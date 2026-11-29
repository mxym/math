#!/usr/bin/env python3
"""Finite exact checks for cyclotomic-dual-midpoint.md; not a proof of the theorems."""
from fractions import Fraction
from math import gcd, lcm


def prime_powers(n):
    d = 2
    while d * d <= n:
        a = 0
        while n % d == 0:
            n //= d
            a += 1
        if a:
            yield d, a
        d += 1
    if n > 1:
        yield n, 1


def determinant(rows):
    a = [list(map(Fraction, row)) for row in rows]
    value = Fraction(1)
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return Fraction(0)
        if i != j:
            a[i], a[j] = a[j], a[i]
            value = -value
        pivot = a[i][i]
        value *= pivot
        for j in range(i+1, len(a)):
            ratio = a[j][i] / pivot
            for k in range(i+1, len(a)):
                a[j][k] -= ratio * a[i][k]
    return value


def fixed_group_order(m):
    # Columns g(e_j-e_0)-(e_j-e_0), read in the basis e_i-e_0 (i >= 1).
    return abs(determinant([
        [int(i == (j+1) % m) - int(i == 1) - int(i == j)
         for j in range(1, m)]
        for i in range(1, m)
    ]))


def main():
    conductor_count = 0
    for conductor in range(1, 361):
        factors = list(prime_powers(conductor))
        expected = lcm(*((p-1)//2 for p, a in factors if p != 2))
        ed = [(p**(a-1)*(p-1), a*p**(a-1)*(p-1)-p**(a-1), p)
              for p, a in factors]
        assert lcm(*(e//gcd(e,2*d) for e, d, p in ed)) == expected
        for k in range(1, expected+2):
            assert all(2*k*d % e == 0 for e, d, p in ed) == (k % expected == 0)
        for e, d, p in ed:
            valuation = Fraction(expected*d, e)
            if valuation.denominator == 2:
                assert p != 2 and e % 2 == 0
                assert (valuation.numerator//2)*e + e//2 == expected*d
            else:
                assert valuation.denominator == 1
                assert valuation.numerator*e == expected*d
        conductor_count += 1

    for m in range(1, 41):
        assert fixed_group_order(m) == m

    midpoint_count = 0
    for p in range(3, 32, 2):
        if list(prime_powers(p)) != [(p, 1)]:
            continue
        for a in range(1, 5):
            d = p**(a-1)*(p-1)
            m = d//2
            delta = a*d-p**(a-1)
            assert delta % 2 == 1 and d//gcd(d, 2) == m
            assert m//gcd(m, delta) == (p-1)//2
            hits = sum((2*j-delta) % m == 0 for j in range(m))
            assert hits == int(p % 4 == 3)
            midpoint_count += 1

    # zeta_5: 4*pi^2 > 36 > 3*sqrt(125).
    assert 36**2 > 9*125
    print(f"PASS: {conductor_count} conductor orders; 40 cyclic determinants; "
          f"{midpoint_count} prime-power symmetry counts; zeta_5 endpoint inequality")


if __name__ == "__main__":
    main()
