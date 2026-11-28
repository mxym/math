#!/usr/bin/env python3
"""Finite independent checks of arithmetic marking and the height sweep."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod


def compositions(k, r):
    if r == 1:
        yield (k,)
    else:
        for a in range(k+1):
            for t in compositions(k-a, r-1):
                yield (a,) + t


def convolution(k, r):
    vec = [1]*(k+1)
    for j in range(1, r):
        vec = [sum(vec[n//a]*a**j for a in range(1, n+1) if n % a == 0)
               if n else 0 for n in range(k+1)]
    return vec[k]


def subgroups(index, r):
    # An index-m sublattice contains m Z^r. Enumerate its reduced group
    # by generator adjunction, independently of any triangular basis.
    vs = tuple(product(range(index), repeat=r))
    target = index**(r-1)
    start = frozenset([(0,)*r])
    groups, todo = {start}, [start]
    while todo:
        src = todo.pop()
        if len(src) == target:
            continue
        for v in vs:
            if v in src:
                continue
            cyc = [tuple((j*x) % index for x in v) for j in range(index)]
            nxt = frozenset(tuple((x+y) % index for x, y in zip(a, b))
                            for a in src for b in cyc)
            if len(nxt) <= target and nxt not in groups:
                groups.add(nxt)
                todo.append(nxt)
    return sum(len(g) == target for g in groups)


counts = [
    subgroups(m, r) for r, cap in ((2, 7), (3, 4))
    for m in range(1, cap+1)
]
expect = [
    convolution(m, r) for r, cap in ((2, 7), (3, 4))
    for m in range(1, cap+1)
]
assert counts == expect

prime_powers = 0
for r in (2, 3, 4):
    for p in (2, 3, 5):
        for e in range(7):
            hnf = sum(p**sum(j*f for j, f in enumerate(t))
                      for t in compositions(e, r))
            reduced = sum(Q(1, p**sum(j*v for j, v in enumerate(t, 1)))
                          for ell in range(e+1) for t in compositions(ell, r-1))
            assert Q(hnf, p**((r-1)*e)) == reduced
            prime_powers += 1


def ord_cap(n, p, j):
    return next((m for m in range(j) if n % p**(m+1)), j)


def local_mark(p, e, r):
    return sum(Q(1, p**sum(j*v for j, v in enumerate(t, 1)))
               for ell in range(e+1) for t in compositions(ell, r-1))


profiles = ((2, 4), (3, 3), (5, 2))
period = prod(p**j for p, j in profiles)
pattern_count = transforms = 0
for r in (2, 3, 4):
    local = [{e: local_mark(p, e, r) for e in range(j+1)}
             for p, j in profiles]
    model = {}
    for es in product(*(range(j+1) for p, j in profiles)):
        w = prod(Q(1, p**e) - (Q(1, p**(e+1)) if e < j else 0)
                 for (p, j), e in zip(profiles, es))
        model[es] = w*period
    for shift in (0, 5, period+42):
        c = Counter(tuple(ord_cap(n, p, j) for p, j in profiles)
                    for n in range(shift+1, shift+period+1))
        assert c == model
        pattern_count += len(c)
        for order in (1, 2, 3, 4):
            actual = sum(weight*prod(a[e]**order for a, e in zip(local, es))
                         for es, weight in c.items())/Q(period)
            marginals = prod(sum((Q(1, p**e) -
                                  (Q(1, p**(e+1)) if e < j else 0))*a[e]**order
                                 for e in range(j+1))
                             for (p, j), a in zip(profiles, local))
            assert actual == marginals
            transforms += 1

sweep = 0
for r in (2, 3, 4, 5):
    P = r-1
    for cod in (1, 2, 3, 4, 5):
        for A, R in product((Q(1, 3), Q(3, 2), Q(2), Q(5, 2)), repeat=2):
            Z = (A*R)**P
            # Threshold z = Z / y**P >= v**P. Exact finite interval
            # integration is by differences of powers in each cell.
            for v in (Q(1), Q(5, 3), Q(2), Q(3)):
                upper = A*R/v
                grid = sorted({Q(0), upper, *(min(upper, Q(j, 12)) for j in range(80))})
                mass = sum(Z*(b**cod-a**cod)/cod for a, b in zip(grid, grid[1:]))
                coeff = A**(P+cod)*R**(P+cod)/cod
                assert mass == coeff/v**cod
                sweep += 1

print("small subgroup cases / actual subgroups / prime powers / CRT profiles / moments / height sweeps:",
      len(counts), sum(counts), prime_powers, pattern_count, transforms, sweep)
