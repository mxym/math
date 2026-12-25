"""Zhang, Yongxian. Finite arithmetic checks; combinatorial inputs in README."""
from itertools import combinations, product
from math import comb
# (sorted true Hoffman intersections, blind intersection, support intersection,
#  blind-to-opposite-support, absolute physical product), from a72f90bc
rows=[((0,0,2,2),0,4,0,4),((1,1,1,1),0,4,0,0),
      ((3,6,6,10),3,1,3,1),((4,4,5,5),2,2,2,2),
      ((4,4,5,5),3,6,0,2),((7,7,9,9),5,4,2,4),
      ((7,9,9,14),6,3,3,3)]
spectrum={0,1,2,4}
keep=[r for r in rows if r[-1] in spectrum and r[-1] not in {1,2}
      and 9 not in r[0]] # no024 angle transfer, no026 coclique difference
assert {(r[1],r[3],r[-1]) for r in keep}=={(0,0,0),(0,0,4)}
assert len([r for r in keep if 15 in r[0]])==0
# Three of five positives occur in both blind sets when a midpoint is reused.
triples=list(map(set,combinations(range(5),3)))
assert min(len(a&b) for a in triples for b in triples)==1
# Exactly one available orientation after choosing f. Check every feasible
# four-zero pinned mate configuration up to exchanging which mate end is zero.
words=list(product(range(2),repeat=6)); maximum=0; pins=0
for subset in combinations(range(6),4):
 for values in product(range(2),repeat=4):
  pins+=1
  pool=[w for w in words if all(w[i]==v for i,v in zip(subset,values))]
  assert len(pool)==4
  for k in range(1,5):
   for a in combinations(pool,k):
    if all(2<=sum(i!=j for i,j in zip(u,v))<=4 for u,v in combinations(a,2)):
     maximum=max(maximum,k)
assert pins==240 and maximum==2
for F in range(3):
 D=15*3*maximum*comb(F,2)
 ceiling=0 if F==0 else min(716,358+D)
 assert ceiling==(0,358,448)[F]
print("PASS: surviving blind/support intersections zero; 240 pinned wing cases, cap 2; F=0/1/2 gives 0/358/448.")
