#!/usr/bin/env python3
"""Finite audits for FactorCentralBinomialGoldenObstruction.md.

The infinitude statement uses the Baker--Harman--Pintz theorem and is not a
finite computation.  This script verifies every elementary local identity
used around that external asymptotic input.
"""

from math import isqrt


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def carry_count_double(x: int, base: int) -> int:
    """Carries when adding x+x in the given base."""
    carries = 0
    incoming = 0
    while x or incoming:
        x, digit = divmod(x, base)
        total = 2 * digit + incoming
        incoming = total // base
        carries += incoming
    return carries


def vp_factorial(n: int, p: int) -> int:
    out = 0
    while n:
        n //= p
        out += n
    return out


def vp_central(n: int, p: int) -> int:
    return vp_factorial(2 * n, p) - 2 * vp_factorial(n, p)


def local_bit(a: int, p: int, q: int) -> bool:
    return carry_count_double(a * q, p) > 0


def two_digit_bit(a: int, p: int, q: int) -> bool:
    # Exact integer version of {a q/p} > 1/2.
    return 2 * ((a * q) % p) > p


def audit_kummer_and_two_digits() -> int:
    checks = 0
    primes = [n for n in range(3, 200) if is_prime(n)]
    for p in primes:
        for q in primes:
            if not (p < q < 2 * p):
                continue
            for a in range(1, min(12, (p - 3) // 4) + 1):
                n = a * p * q
                carries = carry_count_double(a * q, p)
                assert carries == vp_central(n, p)
                assert (carries > 0) == two_digit_bit(a, p, q)
                # Repeat with p and q interchanged.
                carries_q = carry_count_double(a * p, q)
                assert carries_q == vp_central(n, q)
                assert (carries_q > 0) == two_digit_bit(a, q, p)
                checks += 4
    return checks


def audit_golden_banks() -> tuple[int, list[tuple[int, int, int]]]:
    # Finite illustrations only; the theorem's infinite family is supplied
    # by the cited short-interval prime theorem.
    examples = [(1049, 1697, 50), (1279, 2069, 50), (1321, 2137, 50)]
    checks = 0
    for p, q, A in examples:
        assert is_prime(p) and is_prime(q) and p < q < 2 * p
        assert p > 4 * A + 2
        for a in range(1, A + 1):
            cp = carry_count_double(a * q, p)
            cq = carry_count_double(a * p, q)
            assert cp in (0, 1) and cq in (0, 1)
            assert cp == cq
            assert (vp_central(a * p * q, p) > 0) == (cp > 0)
            assert (vp_central(a * p * q, q) > 0) == (cq > 0)
            checks += 5
    return checks, examples


def audit_half_integer_margin() -> int:
    # Exact rational lower bound derived from phi's minimal polynomial.
    # For y=m/(2a) in [1,2],
    # |y^2-y-1| >= 1/(4a^2).  The numerator below is the integer witness.
    checks = 0
    for a in range(1, 1000):
        # Only m near 2a*phi can minimize the distance.  The broad range
        # [2a,4a] covers y in [1,2].
        for m in range(2 * a, 4 * a + 1):
            numerator = m * m - 2 * a * m - 4 * a * a
            assert numerator != 0
            assert abs(numerator) >= 1
            checks += 1
    return checks


def main() -> None:
    k = audit_kummer_and_two_digits()
    g, examples = audit_golden_banks()
    h = audit_half_integer_margin()
    print(f"Kummer/two-digit identities: {k:,} checks")
    print(f"Golden-ratio finite banks: {g:,} checks across {examples}")
    print(f"Half-integer Diophantine numerators: {h:,} checks")
    print("All finite audits passed.")


if __name__ == "__main__":
    main()

