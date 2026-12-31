from itertools import combinations
from math import comb
K=set(range(2,14)); dual=lambda i:i^1
L=[frozenset(p) for p in combinations(range(14),2) if dual(p[0])!=p[1]]
star=lambda x:{p for p in L if x in p}
assert len(L)==84 and len(star(0))==len(star(1))==12 and not star(0)&star(1)
aa=[p for p in L if p<=K]
assert len(aa)==60
assert all(len(K-p)//4==2 for p in star(0)|star(1))
for p in aa:
    eligible=K-p-{dual(i)for i in p}
    assert len(eligible)//2==4
poss=[(m,s) for m in range(85) for s in range(61) if 5*m<=4*s and s+4*m<=108]
assert max(m for m,s in poss)==20
print('PASS 84 labels = 60 + 12 + 12; opposite <=2, full <=4, m<=20')
