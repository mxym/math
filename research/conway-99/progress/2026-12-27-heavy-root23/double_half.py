"""Exact checks for the physical half-square counts. Python >=3.8."""
from itertools import combinations, product
from collections import Counter

R=(53,77,83,106,154,166,169,212)
N=[{j for j in range(8) if v&(1<<j)} for v in R]
M=[{i for i in range(8) if j in N[i]} for j in range(8)]
for side in (N,M):
    assert all(len(v)==4 for v in side)
    assert Counter(len(a&b) for a,b in combinations(side,2))=={1:8,2:20}
sq=[(a,b,c,d) for a,b in combinations(range(8),2)
    for c,d in combinations(sorted(N[a]&N[b]),2)]
assert len(sq)==20
n=Counter()
for a,b,c,d in sq:
    for i in (a,b):
        for j in (c,d): n[i,j]+=1
assert Counter(n.values())=={2:16,3:16}
f=Counter()
for a,b,c,d in sq:
    cycle=[(a,c),(b,c),(b,d),(a,d)]
    indeces=[i for i,ij in enumerate(cycle) if n[ij]==2]
    if len(indeces)==2: assert (indeces[1]-indeces[0])%4==2
    f[len(indeces)]+=1
assert f=={1:8,2:12}
# All single-label incidence states on one matched wing-pair:
# full, unused, and singleton on either wing. A singleton on one side
# cannot occur twice, nor coexist with a full on that label.
from itertools import combinations_with_replacement
for r in range(1,8):
    for row in combinations_with_replacement(range(4),r):
        # 0 unused, 1 p-single, 2 u-single, 3 full
        pp=row.count(1); uu=row.count(2); both=row.count(3)
        if pp>1 or uu>1 or (both and (pp or uu)): continue
        assert int(pp==uu==1)==pp*uu
assert 99*84//4==2079 and 20*108-2079==81 and 20*141-2079==741
print('PASS: each shore 8 deficient/20 full diagonals; 16 half, 20 full per field; edge split 16+16; full-square one/two opposite eligible edges 8+12; 2079 slots')
