"""The remaining graph: exact graph-oriented two-plus-three endpoint model."""
import itertools
from itertools import combinations,product
from collections import Counter,defaultdict
from math import comb
import numpy as np
from fractions import Fraction as F
from scipy.sparse import coo_matrix,csc_matrix


import json
P=list(combinations(range(5),2))
d=lambda i,j:0 if i==j else 18 if (i<2)!=(j<2) else 20
M0=np.array([[648 if i==j else 81*(16-d(i,j))//2 for j in range(5)]for i in range(5)])
from sympy import Matrix
G=Matrix(M0);det=int(G.det());U=np.array(G.adjugate(),dtype=np.int64);assert det==62762119218000
def sd(j,l,s,mk):
 r=196-7*(F(19+63*j,27)+(F(1,9),F(179,72),F(64,9))[l]-F((44-18*j-27*l)**2,5292))
 v=[54*j+81*l-216-189*s*((mk>>i)&1)for i in range(5)]
 return sum(a*int(k)*b for aa,a in enumerate(v)for k,b in zip(U[aa],v))<=r*det
J=('J',0,0,0,0,0,-1);H=('H',0,1,0,0,0,0)
def roles():
 R=[J,H]
 for j,l,s,a,b in product(range(8),range(3),[-1,0,1],range(3),range(4)):
  if (not s)!=(a+b==0):continue
  cent=j+l-4-s*b
  if not -1<=cent<=1:continue
  if not sd(j,l,s,(1<<a)-1|(((1<<b)-1)<<2)):continue
  val=[j+l-4-s*k for k in range(max(0,a+b-2),min(3,a+b)+1)]
  if min(val)<-2 or max(val)>1:continue
  R.append(('O',j,l,s,a,b,cent))
 return R
def solve():
 R=roles();vals=defaultdict(dict);rhs=[];names=[]
 def row(name,bb):names.append(name);rhs.append(bb);return len(rhs)-1
 def add(i,j,v):
  if v:vals[j][i]=vals[j].get(i,0)+v
 def glob(name,b,fn):
  z=row(name,b)
  for i,r in enumerate(R):add(z,i,fn(*r))
 glob('J',19,lambda t,*r:t=='J');glob('H',2,lambda t,*r:t=='H');glob('99',99,lambda *r:1);glob('cap',1,lambda t,j,l,*r:l==2)
 for k in range(2):
  q=2+k
  for sg,bb in [(1,5),(-1,7)]:glob(('sg',k,sg),q*bb,lambda t,j,l,s,a,b,u:(a,b)[k]*int(s==sg))
  glob(('inter',k),2*comb(q,2),lambda t,j,l,s,a,b,u:comb((a,b)[k],2))
 glob('cross',18,lambda t,j,l,s,a,b,u:a*b)
 for val,bb in [(1,2),(-1,35)]:glob(('cent',val),bb,lambda t,j,l,s,a,b,u:val==u)
 off=len(rhs);K=9
 base=lambda t:-2 if t!='O' else 0
 for i,(t,j,l,s,a,b,u) in enumerate(R):
  vec=[14,j,l,38-j+12*int(t=='J'),4-l+12*int(t=='H')]
  for n,v in [(2,a),(3,b)]:vec.extend([v*(-8-4*(base(t)+s)),(n-v)*(-8-4*base(t))])
  for k,v in enumerate(vec):add(row((i,k),0),i,-v)
 A=[]
 def arc(i,r,j,v,aa,bb,col):
  t,d,l,s,a,b,u=r;t0,d0,l0,s0,c,e,v=v
  w=[1,t0=='J',t0=='H',d0,l0]
  for n,lx,ly,h in [(2,a,c,aa),(3,b,e,bb)]:w.extend([base(t0)*lx+s0*h,base(t0)*(n-lx)+s0*(ly-h)])
  for k,vv in enumerate(w):add(off+K*i+k,col,vv)
 def high(s,k):return k if s>0 else 31^k if s<0 else 0
 for i,r in enumerate(R):
  t,d1,l,s,a,b,u=r
  for j in range(i,len(R)):
   t0,d2,l0,s0,c,e,uu=R[j]
   if t=='J' and d2==0 or t=='H' and l0==0:continue
   if t!='H' and t0!='H' and ((l==2 and l0>0) or (l0==2 and l>0)):continue
   for h in range(max(0,a+c-2),min(a,c)+1):
    for k in range(max(0,b+e-3),min(b,e)+1):
     S=(1<<a)-1|(((1<<b)-1)<<2)
     T=(1<<h)-1|(((1<<(c-h))-1)<<a)|(((1<<k)-1)<<2)|(((1<<(e-k))-1)<<(2+b))
     p,q=high(s,S),high(s0,T)
     if (p&q) and (p|q)!=31:continue
     col=len(R)+len(A);arc(i,r,j,R[j],h,k,col);arc(j,R[j],i,r,h,k,col);A.append((i,j,h,k))
 ix=[];iy=[];data=[]
 for j,a in vals.items():
  for k,v in a.items():
   if v:ix.append(k);iy.append(j);data.append(v)
 return R,coo_matrix((data,(ix,iy)),shape=(len(rhs),len(R)+len(A))).tocsc(),np.array(rhs),A
