#!/usr/bin/env python3
"""Exact count and volume checks for a two-dimensional graded observation."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def observed(n):
    out = {(0, 0)}
    for j in range(n):
        out = out | {(s+1, t+j) for s, t in out}
    return out


for n in range(1, 31):
    v = observed(n)
    assert len(v) == n+1 + (n-1)*n*(n+1)//6
    for s in range(n+1):
        lo, hi = s*(s-1)//2, s*(2*n-s-1)//2
        assert {t for r, t in v if r == s} == set(range(lo, hi+1))
    # Independently enumerate all 2x2 determinants of the actual generators.
    volume = sum(j-i for i, j in combinations(range(n), 2))/F(n**3)
    assert volume == F(1, 6)*(1-F(1, n*n))
assert F(1, 2)-F(1, 3) == F(1, 6)  # integral of s(1-s)

y = (1, 2, 2)
frac = [F(0), F(2, 3), F(0), F(0), F(1, 3)]
assert tuple(sum(comb(j, k)*a for j, a in enumerate(frac)) for k in range(3)) == y
for size in range(6):
    for sel in combinations(range(5), size):
        assert (len(sel), sum(sel), sum(comb(j, 2) for j in sel)) != y
# First three columns form a unit lower-triangular binomial-coordinate basis.
# y = 1*[1,0,0] - 2*[1,1,0] + 2*[1,2,1].
assert tuple(comb(0, k)-2*comb(1, k)+2*comb(2, k) for k in range(3)) == y
print("graded Jordan support/volume equalities: 30 lengths")
print("higher-moment boundary hole: exact fractional lift, lattice witness, no binary word")
