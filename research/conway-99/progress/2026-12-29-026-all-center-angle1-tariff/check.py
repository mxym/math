"""Upper frontier for actual product-one payments. 1+2+3 counts label occupied dark count 0,1,2."""
from itertools import product,combinations
from functools import lru_cache
from collections import defaultdict
def shore(e,w):
 # Each component of a nonisolated shore is an edge or a three-vertex path.
 # Describe each vertex by mask of incident internal edges; equal masks denote distinct endpoints.
 vs=[]
 for j in range(w):
  x,y=1<<(2*j),1<<(2*j+1);vs.extend((x,x|y,y))
 for k in range(2*w,e):vs.extend((1<<k,1<<k))
 return vs
def front(S):
 return sorted(x for x in S if not any(x!=y and all(a<=b for a,b in zip(x,y))for y in S))
def profile(e,p,q):
 L=shore(e,p);R=shore(e,q);U=[m.bit_count()for m in L];V=[m.bit_count()for m in R]
 # Process rows. Choose all paid columns at once (0,1,2) respecting row degree, every
 # column's degree over time, and prior rectangles. Equal vertex masks are still distinct.
 def rect(i,j):
  return sum(1<<(r*e+s)for r in range(e)if L[i]>>r&1 for s in range(e)if R[j]>>s&1)
 opt=[]
 for i,u in enumerate(U):
  ls=[]
  for n in range(u+1):
   for js in combinations(range(len(R)),n):
    typ=[U[i]+V[j]-2 for j in js]
    if any(k==1 and e not in (2,3) or k==2 and e!=3 for k in typ):continue
    z=0
    for j in js:
     mr=rect(i,j)
     if z&mr:break
     z|=mr
    else:ls.append((js,z,tuple(typ.count(k)for k in range(3))))
  opt.append(ls)
 @lru_cache(None)
 def solve(i,remain,used):
  if i==len(L):return ((0,0,0),)
  s=set()
  for js,m,v in opt[i]:
   if used&m or any(not remain[j]for j in js):continue
   b=list(remain)
   for j in js:b[j]-=1
   for w in solve(i+1,tuple(b),used|m):
    s.add(tuple(a+c for a,c in zip(v,w)))
  return tuple(front(s))
 # e4 can only pay k=0; match nonisolated degree-one vertices. Direct 4x4 enumeration
 # or a trivial uniform bound suffices; do not use e4 to price others.
 if e==4:
  # Safe simple bound, not asserted optimal.
  return [(min(sum(u==1 for u in U),sum(v==1 for v in V)),0,0)]
 return solve(0,tuple(V),0)
def main():
 for e in range(5):
  for x in range(e//2+1):
   for y in range(x,e//2+1):
    if x+y>(0,0,2,2,1)[e]:continue
    S=profile(e,x,y);print(e,(x,y),S,flush=True)
    assert all(2*a+b<=4*e-2*(x+y)and b+2*c<=2*(x+y)and a+2*b+4*c<=e*e and sum((a,b,c))<=2*e for a,b,c in S) if e<4 else True
    if e in(2,3):assert max(b for a,b,c in S)<=(2 if e==2 else 3)
if __name__=='__main__':main()
