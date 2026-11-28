#!/usr/bin/env python3
"""Exact finite checks for the score decomposition and sampling comparison."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def plus(u, v):
    return [a+b for a, b in zip(u, v)]


def scale(k, v):
    return [k*a for a in v]


def centre(row, cells, total):
    mean = [F(0)] * len(row)
    resid = [F(0)] * len(row)
    nice_diag = sum(row)
    for cell in cells:
        k = sum(row[j] for j in cell)
        p = F(k, len(cell))
        nice_diag -= F(k*k, len(cell))
        for j in cell:
            mean[j] = p-total
            resid[j] = row[j]-p
        assert sum(resid[j] for j in cell) == 0
    assert dot(resid, resid) == nice_diag
    assert dot(mean, resid) == 0
    assert plus(mean, resid) == [a-total for a in row]
    return mean, resid, nice_diag


n = 8
x = [1, 1, 1, 1, 0, 0, 0, 0]
xc = [c-F(1, 2) for c in x]
x_cells = [[j for j in range(n) if x[j] == u] for u in (0, 1)]
rng = Random(441)
num_rows = num_panels = 0
for y in ([1, 1, 0, 0, 1, 1, 0, 0], [1, 1, 1, 0, 1, 0, 0, 0]):
    yc = [c-F(1, 2) for c in y]
    rho = 4*dot(xc, yc)/n
    js = [[j for j in range(n) if (x[j], y[j]) == uv]
          for uv in product((0, 1), repeat=2)]
    cache = []
    for row in product((0, 1), repeat=n):
        if dot(row, x) != dot(row, y):
            continue
        total = F(sum(row), n)
        mx, rx, dx = centre(row, x_cells, total)
        mp, rp, dp = centre(row, js, total)
        w = dot(row, xc)
        assert dot(mx, mx) == 4*w*w/n
        assert dot(mp, xc) == dot(mp, yc) == w
        assert dot(mp, mp) >= 8*w*w/(n*(1+rho))
        cache.append((w, mx, rx, dx, mp, rp, dp))
        num_rows += 1
    for rep in range(500):
        rows = rng.choices(cache, k=rng.randrange(1, 9))
        theta = [F(rng.randrange(-5, 6), rng.randrange(1, 7)) for row in rows]
        w = sum(t*row[0] for t, row in zip(theta, rows))
        ds = sum(t*t*row[6] for t, row in zip(theta, rows))
        mu = [F(0)]*n
        rr = [F(0)]*n
        mxs = [F(0)]*n
        cross = prefix = twice = 0
        for t, row in zip(theta, rows):
            cross += 2*t*dot(rr, row[5])
            rr = plus(rr, scale(t, row[5]))
            mu = plus(mu, scale(t, row[4]))
            mxs = plus(mxs, scale(t, row[1]))
            v = plus(rr, mu)
            assert dot(rr, rr) <= dot(v, v)
            twice += 2*t*t*prefix
            prefix += t*t
        assert dot(v, v) == ds+dot(mu, mu)+cross
        assert dot(mu, mu) >= 8*w*w/(n*(1+rho))
        assert dot(mxs, mxs) == 4*w*w/n
        assert twice == prefix*prefix-sum(t**4 for t in theta)
        num_panels += 1

# Products of positive weights are exponentials of sampled sums.
masks = 0
for size in range(1, 7):
    for weights in product((F(1, 3), F(1), F(5, 2)), repeat=size):
        for sample in range(size+1):
            without = sum(prod(sub) for sub in combinations(weights, sample))
            without /= comb(size, sample)
            assert without <= (sum(weights)/size)**sample
            masks += 1
print("score rows / panels / sampling comparisons:", num_rows, num_panels, masks)
