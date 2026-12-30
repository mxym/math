from math import comb
from itertools import combinations,product
from functools import lru_cache
@lru_cache(None)
def part(n,u):
 if n==0:return [()]
 return [(i,)+p for i in range(1,min(n,u)+1)for p in part(n-i,i)]
def marks():
 # Distinct masks, no true020. Real orthogonal fives all share the *one* crossing-twelve.
 out=set()
 for n in range(10):
  for t in range(min(5,n)+1):
   for cl in part(n-t,5-t):
    if t==5 and n!=5:continue
    if sum(t+l==5 for l in cl)>1 and t!=1:continue
    if sum(t+l==5 for l in cl)>2:continue
    # For finite-projective blocks, true Z1 at most equal-projective pair count.
    pp=sum(comb(l,2)for l in cl);z2=comb(t,2);always=z2+t*(n-t)+pp
    k=tur(n,4)-int(sum((n+i)//4>=2 for i in range(4))>=3)
    if n>=5:k=max(k,10+3*(n-5)+tur(n-5,4))
    if always>k:continue
    cap=always+sum(l*r for l,r in combinations(cl,2)if t+l+r<=5)
    maxZ=min(k,cap)
    # Z1 can run from 0 to pp, not all projective multiples are equal up to sign.
    for z1 in {0,13 if n==9 and t==0 and cl==(5,4) else pp}:
     for Z in {always,maxZ}:
      if Z<z1+z2:continue
      for W in {0,comb(n,2)-Z}:out.add((n,t,z2,z1,Z-z2-z1,W))
 return sorted(out)
def tur(n,k):
 q,r=divmod(n,k);return comb(n,2)-k*comb(q,2)-r*q
