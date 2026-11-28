#!/usr/bin/env python3
"""Exact capped-residue and tilted local checks for the two panels."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

def capped_v(n, p, cap):
    k = 0
    while k < cap and n % p == 0:
        n //= p
        k += 1
    return k

coordinate_entries = 0
for p in (2, 3, 5, 7, 11):
    t, cap = F(1, p), 3
    one = Counter(capped_v(x, p, cap) for x in range(p**cap))
    raw = {}
    for d, w in ((2, 1), (3, 2)):
        counts = Counter()
        for orders in product(range(cap + 1), repeat=d):
            count = 1
            for a in orders:
                count *= one[a]
            counts[min(orders)] += count
            coordinate_entries += 1
        assert sum(counts.values()) == p**(cap*d)
        masses = [F(counts[a], p**(cap*d)) for a in range(cap + 1)]
        assert masses == [
            (1-t**d)*t**(d*a) if a < cap else t**(d*a)
            for a in range(cap + 1)
        ]
        raw[d] = [masses[a]*p**(w*a) for a in range(cap)]
        raw[d].append(masses[cap]*p**(w*cap)*(1-t**d)/(1-t**(d-w)))
        assert sum(raw[d]) == (1-t**d)/(1-t)
    norm = sum(raw[2]) * sum(raw[3])
    assert norm*(1-t)**2 == (1-t**2)*(1-t**3)
    ordinary = sum(raw[2][a]*raw[3][b] for a, b in ((0, 0), (1, 0), (0, 1)))
    assert (norm-ordinary)/norm == 3*t**2-2*t**3

root_tests = 0
for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    t, cap = F(1, p), 3
    survival = [F(1)]
    for a in range(1, cap+1):
        q = p**a
        roots = sum((x*x+1) % q == 0 for x in range(q))
        root_tests += q
        survival.append(F(roots, q*q))  # independent y is 0 modulo q
    if p == 2:
        assert survival == [F(1), F(1, 4), F(0), F(0)]
    elif p % 4 == 1:
        assert survival[1:] == [2*t**(2*a) for a in range(1, cap+1)]
    else:
        assert survival[1:] == [F(0)]*cap
    weighted = [(survival[a]-survival[a+1])*p**a for a in range(cap)]
    weighted.append(survival[cap]*p**cap*(1-t*t)/(1-t))
    norm = sum(weighted)
    if p == 2:
        h, r = norm*(1-t), (norm-weighted[0])/norm
        assert h == F(5, 8) and r == F(2, 5)
    elif p % 4 == 1:
        h, r = norm*(1-t)**2, sum(weighted[2:])/norm
        assert h == 1-3*t*t+2*t**3 and r == 2*t*t*(1+t)/(1+2*t)
    else:
        assert norm*(1-t*t) == 1-t*t and sum(weighted[2:]) == 0
print("coordinate histogram cells:", coordinate_entries)
print("nonsplit-panel root tests:", root_tests)
print("exact local correction and tilted residual identities: 16")
