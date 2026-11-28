#!/usr/bin/env python3
"""Exact checks of lattice covolumes, inset lifts and leading zero roots."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random


def qr(f, q):
    d = len(q) - 1
    z = list(map(F, f)) + [F(0)] * max(0, d-len(f))
    u = [F(0)] * max(0, len(f)-d)
    for j in range(len(z)-1, d-1, -1):
        c = z[j] / q[-1]
        u[j-d] = c
        for i, q_i in enumerate(q):
            z[j-d+i] -= c*q_i
    return u, tuple(z[:d])


def det(columns):
    a = [list(map(F, row)) for row in zip(*columns)]
    z = F(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            z = -z
        p = a[i][i]
        z *= p
        for j in range(i+1, len(a)):
            k = a[j][i]/p
            for h in range(i+1, len(a)):
                a[j][h] -= k*a[i][h]
            a[j][i] = 0
    return z


def mul(q, u):
    z = [F(0)]*(len(q)+len(u)-1)
    for i, a in enumerate(q):
        for j, b in enumerate(u):
            z[i+j] += a*b
    return z


q_list = [(1, -3, 2), (5, -6, 5), (1, -2, 1),
          (0, -4, 1, 6), (6, -7, 0, -4), (1, -6, 9)]
lattice_cases = 0
for q in q_list:
    d, a = len(q)-1, abs(q[-1])
    assert gcd(*q) == 1
    for n in range(d, d+5):
        scale = a**n
        v = [qr([0]*j+[1], q)[1] for j in range(n)]
        w = [[scale*c for c in col] for col in v]
        assert all(x.denominator == 1 for col in w for x in col)
        indices = [det(cols) for cols in combinations(w, d)]
        assert all(z.denominator == 1 for z in indices)
        g = gcd(*(int(z) for z in indices))
        assert F(g, scale**d) == F(1, a**(n-d)), (q, n)
        lattice_cases += 1

rng = Random(1726)
lift_cases = 0
for q in q_list:
    d, L = len(q)-1, sum(map(abs, q))
    for n in range(d+1, d+5):
        for trial in range(12):
            H = L + 1 + trial % 5
            lo, hi = (L+2)//2, H-(L+2)//2
            centre = [rng.randint(lo, hi) for _ in range(n)] if lo <= hi else [H//2]*n
            delta = [F(rng.randrange(-2, 3), 4*L) for _ in range(n-d)]
            if lo > hi:
                delta = [F(0)]*(n-d)
            far = [rng.randrange(-100, 101) for _ in range(n-d)]
            f = [b+z for b, z in zip(centre, mul(q, delta))]
            a0 = [b+z for b, z in zip(centre, mul(q, far))]
            assert all(F(L, 2) <= v <= H-F(L, 2) for v in f)
            u, r = qr([v-w for v, w in zip(f, a0)], q)
            assert not any(r)
            up = [int((x+F(1, 2)) // 1) for x in u]
            witness = [v+w for v, w in zip(a0, mul(q, up))]
            assert all(w.denominator == 1 and 0 <= w <= H for w in witness)
            assert max(abs(v-w) for v, w in zip(f, witness)) <= F(L, 2)
            assert qr(f, q)[1] == qr(witness, q)[1]
            lift_cases += 1

# At the smallest theorem alphabet H=L+1, a row can attain L/2.
q, H = (1, 1, 1), 4
a0 = [2, 1, 0, 1, 2]
f = [v+w for v, w in zip(a0, mul(q, [F(1, 2)]*3))]
u, r = qr([v-w for v, w in zip(f, a0)], q)
assert not any(r)
up = [int((x+F(1, 2)) // 1) for x in u]
w = [v+z for v, z in zip(a0, mul(q, up))]
assert min(f) == F(3, 2) and max(f) == F(5, 2)
assert max(abs(v-z) for v, z in zip(f, w)) == F(3, 2)
assert all(x.denominator == 1 and 0 <= x <= H for x in w)
assert qr(f, q)[1] == qr(w, q)[1]
lift_cases += 1

strip_cases = 0
for q in [(1, -3, 2), (1, 1), (1,)]:
    for k in range(1, 3):
        for n in range(k+1, 7):
            for H in range(1, 3):
                full = {qr(x, (0,)*k+q)[1] for x in product(range(H+1), repeat=n)}
                tail = {qr(x, q)[1] for x in product(range(H+1), repeat=n-k)}
                assert len(full) == (H+1)**k * len(tail)
                strip_cases += 1

print(f"lattice covolumes: {lattice_cases}; exact inset lifts: {lift_cases}")
print(f"zero-root stripping cardinalities: {strip_cases}")
