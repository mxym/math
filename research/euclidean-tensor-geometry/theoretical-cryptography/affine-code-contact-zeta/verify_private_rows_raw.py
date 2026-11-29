#!/usr/bin/env python3
"""Exact whole-quotient valuation histograms versus the private-variable law."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


def depth(v, p, L):
    if v == 0:
        return L
    j = 0
    while j < L and v % p == 0:
        j += 1
        v //= p
    return j


def direct(a, b, p, L, n):
    m, Q = len(a), p**L
    out = Counter()
    for x in product(range(Q), repeat=n):
        v = [sum(u*z for u, z in zip(row, x))-bb for row, bb in zip(a, b)]
        for y in product(range(Q), repeat=m):
            out[tuple(depth(t+p*u, p, L) for t, u in zip(v, y))] += 1
    return {h: F(c, Q**(n+m)) for h, c in out.items()}


def mixture(a, b, p, L, n):
    out = Counter()
    high = {j: F(p-1, p**j) for j in range(1, L)}
    high[L] = F(1, p**(L-1))
    for x in product(range(p), repeat=n):
        arow = [sum(u*z for u, z in zip(row, x))-bb for row, bb in zip(a, b)]
        tables = [high if t % p == 0 else {0: F(1)} for t in arow]
        for h in product(*(list(t) for t in tables)):
            val = F(1, p**n)
            for t, j in zip(tables, h):
                val *= t[j]
            out[h] += val
    return dict(out)


def anchored_rank(rows, p, n):
    rows = [[v % p for v in x] for x in rows]
    k = 0
    for j in range(n):
        pick = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if pick is None:
            continue
        rows[pick], rows[k] = rows[k], rows[pick]
        inv = pow(rows[k][j], -1, p)
        rows[k] = [v*inv % p for v in rows[k]]
        for i in range(k+1, len(rows)):
            z = rows[i][j]
            rows[i] = [(u-z*v) % p for u, v in zip(rows[i], rows[k])]
        k += 1
    return k


def verify_pointed(a, b, p, n):
    m = len(a)
    weights = [F(i+3, i+2) for i in range(m)]
    vals = [tuple(sum(u*z for u, z in zip(row, x))-bb
                  for row, bb in zip(a, b)) for x in product(range(p), repeat=n)]
    expected = F(0)
    for v in vals:
        cur = F(1, p**n)
        for i, u in enumerate(v):
            if u % p == 0:
                cur *= weights[i]
        expected += cur
    got = F(0)
    for mask in range(1 << m):
        ids = [i for i in range(m) if mask >> i & 1]
        rz = [tuple(a[i]) + (b[i],) for i in ids]
        d = anchored_rank(rz, p, n+1)
        c = anchored_rank(rz+[(0,)*n+(1,)], p, n+1)
        factor = (F(1, p**d)-F(1, p**c))/F(p-1, p)
        raw = F(sum(all(v[i] % p == 0 for i in ids) for v in vals), p**n)
        assert raw == factor, (p, a, b, ids)
        for i in ids:
            factor *= weights[i]-1
        got += factor
    assert got == expected
    return 1 << m


def main():
    rng = Random(120867)
    panels = [
        (2, 4, 1, ((1,), (1,)), (0,1)),
        (2, 3, 1, ((0,), (0,), (1,)), (0,1,1)),
        (3, 3, 1, ((1,), (1,)), (0,3)),
        (5, 2, 0, ((), ()), (0,4)),
        (2, 3, 2, (), ()),
    ]
    for p, reps in ((2, 21), (3, 15), (5, 12)):
        for j in range(reps):
            n = 1+j%2
            m = 1+j%3
            L = 2 if p <= 3 else (2 if n+m <=3 else 1)
            a = tuple(tuple(rng.randrange(-3*p,3*p) for _ in range(n)) for _ in range(m))
            b = tuple(rng.randrange(-p*p,p*p) for _ in range(m))
            panels.append((p,L,n,a,b))
    total = states = rankchecks = 0
    for p,L,n,a,b in panels:
        d = direct(a,b,p,L,n)
        x = mixture(a,b,p,L,n)
        assert d == x and sum(d.values()) == 1
        rankchecks += verify_pointed(a,b,p,n)
        total += p**(L*(n+len(a)))
        states += len(d)
    print("Whole quotient panels / full tuples / nonzero clipped profile cells:",
          len(panels),total,states)
    print("Independent pointed-rank and raw subset probabilities:",rankchecks)


if __name__ == "__main__":
    main()
