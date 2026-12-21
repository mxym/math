#!/usr/bin/env python3
"""Pure integer projection excluding five negative degree-two sites in 127/P3."""
from collections import Counter
from itertools import combinations, permutations, product

L = range(5)
X = (13, 19, 6, 8, 16)  # degree 3,3,2,1,1 seats
def mask(vertices):
    return sum(1 << i for i in vertices)

def relabel(m, perm):
    return mask(perm[i] for i in L if m >> i & 1)

def ordered(masks):
    return tuple(sorted(masks, key=lambda m: (-m.bit_count(), m)))

Y = sorted({ordered(relabel(m, p) for m in X) for p in permutations(L)})
B = []
for triple in map(mask, combinations(L, 3)):
    for u, v in combinations(map(mask, combinations(L, 2)), 2):
        big = (triple, u, v)
        if any((a & b).bit_count() > 1 for a, b in combinations(big, 2)):
            continue
        counts = [sum(m >> i & 1 for m in big) for i in L]
        if max(counts) > 2:
            continue
        small = tuple(1 << i for i in L for _ in range(2-counts[i]))
        assert len(small) == 3
        B.append(big+small)

L_pairs = [mask(t) for t in combinations(L, 2)]
def allowed_witnesses(seats):
    return all(sum(m & pair == pair for m in seats) <= 2 for pair in L_pairs)


stats = Counter()
for A, third in product(Y, B):
    if not allowed_witnesses(X+A+third):
        continue
    stats["witness"] += 1
    left, right, center = X[:3], A[:3], third[:3]
    if any(a & b == 0 for a,b in combinations(center,2)):
        stats["has_B_edge"] += 1
    cross = [(i,j) for i,j in product(range(3), repeat=2)
             if (left[i] & right[j]).bit_count() <= 1]
    for edges in combinations(cross, 4):
        if any(sum(i==k for i,j in edges)>d for k,d in enumerate((2,2,1))):
            continue
        if any(sum(j==k for i,j in edges)>d for k,d in enumerate((2,2,1))):
            continue
        stats["residual"] += 1

result = [len(Y),len(B),stats["witness"],stats["has_B_edge"],stats["residual"]]
assert result == [60,180,96,58,0]
print("A labels, B labels, witness-compatible, with B edge, residual:", *result)
