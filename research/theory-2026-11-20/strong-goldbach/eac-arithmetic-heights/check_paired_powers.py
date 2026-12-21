#!/usr/bin/env python3
"""Finite certificates for PairedPowers.md. The density limit uses a separate proof."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path

from finite import odd_primes, require

P = (3, 5, 7, 11, 13, 19, 23, 47)
V = tuple(2*p+1 for p in P)
SEEDS = (2203, 53, 599, 83, 5171, 163, 9767, 1061)
BASE = prod(P)


def exponents(n):
    out = []
    for p in P:
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        out.append(k)
    require(n == 1, "small support")
    return tuple(out)


def check_rows(W):
    require(W % 4 == 1, "even center")
    N = (W-1)//2
    R = tuple((W//v-1)//2 for v in V)
    C = P+R
    require(min(R) > max(P) and all(r % 2 for r in R), "labels")
    require(all(gcd(x, N) == 1 and 3*x < N for x in C), "units and sizes")
    require(all(gcd(x, y) == 1 for x, y in combinations(C, 2)), "pairwise gcd")
    for p, v, r in zip(P, V, R):
        require(W % (v*BASE) == 0, "all small labels")
        require(N-p == v*r and N-r == p*(W//v), "two rows")
    return R


def certificate(r, h, z, d):
    require(z**d == h*r+1 and z > h+1, "power and size")
    divisor = gcd(r, z-1)
    require(1 < divisor < r and r % divisor == 0, "proper divisor")


def positives():
    matches = 0
    for line in Path(__file__).with_name("four_mixed_27.txt").read_text().splitlines():
        if line.startswith("candidate "):
            data = dict(field.split("=") for field in line.split()[1:])
            for key in ("c", "d"):
                r = int(data[key])
                certificate(r, 56, isqrt(56*r+1), 2)
                matches += 1
    require(matches == 36, "square controls")
    z = 3*BASE**2
    for i, v in enumerate(V):
        W = v*z**3
        labels = check_rows(W)
        certificate(labels[i], 2, z, 3)
        hits = [j for j, u in enumerate(V) if gcd(*exponents(W//u)) > 1]
        require(hits == [i], "single power hit")
    print(f"{matches} square and {len(V)} isolated cubic hits PASS")


def progression():
    W = 25*BASE**58
    R = check_rows(W)
    primes = set(odd_primes(max(SEEDS)))
    extra = sorted(q for q in primes if q <= 47 and q not in P)
    require(extra == [17, 29, 31, 37, 41, 43], "trial list")
    require(set(SEEDS) <= primes, "prime divisors")
    for r, u in zip(R, SEEDS):
        require(1 < u < r and r % u == 0, "seed divisibility")
        require(all(r % q for q in primes if q <= 47), "trial exclusions")
    a = [exponents(v) for v in V]
    for v in V:
        n = exponents(W//v)
        require(gcd(*(abs(i-j) for i, j in combinations(n, 2))) == 1, "seed offsets")
    for x, y in combinations(a, 2):
        require(gcd(*(abs(i-j) for i, j in zip(x, y))) == 1, "collision modulus")
    M = 2
    for q in extra+list(SEEDS):
        M *= (q-1)//gcd(M, q-1)
    require(M == 27305321359254578640, "period")
    for q in extra+list(SEEDS):
        require(all(pow(p, M, q) == 1 for p in P), "independent periods")
    least = min(q for q in primes if M % q)
    bound = 8*(F(1, least**8)+F(1, 7*least**7))
    require(least == 17 and bound == F(192, 48830302087) < F(4, 10**9), "tail")
    print(f"eight divisors, seed offsets, independent period {M}, tail <= {bound} PASS")


if __name__ == "__main__":
    positives()
    progression()
