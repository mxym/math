#!/usr/bin/env python3
"""Check period fixtures using incidence columns and exact determinants."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd


def det(cols):
    a = [list(map(F, r)) for r in zip(*cols)]
    v = F(1)
    for j in range(len(a)):
        i = next((i for i in range(j, len(a)) if a[i][j]), None)
        if i is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            v = -v
        p = a[j][j]
        v *= p
        for i in range(j+1, len(a)):
            m = a[i][j]/p
            for k in range(j+1, len(a)):
                a[i][k] -= m*a[j][k]
    return v


def cols(q, n):
    d = len(q)-1
    v = (1,) + (0,)*(d-1)
    for _ in range(n):
        yield v
        v = tuple(a-v[-1]*b for a, b in zip((0,)+v[:-1], q))


pairs = [(2, 3), (2, 5), (3, 4)]
total_minors = 0
for a, b in pairs:
    assert gcd(a, b) == 1
    d, m = a+b-1, a*b
    # Q=(X^a-1)(1+X+...+X^(b-1)).
    q = tuple(int(a <= j < a+b)-int(j < b) for j in range(d+1))
    assert q[-1] == 1
    v = list(cols(q, m+1))
    incidence = [tuple(int(i == j % a)-int(i == a+j % b) for i in range(d))
                 for j in range(m)]
    basis = incidence[:d]
    assert abs(det(basis)) == 1
    for z, y in zip(v, incidence):
        assert tuple(sum(z[j]*basis[j][i] for j in range(d)) for i in range(d)) == y
    assert len(set(v[:m])) == m
    canon = lambda z: z if next(x for x in z if x) > 0 else tuple(-x for x in z)
    assert len({canon(z) for z in v[:m]}) == m
    assert v[m] == v[0]
    for J in combinations(range(m), d):
        vd = det([v[j] for j in J])
        wd = det([incidence[j] for j in J])
        assert vd*det(basis) == wd and abs(wd) <= 1
        total_minors += 1

q = (-1, 0, -1, 1, 0, 1)
v = list(cols(q, 13))
assert v[12] == v[0] and all(abs(c) <= 1 for col in v for c in col)
assert all(v[j] not in (v[0], tuple(-c for c in v[0])) for j in range(1, 12))
assert v[8] == (1, -1, 1, -1, 1) and v[9] == (1, 1, 0, 0, -1)
assert det([v[8][:2], v[9][:2]]) == 2
print(f"accepted CRT incidence cycles: {len(pairs)}; maximal minors: {total_minors}")
print("rejected 12-column cyclotomic cycle: entries bounded by one; determinant two")
