#!/usr/bin/env python3
"""Exact integer fixtures for bounded directions, rounded clocks and heights."""

from itertools import product
from math import gcd, isqrt, prod


def rounded_clock(n, q, m):
    assert n > 0 and q > 0 and m > 0
    return ((2*n+q*m)//(2*q*m))*m


def square_resultant(a, b):
    return prod(a*(3-j) - b*(2-i) for i,j in product(range(2), repeat=2))


square = 0
for q in range(16, 81):
    grid = range(2*q-7, 2*q-2)
    a,b = next((a,b) for a,b in product(grid, repeat=2) if square_resultant(a,b))
    r = square_resultant(a,b)
    for n in (10**5*q**6, 10**5*q**6+1, 10**5*q**6+q**2+1):
        t = rounded_clock(n, q, abs(r))
        x,y = 2+t*a, 3+t*b
        values = x*(x-1), y*(y-1)
        assert n <= x <= 2*n and n <= y <= 2*n
        assert gcd(*values) == 2 and all(v % abs(r) == w % abs(r) for v,w in zip(values, (2,6)))
        assert all(abs(v*q-n*w) <= n for v,w in ((x,a),(y,b)))
        assert 0 <= (2*n*n-max(values)//2)*q <= 20*n*n
        assert gcd(2*n*(2*n-1), 2*n*(2*n-1)) == 2*n*(2*n-1)
        square += 1


irrational = 0
for q in range(45, 151):
    # Continuous optimum x=1-1/sqrt(3), y=1/sqrt(3).
    # With interior point (1/4,1/4) and h=40, compute both floors exactly.
    k = q-40
    u = isqrt(k*k//3)
    assert 3*u*u < k*k < 3*(u+1)**2
    cx,cy = q-31-u, 10+u
    a,b = next((a,b) for a,b in product(range(cx,cx+4), range(cy,cy+4))
               if a*b*(a+2*b))
    r = -a*b*(a+2*b)
    for n in (10**4*q**5, 10**4*q**5+q**3+1, 10**4*q**5+q**4+1):
        t = rounded_clock(n, q, abs(r))
        x,y = t*a, t*b
        f,g = x*y*(x+2*y), x+1
        assert x >= 0 and y >= 0 and x+y <= n
        assert gcd(f,g) == 1 and f >= g
        assert f % abs(r) == 0 and g % abs(r) == 1 % abs(r)
        # A=2/(3 sqrt(3)); compare against it without floating-point arithmetic.
        assert 27*f*f <= 4*n**6
        assert 27*(f*q+30*n**3)**2 >= 4*q*q*n**6
        irrational += 1

print(f"protected square-box witnesses {square}; irrational simplex witnesses {irrational}")


def first_primes(n):
    result, x = [], 2
    while len(result) < n:
        if all(x%p for p in result if p*p <= x):
            result.append(x)
        x += 1
    return result


windows, offsets = 0,0
for h in range(1,10):
    # Construct the global corner conditions before determining N.
    pairs = list(product(range(h+1),repeat=2))
    prime = first_primes(len(pairs))
    modulus = prod(prime)
    coeff = [(modulus//p)*pow(modulus//p,-1,p) for p in prime]
    u = sum(c*i for c,(i,j) in zip(coeff,pairs)) % modulus
    v = sum(c*j for c,(i,j) in zip(coeff,pairs)) % modulus
    p,q = 1,1
    while q < 4*modulus:
        p,q = p+2*q,p+q
    assert 4*modulus <= q < 12*modulus and abs(p*p-2*q*q)==1
    # Index of the nearest rational q-grid point to the shifted
    # target. All floors of sqrt(2) times an integer use isqrt.
    k = 2*q*(u+q*modulus)
    a = ((2*v+1)*q + modulus - isqrt(2*k*k)-1)//(2*modulus)
    j = (a*pow(p,-1,q))%q
    n = u+modulus*(q+j)
    s = isqrt(2*n*n)
    assert 4*modulus*modulus <= n <= 25*modulus*modulus
    assert n%modulus == u and s%modulus == v
    for p,(i,j) in zip(prime,pairs):
        x,y = n-i,s-j
        assert x>0 and y>0 and gcd(x,y) >= p
        offsets += 1
    windows += 1

print(f"effective irrational-rotation CRT windows {windows}; obstructed corner offsets {offsets}")
