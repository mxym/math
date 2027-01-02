from itertools import combinations_with_replacement,combinations
from math import comb
from fractions import Fraction as F
from functools import lru_cache
rows=(43,86,89,101,149,172,178,202);col=tuple(sum(1<<i for i,m in enumerate(rows)if m>>j&1)for j in range(8))
for X in (rows,col):
 assert all(m.bit_count()==4 for m in X) and min((x&y).bit_count()for x,y in combinations(X,2))==1
@lru_cache(None)
def okay(b,l):
 return any(sum(t)==4*b and sum(comb(u,2)for u in t)<=2*comb(b,2) and t.count(3)<=comb(b,3) for t in combinations_with_replacement(range(min(3,b)+1),l))
allrows=set()
for p in range(9):
 for m in range(p+1):
  for a in range(9-p):
   for b in range(9-m):
    if a-b!=3*(p-m)or not okay(a,8-m-b)or not okay(b,8-p-a):continue
    if (p,m,a,b)==(2,0,6,0):continue # the same-shore common neighbor from the explicit board
    allrows.add((p,m,a,b))
assert all(0<=p-m<=1 and ((a,b)==(3,0)and m<=2 if p>m else a==b and a<=(2 if p==0 else 1 if p<=3 else 0))for p,m,a,b in allrows)
assert -F(7,3)*F(9,15)-F(1,2)+F(9,10)==-1
assert -F(2,35)+F(1,5)+F(1,7)==F(2,7)
print('PASS. Necessary signed traces:',sorted(allrows))
