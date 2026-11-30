#!/usr/bin/env python3
"""Fixed synthetic checks of the clipped-shell spectrum and input normalization."""
from functools import lru_cache
from itertools import product
from math import gcd, isqrt
from fractions import Fraction
from random import Random


def bits(x):
    while x:
        y = x & -x
        yield y.bit_length() - 1
        x ^= y


def mul(x, y):
    if x.bit_count() > y.bit_count():
        x, y = y, x
    z = 0
    for i in bits(x):
        z ^= y << i
    return z


def div(x, y):
    q = 0
    dy = y.bit_length()
    while x.bit_length() >= dy:
        j = x.bit_length() - dy
        q ^= 1 << j
        x ^= y << j
    return q, x


def quo(x, y):
    q, r = div(x, y)
    assert r == 0
    return q


def pgcd(x, y):
    while y:
        x, y = y, div(x, y)[1]
    return x


def divisors(n):
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return small + [n // d for d in small if n // d != d]


def rad(n):
    answer = 1
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            answer *= p
            while n % p == 0:
                n //= p
    return answer * n


@lru_cache(None)
def cyclo(n):
    f = 1 | (1 << n)
    for d in sorted(divisors(n)):
        if d != n:
            f = quo(f, cyclo(d))
    return f


def reduced_x(x):
    numerator = sum(1 << ((x - 1)//2 + x*j)
                    for j in range(x) if gcd(x, 2*j+1) == 1)
    denominator = (1 << (x*x)) | 1
    common = pgcd(numerator, denominator)
    actual = quo(denominator, common)
    assert actual == cyclo(x*rad(x))
    return quo(numerator, common), actual


def check_rational():
    cases, total_degrees = 0, 0
    for x in range(3, 198, 2):
        p, q = reduced_x(x)
        assert pgcd(p, q) == 1
        total_degrees += q.bit_length() - 1
        cases += 1
    r = Random(940263)
    for S in [tuple(range(3, R+1, 2)) for R in range(3, 32, 2)] + [
        tuple(x for x in range(3, 40, 2) if r.getrandbits(1)) for _ in range(60)
    ]:
        P, Q = 0, 1
        for x in S:
            p, q = reduced_x(x)
            P, Q = mul(P, q) ^ mul(p, Q), mul(Q, q)
        assert pgcd(P, Q) == 1
        # Agreement with ordinary coefficients by multiplying series by Q.
        size = 1 + (Q.bit_length() - 1) + 120
        seq = sum(a(m, S) << m for m in range(size))
        assert mul(seq, Q) & ((1 << size) - 1) == P
        cases += 1
    return cases, total_degrees


def a(m, S):
    n = 2*m + 1
    return sum(n % x == 0 and gcd(x, n//x) == 1 for x in S) & 1


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length()
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return len(pivots)


def check_rank():
    trials = []
    for R in (3, 5, 7, 9, 11, 13):
        S = tuple(range(3, R+1, 2))
        D = 1
        for x in S:
            D = mul(D, cyclo(x*rad(x)))
        r = D.bit_length() - 1
        k = (r-1).bit_length()
        A = 1 << max(k, (R*R).bit_length())
        assert A+r-1 < 2*A and (1 << k) >= r
        matrix = [sum(a(((A+i) << k)+j, S) << j for j in range(r))
                  for i in range(r)]
        hann = [sum(a(A+i+j, S) << j for j in range(r)) for i in range(r)]
        assert rank(matrix) == r and rank(hann) == r
        Q = sum(1 << (r-j) for j in bits(D))
        samples = (0, 1, A, (A << k)+r-1, (1 << 91)+2026)
        dotmask = sum(a(m, S) << m for m in range(r))
        for m in samples:
            state = 1
            for b in bin(m)[2:]:
                state = div(mul(state, state) << (b == '1'), Q)[1]
            assert (state & dotmask).bit_count() % 2 == a(m, S)
        trials.append(r)
    return trials


def check_normalization():
    # Synthetic fixed-variable rational polynomials; no unknown factors.
    test_rng = Random(110925)
    samples = 0
    for _ in range(120):
        lo = tuple(test_rng.randrange(-6, 1) for _ in range(3))
        wd = tuple(test_rng.randrange(1, 6) for _ in range(3))
        a, b, c, d, e = (Fraction(test_rng.randrange(-11, 12), test_rng.randrange(1, 8))
                         for _ in range(5))
        # Shift and expand c*x*y + a*x*x + b*y*y + d*t + e exactly.
        x0, y0, t0 = lo
        coeffs = (a, b, c, 2*a*x0+c*y0, 2*b*y0+c*x0, d,
                  a*x0*x0+b*y0*y0+c*x0*y0+d*t0+e)
        denom = 1
        for v in coeffs:
            denom *= v.denominator
        coeffs = tuple(int(v*denom) for v in coeffs)
        lower, upper = sorted((test_rng.randrange(-25, 4), test_rng.randrange(-3, 28)))
        for u, v, w in product(*(range(z+1) for z in wd)):
            x, y, t = x0+u, y0+v, t0+w
            exact = a*x*x+b*y*y+c*x*y+d*t+e
            values = (u*u, v*v, u*v, u, v, w, 1)
            lhs = sum(max(k, 0)*q for k, q in zip(coeffs, values))
            rhs = sum(max(-k, 0)*q for k, q in zip(coeffs, values))
            assert (lhs-rhs) == exact*denom
            assert (lower < exact <= upper) == (rhs+denom*lower < lhs <= rhs+denom*upper)
            samples += 1
    return samples


if __name__ == '__main__':
    print("PASS rational checks / sum of individual degrees =", *check_rational())
    print("PASS finite Hankel and binary cut ranks =", check_rank())
    print("PASS exact rational shift and signed-side controls =", check_normalization())
