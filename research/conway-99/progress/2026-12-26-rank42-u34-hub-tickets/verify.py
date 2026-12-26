from itertools import product,combinations_with_replacement
from math import comb
from collections import Counter
V=tuple(x for x in product(range(7),repeat=2)if sum(z*z for z in x)%7==6)
neg=lambda x:tuple(-z%7 for z in x)
zs=lambda a:all(sum(x[i]for x in a)%7==0 for i in range(2))
assert len(V)==8
tri=list(combinations_with_replacement(V,3))
assert len(tri)==120 and not any(zs(x)for x in tri)
quad=list(combinations_with_replacement(V,4))
zero=[a for a in quad if zs(a)]
assert len(quad)==330 and len(zero)==10
for a in zero:
 n=Counter(a);assert all(n[v]==n[neg(v)]for v in V)
 assert sum(n[v]*n[neg(v)]for v in V if v<neg(v)) in (2,4)
tar=[8,16,10,18,12,6]
def enum(j,n,x):
 if j==5:
  if x==6*n:yield (n,)
  return
 for u in range(min(n,x//tar[j])+1):
  yield from ((u,)+v for v in enum(j+1,n-u,x-u*tar[j]))
vec=list(enum(0,34,212));assert len(vec)==4
assert sorted((35-x[-1],x) for x in vec)==[(3,(0,0,2,0,0,32)),(3,(1,0,0,0,1,32)),(4,(2,0,1,0,0,31)),(5,(4,0,0,0,0,30))]
print('PASS seven true triple tickets; two complete e119 radial families excluded, two remaining; 120/330/10 finite-circle fingerprints')