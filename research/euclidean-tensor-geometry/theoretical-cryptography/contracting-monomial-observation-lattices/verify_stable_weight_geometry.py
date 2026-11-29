#!/usr/bin/env python3
"""Exact lattice and initial-form controls for contracting monomial bases."""
from fractions import Fraction as F
from itertools import product


def dots(v, w):
    return sum(x * y for x, y in zip(v, w))


def mv(A, v):
    return tuple(dots(row, v) for row in A)


def transpose(A):
    return tuple(zip(*A))


def mm(A, B):
    return tuple(tuple(dots(a, b) for b in transpose(B)) for a in A)


def power(A, n):
    C = tuple(tuple(int(i == j) for j in range(len(A))) for i in range(len(A)))
    for _ in range(n):
        C = mm(C, A)
    return C


def rank(A):
    A = [list(map(F, a)) for a in A]
    r = 0
    for j in range(len(A[0])):
        i = next((i for i in range(r, len(A)) if A[i][j]), None)
        if i is None:
            continue
        A[i], A[r] = A[r], A[i]
        for k in range(r + 1, len(A)):
            c = A[k][j] / A[r][j]
            A[k] = [x - c * y for x, y in zip(A[k], A[r])]
        r += 1
    return r


def span_member(columns, v):
    return rank(columns + (v,)) == rank(columns)


def support_pullback(B, P):
    return {mv(transpose(B), v): c for v, c in P.items()}


def initial(P, w):
    u = min(dots(w, a) for a in P)
    return {a: c for a, c in P.items() if dots(w, a) == u}


def initial_orbit(B, support, w):
    for _ in range(4):
        wn = mv(B, w)
        assert all(x > 0 for x in wn)
        assert initial(support_pullback(B, support), w) == support_pullback(B, initial(support, wn))
        w = wn


def test_stable_panels():
    panels = three_dimensional = 0
    candidates = [
        ((a, b), (c, d)) for a, b, c, d in product(range(4), repeat=4)
        if a + b >= 2 and c + d >= 2
    ]
    candidates += [
        ((1, 1, 1), (0, 1, 1), (0, 0, 2)),
        ((0, 1, 1), (1, 0, 1), (0, 0, 2)),
        ((0, 0, 2), (1, 0, 1), (0, 1, 1)),
        ((1, 0, 1), (1, 0, 1), (0, 0, 2)),
        ((0, 2, 0), (0, 0, 2), (2, 0, 0)),
    ]
    for B in candidates:
        n = len(B)
        T, stable = transpose(B), power(transpose(B), n)
        columns = transpose(stable)
        assert rank(stable) == rank(mm(T, stable))
        tp = power(T, 12)
        N = tuple(tuple(x - int(i == j) for j, x in enumerate(row)) for i, row in enumerate(tp))
        G = power(N, n)
        test_vectors = tuple(v for v in product(range(-2, 3), repeat=n) if span_member(columns, v))
        gvectors = tuple(v for v in test_vectors if not any(mv(G, v)))
        assert all(not any(v) or min(v) < 0 < max(v) for v in gvectors)
        w = next((w for w in product(range(1, 9), repeat=n) if all(not dots(w, v) for v in gvectors)), None)
        assert w is not None
        for v in test_vectors:
            pv = not any(mv(N, v))
            assert pv == any(mv(power(T, a), v) == v for a in (1, 2, 3, 4, 6, 12))
            assert not pv or v in gvectors
            c = tuple(sum(row) for row in stable)
            k = 1 + max(map(abs, v))
            assert all(x >= 0 for x in (a + k * b for a, b in zip(v, c)))
            if min(v) >= 0 and any(v):
                u = v
                for _ in range(4):
                    nu = mv(T, u)
                    assert sum(nu) >= 2 * sum(u)
                    u = nu
        P = {}
        for v in product(range(3), repeat=n):
            e = mv(stable, v)
            P[e] = 1 + sum(x * x for x in e)
        initial_orbit(B, P, w)
        panels += 1
        three_dimensional += n == 3
    return panels, three_dimensional


def test_exact_jordan_and_subunit():
    B = ((1, 1, 1), (0, 1, 1), (0, 0, 2))
    T = transpose(B)
    u, r = (1, 0, -2), (0, 1, -1)
    assert mv(T, r) == r
    assert mv(T, u) == tuple(x + y for x, y in zip(u, r))
    assert mv(power(T, 20), u) == tuple(x + 20 * y for x, y in zip(u, r))
    B = ((2, 1), (3, 2))
    C = ((2, -1), (-3, 2))
    assert mm(C, B) == ((1, 0), (0, 1))
    T = transpose(B)
    assert sum(T[i][i] for i in range(2)) == 4 and rank(T) == 2
    # Both conjugates of X^2-4X+1 act on every nonzero rational ray.
    checked = 0
    for v in product(range(-10, 11), repeat=2):
        if any(v):
            assert rank((v, mv(T, v))) == 2
            checked += 1
    # Stable-companion supports really are disjoint under the unimodular complement.
    supports = [{(2 * i + j, i): 1 for i in range(9)} for j in range(-5, 6)]
    assert all(not set(A) & set(B) for i, A in enumerate(supports) for B in supports[:i])
    return checked, len(supports)


if __name__ == "__main__":
    print("Stable lattice / positive weight / initial-form panels (dimension 3 included):",
          *test_stable_panels())
    print("Exact subunit-conjugate directions / stable complement supports:",
          *test_exact_jordan_and_subunit())
