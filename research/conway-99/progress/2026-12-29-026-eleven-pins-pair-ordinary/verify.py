from itertools import combinations,combinations_with_replacement,product
from collections import Counter
from fractions import Fraction
R=(53,77,83,106,154,166,169,212)
X=tuple(sum((r>>j&1)<<i for i,r in enumerate(R)) for j in range(8))
for S in (R,X):
 assert set(r.bit_count() for r in S)=={4}
 ks=Counter((a&b).bit_count() for a,b in combinations(S,2))
 assert ks=={1:8,2:20}
 for a,b in combinations(S,2):
  c=(a&b).bit_count()
  # Each signed site sees two highs. Total common-neighbor capacity is two.
  assert 4-(2-c)>=3
  if 8-(a|b).bit_count()>=2:assert c==2 and 4-(2-c)==4
for k in range(9):
 for a,b,ell in product(range(9),range(9),range(5)):
  if 5+max(a,b)+ell>k or min(a,b)<k-5:continue
  assert not ell
  assert a<k-4
assert [t for t in combinations_with_replacement(range(9,14),3) if sum(t)<=29 and t!=(9,9,9)]==[(9,9,10),(9,9,11),(9,10,10)]
assert [(r,w)for r in range(10,14)for w in (0,1)if 108-8*r-28-2*w>=0]==[(10,0)]
for ell in (0,1):
 assert 52+2*(2+ell)-5*5-8*3<8+2*ell
vs=[]
for e in range(5):
 for w in range(min(1,e//2)+1):
  k=e-2*w
  edges=[(2*i,2*i+1)for i in range(k)]+([(2*k,2*k+1),(2*k+1,2*k+2)]if w else[])
  vs.append(sum(Fraction(1,1 if sum(set(ed).isdisjoint(cut)for ed in edges)>=2 else 2)for cut in combinations(range(13),2)))
assert vs==[39,39,57,Fraction(123,2),72,Fraction(139,2),78,76]
assert 78*84912==6623136
print('PASS both ordinary shores 56 pairs; high-union and cross-avoidance contradiction; three remaining 018 distance types; e(Q)=2 contradiction; eight 78-deletion ledgers; 6623136 distinct eleven-sets.')
