#!/usr/bin/env python3
"""Exact moment and word checks for the finite Prouhet recoding."""
from itertools import product
from math import comb
from random import Random


def groups(r, e, M):
    ans = [[] for _ in range(r)]
    for j in range(r**e):
        x, s = j, 0
        while x:
            x, digit = divmod(x, r)
            s += digit
        ans[s % r].append(M*j)
    return ans


sets = jet_sums = 0
for M, r, e in product(range(1, 4), range(2, 6), range(1, 5)):
    g = groups(r, e, M)
    assert sorted(x for group in g for x in group) == list(range(0, M*r**e, M))
    assert all(len(group) == r**(e-1) for group in g)
    for k in range(e):
        assert len({sum(comb(x//M, k) for x in group) for group in g}) == 1
        # Check moments also after spacing by M (triangular change of basis).
        assert len({sum(comb(x, k) for x in group) for group in g}) == 1
        jet_sums += 1
    sets += 1


def zero(d):
    return (0,)*d


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y))


def weight(c, x):
    return tuple(c*a for a in x)


def observe(slots, powers, n, d):
    out = zero(d)
    for j in range(n):
        if j in slots:
            out = plus(out, powers[slots[j]][j])
    return out


fixtures = [
    (lambda z: (z[0]+z[1], z[1]+z[2], z[2]), [(0, 0, 1)], 1, 3),
    (lambda z: (z[0]+z[1], z[1], z[2]+z[3], z[3], -z[4]),
     [(0, 1, 0, 0, 1), (0, 0, 0, 1, 1)], 2, 2),
    (lambda z: (-z[1]+z[2], z[0]+z[3], -z[3], z[2]),
     [(0, 0, 1, 0), (0, 1, 0, 0)], 4, 2),
]
rng = Random(5820)
words = units = 0
for T, B, M, e in fixtures:
    d = len(B[0])
    for H in (2, 3):
        r = H*len(B)
        g = groups(r, e, M)
        m = M*r**e+1
        assert max(p for c in g for p in c) < m and (m-1) % M == 0
        def U(v):
            out = zero(d)
            chosen = set(g[0])
            for j in range(max(chosen)+1):
                if j in chosen:
                    out = plus(out, v)
                v = T(v)
            return out

        for i in range(d):
            v = tuple(int(j == i) for j in range(d))
            for _ in range(e):
                v = plus(U(v), weight(-r**(e-1), v))
            assert v == zero(d)
        units += 1
        n = 4
        powers = [[b] for b in B]
        for _ in range(m*n-1):
            for v in powers:
                v.append(T(v[-1]))
        for v in powers:
            observed = {tuple(sum(v[p][i] for p in group) for i in range(d)) for group in g}
            assert len(observed) == 1
        for _ in range(24):
            coeff = [[rng.randrange(H+1) for _ in B] for _ in range(n)]
            slots = {}
            rhs = zero(d)
            for j, a in enumerate(coeff):
                for b, k in enumerate(a):
                    z = tuple(sum(powers[b][j*m+p][i] for p in g[0]) for i in range(d))
                    rhs = plus(rhs, weight(k, z))
                    for c in range(k):
                        for p in g[H*b+c]:
                            assert j*m+p not in slots
                            slots[j*m+p] = b
            assert observe(slots, powers, m*n, d) == rhs
            words += 1

print(f"Prouhet partitions: {sets}; equal-jet orders checked: {jet_sums}")
print(f"exact original-alphabet words: {words}; invertible common blocks: {units}")
