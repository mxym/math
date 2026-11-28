#!/usr/bin/env python3
"""Finite exact fixtures for the dyadic orthogonal induction note.

No input and no numerical or cryptographic dependencies. The proof is not a search.
"""
from fractions import Fraction as F
from itertools import permutations, product


def gram_from_columns(B):
    return [[sum(x*y for x, y in zip(c, d))
             for d in zip(*B)] for c in zip(*B)]


def preserving_signed(G):
    d = len(G)
    for pi in permutations(range(d)):
        if any(abs(G[i][j]) != abs(G[pi[i]][pi[j]])
               for i in range(d) for j in range(i, d)):
            continue
        for signs in product((-1, 1), repeat=d):
            if all(G[i][j] == signs[i]*signs[j]*G[pi[i]][pi[j]]
                   for i in range(d) for j in range(i, d)):
                yield tuple(zip(pi, signs))


def act(P, i, n):
    s = 1
    for _ in range(n):
        i, u = P[i]
        s *= u
    return i, s


def connected(G):
    found = {0}
    many = -1
    while len(found) != many:
        many = len(found)
        found |= {j for i in found for j in range(len(G)) if G[i][j]}
    return len(found) == len(G)


def metric_fixtures():
    path_points = 0
    for d in range(3, 9):
        B = [[16*(i == j)+(2 if i == 0 else 1)*(i+1 == j)
              for j in range(d)] for i in range(d)]
        G = gram_from_columns(B)
        assert all(256 <= G[i][i] <= 260 for i in range(d))
        assert G[0][1] == 32
        assert all(G[i][i+1] == 16 for i in range(1, d-1))
        assert all(G[i][j] == 0 for i in range(d) for j in range(i+2, d))
        assert connected(G)
        result = list(preserving_signed(G))
        assert result == [tuple((i, s) for i in range(d)) for s in (-1, 1)]
        for x in product((-1, 0, 1), repeat=d):
            m = sum(map(abs, x))
            y = sum(x[i]*G[i][j]*x[j] for i in range(d) for j in range(d))
            if m == 1:
                assert y <= 260
            if m >= 2:
                assert y >= 392
            path_points += 1
    e = F(1, 2048)
    delta = 81*e/64
    assert 81*(1+e) < 98*(1-e)
    assert 3*delta < F(1, 256)
    assert 8*delta**2 < F(1, 256)**2

    H = [[16, 0, 1, -2], [0, 16, 2, 1],
         [1, 2, 16, 0], [-2, 1, 0, 16]]
    iso = list(preserving_signed(H))
    assert connected(H) and len(iso) == 8
    assert all(all(act(P, i, 4) == (i, 1) for i in range(4)) for P in iso)
    assert any(all(act(P, i, 2) == (i, -1) for i in range(4)) for P in iso)

    cycle_checks = 0
    for d in (4, 8, 16, 32):
        C = tuple(((i+1) % d, -1 if i == d-1 else 1) for i in range(d))
        G = [[16*(i==j) for j in range(d)] for i in range(d)]
        for i, (j, s) in enumerate(C):
            G[i][j] = G[j][i] = s
        assert connected(G)
        assert all(G[i][j] == u*v*G[a][b] for i, (a, u) in enumerate(C)
                   for j, (b, v) in enumerate(C))
        assert all(act(C, i, d)==(i, -1) for i in range(d))
        cycle_checks += d**2
    return path_points, len(iso), cycle_checks


def induction_fixtures():
    actions = packings = traces = 0
    for N in (1, 2, 4, 8, 16, 32):
        for q in (1, 2, 4, 8, 16, 32):
            if N % q:
                continue
            ell = N//q
            for h in (1, 2, 3):
                d = h*q
                # J is h disjoint signed q-cycles in this fixture. These
                # are only signed permutation tests, not indecomposable examples.
                P = []
                for block in range(ell):
                    for i in range(d):
                        if block+1 < ell:
                            P.append((d*(block+1)+i, 1))
                        else:
                            k = i % q
                            P.append((i-k+(k+1)%q, -1 if k==q-1 else 1))
                assert all(act(P, i, N)==(i,-1) for i in range(N*h))
                for i in range(d):
                    assert {act(P,i,j)[0]//d for j in range(ell)}==set(range(ell))
                actions += N*h
            allowed = [ell*(1<<i) for i in range(q.bit_length())]
            possible = {0}
            for k in range(1,128+N+1):
                if any(k-a in possible for a in allowed):
                    possible.add(k)
            for m in range(129):
                assert min(k for k in possible if k >= m)==ell*((m+ell-1)//ell)
                packings += 1
        # On the signed regular module Trace(zeta^a) is the domain trace
        # of the power of its multiplication operator, with negative a
        # handled modulo 2N. Thus check exact all-pairs normalizations.
        C = tuple(((i+1) % N, -1 if i==N-1 else 1) for i in range(N))
        T = [sum(s for i in range(N) for j,s in [act(C,i,a)] if j==i)
             for a in range(2*N)]
        assert all(T[(i-j) % (2*N)] == N*(i==j) for i in range(N)
                   for j in range(N))
        traces += N**2
    return actions, packings, traces


if __name__ == "__main__":
    print("PASS exact weighted paths / q=2 isometries / signed cycle entries:",
          metric_fixtures())
    print("PASS induced basis actions / capacity cases / trace entries:",
          induction_fixtures())
