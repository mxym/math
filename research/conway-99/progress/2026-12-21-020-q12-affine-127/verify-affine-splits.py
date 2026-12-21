from collections import Counter
from itertools import combinations
from overlays import PACK

P = range(8)
L = [sum(1 << i for i in c) for c in combinations(P, 3)]
M0 = PACK[0][0]
assert min(sum((M0[j] & a).bit_count() for j in P if b >> j & 1)
           for a in L for b in L) == 2
counts = Counter()
for M, H in PACK:
    masks = [(sum(1 << i for i in p), sum(1 << j for j in n)) for p, n in H]
    for a in L:
        for b in L:
            e = sum((M[j] & a).bit_count() for j in P if b >> j & 1)
            if e not in (2, 3):
                continue
            n = sum(not (u & a or v & b) for u, v in masks)
            if n >= e + 1:
                counts[e, n] += 1
assert counts == {(2, 3): 231, (3, 4): 80}
print("3-by-3 minimum: 2; C8 overlays:", len(PACK), "; split counts:", dict(counts))
