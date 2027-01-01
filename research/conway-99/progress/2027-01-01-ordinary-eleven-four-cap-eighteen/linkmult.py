from itertools import combinations_with_replacement
from functools import lru_cache
def graph(d):
 d=sorted(d,reverse=True);n=len(d)
 return sum(d)%2==0 and all(sum(d[:i])<=i*(i-1)+sum(min(i,t)for t in d[i:])for i in range(1,n+1))
@lru_cache(None)
def options(c,b,h):
 n=tuple(l for l,f in enumerate(h,1)for _ in range(f));a=(sum(n)+b)//3
 if not graph(tuple(2*v for v in n)+(2,)*b):return ()
 ds=[]
 def rec(i,x,nr):
  if i==len(h):
   if nr:return
   y=tuple(u-v for u,v in zip(n,x))
   if graph(x)and graph([2*z for z in y])and graph([2*u-v for u,v in zip(n,x)]):ds.append(tuple(x))
   return
  k=i+1;mi=max(0,2*k-c+1,k-a+b);ma=min(k,b)
  for w in combinations_with_replacement(range(mi,ma+1),h[i]):
   if sum(w)<=nr:rec(i+1,x+w,nr-sum(w))
 rec(0,(),2*b)
 return tuple(ds)
