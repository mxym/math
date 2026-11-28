#!/usr/bin/env python3
"""Exact trace jets on a nonsplit branched width-one instance."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, prod

# Degree and lower coefficients of each monic relation. For x and y the
# roots are 1 and sqrt(2)'s two conjugates, not a list used by the DP.
relations = {
    'x': (2, -2, -1), 'y': (2, -2, -1),
    'u': (0, -1), 'v': (0, -1), 'a': (0, -1),
    'n': (4, 0, -4, 0),
}


@lru_cache(None)
def basis(bag):
    return tuple(product(*(range(len(relations[v])) for v in bag)))


@lru_cache(None)
def powvar(v, k):
    f = relations[v]
    d = len(f)
    if k < d:
        return tuple(int(j == k) for j in range(d))
    rows = [powvar(v, k-d+i) for i in range(d)]
    return tuple(-sum(c*row[j] for c, row in zip(f, rows)) for j in range(d))


def elem(bag, terms):
    return tuple(Q(terms.get(ex, 0)) for ex in basis(bag))


def const(bag, c):
    return elem(bag, {(0,)*len(bag): c})


def var(bag, v):
    return elem(bag, {tuple(int(w == v) for w in bag): 1})


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(s, a):
    return tuple(s*x for x in a)


@lru_cache(None)
def monomial_product(bag, ex1, ex2):
    rows = [powvar(v, a+b) for v, a, b in zip(bag, ex1, ex2)]
    return tuple(prod(row[i] for row, i in zip(rows, e)) for e in basis(bag))


def mul(bag, a, b):
    exps = basis(bag)
    out = [Q(0)] * len(exps)
    for i, u in enumerate(a):
        if not u:
            continue
        for j, v in enumerate(b):
            if v:
                for k, aijk in enumerate(monomial_product(bag, exps[i], exps[j])):
                    out[k] += u*v*aijk
    return tuple(out)


def mm(bag, a):
    return list(zip(*(mul(bag, a, elem(bag, {e: 1})) for e in basis(bag))))


def trace(bag, a):
    M = mm(bag, a)
    return sum(M[i][i] for i in range(len(M)))


def rref(rows, ncols):
    P = [list(map(Q, row)) for row in rows]
    piv = []
    for j in range(ncols):
        i = len(piv)
        r = next((k for k in range(i, len(P)) if P[k][j]), None)
        if r is None:
            continue
        P[i], P[r] = P[r], P[i]
        P[i] = [x/P[i][j] for x in P[i]]
        for k in range(len(P)):
            if k != i and P[k][j]:
                P[k] = [x-P[k][j]*y for x, y in zip(P[k], P[i])]
        piv.append(j)
    return P, piv


def nullspace(rows, r):
    A, piv = rref(rows, r)
    out = []
    for j in range(r):
        if j not in piv:
            x = [Q(i == j) for i in range(r)]
            for i, k in enumerate(piv):
                x[k] = -A[i][j]
            out.append(tuple(x))
    return out


def solve(rows, b, n):
    R, piv = rref([list(row)+[v] for row, v in zip(rows, b)], n)
    assert piv == list(range(n))
    assert all(all(a == 0 for a in row) for row in R[n:])
    return tuple(row[-1] for row in R[:n])


def mask(bag, q):
    r = len(basis(bag))
    M = mm(bag, q)
    ker = nullspace(M, r)
    eqs = list(M)
    rhs = [Q(0)] * r
    for u in ker:
        eqs.extend(mm(bag, u))
        rhs.extend(u)
    e = solve(eqs, rhs, r)
    assert mul(bag, e, e) == e and not any(mul(bag, e, q))
    return e


def lift(small, large, f):
    pos = {v: i for i, v in enumerate(small)}
    return elem(large, {tuple(e[pos[v]] if v in pos else 0 for v in large): val
                        for e, val in zip(basis(small), f)})


@lru_cache(None)
def push_matrix(small, large):
    standard = [elem(small, {e: 1}) for e in basis(small)]
    gram = [tuple(trace(small, mul(small, a, b)) for a in standard)
            for b in standard]
    tests = [lift(small, large, a) for a in standard]
    cols = []
    for e in basis(large):
        u = elem(large, {e: 1})
        vals = [trace(large, mul(large, u, t)) for t in tests]
        cols.append(solve(gram, vals, len(standard)))
    return tuple(zip(*cols))


def push(small, large, f):
    return tuple(sum(a*b for a, b in zip(row, f))
                 for row in push_matrix(small, large))


def jet_mul(bag, A, B, kmax):
    out = []
    for k in range(kmax+1):
        c = const(bag, 0)
        for j in range(k+1):
            c = add(c, scale(comb(k, j), mul(bag, A[j], B[k-j])))
        out.append(c)
    return out


bags = {
    0: ('x', 'y'), 1: ('x', 'u'), 2: ('y', 'v'), 3: ('x', 'a'),
}
edges = {0: (1, 2, 3), 1: (0,), 2: (0,), 3: (0,)}
local = {}
for t, bag in bags.items():
    if t == 0:
        x, y = var(bag, 'x'), var(bag, 'y')
        q, z = add(x, scale(-1, y)), scale(2, add(x, y))
    elif t in (1, 3):
        x, bit = (var(bag, v) for v in bag)
        q = mul(bag, bit, add(mul(bag, x, x), const(bag, -2)))
        z = bit if t == 1 else const(bag, 0)
    else:
        y, v = var(bag, 'y'), var(bag, 'v')
        q, z = mul(bag, v, add(y, const(bag, -1))), scale(-1, v)
    local[t] = mask(bag, q), z


def collect(t, parent, kmax):
    bag = bags[t]
    e, z = local[t]
    jet = [e]
    for j in range(kmax):
        jet.append(mul(bag, z, jet[-1]))
    for u in edges[t]:
        if u != parent:
            small, child = collect(u, t, kmax)
            jet = jet_mul(bag, jet, [lift(small, bag, a) for a in child], kmax)
    small = tuple(v for v in sorted(bag) if parent is not None and v in bags[parent])
    return small, [push(small, bag, a) for a in jet]


# Independent closed spectrum check. At x=y=1 there are sums 4 and 3.
# At both sqrt(2) conjugates, totals are 4*x and 4*x+1, each doubled.
def ref_moment(k):
    radical = sum(comb(k, j)*(32**(j//2)) for j in range(0, k+1, 2))
    pure = (32**(k//2)) if k % 2 == 0 else 0
    return 4**k + 3**k + 4*(radical+pure)


K = 16
expected = tuple(ref_moment(k) for k in range(K+1))
for root in bags:
    small, jets = collect(root, None, K)
    assert small == () and tuple(j[0] for j in jets) == expected
assert expected[0] == 10

# Exact trace radical of the nonreduced algebra Q[n]/((n^2-2)^2).
b = ('n',)
std = [elem(b, {e: 1}) for e in basis(b)]
g = [tuple(trace(b, mul(b, a, z)) for a in std) for z in std]
assert nullspace(g, 4) == [(-2, 0, 1, 0), (0, -2, 0, 1)]

# Noninjective pushforward: Q[u]/(u^2-u) -> Q with u mapped to 0.
# The missing character u=1 gets zero, not an extension-count weight.
z = solve([[2, 1], [1, 1]], [7, 0], 2)
assert z == (7, -7) and sum(z) == 0
print("PASS: 68 branched nonsplit tree-jet coefficients, 10 configurations, trace radical and missing-character pushforward")
