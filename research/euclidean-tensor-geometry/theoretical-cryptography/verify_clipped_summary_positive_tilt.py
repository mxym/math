#!/usr/bin/env python3
"""Exact finite checks of the conditional-summary counterexample and tilted carrier."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def test_raw_conditionals():
    # At the separator all active data and seed bits occur in chi_a.
    for n in range(1, 5):
        m = n*(n+3)//2
        mask = (1 << m)-1
        for omitted in range(m):
            counts = Counter((x & (mask ^ (1 << omitted)), x.bit_count() % 2)
                             for x in range(1 << m))
            assert len(counts) == 1 << m
            assert all(z == 1 for z in counts.values())
    t = F(1, 64)
    a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    for g in [-1, 1]:
        def eta(a0, a1):
            return (a0*a0-a1*a1)/(a0*a0+a1*a1)
        # Reversing each fair chi reverses the two values, never their law.
        actual = [eta(a+g*b, a+g*b*chi) for chi in [-1, 1]]
        other = [eta(a+g*b, a-g*b*chi) for chi in [-1, 1]]
        assert actual == list(reversed(other))
        assert eta(a+g*b, a-g*b)**2/(4*b*b) == a*a
        assert eta(a+g*b, a+g*b) == 0
    print("exact raw-bit conditional equivalence and distinct post-suffix normalized moments")


def seed_vectors(n):
    monomials = [0]+[1 << i for i in range(n)]
    monomials += [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
    columns = [sum((x & m == m) << j for j, m in enumerate(monomials))
               for x in range(1 << n)]
    return [tuple((-1)**((s & c).bit_count() % 2) for c in columns)
            for s in range(1 << len(monomials))]


def test_tilt():
    for n in [1, 2, 3]:
        points = seed_vectors(n)
        d, num = 1 << n, len(points)
        for i, j in product(range(d), repeat=2):
            assert sum(x[i]*x[j] for x in points) == (num if i == j else 0)
        for v0 in [F(3, 5), F(-3, 5)]:
            v = [v0, F(4, 5)] + [F(0)]*(d-2)
            tilted = [(1+sum(x*y for x, y in zip(row, v)))**2/(2*num)
                      for row in points]
            assert sum(tilted) == 1
            assert [sum(q*x[i] for q, x in zip(tilted, points)) for i in range(d)] == v
            assert sum(q for q, x in zip(tilted, points) if x[0] == -1) == (1-v0)/2
        for i, j in [(i, i^1) for i in range(0, d, 2)]:
            assert all(((1+x[i])**2+(1-x[i])**2)/4 == 1 for x in points)
            # Plus/minus input average; the Hadamard output amplitudes are
            # (x[i]+/-x[j])/sqrt(2), so the densities below are rational.
            out0 = [(1+F((x[i]+x[j])**2, 2))/(2*num) for x in points]
            out1 = [(1+F((x[i]-x[j])**2, 2))/(2*num) for x in points]
            assert sum(out0) == sum(out1) == 1
            assert sum(abs(x-y) for x, y in zip(out0, out1))/2 == F(1, 2)
            for x, y in product(points, repeat=2):
                # sqrt(2)*<y,Hx> on the specified pair is at most 2.
                assert y[i]*(x[i]+x[j])+y[j]*(x[i]-x[j]) <= 2
    print("exact tilt and signed seed decoder; one-Hadamard target mixtures at TV 1/2")


if __name__ == "__main__":
    test_raw_conditionals()
    test_tilt()
