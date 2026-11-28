#!/usr/bin/env python3
"""Exact finite residue checks for the illustrative valuation supports."""
from math import gcd

def vcap(n, p, k):
    v = 0
    while v < k and n % p == 0:
        v += 1
        n //= p
    return v

def brute(p, k):
    modulus = p**k
    power_values = [[vcap(x*x - a, p, k) for a in (2, 3)]
                    for x in range(modulus)]
    y_values = [[vcap(y-a, p, k) for a in (0, 1)]
                for y in range(modulus)]
    vl = set()
    for x1, x2 in power_values:
        for y1, y2 in y_values:
            k1, k2 = min(x1, y1), min(x2, y2)
            if max(k1, k2) < k:
                vl.add((2*k1, 3*k2))
    return vl

def predicted(p, k):
    v = {(0, 0)}
    for h in range(1, k):
        if p == 2:
            if h == 1:
                v.update({(2, 0), (0, 3)})
        elif p == 3:
            if h == 1:
                v.add((0, 3))
        else:
            if pow(2, (p-1)//2, p) == 1:
                v.add((2*h, 0))
            if pow(3, (p-1)//2, p) == 1:
                v.add((0, 3*h))
    return v

tests = [(2, 4), (3, 3), (5, 2), (7, 2), (11, 2),
         (13, 2), (17, 2), (19, 2), (23, 2)]
seen = 0
for p, k in tests:
    assert brute(p, k) == predicted(p, k), (p, k)
    seen += p**(2*k)
assert (2, 3) not in brute(23, 2)
assert {(2, 0), (0, 3)} <= brute(23, 2)
print(f"exact local panels={len(tests)}; residue pairs={seen}; split-prime mixed exponent excluded")

units = [a for a in range(24) if gcd(a, 24) == 1]
directions = [(a % 8 in (1, 7), a % 12 in (1, 11)) for a in units]
assert (sum(u for u, v in directions), sum(v for u, v in directions),
        sum(u or v for u, v in directions)) == (4, 4, 6)
for w1, w2, L, total in [(1, 1, 2, 4), (3, 2, 6, 8), (2, 1, 3, 4)]:
    assert min(2*w1, 3*w2) == L
    assert sum((u and 2*w1 == L)+(v and 3*w2 == L)
               for u, v in directions) == total
print("quadratic Frobenius patterns=8; tied distinct directions=8/8; merged direction=6/8")
