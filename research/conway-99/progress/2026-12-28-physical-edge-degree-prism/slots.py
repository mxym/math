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
