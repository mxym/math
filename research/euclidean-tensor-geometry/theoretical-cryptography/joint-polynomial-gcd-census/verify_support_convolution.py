#!/usr/bin/env python3
"""Compare direct coprime-pair counts, an Euler expansion and a signed convolution."""
from math import comb, gcd, isqrt

def primes_through(n):
    ok = [True]*(n+1)
    ok[0] = ok[1] = False
    for p in range(2, isqrt(n)+1):
        if ok[p]:
            for i in range(p*p, n+1, p):
                ok[i] = False
    return [p for p in range(2, n+1) if ok[p]]

def multiply_truncated(f, g, n):
    z = {}
    for i, a in f.items():
        for j, b in g.items():
            if i*j <= n:
                z[i*j] = z.get(i*j, 0) + a*b
    return {i: a for i, a in z.items() if a}

def local(p, u, v, n):
    z = {1: 1}
    for a in (u, v):
        power = p**a
        q = power
        while q <= n:
            z[q] = z.get(q, 0)+1
            q *= power
    return z

def correction(p, u, v, n):
    L = min(u, v)
    mult = int(u == L)+int(v == L)
    b = {p**(L*j): (-1)**j*comb(mult, j) for j in range(mult+1)}
    return multiply_truncated(local(p, u, v, n), b, n)

def direct(u, v, n, even_coordinate=0):
    f = {}
    a = 1
    while a**u <= n:
        b = 1
        while a**u * b**v <= n:
            if gcd(a, b) == 1 and (not even_coordinate or
                                      (a, b)[even_coordinate-1] % 2 == 0):
                t = a**u * b**v
                f[t] = f.get(t, 0)+1
            b += 1
        a += 1
    return f

def frobenian_base(L, mult, n, odd_only=False):
    D = {}
    i = 1
    while i**L <= n:
        if odd_only and i % 2 == 0:
            i += 1
            continue
        if mult == 1:
            D[i**L] = 1
        else:
            D[i**L] = 2*sum(i % k == 0 for k in range(1, isqrt(i)+1))
            D[i**L] -= int(isqrt(i)**2 == i)
        i += 1
    return D

n = 2500
primes = primes_through(n)
count = 0
for u, v in [(1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (4, 3)]:
    euler = {1: 1}
    h = {1: 1}
    for p in primes:
        euler = multiply_truncated(euler, local(p, u, v, n), n)
        local_h = correction(p, u, v, n)
        assert all(i == 1 or i >= p**(min(u, v)+1) for i in local_h)
        h = multiply_truncated(h, local_h, n)
    L = min(u, v)
    r = frobenian_base(L, int(u == L)+int(v == L), n)
    observed = direct(u, v, n)
    assert observed == euler == multiply_truncated(r, h, n)
    assert any(a < 0 for a in h.values())
    count += sum(observed.values())
print(f"weighted coprime-pair panels=6; coefficient checks={6*n}; vectors counted={count}")
print("direct, local Euler and signed-convolution tables agree; cancellation gap checked")

for u, v, coordinate in [(1, 2, 1), (2, 2, 2)]:
    exponent = (u, v)[coordinate-1]
    p2 = {p: 1 for k in range(1, n.bit_length()) if (p := 2**(k*exponent)) <= n}
    assert 1 not in p2
    euler = dict(p2)
    h = dict(p2)
    for p in primes:
        if p == 2:
            continue
        euler = multiply_truncated(euler, local(p, u, v, n), n)
        h = multiply_truncated(h, correction(p, u, v, n), n)
    L = min(u, v)
    r = frobenian_base(L, int(u == L)+int(v == L), n, odd_only=True)
    assert direct(u, v, n, coordinate) == euler == multiply_truncated(r, h, n)
print(f"congruence-class panels=2; coefficient checks={2*n}; bad-prime constant term absent")
