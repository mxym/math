"""Integer two-site reduction of component signature (a,b)=(6,15)."""
from itertools import product,combinations_with_replacement
from collections import Counter
from pathlib import Path
from math import isqrt
import json
def dot(v,w):return (v[0]*w[0]+3*v[1]*w[1])%7
def diag(p,q):return 252-33*p-44*q
V=[v for v in product(range(7),repeat=2)if any(v)];T=[(p,q,v)for p in range(7)for q in range(6)for v in V if 3*p+4*q<=22 and(p,q)!=(2,4)and dot(v,v)==(p-q)%7];H=[s for s in T if s[1]>=4]
def vals(d,e,r,odd,small):
 u=isqrt(d*e);return [z for z in range(-u,u+1) if z%7==2*r%7 and z%11==10 and z%2==odd and (not small or z in(-34,-12,10,32))]
def cases():
 for S in combinations_with_replacement(H,2):
  (p,q,v),(s,t,w)=S
  if v!=min(z for i,j,z in H if(i,j)==(p,q)):continue
  lv=([(-1,-1)] if not p and not s else [(-1,0)]if not p else [(0,0),(0,1)])
  d=diag(p,q);e=diag(s,t)
  for L in lv:
   for u in vals(d,e,dot(v,w),int(L[0]>=0 and L[0]==L[1]),q==5 or t==5):
    if 2*u!=d+e:yield S,L,u
def system(S,L,u):
 ta=max(L)+1;d,e=[diag(p,q)for p,q,v in S];G=((d,u),(u,e));rows=Counter()
 for p,q,v in T:
  dd=diag(p,q)
  for m in range(1<<ta):
   if not m.bit_count()<=p<=m.bit_count()+6-ta:continue
   ls=[vals(G[i][i],dd,dot(x,v),0 if L[i]<0 else (m>>L[i])&1,q==5 or s==5)for i,(t,s,x)in enumerate(S)]
   for k,l in product(*ls):
    if d*e*dd+2*u*k*l-d*l*l-e*k*k-dd*u*u<0:continue
    eq=[i for i,z in enumerate((k,l)) if G[i][i]+dd==2*z]
    if any(v!=S[i][2]for i in eq):continue
    if eq and q>=4:cap=3 if q==5 else(4 if not p else 5)
    else:cap=99
    rows[p,q,m,k,l]+=cap
 occ={(p,q,0 if not p else(1<<L[i]),*G[i])for i,(p,q,v)in enumerate(S)}
 assert occ<=rows.keys()
 B=[];hi=[];lo=[]
 for z,cap in sorted(rows.items()):
  p,q,m,k,l=z;B.append([1,p,q]+[(m>>j)&1 for j in range(ta)]+[k,l,k*k,k*l,l*l]);hi.append(min(99,cap));lo.append(int(z in occ))
 rhs=[99,84,315]+[14]*ta+[0,0,462*d,462*u,462*e];return B,rhs,lo,hi
def go(gen=False):
 C={};n=0
 if not gen:C={x[0]:x[1:]for x in json.loads(Path('double14-two615-certs.json').read_text())}
 out=[];kept=Counter()
 for ix,(S,L,u) in enumerate(cases()):
  n+=1;B,rhs,lo,hi=system(S,L,u)
  if gen:
   import numpy as np
   from scipy.optimize import linprog
   A=np.array(B).T;bb=np.array(rhs)-A@lo;U=np.array(hi)-lo
   r=linprog(np.r_[np.zeros(len(B)),1.],A_eq=np.c_[A,bb],b_eq=bb,bounds=list(zip(np.zeros(len(B)+1),np.r_[U,1])),method='highs')
   assert r.success
   if r.fun>1e-7:
    for den in [1,6,60,420,5040,1000000,100000000,10000000000]:
     y=np.rint(r.eqlin.marginals*den).astype(np.int64);gap=int(y@bb-U@np.maximum(0,A.T@y))
     if gap>0:break
    assert gap>0;C[ix]=[[[i,int(t)]for i,t in enumerate(y)if t],gap]
  if ix in C:
   y,h=C[ix];need=sum(rhs[j]*t for j,t in y);upper=0
   for b,l,k in zip(B,lo,hi):
    c=sum(b[j]*t for j,t in y);upper+=c*l+max(c,0)*(k-l)
   assert need-upper==h>0;out.append([ix,y,h])
  else:
   p1,q1,_=S[0];p2,q2,_=S[1];kept[p1,q1,p2,q2,u]+=1
   assert ((p1,q1,p2,q2)==(0,4,0,4)and u in(10,32))or ((p1,q1,p2,q2,u)==(0,4,0,5,-12))or((p1,q1,p2,q2,u)==(1,4,1,4,32)and L==(0,1))
 assert len(C)==len(out)==15 and n==23;print(n,len(out),sum(kept.values()),min(z[2]for z in out),sum(z[2]for z in out))
 if gen:Path('double14-two615-certs.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
if __name__=='__main__':import sys;go('--generate' in sys.argv)
