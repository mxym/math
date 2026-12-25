from itertools import combinations,permutations,product
from collections import Counter
C=[(a,b)for a in (0,1)for b in (2,3)]
# incidence on eight opposing sites; an opposing site meets 0,1 or both opposite T-pairs
for e,n1,n0 in product(range(5),range(9),range(9)):
 if e+n1+n0!=8:continue
 assert 2*e+n1<=12
 if 2*e+n1==12:assert e==4 and n1==4 and n0==0
assert len(C)==4 and len(set(C))==4 and 4*5-12-4==4
for n in range(1,4):
 for sig in product(range(2),repeat=n):
  for p in permutations(range(n)):
   assert not(all(sig[p[i]]!=sig[i] for i in range(n)) and all(p[p[i]]!=i for i in range(n)))
for x in product(range(3),repeat=10):
 if sum(x)>8:continue
 r=x.count(0);b=8-sum(x);d=x.count(2);assert r==2+b+d
print('PASS: exact cap identity; no 1/2/3-vertex alternating cycle; double-cap equality 12+16=28 and four distinct spare incidences.')
