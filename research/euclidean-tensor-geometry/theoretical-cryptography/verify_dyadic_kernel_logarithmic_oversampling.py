#!/usr/bin/env python3
"""Exact finite checks for the logarithmic-oversampling kernel proof.

Uses only supplied synthetic integer matrices, never cryptographic data.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, prod
from random import Random


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mul(A, x):
    return tuple(dot(row, x) for row in A)


def trans(A):
    return tuple(zip(*A))


def mm(A, B):
    return tuple(tuple(dot(row, col) for col in trans(B)) for row in A)


def inv(A):
    n = len(A)
    R = [[F(x) for x in v] + [F(i == j) for j in range(n)]
         for i, v in enumerate(A)]
    for i in range(n):
        j = next(j for j in range(i, n) if R[j][i])
        R[i], R[j] = R[j], R[i]
        d = R[i][i]
        R[i] = [v/d for v in R[i]]
        for j in range(n):
            if j != i:
                c = R[j][i]
                R[j] = [v-c*w for v, w in zip(R[j], R[i])]
    return tuple(tuple(row[n:]) for row in R)


def negacyclic_rotate(x, d):
    return tuple(y for i in range(0, len(x), d)
                 for y in (-x[i+d-1], *x[i:i+d-1]))


def column_matrix(original, d):
    cols = []
    for x in original:
        y = x
        for _ in range(d):
            cols.append(y)
            y = negacyclic_rotate(y, d)
        assert tuple(-v for v in x) == y
    return trans(cols)


def nearest_integer(x):
    h = x+F(1, 2)
    return h.numerator//h.denominator


def representative_checks():
    cases = [
        (1, [(1, 0), (0, 1), (3, -1), (2, 5)]),
        (2, [(1, 0), (2, -1), (0, 2)]),
        (4, [(1, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0, 0, 0),
             (3, 1, -2, 2, -1, 0, 2, 1), (-2, 1, 0, 1, 3, -1, 1, 2)]),
    ]
    rng = Random(21)
    tested = 0
    for d, xs in cases:
        A = column_matrix(xs, d)
        AT = trans(A)
        R = inv(mm(A, AT))
        S = mm(R, A)
        Q = mm(AT, S)
        assert Q == trans(Q) and mm(Q, Q) == Q
        n = len(AT)
        leverage = max(Q[i][i] for i in range(n))
        zs = list(product(range(-1, 2), repeat=n)) if n <= 6 else [
            tuple(rng.randint(-2, 2) for _ in range(n)) for _ in range(503)
        ]
        for z in zs:
            a = mul(S, z)
            shift = tuple(nearest_integer(aa) for aa in a)
            w = tuple(x-y for x, y in zip(z, mul(AT, a)))
            z2 = tuple(x-y for x, y in zip(z, mul(AT, shift)))
            a2 = mul(S, z2)
            assert all(-F(1, 2) <= aa < F(1, 2) for aa in a2)
            assert w == tuple(x-y for x, y in zip(z2, mul(AT, a2)))
            assert not any(mul(A, w))
            assert dot(w, w) == dot(z, z)-dot(z, mul(Q, z))
            assert dot(z, mul(Q, z)) <= leverage * sum(x != 0 for x in z) * dot(z, z)
            shift2 = tuple(F((i % 3)-1, 19) for i in range(len(a2)))
            b = tuple(x+y for x, y in zip(a2, shift2))
            v = tuple(x-y for x, y in zip(z2, mul(AT, b)))
            err = mul(AT, shift2)
            assert dot(v, v) == dot(w, w) + dot(err, err)
            tested += 1
    return tested


def entropy_checks():
    tested = 0
    for m, d in product(range(1, 9), range(1, 6)):
        for ks in product(range(m+1), repeat=d):
            k = sum(ks)
            if not k:
                continue
            assert k**k <= d**k * prod(j**j for j in ks if j)
            tested += 1
    return tested


def shell_checks():
    tested = 0
    for n in range(1, 7):
        counts = {}
        for z in product(range(-4, 5), repeat=n):
            k = dot(z, z)
            if k > 18:
                continue
            if max(map(abs, z)) > 1:
                assert sum(v != 0 for v in z) <= k-3
            ent = counts.setdefault(k, [0, 0])
            ent[0] += 1
            ent[1] += int(max(map(abs, z)) <= 1)
        for k in range(19):
            got, plain = counts.get(k, [0, 0])
            assert isqrt(k) <= 4
            assert got <= 2**k*comb(n+k, k)
            assert plain == (2**k*comb(n, k) if k <= n else 0)
            tested += 1
    for a, b, c in product(range(1, 11), range(1, 11), range(17)):
        B, E = F(a, b), F(a, b)*(1+F(c, 3))
        displacement = B/16
        assert E >= B/8 + F(3, 4)*(E+displacement)
    return tested, 1700


if __name__ == "__main__":
    print("PASS: projected representatives and leverage", representative_checks())
    print("PASS: exact restricted-column entropy", entropy_checks())
    print("PASS: integer energy shells and dense exponent", shell_checks())
