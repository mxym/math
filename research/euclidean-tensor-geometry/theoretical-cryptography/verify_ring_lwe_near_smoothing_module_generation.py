#!/usr/bin/env python3
"""Finite exact checks for the declared-module Gaussian generation proof.

This does not check analytic Poisson bounds or sample any cryptographic data.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, prod


def character_geometry():
    tested = 0
    for gram in [(1, 0, 1), (2, 1, 2), (2, -1, 1), (4, 1, 1), (3, -1, 2)]:
        a, b, c = gram

        def energy(x, y):
            return a*x*x + 2*b*x*y + c*y*y

        # A Gram bound of I/4 certifies all minima below the enumerated cutoff.
        assert (4*a-1)*(4*c-1) > (4*b)**2
        zs = tuple(range(-6, 7))
        lam2 = min(energy(u, v) for u, v in product(zs, repeat=2) if u or v)
        for m in range(2, 17):
            distances = {(x, y): min(energy(x-m*u, y-m*v)
                                   for u, v in product(zs, repeat=2))
                         for x, y in product(range(m), repeat=2)}
            assert max(distances.values()) < 9*m*m
            for x, y in distances:
                if not (x or y):
                    continue
                order = m // gcd(m, gcd(x, y))
                got = max(distances[(k*x % m, k*y % m)] for k in range(order))
                assert 9*got >= m*m*lam2
                tested += 1
            if gram == (1, 0, 1) and m == 3:
                assert max(distances[(k, 0)] for k in range(3))*9 == 9*lam2
    return tested


def rank_budget():
    eps = Fraction(1, 2**20)
    assert (((1+eps)/(1-eps))**9 * eps/2) < Fraction(1, 3)**9
    assert Fraction(9, 7)/4 < Fraction(1, 3)
    assert Fraction(7, 8)**8 < Fraction(1, 2)
    tested = 0
    for rank, h, bad in product(range(1, 11), range(1, 8), range(1, 25)):
        ell = (bad-1).bit_length()
        m = 8*(rank+h+ell)
        exact = Fraction(sum(comb(m, j)*3**(m-j) for j in range(rank)), 4**m)
        assert exact <= 2**rank*Fraction(7, 8)**m
        assert bad*2**rank*Fraction(7, 8)**m <= Fraction(1, 2**h)
        tested += 1
    return tested


def prime_factors(x):
    p = 2
    while p*p <= x:
        if x % p == 0:
            yield p
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        yield x


def index_2(columns):
    return gcd(*(a*d-b*c for (a, b), (c, d) in combinations(columns, 2)))


def module_cols(x):
    # R=Z[w] with w^2=-5; I=(2,1+w) in the basis [2,1+w].
    # All receiver data below are explicitly constructed tiny module vectors.
    a, b = x
    return [x, (-a-3*b, 2*a+b)]


def residuals(anchor_index):
    out = []
    for p in prime_factors(anchor_index):
        pI = [(p, 0), (0, p)]
        roots = [z for z in range(p) if (z*z+5) % p == 0]
        if not roots:
            out.append((p*p, pI))
        else:
            for z in roots:
                out.append((p, pI+[(-1-z, 2), (-3, 1-z)]))
    return out


def declared_nonprincipal_example():
    tested = 0
    anchor_count = 0
    for x in product(range(-4, 5), repeat=2):
        if x == (0, 0):
            continue
        a, b = x
        fx = module_cols(x)
        idx = index_2(fx)
        assert 2*idx == (2*a+b)**2 + 5*b*b
        assert idx > 1  # The class of I is nonprincipal.
        possible = []
        for q, pI in residuals(idx):
            assert index_2(pI) == q
            if index_2(pI+fx) > 1:
                assert index_2(pI+fx) == q
                possible.append((q, pI))
        assert idx % prod(q for q, _ in possible) == 0
        assert 2**len(possible) <= idx
        for y, z in product(product(range(-2, 3), repeat=2), repeat=2):
            span = fx + module_cols(y) + module_cols(z)
            assert (index_2(span) == 1) == all(index_2(pI+span) == 1
                                             for _, pI in possible)
            tested += 1
        anchor_count += 1
    return anchor_count, tested


if __name__ == "__main__":
    print("PASS: torsion characters", character_geometry())
    print("PASS: exact rank budgets", rank_budget())
    print("PASS: declared nonprincipal anchors and residual tests",
          declared_nonprincipal_example())
