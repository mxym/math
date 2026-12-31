from itertools import product
from fractions import Fraction as F
if not __debug__:raise RuntimeError('assertions required')
# Real 4-path plus 3-path, in the indexing P4 = 0..3, P3 = 4..6.
edges=[(0,1),(1,2),(2,3),(4,5),(5,6)]
splits={sum(c) for c in product(range(2),repeat=7) if all(c[u]!=c[v]for u,v in edges)}
assert splits=={3,4}
trials=0; survivors=set()
for w in range(10):
 for m in range(13):
  n=24-w-m
  if not m<=n<=12 or 3*n>4*m:continue
  assert m>=7;d=n-m
  for L in range(8):
   trials+=1;outside=7-2*L-3*d
   if outside<0 or m>4*L+outside:continue
   if outside==0 and L not in splits:continue
   survivors.add((w,m,n));assert m==n and w%2==0
assert 9 not in {z[0]for z in survivors} and 48-2*9==30
for D,v in ((8,F(640,17)),(7,F(28))):
 t=F(1,9);c=F(3,D*(D+2))-t/D;assert c>0 and F(6,D+4)>t and (1-t)/c==v
assert int(F(640,17))==37 and F(9,72)==F(1,8) and 7/F(1,8)==56>55
print('PASS: all proper seven-core shore counts',sorted(splits),';',trials,'blind-budget cases give balanced private shores.')
print('PASS: exterior product nine impossible; combined with no ten, 640/17 and strict <28 give at most 37/27 lines.')

