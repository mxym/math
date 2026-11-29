#!/usr/bin/env python3
"""Exact finite checks for a declared dyadic Gaussian output comparison."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod


def index_map(n, d):
    return tuple((i-1, 1) if i % d else (i+d-1, -1) for i in range(n))


def rotate(x, mp):
    return tuple(x[j]*s for j, s in mp)


def project_mat(M, d, mp):
    n = len(mp)
    total = [[0]*n for _ in range(n)]
    for _ in range(d):
        for i, j in product(range(n), repeat=2):
            total[i][j] += M[i][j]
        M = tuple(tuple(si*sj*M[a][b] for b, sj in mp) for a, si in mp)
    return tuple(tuple(F(u, d) for u in row) for row in total)


def rankone(x):
    return tuple(tuple(a*b for b in x) for a in x)


def subv(U, V):
    return tuple(tuple(a-b for a, b in zip(u, v)) for u, v in zip(U, V))


def flat(U):
    return tuple(a for row in U for a in row)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def diag(M):
    return tuple(row[i] for i, row in enumerate(M))


def two_distributions():
    return [(((-1, 1), (1, 1)), 2, -2),
            (((-2, 1), (0, 6), (2, 1)), 8, 1)]


def cov_checks():
    rng = Random(729)
    tested = 0
    for d, r in [(2, 1), (2, 2), (2, 3), (4, 1), (4, 2), (8, 1)]:
        n = d*r
        mp = index_map(n, d)
        mats = []
        for _ in range(4):
            M = [[rng.randrange(-3, 4) for _ in range(n)] for __ in range(n)]
            M = tuple(tuple(M[i][j]+M[j][i] for j in range(n)) for i in range(n))
            C = project_mat(M, d, mp)
            co = diag(C)
            assert all(co[i] == co[i//d*d] for i in range(n))
            mats.append(C)
        for abc, denom, kappa in two_distributions():
            if n > 6 and denom > 2:
                continue
            moments = [[F(0) for C in mats] for B in mats]
            for tup in product(abc, repeat=n):
                x, weights = zip(*tup)
                p = F(prod(weights), denom**n)
                rv = [sum(C[i][j]*x[i]*x[j] for i, j in product(range(n), repeat=2))
                      -sum(diag(C)) for C in mats]
                for i, j in product(range(len(mats)), repeat=2):
                    moments[i][j] += p*rv[i]*rv[j]
            for i, B in enumerate(mats):
                for j, C in enumerate(mats):
                    normB = flat(B)
                    normC = flat(C)
                    expected = 2*dot(normB, normC) + kappa*dot(diag(B), diag(C))
                    assert moments[i][j] == expected
                    tested += 1
    return tested


def hilbert_checks():
    tested = pair_count = 0
    for d, r in [(2, 1), (2, 2), (4, 1)]:
        n = d*r
        L = d//2*r*r
        mp = index_map(n, d)
        I = tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
        for abc, denom, kappa in two_distributions():
            items = []
            for tup in product(abc, repeat=n):
                x, weights = zip(*tup)
                Z = flat(subv(project_mat(rankone(x), d, mp), I))
                num = prod(weights)
                H = dot(Z, Z)/2
                items.append((Z, num, H))
            mean = sum(num*H for _, num, H in items)/denom**n
            var = sum(num*(H-mean)**2 for _, num, H in items)/denom**n
            assert mean == L+F(kappa*r, 2)
            outmean = outvar = cross = F(0)
            for (x, a, H), (y, b, Y) in product(items, repeat=2):
                P = F(a*b, denom**(2*n))
                dotxy = dot(x, y)/2
                F2 = (H+Y+2*dotxy)/4
                outmean += P*F2
                outvar += P*(F2-mean/2)**2
                cross += P*dotxy**2
                pair_count += 1
            assert cross == L-r+r*(1+F(kappa, 2))**2
            assert outmean == mean/2
            assert outvar == var/8+cross/4
            tested += 1
    return tested, pair_count


def width_checks():
    tested = 0
    for d, r, m in product([2, 4, 8, 16], range(1, 11), range(1, 26)):
        D, N, v = d*r, d*m, F((d//2)*r*r, m)
        assert F(D*D, N)/v == 2
        tested += 1
    return tested


if __name__ == "__main__":
    print("PASS: exact quadratic covariance forms", cov_checks())
    print("PASS: Hilbert Gram moments, including m=2", hilbert_checks())
    print("PASS: discrete output mesh normalizations", width_checks())
