import sys,itertools as it
from functools import lru_cache
from collections import Counter
mode=sys.argv[1];n=7;A=([28,96,1,1,1,2,2] if mode=='h' else [10,17,96,1,2,4,4])
G=[]
for pi in it.permutations(range(n)):
 if all((A[i]>>j&1)==(A[pi[i]]>>pi[j]&1)for i in range(n)for j in range(n)):G.append(pi)
@lru_cache(None)
def permmap(p):
 return tuple(sum((1<<k)for k in range(8)if j>>p[k]&1)for j in range(256))
@lru_cache(None)
def front(a):
 orders=set();best=None
 for g in G:
  r=[a[i]for i in g];v=[tuple(x>>i&1 for x in r)for i in range(8)];p=sorted(range(8),key=v.__getitem__);q=tuple(sorted(v))
  if best is None or q<best:best=q;orders.clear()
  if q!=best:continue
  b=[list(y)for k,y in it.groupby(p,key=v.__getitem__)]
  for k in it.product(*(it.permutations(t)for t in b)):orders.add(tuple(i for x in k for i in x))
 first=tuple(sum(d[i]<<j for j,d in enumerate(best)) for i in range(n))
 return first,tuple(permmap(o)for o in orders)
s=set()
for line in open(sys.argv[2]):
 r=tuple(map(int,line.split()));a,p=front(r[:n]);b=min(tuple(sorted(t[i]for i in r[n:]))for t in p);s.add(a+b)
with open(sys.argv[3],'w')as f:
 for z in sorted(s):print(*z,file=f)
print(mode,len(s),len(G),front.cache_info(),flush=True)
