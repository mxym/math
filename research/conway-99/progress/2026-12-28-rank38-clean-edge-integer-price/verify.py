CK=lambda n:n*(n-1)//2
def edgegen():
 from itertools import combinations_with_replacement
 # For each edge the 12 square labels; each passing line uses 2 or 3, no pair of labels repeated.
 # Form counts of labels occurring 0..5 times, up to individual-line partner constraints.
 def part(h,n,c):
  if h==5:yield tuple(c+[n]);return
  for u in range(n+1):yield from part(h+1,n-u,c+[u])
 for ns in part(0,12,[]):
  s=sum(k*v for k,v in enumerate(ns)); by=sum(CK(k)*v for k,v in enumerate(ns)); m=12-ns[0]
  for r in range((s+2)//3,min(20,s//2)+1):
   x=3*r-s
   if not 0<=x<=r or by>CK(r) or 3*r-2*x>CK(m):continue
   if x>12-ns[5] or 3*r-2*x>CK(m)-max(0,m-6):continue
   if any(k>m-1 and v for k,v in enumerate(ns[1:],1)):continue
   if 3*(r-x)>sum(v*min(k,m-1-k)for k,v in enumerate(ns)if k and v):continue
   if sum(k*v*(5-k) for k,v in enumerate(ns))<max(0,9-r)*x+max(0,13-r)*(r-x):continue
   yield (r,x,ns,by)
from collections import Counter
from functools import lru_cache
from pathlib import Path
from itertools import product
import runpy,sys,json,time
@lru_cache(None)
def eg(d):
 d=sorted(d,reverse=True);n=len(d)
 return not (sum(d)%2) and all(sum(d[:k])<=k*(k-1)+sum(min(k,v)for v in d[k:])for k in range(1,n+1))
def necessary(r,x,ns):
 d=tuple(k for k,v in reversed(list(enumerate(ns)))for _ in range(v)if k);m=len(d);y=r-x
 if not d:return (0,1,0)
 lo=[max(0,2*z-m+1,z-y)for z in d];hi=[min(x,z)for z in d];n=len(d)
 inp=sum(k*(k-1)//2 for k in d);best=99;ct=0;u=[0]*n;need=max(0,m-6);R=[0]*(n+1);T=[0]*(n+1)
 for i in range(n-1,-1,-1):R[i]=R[i+1]+lo[i];T[i]=T[i+1]+hi[i]
 floor=max(0,2*need-(m*(m-1)//2-3*r+2*x))
 def rec(i,s):
  nonlocal best,ct
  if best==floor or s<R[i]or s>T[i]:return
  if i<n:
   h=hi[i]if not i or d[i]!=d[i-1]else min(hi[i],u[i-1])
   for a in range(lo[i],min(h,s)+1):
    u[i]=a;rec(i+1,s-a)
   return
  a=tuple(u);g=tuple(m-1-2*z+b for z,b in zip(d,u));t=tuple(2*(z-b)for z,b in zip(d,u))
  if sum(z>0 for z in g)<2*need or not eg(tuple(sorted(a)))or not eg(tuple(sorted(g)))or not eg(tuple(sorted(t))):return
  gs=sum(min(2,z)for z in g)//2;pr=max(0,2*need-gs);ct+=1;best=min(best,pr)
 rec(0,2*x)
 return best if ct else -1,ct,inp

from fractions import Fraction
w=(0,36,59,74,69,64)
def verify():
 n=bad=0
 for r,u,h,b in edgegen():
  n+=1
  if r>17 or u>h[0] or u==h[0]==1:continue
  if 45*r<=sum(x*y for x,y in zip(w,h)):continue
  bad+=1
  assert necessary(r,u,h)[0]<0,(r,u,h)
 assert n==18645 and bad==29
 print('edge price: 18645 complete prior candidates, 29 violating candidates after clean hinge, all 29 fail the physical wing degree test')
 for c,cap in ((89,226),(178,157)):
  num=178*4158; den=45*32+10*40+c*16
  for s in range(6):
   for p in (range(3) if c==89 else range(2)):
    if s*p==0:assert 10*s+c*p+2*w[s]<=178
  assert num//den==cap
  print('exact D bound',Fraction(num,den),'integer',cap)
if __name__=='__main__':verify()

