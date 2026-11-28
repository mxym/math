#!/usr/bin/env python3
"""Exact coefficients for the powerful example X=A^2 B^3."""
from math import isqrt

limit = 250000
coeff = [0]*(limit+1)
b = 1
while b**3 <= limit:
    for a in range(1, isqrt(limit//b**3)+1):
        coeff[a*a*b**3] += a*b*b
    b += 1

spf = list(range(limit+1))
for p in range(2, isqrt(limit)+1):
    if spf[p] == p:
        for n in range(p*p, limit+1, p):
            if spf[n] == n:
                spf[n] = p
positive = 0
for n in range(1, limit+1):
    m, expected = n, 1
    while m > 1:
        p, k = spf[m], 0
        while m % p == 0:
            m //= p
            k += 1
        local = 0
        for e_b in range(k//3+1):
            r = k-3*e_b
            if r % 2 == 0:
                local += p**(r//2+2*e_b)
        expected *= local
    assert coeff[n] == expected
    positive += expected != 0

# Distinct selected primes are independent local blocks. Factor their
# known exponents out in a finite law by exact coefficient comparison.
# Directly enumerate the two capped valuation coordinates at each prime.
primes, cap = (2, 3, 5), 3
full, deleted = {1: 1}, {1: 1}
for p in primes:
    local = {}
    for a in range(cap+1):
        for b in range(cap+1):
            q = p**(2*a+3*b)
            local[q] = local.get(q, 0)+p**(a+2*b)
    assert local.get(p, 0) == 0
    assert local[p*p] == p and local[p**3] == p*p
    full = {n*q: w*v for n, w in full.items() for q, v in local.items()}
    if p == 5:
        deleted = local
for n, w in deleted.items():
    assert full[n] == w
    assert full[n*2**2*3**3] == w*2*3**2
print("powerful coefficient checks:", limit, "nonzero support:", positive)
print("finite deleted-factor cases and full coefficients:", len(deleted), len(full))
