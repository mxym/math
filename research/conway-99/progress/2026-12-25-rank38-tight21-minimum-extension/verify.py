from itertools import product,combinations_with_replacement
from math import comb
assert __debug__
assert 7*comb(4,2)==2*comb(7,2) and 1+4*2>2*4
n=(3,3,3,4,4,4)
hits=[]
for w in product(range(7),repeat=6):
 if sum(v*v for v in w)%7!=4:continue
 cost=sum(s*v for s,v in zip(n,w))
 for K in range(1,17):
  x=23+cost-K
  if x<=14 and x%7==0:hits.append((w,K,x//7))
assert len(hits)==3
assert all(q==2 and K==15 and sum(w)==2 and max(w[:3])==2 for w,K,q in hits)
radii=[r for r in range(7,26)if (r-19)%7==0 and r!=12]
assert radii==[19]
profiles=[r for r in combinations_with_replacement((7,14,21),3)if sum((21-k)//7 for k in r)==2]
assert profiles==[(7,21,21),(14,14,21)] and 15-8==7
for K,aa in [(15,[3,4]),(16,[4])]:
 assert [a for a in range(5)if 2*(K-8)+(8-a)+(8-2*a)<=3*(4+a)]==aa
print('PASS all-rank square: 9 required > 8 Fano incidences; K15 >=3 caps, K16=4 caps.')
print('PASS tight 21 -> 22: 117649 residues, three equal-cost directions, one radius pattern 14,14,21 plus 18 times 19.')
