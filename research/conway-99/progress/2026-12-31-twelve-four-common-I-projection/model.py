"""Exact matrix generation; SciPy is used solely for sparse storage."""
import numpy as np
from scipy.sparse import coo_matrix,csc_matrix
from itertools import product
from math import comb
from collections import defaultdict
def gen(m):
 masks=(1<<m)-1
 R=[('J',0,0,0,0),('H',0,1,0,0)]
 for j,l,s,a in product(range(8),range(3),[-1,0,1],range(m+1)):
  if (s==0)!=(a==0):continue
  # common three field centroids on every triple
  lo,hi=max(0,a-(m-3)),min(a,3)
  if min(j+l-4-s*lo,j+l-4-s*hi)<-2 or max(j+l-4-s*lo,j+l-4-s*hi)>2:continue
  R.append(('out',j,l,s,a))
 ng=len(R);co=defaultdict(dict);rhs=[]
 def row(d=0):rhs.append(d);return len(rhs)-1
 def add(i,j,v):
  if v:co[j][i]=co[j].get(i,0)+v
 def gl(b,coef):
  i=row(b)
  for j,r in enumerate(R):add(i,j,coef(*r))
  return i
 gl(19,lambda t,*_:t=='J');gl(2,lambda t,*_:t=='H');gl(99,lambda *r:1)
 gl(5*m,lambda t,j,l,s,a:a*int(s==1));gl(7*m,lambda t,j,l,s,a:a*int(s==-1))
 gl(1,lambda t,j,l,s,a:l==2)
 # summed pair intersection: impose bounds via 2 one-sided rows/slacks
 sl=[]
 for bound,sg in [(2*comb(m,2)+m*m//4,1),(max(comb(m,2),12*comb(m,2)-4*m*m),-1)]:
  sl.append((gl(bound,lambda t,j,l,s,a:comb(a,2)),sg))
 # charge-3 norm<=41, max 1 positive double (foreign +2 triggers unique positive).
 def count2(j,l,s,a):
  return sum(comb(a,k)*comb(m-a,3-k) for k in range(4) if k<=a and 3-k<=m-a and j+l-4-s*k==2)
 sl.append((gl(comb(m,3),lambda t,j,l,s,a:0 if t!='out' else count2(j,l,s,a)),1))
 K=7;off=len(rhs);p0=lambda t:-2 if t in ['J','H'] else 0
 for i,(t,j,l,s,a) in enumerate(R):
  demands=[14,j,l,38-j+12*(t=='J'),4-l+12*(t=='H'),a*(-8-4*(p0(t)+s)),(m-a)*(-8-4*p0(t))]
  for k,d in enumerate(demands):add(row(),i,-d)
 A=[]
 def arc(i,r,j,v,h,c):
  t,d,l,s,a=r;u,d0,l0,s0,b=v
  vals=[1,int(u=='J'),int(u=='H'),d0,l0,p0(u)*a+s0*h,p0(u)*(m-a)+s0*(b-h)]
  for k,v in enumerate(vals):add(off+K*i+k,c,v)
 for i,r in enumerate(R):
  t,d,l,s,a=r
  for j in range(i,len(R)):
   u,jj,ll,ss,b=R[j]
   if (t=='J' and not jj) or (t=='H' and not ll):continue
   if t!='H' and u!='H' and ((l==2 and ll>0) or (ll==2 and l>0)):continue
   for h in range(max(0,a+b-m),min(a,b)+1):
    high=lambda x,mk:mk if x>0 else masks^mk if x<0 else 0
    S1=(1<<a)-1;S2=((1<<h)-1)|(((1<<(b-h))-1)<<a)
    ar=high(s,S1);br=high(ss,S2)
    if ar&br and (ar|br)!=masks:continue
    c=len(R)+len(A);arc(i,r,j,R[j],h,c);arc(j,R[j],i,r,h,c);A.append((i,j,h))
 cid=len(A)+len(R)
 for i,v in sl:add(i,cid,v);cid+=1
 v=[];ix=[];iy=[]
 for j,nm in co.items():
  for i,d in nm.items():
   if d:ix.append(i);iy.append(j);v.append(d)
 return R,coo_matrix((v,(ix,iy)),shape=(len(rhs),cid)).tocsc(),np.array(rhs,dtype=int),A

from itertools import combinations

from itertools import permutations
from functools import lru_cache
gen=lru_cache(None)(gen)
def lists(n):
 P=list(combinations(range(n),2));I={a:i for i,a in enumerate(P)};TR=[tuple(I[y] for y in combinations(s,2)) for s in combinations(range(n),3)];return P,I,TR
def enum(n):
 P,I,TR=lists(n);ps=[[I[tuple(sorted((p[i],p[j])))]for i,j in P]for p in permutations(range(n))]
 for g in product([18,20,22],repeat=len(P)):
  if sum(g)<=8*n*n and all(56<=sum(g[k]for k in tri)<=60 for tri in TR) and all(g<=tuple(g[k]for k in v)for v in ps):yield g
from scipy.sparse import coo_matrix,hstack,vstack
from collections import Counter
import sys
def extend(gs,nfields):
 P,I,TR=lists(nfields)
 R,M,b,arcs=gen(nfields);S=list(combinations(range(nfields),3));TM=[sum(1<<a for a in t) for t in S]
 norms=[97-sum(gs[k] for k in q) for q in TR]
 # Absolute site projection containing all five original fields and all 21 stations.
 # Project station I first, leaving measured residual. Additional five-site residual per y.
 from fractions import Fraction as F
 from sympy import Matrix
 G=[[648 if i==j else 81*(16-gs[I[tuple(sorted((i,j)))]])//2 for j in range(nfields)]for i in range(nfields)]
 # G is the centered Schur residual on five X_i.
 U=Matrix(G); ok=U.is_positive_semidefinite
 assert ok
 piv=U.rref()[1];B=U.extract(piv,piv);Dt=int(B.det());adj=B.adjugate()
 def sd(j,l,sg,mk):
  r=196-7*(F(19+63*j,27)+(F(1,9),F(179,72),F(64,9))[l]-F((44-18*j-27*l)**2,5292))
  v=[54*j+81*l-216-189*sg*((mk>>i)&1) for i in range(nfields)]
  w=Matrix([v[i] for i in piv]);b=adj*w
  if any(sum(int(U[k,i])*int(u)for i,u in zip(piv,b))!=Dt*v[k] for k in range(nfields)):return False
  return r*Dt>=int((w.T*b)[0])
 NE=[]
 for ri,(t,j,l,sg,a) in enumerate(R):
  if t!='out':opts={0}
  else:opts=[mk for mk in range(1<<nfields)if mk.bit_count()==a]
  for mk in opts:
   if t=="out" and not sd(j,l,sg,mk):continue
   Z=[(-1 if t=='J' else 0) if t!='out' else j+l-4-sg*(mk&u).bit_count() for u in TM]
   if any(abs(v)>1 and n==37 or v>=2 and n==41 for n,v in zip(norms,Z)):continue
   # No 337 cap assumption in the 24 general prices.
   NE.append((ri,mk,Z))
 n=len(NE);cols=[{} for _ in NE];rhs=[];sl=[];old=[]
 def row0(bb,terms,var=None,s=0):
  k=len(rhs);rhs.append(bb)
  for i,c in terms:
   if c:cols[i][k]=c
  if var is not None:old.append((k,var,-1))
  if s:sl.append((k,s))
 for r in range(len(R)):row0(0,[(i,1)for i,(x,_,_)in enumerate(NE)if x==r],var=r)
 for j in range(nfields):
  for s,bb in [(1,5),(-1,7)]:
   row0(bb,[(i,int(R[r][3]==s)*((mk>>j)&1))for i,(r,mk,_)in enumerate(NE)])
 for (i,j),d in zip(P,gs):row0(12-d//2,[(p,(mk>>i)&(mk>>j)&1)for p,(_,mk,_)in enumerate(NE)])
 for k,T in enumerate(TM):
  row0(norms[k],[(i,Z[k]**2) for i,(_,_,Z) in enumerate(NE)])
  if norms[k]==39:row0(1,[(i,int(abs(Z[k])==2)) for i,(_,_,Z) in enumerate(NE)],s=1)
  if norms[k]==37:
   row0(2,[(i,Z[k]==1) for i,(_,_,Z) in enumerate(NE)])
   row0(35,[(i,Z[k]==-1) for i,(_,_,Z) in enumerate(NE)])
 # ensure all charge3 fields exact products with J through actual sum.
 # Include sum of j,l weighted Z and W by using known sums.
 for k,T in enumerate(TM):
  for f,bb in [(1,-38),(2,-12)]:
   row0(bb,[(i,(max(R[r][1],0) if f==1 else R[r][2])*Z[k]) for i,(r,mk,Z) in enumerate(NE)])
 # Sum of W on neighbors of each j, of z/w etc for each individual i.
 for k in range(nfields):
  for f,bb in [(1,0),(2,0)]:
   row0(bb,[(i,R[r][f]*(-2 if R[r][0]!='out' else R[r][3]*((mk>>k)&1))) for i,(r,mk,Z) in enumerate(NE)])
 off=M.shape[0];base=M.shape[1];ix=[];iy=[];data=[]
 for k,var,c in old:ix.append(k);iy.append(var);data.append(c)
 for i,c in enumerate(cols):
  for k,v in c.items():ix.append(k);iy.append(i+base);data.append(v)
 for i,(k,s) in enumerate(sl):ix.append(k);iy.append(i+base+len(cols));data.append(s)
 cm=coo_matrix((data,(ix,iy)),shape=(len(rhs),base+len(cols)+len(sl))).tocsc()
 b2=np.r_[b,rhs]
 return vstack((hstack([M,csc_matrix((off,len(cols)+len(sl)))]),cm)).tocsc(),b2
