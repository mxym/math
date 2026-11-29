#!/usr/bin/env python3
"""Exact truncated formal series controls with singular/periodic base maps."""
from itertools import product


def multiply(A, B, p, layers):
    C = {}
    for (i, j), a in A.items():
        for (k, l), b in B.items():
            if i + j + k + l < layers:
                e = i + k, j + l
                C[e] = (C.get(e, 0) + a * b) % p
    return {e: c for e, c in C.items() if c}


ONE = {(0, 0): 1}


def invert(A, p, layers):
    assert A.get((0, 0)) == 1
    H = {e: (-a) % p for e, a in A.items() if any(e)}
    accum, term = dict(ONE), dict(ONE)
    for _ in range(1, layers):
        term = multiply(term, H, p, layers)
        if not term:
            break
        for e, c in term.items():
            accum[e] = (accum.get(e, 0) + c) % p
    return {e: c for e, c in accum.items() if c}


def powers(A, n, p, layers):
    if n < 0:
        A, n = invert(A, p, layers), -n
    C = dict(ONE)
    while n:
        if n & 1:
            C = multiply(C, A, p, layers)
        n //= 2
        if n:
            A = multiply(A, A, p, layers)
    return C


def pull(A, B, p, layers):
    C = {}
    for (i, j), c in A.items():
        u, v = B[0][0] * i + B[1][0] * j, B[0][1] * i + B[1][1] * j
        if u + v < layers:
            C[u, v] = (C.get((u, v), 0) + c) % p
    return {e: c for e, c in C.items() if c}


def couple(A, e, p, layers):
    a, b = (powers(X, n, p, layers) for X, n in zip(A, e))
    return multiply(a, b, p, layers)


def test_finite_radicals():
    panels = checks = fiber = 0
    for p, layers in ((2, 14), (3, 16), (5, 18)):
        for g in range(1, p):
            h = p - g
            B = ((g, h), (g, h))
            prime = {(0, 0): 1, (g, h): p - 1}
            for c in range(1, p):
                A = ({(0, 0): 1, (1, 0): p - c}, {(0, 0): 1, (0, 1): p - c})
                labels = tuple(pull(X, B, p, layers) for X in A)
                assert labels[0] == labels[1]
                if c == 1:
                    assert labels[0] == prime
                for M in (((1, 0), (0, 1)), ((0, 1), (2, 0)),
                          ((1, -1), (1, -1)), ((0, 0), (2, -1)),
                          ((-1, 1), (1, 2)), ((-2, 0), (0, 2))):
                    Y = (dict(ONE), dict(ONE))
                    for _ in range((layers - 1).bit_length() + 1):
                        maps = tuple(pull(X, B, p, layers) for X in Y)
                        Y = tuple(multiply(A[i], couple(maps, M[i], p, layers), p, layers)
                                  for i in range(2))
                    Z = tuple(pull(X, B, p, layers) for X in Y)
                    assert all(pull(X, B, p, layers) == powers(X, p, p, layers) for X in Z)
                    R = tuple(tuple(int(i == j) - p * M[i][j] for j in range(2)) for i in range(2))
                    for i in range(2):
                        assert couple(Z, R[i], p, layers) == labels[i]
                        assert multiply(A[i], couple(Z, M[i], p, layers), p, layers) == Y[i]
                        checks += 1
                    a, b = R[0]
                    c0, d = R[1]
                    det = a * d - b * c0
                    assert det % p
                    for u, v in product(range(-2, 3), repeat=2):
                        # Adjugate gives the exact exponent of the unique label shared by the two rows.
                        mu, nu = u * d - v * c0, v * a - u * b
                        P = couple(Z, (u * det, v * det), p, layers)
                        assert P == powers(labels[0], mu + nu, p, layers)
                        fiber += 1
                    panels += 1
    return panels, checks, fiber


def test_periodic_support():
    B = ((2, 1), (1, 2))
    Bswap = ((1, 2), (2, 1))
    periodic, rejected = 0, 0
    for i, j in product(range(-5, 6), repeat=2):
        if (i, j) == (0, 0):
            continue
        f = 2 * i + j, i + 2 * j
        g = i + 2 * j, 2 * i + j
        h = g[0] + 2 * g[1], 2 * g[0] + g[1]
        assert (f == (i, j)) == (i == -j)
        assert (h == (i, j)) == (i == -j)
        if f == (i, j):
            # A unit-at-origin normalized support at this slope would need a nonnegative difference.
            assert i * j < 0
            periodic += 1
        if i >= 0 and j >= 0:
            assert f != (i, j) and h != (i, j)
            rejected += 1
    return periodic, rejected


if __name__ == "__main__":
    print("Singular bases and signed couplings / exact divisor equations / radical observation powers:",
          *test_finite_radicals())
    print("Periodic weight directions / nonconstant admissible differences excluded:",
          *test_periodic_support())
