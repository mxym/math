from itertools import product,combinations
from collections import Counter
def parts(n,mm=3):
 if n==0:yield ();return
 for k in range(min(mm,n),0,-1):
  for v in parts(n-k,k):yield (k,)+v
def component(co,m):
 r=[(x*m+3)%7-3 for x in co];good={}
 # each mod7 coefficient permits lifts; only need bounded necessary witnesses
 for ss in product(range(-1,2),repeat=len(r)):
  a=tuple(x+7*y for x,y in zip(r,ss));v=sum(z*z for z in a)-sum(x*y for i,x in enumerate(a)for y in a[:i]);k=sum(a)
  if v<good.get(k,10000):good[k]=v
 return good
from functools import lru_cache
component=lru_cache(None)(component)
from itertools import combinations_with_replacement as cwr
def enum(part,prev=None):
 if not part:yield ();return
 for co in cwr(range(1,7),part[0]):
  if prev and prev[0]==part[0] and co<prev[1]:continue
  for v in enum(part[1:],(part[0],co)):yield (co,)+v
def comb(sc,m):
 costs={0:0}
 for co in sc:
  a=component(co,m);n={}
  for k,u in costs.items():
   for j,v in a.items():
    if u+v<n.get(k+j,20000):n[k+j]=u+v
  costs=n
 return costs.get(0,10000)
freq=Counter();bad=[]
for k in range(2,8):
 for pp in parts(k):
  if pp.count(3)>1:continue
  h=Counter()
  for sc in enum(pp):
   if sum(map(sum,sc))%7:continue
   v=min(comb(sc,m)for m in (1,2,3));h[v]+=1
   if v>=49:bad.append((v,sc))
  print(k,pp,max(h,default=0),sum(h.values()),sum(n for v,n in h.items()if v>=49),flush=True);freq.update(h)
assert sum(freq.values())==14406 and max(freq)==42 and not bad
print('PASS 14406 coefficient types; maximal certified E is 42, hence cost at most 12.')
