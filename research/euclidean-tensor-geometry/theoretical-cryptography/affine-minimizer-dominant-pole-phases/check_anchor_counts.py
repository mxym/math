#!/usr/bin/env python3
"""Compare literal finite-ring determinant counts with valuation strata."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def ring(p, depth, equal):
    mod = p**depth
    def add(a, b):
        if not equal:
            return (a+b) % mod
        out = 0
        for j in range(depth):
            out += (((a//p**j) % p + (b//p**j) % p) % p)*p**j
        return out
    def mul(a, b):
        if not equal:
            return (a*b) % mod
        out = 0
        for j in range(depth):
            s = sum(((a//p**i) % p)*((b//p**(j-i)) % p)
                    for i in range(j+1))
            out += (s % p)*p**j
        return out
    def valuation(a):
        v = 0
        while v < depth and a % p == 0:
            a //= p
            v += 1
        return v
    return mod, add, mul, valuation


def find(par, x):
    while par[x] != x:
        x = par[x]
    return x


def greedy(n, weighted):
    par = list(range(n))
    out = 0
    for w, u, v in sorted(weighted, reverse=True):
        if w <= 0:
            break
        i, j = find(par, u), find(par, v)
        if i != j:
            par[i] = j
            out += w
    return out


def profile_formula(q, L, p, edges):
    n = len(p)
    s = sum(a < L for a in p)
    wt = [(L-p[u]-p[v], u, v) for u, v in edges]
    par = list(range(n))
    c1 = s
    for w, u, v in wt:
        if w > 0:
            i, j = find(par, u), find(par, v)
            if i != j:
                par[i] = j
                c1 -= 1
    f = 2*sum(p)+greedy(n, wt)
    return ((1-Q(1,q**3))**(-n)
            *(1-Q(1,q))**(s+sum(a > 0 for a in p))
            *(1+Q(1,q))**c1 * Q(1,q**f))


graphs = ((2, ((0, 1),)), (3, ((0, 1),)),
          (3, ((0, 1), (1, 2))), (3, ((0, 1), (1, 2), (0, 2))),
          (3, ()))
panels = hits = profiles = zprofiles = 0
for q, L, equal in product((2, 3), (1, 2), (False, True)):
    M, add, mul, val = ring(q, L, equal)
    W = list(product(range(M), repeat=2))
    ds = [min(val(x), val(y)) for x, y in W]
    ww = [M if d == 0 else M-M//q for d in ds]
    assert sum(ww) == M**3-(M//q)**3
    ok = [[mul(x, v) == mul(y, u) for u, v in W] for x, y in W]
    for n, edges in graphs:
        C = Counter()
        for sel in product(range(len(W)), repeat=n):
            if all(ok[sel[u]][sel[v]] for u, v in edges):
                mass = 1
                for i in sel:
                    mass *= ww[i]
                C[tuple(ds[i] for i in sel)] += mass
                hits += 1
        whole = (M**3-(M//q)**3)**n
        expected = 0
        for a in product(range(L+1), repeat=n):
            got = Q(C[a], whole)
            want = profile_formula(q, L, a, edges)
            assert got == want, (q, L, equal, n, edges, a, got, want)
            expected += want
            profiles += 1
            zprofiles += L in a
        assert 0 < expected <= 1
        panels += 1

# Change the actual primitive anchor, not only the tabulated last two rows.
M, add, mul, val = ring(2, 2, True)
def prod(xs):
    r = 1
    for x in xs:
        r = mul(r,x)
    return r
def detzero(A, B, C):
    P = (prod((A[0],B[1],C[2])),prod((A[1],B[2],C[0])),
         prod((A[2],B[0],C[1])))
    N = (prod((A[0],B[2],C[1])),prod((A[1],B[0],C[2])),
         prod((A[2],B[1],C[0])))
    return add(P[0], add(*P[1:])) == add(N[0], add(*N[1:]))
primitive = [v for v in product(range(M), repeat=3) if min(map(val,v)) == 0]
target = sum(profile_formula(2, 2, a, ((0,1),))
             for a in product(range(3), repeat=2))
anchor_panels = 0
for A in ((1,2,3),(2,0,1),(3,3,3),(0,1,0)):
    yes = sum(detzero(A,B,C) for B,C in product(primitive, repeat=2))
    assert Q(yes,len(primitive)**2) == target
    anchor_panels += 1

print("Literal determinant panels / successful projected tuples / valuation profiles / zero-column profiles:", panels, hits, profiles, zprofiles)
print("Nonstandard primitive anchor panels:", anchor_panels)
