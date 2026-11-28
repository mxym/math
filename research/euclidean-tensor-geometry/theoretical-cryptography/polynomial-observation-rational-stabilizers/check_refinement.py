#!/usr/bin/env python3
"""Exact span/refinement tests, including a nonintegral rational symmetry."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import reduce
from itertools import product
from math import gcd


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    return (x[1]*y[2]-x[2]*y[1],
            x[2]*y[0]-x[0]*y[2],
            x[0]*y[1]-x[1]*y[0])


def canonical(w):
    g = reduce(gcd, w)
    return tuple(t//(g if next(t for t in w if t) > 0 else -g) for t in w)


def mat_rel(x, y):
    rows = next((i,j) for i in range(3) for j in range(i+1,3)
                if x[0][i]*x[1][j] != x[0][j]*x[1][i])
    i,j = rows
    D = x[0][i]*x[1][j]-x[0][j]*x[1][i]
    a = [(Q(v[i]*x[1][j]-v[j]*x[1][i], D),
          Q(x[0][i]*v[j]-x[0][j]*v[i], D)) for v in y]
    assert y == tuple(tuple(sum(c[t]*x[t][k] for t in (0,1)) for k in range(3))
                      for c in a)
    return a


def signatures(x):
    a,b = x
    return ((dot(a,a),dot(b,b)),
            (dot(a,a),dot(a,b),dot(b,b)), cross(a,b))


def verify(B):
    alphabet = tuple(product(range(-B,B+1), repeat=3))
    tables = [defaultdict(set) for _ in range(5)]
    frames = []
    for x in product(alphabet, repeat=2):
        N,G,W = signatures(x)
        if not any(W):
            continue
        V = canonical(W)
        keys = ((V,N),(V,G),(V,W),(V,N,W),(V,G,W))
        frames.append((x,keys))
        for tbl,k in zip(tables,keys):
            tbl[k].add(x)
    proper = checked = extras = 0
    for i,(x,keys) in enumerate(frames):
        N,G,W,NW,GW = [tbl[k] for tbl,k in zip(tables,keys)]
        assert G <= N and NW == N & W and GW == G & W
        proper += G != N
        sign = tuple(-v for v in x[0]), tuple(-v for v in x[1])
        assert sign in GW
        for s,t in product((-1,1), repeat=2):
            y = (tuple(s*v for v in x[0]), tuple(t*v for v in x[1]))
            assert y in N
            if s*t < 0:
                assert y not in W
                assert (y in G) == (dot(*x) == 0)
        if i%29:
            continue
        # Compare the actual observed fibre with its universal relative
        # candidates. Other relative matrices are accidental.
        for y in N | G | NW | GW:
            M = mat_rel(x,y)
            diag = M[0][1] == M[1][0] == 0 and abs(M[0][0]) == abs(M[1][1]) == 1
            central = diag and M[0][0] == M[1][1]
            dw = M[0][0]*M[1][1]-M[0][1]*M[1][0] == 1
            assert dw == (y in W)
            assert not diag or y in N
            assert not central or y in GW
            if y in GW and not central:
                extras += 1
            checked += 1
    return len(frames), proper, checked, extras


totals = [verify(B) for B in (1,2)]
A = ((Q(3,5),Q(-4,5)),(Q(4,5),Q(3,5)))
x = ((1,0,0),(3,5,0))
y = tuple(tuple(sum(x[j][k]*A[j][i] for j in range(2)) for k in range(3))
          for i in range(2))
assert all(t.denominator == 1 for col in y for t in col)
n,g,w = signatures(x)
nn,gg,ww = signatures(y)
assert sum(n) == sum(nn) and g != gg and w == ww
assert gcd(*w) == 5
for u,v in product(range(-10,11), repeat=2):
    condition = all((u*A[0][i]+v*A[1][i]).denominator == 1 for i in range(2))
    assert condition == ((v-3*u) % 5 == 0)
print("panels / full frames / proper norm-Gram refinements / relative tests / accidental Gram-wedge / rational witness grid:",
      len(totals), *(sum(t[j] for t in totals) for j in range(4)), 21**2)
