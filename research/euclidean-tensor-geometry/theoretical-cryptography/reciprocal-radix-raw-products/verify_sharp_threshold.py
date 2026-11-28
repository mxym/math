#!/usr/bin/env python3
"""Exact fixed collision blocks and prime-digit identities; no input solver."""
from itertools import product
from math import gcd, isqrt

def val(w, b):
    y = 0
    for c in reversed(w):
        y = b*y + c
    return y

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return tuple(out)

def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

def digits(n, b):
    out = []
    while n:
        n, d = divmod(n, b)
        out.append(d)
    return tuple(out)

def carries(w, b):
    out, k = [], 0
    for x in w:
        k = (x+k)//b
        out.append(k)
    return tuple(out)

packed = 0
for b in range(2, 9):
    cap = b*(b-1)
    a = (b+1, 0, 0, b+1)
    c = (1, cap+1, cap+1, 1)
    k = (b, -(b*b+1), b)
    assert tuple(x-y for x, y in zip(a,c)) == mul(k,(1,1))
    assert val(a,b) == val(c,b)
    for r in range(1, 7):
        rows = set()
        observed = None
        for half in product((a, c), repeat=r):
            w = sum(half + half[::-1], ())
            assert len(w) == 8*r and w[-1] > 0 and w == w[::-1]
            assert min(w) >= 0 and max(w) <= cap+1
            y = val(w,b)
            if observed is None:
                observed = y
            assert y == observed
            rows.add(w)
        assert len(rows) == 2**r
        packed += len(rows)

# A genuine boundary-height raw product of two non-reciprocal digit polynomials.
b, p, q = 4, 1637, 1433
a, c = digits(p,b), digits(q,b)
assert prime(p) and prime(q) and a == c[::-1] and a != c
w = mul(a,c)
assert w == (1,3,5,8,9,12,9,8,5,3,1) == w[::-1]
assert max(w) == b*(b-1)
assert val(w,b) == p*q == 2345821
assert carries(w,b) == (0,0,1,2,2,3,3,2,1,1,0)

# A distinct-prime fixture having a nonzero final outgoing carry.
b, p, q = 5, 192007, 172787
a, c = digits(p,b), digits(q,b)
assert prime(p) and prime(q) and a == c[::-1]
w = mul(a,c)
assert w == (4,6,4,7,10,8,12,19,12,8,10,7,4,6,4) == w[::-1]
assert val(w,b) == p*q and max(w) == 19
assert carries(w,b) == (0,1,1,1,2,2,2,4,3,2,2,1,1,1,1)
assert len(digits(p*q,b)) == len(w)+1
assert (p*q)//(b**len(w)) == 1

# Prime-base removal and the distinct composite-base content situation.
assert digits(3,3) == (0,1)
assert mul(mul(digits(3,3),digits(3,3)),digits(13,3)) == (0,0,1,1,1)
assert val((1,1,1),3)*3**2 == 3**2*13
w = mul(mul(digits(2,4),digits(2,4)),digits(5,4))
assert w == (4,4) and gcd(*w) == 4 and val(w,4) == 20

print(f"PASS sharpness: {packed} packed collisions; "
      "height-boundary, final-carry, normalization, and content fixtures")
