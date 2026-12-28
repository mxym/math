from itertools import product
from math import comb
if not __debug__:raise RuntimeError('assertions required')
V=(-4,-2,-1,1,2,4)
rows={x for x in product(V,repeat=3)if sum(x)==8}
assert rows=={(4,2,2),(2,4,2),(2,2,4)}
for g,h in product(rows,repeat=2):
 assert any(x==y==2 for x,y in zip(g,h))
def beta(n,k):
 q,s=divmod(n,k);return k*comb(q,2)+q*s
for f in range(56):
 assert beta(f,10)==max(j*f-10*comb(j+1,2)for j in range(7))
assert [beta(i,10)for i in (28,35,45,54)]==[26,45,80,120]
print('PASS three signed row types, nine simultaneous row pairs, all 56 F counts and six affine pieces')
