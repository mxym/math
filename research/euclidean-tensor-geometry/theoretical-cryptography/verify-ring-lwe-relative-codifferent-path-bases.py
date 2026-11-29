#!/usr/bin/env python3
"""Exact trace, determinant and finite tree fixtures for relative path bases.

Only finite cyclotomic algebra and graph matrices. No learning samples or
underlying cryptographic instances are read, generated, or processed.
"""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod, factorial


@cache
def factors(N):
    out = []
    p = 2
    while p * p <= N:
        a = 0
        while N % p == 0:
            N //= p
            a += 1
        if a:
            out.append((p, a))
        p += 1
    if N > 1:
        out.append((N, 1))
    return tuple(out)


def phi(N):
    return prod((p-1) * p**(a-1) for p, a in factors(N))


def effective(m):
    return m // 2 if m % 4 == 2 else m


@cache
def trace(N, j):
    c = 1
    j %= N
    for p, a in factors(N):
        if j % p**a == 0:
            c *= (p-1) * p**(a-1)
        elif j % p**(a-1) == 0:
            c *= -p**(a-1)
        else:
            return 0
    return c


def local(p, a, b):
    # Sparse cyclotomic coordinates as tuples of (integer exponent, rational coeff).
    N = p**a
    if b:
        d = p**(a-b)
        return [((i, F(1, d)),) for i in range(d)], [
            [F(i == j, d) for j in range(d)] for i in range(d)]
    if p == 2:
        d = N//2
        return [((i, F(1, d)),) for i in range(d)], [
            [F(i == j, d) for j in range(d)] for i in range(d)]
    h, d = p**(a-1), phi(N)
    col = [((k+h*j, F(1,N)), (k+h*(j+1), F(-1,N)))
           for k, j in product(range(h), range(p-1))]
    G = []
    for s, j in product(range(h), range(p-1)):
        G.append([F((2 if i == j else -1 if abs(i-j) == 1 else 0)
                    if s == t else 0, N)
                  for t, i in product(range(h), range(p-1))])
    assert len(col) == len(G) == d
    return col, G


def mul(A, B, M):
    out = {}
    for i, x in A:
        for j, y in B:
            k = (i+j) % M
            out[k] = out.get(k, F(0)) + x*y
    return tuple((i, a) for i, a in out.items() if a)


def basis(M, D):
    assert M % D == 0
    d = dict(factors(D))
    C = [((0,F(1)),)]
    G = [[F(1)]]
    for p, a in factors(M):
        Cs, Gs = local(p, a, d.get(p, 0))
        L = len(Gs)
        N = p**a
        C = [mul(c, tuple((i*(M//N), w) for i,w in s), M)
             for c,s in product(C,Cs)]
        ix = list(product(range(len(G)), range(L)))
        G = [[G[i][j]*Gs[s][t] for j,t in ix] for i,s in ix]
    return C, G


def det_bareiss(M):
    A = [list(map(int, row)) for row in M]
    n = len(A)
    d, orientation = 1, 1
    for i in range(n-1):
        j = next((j for j in range(i,n) if A[j][i]), None)
        if j is None:
            return 0
        if j != i:
            A[i], A[j] = A[j], A[i]
            orientation = -orientation
        p = A[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                v = p*A[j][k]-A[j][i]*A[i][k]
                assert v % d == 0
                A[j][k] = v//d
            A[j][i] = 0
        d = p
    return orientation*A[-1][-1]


def pairing(A,B,M):
    return sum(a*b*trace(M,i-j) for i,a in A for j,b in B)


def check_actual_relative_bases():
    cases, entries = 0,0
    for m,d in ((1,1),(2,1),(3,1),(5,1),(7,1),(9,1),(25,1),(27,1),
                 (12,3),(12,4),(15,3),(15,5),(18,3),(18,9),(20,4),
                 (24,4),(24,8),(36,12),(40,4),(60,4),(60,12),
                 (72,8),(84,12),(105,15),(120,8),(135,15),(180,3)):
        M,D = effective(m),effective(d)
        C,G = basis(M,D)
        Ds,_ = basis(D,1)
        n,k = phi(M),phi(D)
        assert len(C)*len(Ds) == n
        V = [mul(c,tuple((j*(M//D),z) for j,z in u),M)
             for c,u in product(C,Ds)]
        # Direct trace-dual certificate versus the target power basis.
        T = [[sum(z*trace(M,j+i) for j,z in v) for v in V]
             for i in range(n)]
        assert all(x.denominator == 1 for row in T for x in row)
        assert abs(det_bareiss(T)) == 1
        source = [[pairing(x,y,D) for y in Ds] for x in Ds]
        for i,v in enumerate(V):
            for j in range(i+1):
                assert pairing(v,V[j],M) == G[i//k][j//k]*source[i%k][j%k]
                entries += 1
        cases += 1
    return cases,entries


def tree_from_prufer(word, p):
    deg = [1]*p
    for v in word:
        deg[v] += 1
    edges, left = [], list(deg)
    for v in word:
        u = left.index(1)
        edges.append((u,v))
        left[u] = 0
        left[v] -= 1
    edges.append(tuple(i for i,t in enumerate(left) if t == 1))
    return edges,deg


def check_tree_barrier():
    cases, paths = 0,0
    for p in (3,5,7):
        hit = 0
        for word in product(range(p),repeat=p-2):
            edges, deg = tree_from_prufer(word,p)
            k = max(deg)
            if k <= 2:
                hit += 1
            else:
                v = deg.index(k)
                x = [0]*p
                x[v] = k
                for i,j in edges:
                    if i == v:
                        x[j] = -1
                    elif j == v:
                        x[i] = -1
                top = sum((x[i]-x[j])**2 for i,j in edges)
                assert F(top,sum(t*t for t in x)) >= k+1 >= 4
            cases += 1
        assert hit == factorial(p)//2
        paths += hit
    return cases,paths


def check_dyadic_support():
    count = 0
    for n in (1,2,4,8,16):
        signed = [tuple(s*int(t==i) for t in range(n))
                  for i,s in product(range(n),(-1,1))]
        for xs in product(signed,repeat=3):
            assert any(sum(z) for z in zip(*xs))
            count += 1
    return count


if __name__ == "__main__":
    print("PASS: relative trace/basis, trees/paths, dyadic triples =",
          check_actual_relative_bases(), check_tree_barrier(), check_dyadic_support())
