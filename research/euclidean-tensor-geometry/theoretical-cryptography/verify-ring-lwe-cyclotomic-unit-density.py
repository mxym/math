#!/usr/bin/env python3
"""Finite checks of the cyclotomic public-unit-density estimates.

Only synthetic finite rings and finite sieve identities are enumerated.
No Ring-LWE samples, inference, or scheme parameters occur.
"""
from functools import cache
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, lcm, log, prod


@cache
def primes_dividing(n):
    d = 2
    ans = []
    while d * d <= n:
        if n % d == 0:
            ans.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ans.append(n)
    return tuple(ans)


@cache
def phi(n):
    return prod(p - 1 for p in primes_dividing(n)) * (
        n // prod(primes_dividing(n)))


@cache
def mu(n):
    p = primes_dividing(n)
    return (-1) ** len(p) if prod(p) == n else 0


def order(p, n):
    if n == 1:
        return 1
    assert gcd(p, n) == 1
    z = p % n
    f = 1
    while z != 1:
        z = z * p % n
        f += 1
    return f


def local(m, p):
    while m % p == 0:
        m //= p
    f = order(p, m)
    assert phi(m) % f == 0
    return F(p ** f - 1, p ** f) ** (phi(m) // f)


def trim(x):
    while len(x) > 1 and x[-1] == 0:
        x.pop()
    return x


def monic_div(a, b):
    r = list(a)
    q = [0] * (len(a) - len(b) + 1)
    for s in range(len(q) - 1, -1, -1):
        t = r[s + len(b) - 1]
        q[s] = t
        for j, v in enumerate(b):
            r[s + j] -= t * v
    assert not any(r)
    return tuple(trim(q))


@cache
def cyclo(m):
    a = [-1] + [0] * (m - 1) + [1]
    for d in range(1, m):
        if m % d == 0:
            a = monic_div(a, cyclo(d))
    return tuple(a)


@cache
def signed_perm(n):
    return [(p, (-1) ** sum(p[i] > p[j]
                            for i in range(n) for j in range(i + 1, n)))
            for p in permutations(range(n))]


def det_of_multiplier(coeff, modpoly, q):
    n = len(coeff)
    cols = [list(coeff)]
    for _ in range(1, n):
        c = cols[-1]
        head = [0] + c[:-1]
        cols.append([(t - c[-1] * m) % q for t, m in zip(head, modpoly)])
    return sum(s * prod(cols[i][p[i]] for i in range(n))
               for p, s in signed_perm(n))


def check_ring_product():
    cases, points = 0, 0
    for m in (2, 3, 4, 5, 6, 8, 10, 12):
        f = cyclo(m)
        n = len(f) - 1
        assert n == phi(m)
        for q in (2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18):
            if q ** n > 8500:
                continue
            count = sum(gcd(det_of_multiplier(a, f, q), q) == 1
                        for a in product(range(q), repeat=n))
            assert F(count, q ** n) == prod(local(m, p) for p in primes_dividing(q))
            cases += 1
            points += q ** n
    return cases, points


def check_sharp_local_and_budget():
    count, side = 0, 0
    qlist = (2, 3, 5, 6, 10, 12, 30, 49, 105, 210, 385, 4725)
    for m in range(2, 151):
        for p in (2, 3, 5, 7, 11, 13, 19, 23, 31, 41, 53, 61, 67, 71):
            M = m
            while M % p == 0:
                M //= p
            minimum = F(p - 1, p) ** phi(p - 1)
            value = local(m, p)
            assert value >= minimum >= F(1, 2)
            assert (value == minimum) == (order(p, M) == 1 and phi(M) == phi(p - 1))
            assert local(p * (p - 1), p) == minimum
            count += 1
        for q in qlist:
            ps = primes_dividing(q)
            # Arithmetic identities above are exact; logarithmic sanity only.
            loss = -sum(log(float(local(m, p))) for p in ps)
            assert loss <= log(2) + 2 * log(prod(ps)) / log(m) + 1e-12
            if gcd(m, q) == 1:
                assert loss <= log(prod(ps)) / log(m + 1) + 1e-12
            assert -sum(log(float(local(m, p))) for p in ps if m % p == 0) <= 2
            side += 1
    return count, side


def check_sieve_weights():
    cases, rows = 0, 0
    for m in (1, 2, 3, 6, 9, 10, 12, 35, 105, 150, 231, 227, 12345):
        for z in (2, 3, 5, 10, 13, 19, 24, 30, 41):
            ds = [d for d in range(1, z + 1) if mu(d) and gcd(d, m) == 1]
            G = sum(F(1, phi(d)) for d in ds)
            ys = {d: F(mu(d), phi(d)) / G for d in ds}
            lam = {d: d * sum(mu(j // d) * ys[j] for j in ds if j % d == 0)
                   for d in ds}
            assert lam[1] == 1
            assert all(abs(v) <= 1 for v in lam.values())
            assert sum(lam[a] * lam[b] / lcm(a, b) for a in ds for b in ds) == 1 / G
            G1 = sum(F(abs(mu(d)), phi(d)) for d in range(1, z + 1))
            assert G * F(m, phi(m)) >= G1
            cases += 1
            cut = [p for p in range(2, z + 1) if primes_dividing(p) == (p,)
                   and phi(p) == p - 1 and gcd(p, m) == 1]
            for y in (3, 20, 80, 200, 375):
                sift, sq = 0, F(0)
                for k in range(1, y + 1):
                    v = 1 + m * k
                    is_sift = all(v % p for p in cut)
                    w = sum(lam[a] for a in ds if v % a == 0)
                    assert not is_sift or w == 1
                    sift += is_sift
                    sq += w * w
                assert sift <= sq <= y / G + sum(abs(v) for v in lam.values()) ** 2
                rows += 1
    return cases, rows


def check_index_exception():
    cases, counts = 0, 0
    for m in (2, 3, 4, 5, 6, 8, 11, 12, 15, 16, 27, 32, 59, 60, 80, 105):
        for y in (10, 19, 38, 50, 100):
            base = [p for p in range(2, 1 + m * y + 1)
                    if gcd(p, m) == 1 and primes_dividing(p) == (p,) and phi(p) == p - 1]
            idx = {}
            for p in base:
                n = p ** order(p, m)
                if n <= 1 + m * y:
                    assert (n - 1) % m == 0
                    k = (n - 1) // m
                    assert k not in idx
                    idx[k] = p
            counts += len(idx)
            for z in (3, 5, 8, 10):
                ds = [d for d in range(1, z + 1) if mu(d) and gcd(d, m) == 1]
                G = sum(F(1, phi(d)) for d in ds)
                assert len(idx) <= y / G + z * z + z
                assert sum(p <= z for p in idx.values()) <= z
                cases += 1
    return cases, counts


def check_scalar_convolution():
    def h(d):
        value = F(1)
        for p in primes_dividing(d):
            exp = 0
            while d % p == 0:
                d //= p
                exp += 1
            if exp >= 3:
                return F(0)
            value *= F((-1) ** (exp - 1), p * (p - 1))
        return value
    for v in range(1, 601):
        assert sum(F(d, v) * h(d) for d in range(1, v + 1) if v % d == 0) == F(abs(mu(v)), phi(v))
    return 600


if __name__ == "__main__":
    print("PASS: ring, local, sieve, index, convolution =",
          check_ring_product(), check_sharp_local_and_budget(),
          check_sieve_weights(), check_index_exception(), check_scalar_convolution())
