"""Exact finite checks of the radial lower bound, including reversals."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i+j] += ai*bj
    return c


def radial_sq(const, roots):
    interior = sorted(F(a*a) for a in roots if 0 < abs(a) < 1)
    cuts = sorted(set([F(0), F(1)] + interior))
    best = F(0)
    for lo, hi in zip(cuts, cuts[1:]):
        active = [v for v in interior if v <= lo]
        k = len(active)
        c = F(const*const) / prod(active)
        points = [lo, hi]
        critical = F(k, k+1)
        if lo <= critical <= hi:
            points.append(critical)
        best = max(best, *(c*(1-x)*x**k for x in points))
    return best


pool = (F(-3), F(-1), F(-1, 2), F(1, 3), F(1), F(2))
multipliers = [a for ell in range(1, 5)
               for a in product((-1, 0, 1), repeat=ell) if any(a)]
polys = checks = 0
for degree in range(5):
    for roots in combinations_with_replacement(pool, degree):
        q = [-2] if degree % 2 else [1]
        for a in roots:
            q = mul(q, [-a.numerator, a.denominator])
        m = abs(q[-1]) * prod(max(1, abs(a)) for a in roots)
        s = min(sum(abs(a) < 1 for a in roots),
                sum(abs(a) > 1 for a in roots))
        gamma_sq = F(s**s, (s+1)**(s+1))
        bound = max(radial_sq(q[0], roots),
                    radial_sq(q[-1], tuple(1/a for a in roots)))
        assert m*m*gamma_sq <= bound <= m*m
        if s == 0:
            assert bound == m*m
        for shift in (0, 2):
            for a in multipliers:
                h = max(map(abs, mul([0]*shift+q, a)))
                assert h*h >= bound
                checks += 1
        polys += 1
assert radial_sq(99000, (F(1, 10), F(10), F(99, 100), F(100, 99))) == 495000**2
print(f"PASS: {polys} rational-split divisors, {checks} exact multiple checks, reversed-radius and strict-improvement fixtures")
