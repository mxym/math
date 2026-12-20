"""Pointwise high-side bound from small exceptional axial diagrams; integer-only."""
from itertools import combinations,product
from functools import lru_cache
E=tuple(combinations(range(7),2))
@lru_cache(None)
def axis(b,z,r,p):
 # b blue cells; z zero-flip; r one-flip reversing axis; p one-flip preserving it.
 # Every blue cell contributes one U and one opposite V, hence +1 to q at each sign.
 if b+2*z+r==1 and p==0 and (b+r)%2:return None
 x=2*z+r
 return max(sum(d for d in (x+b1+2*p1,x+(b-b1)+2*(p-p1))if d>=3)for b1 in range(b+1)for p1 in range(p+1))
def maxside(v,d):
 best=None; ct=0
 for B in combinations(range(21),v):
  ds=[sum(i in E[e]for e in B)for i in range(7)];R=sorted(set(range(21))-set(B))
  for z in range(d//4+1):
   o=(d-4*z)//2
   for Z in combinations(R,z):
    zs=[sum(i in E[e]for e in Z)for i in range(7)]
    for O in combinations([e for e in R if e not in Z],o):
     for sg in product((0,1),repeat=o):
      hs=[0]*7;ts=[0]*7
      for e,s in zip(O,sg):hs[E[e][s]]+=1;ts[E[e][1-s]]+=1
      vals=[axis(*args) for args in zip(ds,zs,hs,ts)]
      if None in vals:continue
      ct+=1;cost=sum(vals);best=cost if best is None else max(best,cost)
 return best,ct
if __name__=='__main__':
 for v in range(5):
  for d in range(0,8,2):
   if (v,d)==(0,0)or 8*v+5*d>=36:continue
   b,c=maxside(v,d)
   print(v,d,b,c,flush=True)
   assert b is None or 2*b<=12*v+9*d-36
