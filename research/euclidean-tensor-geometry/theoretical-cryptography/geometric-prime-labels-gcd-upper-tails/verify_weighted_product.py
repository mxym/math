#!/usr/bin/env python3
"""Independent aggregate and exact-power fixtures for the unequal-order panel."""
from fractions import Fraction as F
from math import isqrt

cap = 40000
by_pairs = [0]*(cap+1)
for b in range(1, isqrt(cap)+1):
    for a in range(1, cap//(b*b)+1):
        by_pairs[a*b*b] += b

spf = list(range(cap+1))
for p in range(2, isqrt(cap)+1):
    if spf[p] == p:
        for n in range(p*p, cap+1, p):
            if spf[n] == n:
                spf[n] = p

for n in range(1, cap+1):
    m, expected = n, 1
    while m > 1:
        p, k = spf[m], 0
        while m % p == 0:
            m //= p
            k += 1
        expected *= sum(p**j for j in range(k//2+1))
    assert by_pairs[n] == expected

harmonics, running = [F(0)], 0
for m in range(1, isqrt(cap)+1):
    harmonics.append(harmonics[-1]+F(1, m))
for x in range(1, cap+1):
    running += by_pairs[x]
    m = isqrt(x)
    error = x*harmonics[m] - running
    assert 0 <= error < m*(m+1)//2

# For the order-2 label at any prime, its first labelled order enters
# prime-exponent 2, not exponent 1. Check this and the residual split
# against a separate finite polynomial multiplication in the index k.
checks = 0
for p in (2, 3, 5, 7, 11, 13):
    for k in range(31):
        partition = [0, 0, 0, 0]  # unlabelled, label 1, label 2, residual
        for a in range(k+1):
            for b in range(k//2+1):
                if a+2*b == k:
                    label = {(0, 0): 0, (1, 0): 1, (0, 1): 2}.get((a, b), 3)
                    partition[label] += p**b
        total = sum(p**b for b in range(k//2+1))
        expected = [int(k == 0), int(k == 1), p*int(k == 2)]
        assert partition == expected+[total-sum(expected)]
        checks += 1
print("exact weighted-product coefficients:", cap)
print("harmonic summatory error checks:", cap)
print("local labelled exponent checks:", checks)
