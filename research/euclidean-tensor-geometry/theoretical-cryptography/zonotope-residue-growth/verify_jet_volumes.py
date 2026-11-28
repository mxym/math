#!/usr/bin/env python3
"""Exact zonotope determinants versus independent jet formulas."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod


def columns(q, n):
    d = len(q)-1
    v = [F(1)]+[F(0)]*(d-1)
    for _ in range(n):
        yield v
        lead = v[-1]
        v = [F(0)]+v[:-1]
        v = [a-lead*F(b, q[-1]) for a, b in zip(v, q[:-1])]


def volume(q, n):
    d = len(q)-1
    pm = []
    for p in permutations(range(d)):
        sign = (-1)**sum(p[i] > p[j] for i in range(d) for j in range(i+1, d))
        pm.append((p, sign))
    return sum(abs(sum(s*prod(cols[j][p[j]] for j in range(d)) for p, s in pm))
               for cols in combinations(columns(q, n), d))


def triangle(n):
    return n*(n-1)*(n+1)//6


def complex_expected(n):
    x, y = F(1), F(0)
    out = F(0)
    for j in range(1, n):
        x, y = (3*x-4*y)/5, (4*x+3*y)/5
        out += (n-j)*abs(y)
    return F(5, 4)*out


def mixed_expected(n):
    a = F(3, 2)
    v = [a**j for j in range(n)]
    # Jets (f(1), f'(1), f(3/2)); basis determinant (3/2-1)^2.
    entries = [(j-i)*(v[k]-v[i]) - (k-i)*(v[j]-v[i])
               for i, j, k in combinations(range(n), 3)]
    assert min(entries) > 0
    return sum(entries)/(a-1)**2


cases = [(1, -2, 1), (1, 0, 2, 0, 1), (5, -6, 5), (-3, 8, -7, 2)]
expected = [triangle, lambda n: triangle((n+1)//2)*triangle(n//2),
            complex_expected, mixed_expected]
labels = ["real Jordan", "complex Jordan", "nonmonic unit", "mixed expanding/Jordan"]
for q, f, name in zip(cases, expected, labels):
    count = 0
    for n in range(len(q)-1, 13):
        assert volume(q, n) == f(n), (name, n)
        count += 1
    print(f"{name}: {count} exact volume comparisons")
