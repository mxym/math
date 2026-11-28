#!/usr/bin/env python3
"""Exact checks for the biquadratic two-cone realization."""
from itertools import product
from math import gcd

def val(n, p, k):
    i = 0
    while i < k and n % p == 0:
        i += 1
        n //= p
    return i

def expected(p, k):
    Q = {(0, 0)}
    if any((x*x-3)%p == 0 for x in range(p)):
        Q |= {(a+b, b) for a,b in product(range(k), repeat=2) if a+b < k}
    if any((x*x-2)%p == 0 for x in range(p)):
        Q |= {(0, 2*b) for b in range(k) if 2*b < k}
    return Q

def direct(p, k):
    q = p**k
    exp = {p**i:i for i in range(k)}
    found = set()
    for t in range(q):
        A = (t*t-3)%q
        B = (t*t-2)%q
        for y1, y2 in product(range(q), repeat=2):
            g1 = gcd(q, A*A, A*y1, A*y2, y1*y2)
            g2 = gcd(q, A*B*B, A*B*y1, A*y1*y1, y2*B*B, y2*B*y1, y2*y1*y1)
            if g1 != q and g2 != q:
                found.add((exp[g1], exp[g2]))
    return found

panels = ((5,2),(7,2),(11,2))
size = 0
for p,k in panels:
    assert direct(p,k) == expected(p,k)
    size += p**(3*k)
print(f"direct polynomial-generator panels={len(panels)}; residue triples={size}")

def signatures(p,k):
    sig = {(val(t*t-3,p,k),val(t*t-2,p,k)) for t in range(p**k)}
    out = set()
    for a,b in sig:
        assert min(a,b) == 0
        for u,v in product(range(k+1), repeat=2):
            e = (min(a,u)+min(a,v), min(a,v)+2*min(b,u))
            if max(e) < k:
                out.add(e)
    return out

def roots_quadratic_extension(p, d):
    nr = next(n for n in range(1,p) if pow(n,(p-1)//2,p) == p-1)
    return {(u,v) for u,v in product(range(p),repeat=2)
            if (u*u+nr*v*v-d)%p == 0 and (2*u*v)%p == 0}

samples = (5,7,11,13,17,19,23)
for p in samples:
    assert signatures(p,3) == expected(p,3)
    r2,r3 = (roots_quadratic_extension(p,d) for d in (2,3))
    assert len(r2)==len(r3)==2 and not r2&r3
assert {(1,0),(0,2)} <= signatures(23,4)
assert (1,2) not in signatures(23,4)
print(f"valuation signature panels={len(samples)}; extension-root panels={len(samples)}; mixed exponent absent")
