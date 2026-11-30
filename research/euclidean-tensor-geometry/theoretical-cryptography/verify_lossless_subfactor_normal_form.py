#!/usr/bin/env python3
"""Exact finite checks for injective short-error filtering and search recovery.

Requires SymPy through verify_short_subfactor_filter.py.  The tiny Ring-LWE
instances verify the algebra; the asymptotic injectivity proof is in the note.
"""

from itertools import product as cartesian_product
from math import exp, pi, sqrt
from random import Random

from sympy import Poly, invert, isprime, symbols
from sympy.polys.polyerrors import NotInvertible

from verify_short_subfactor_filter import (
    filter_coeffs,
    product,
    project,
    short_filter,
)


def alphabet_table(g, q, bound):
    table = {}
    for digits in cartesian_product(range(-bound, bound + 1), repeat=len(g)):
        value = sum(x * z for x, z in zip(g, digits)) % q
        table.setdefault(value, digits)
    return table


def invert_polynomial(a, q):
    n = len(a)
    x = symbols("x")
    poly = Poly(sum(int(a[k]) * x**k for k in range(n)), x, modulus=q)
    modulus = Poly(x**n + 1, x, modulus=q)
    inverse = invert(poly, modulus)
    return [int(inverse.nth(k)) % q for k in range(n)]


def search_reconstruction_check(trials=40):
    n, q, h, bound = 4, 17, 2, 1
    r = n // h
    _, eta, g, _ = short_filter(q, n, h)
    table = alphabet_table(g, q, bound)
    assert len(table) == (2 * bound + 1) ** h
    assert 2 * bound * h**0.5 < q ** (1 / h)
    rng = Random(20261130)
    for _ in range(trials):
        while True:
            a0 = [rng.randrange(q) for _ in range(n)]
            try:
                a0_inv = invert_polynomial(a0, q)
                break
            except NotInvertible:
                pass
        assert product(a0, a0_inv, q, q - 1) == [1, 0, 0, 0]
        s = [rng.randrange(q) for _ in range(n)]
        e0 = [rng.randrange(-bound, bound + 1) for _ in range(n)]
        b0 = [(x + y) % q for x, y in zip(product(a0, s, q, q - 1), e0)]
        reduced_secret = filter_coeffs(e0, g, q)
        for _row in range(3):
            a = [rng.randrange(q) for _ in range(n)]
            e = [rng.randrange(-bound, bound + 1) for _ in range(n)]
            b = [(x + y) % q for x, y in zip(product(a, s, q, q - 1), e)]
            ratio = product(a, a0_inv, q, q - 1)
            a_normal = [(-x) % q for x in ratio]
            b_normal = [(x - y) % q for x, y in zip(
                b, product(ratio, b0, q, q - 1))]
            expect_normal = [(x + y) % q for x, y in zip(
                product(a_normal, e0, q, q - 1), e)]
            assert b_normal == expect_normal
            a_reduced = project(a_normal, eta, h, q)
            b_reduced = filter_coeffs(b_normal, g, q)
            e_reduced = filter_coeffs(e, g, q)
            ring_product = product(a_reduced, reduced_secret, q, eta)
            expect_reduced = [(x + y) % q for x, y in zip(
                ring_product, e_reduced)]
            assert b_reduced == expect_reduced
            scalar_row = [a_reduced[0]] + [
                eta * a_reduced[r - k] % q for k in range(1, r)]
            assert sum(x * y for x, y in zip(
                scalar_row, reduced_secret)) % q == ring_product[0]
            mask = [rng.randrange(q) for _ in range(r)]
            masked_secret = [(x + y) % q for x, y in zip(
                reduced_secret, mask)]
            masked_label = (b_reduced[0] + sum(x * y for x, y in zip(
                scalar_row, mask))) % q
            assert masked_label == (sum(x * y for x, y in zip(
                scalar_row, masked_secret)) + e_reduced[0]) % q
        recovered_e0 = [0] * n
        for j, value in enumerate(reduced_secret):
            for k, digit in enumerate(table[value]):
                recovered_e0[j + k * r] = digit
        assert recovered_e0 == e0
        recovered_s = product(a0_inv, [(x - y) % q for x, y in zip(
            b0, recovered_e0)], q, q - 1)
        assert recovered_s == s
    return {"N": n, "q": q, "h": h, "bound": bound,
            "alphabet_size": len(table), "reconstruction_trials": trials}


def smoothing_density_check():
    sigma, tau = 1.0, 0.5
    variance = sigma * sigma + tau * tau
    v_squared = sigma * sigma * tau * tau / variance
    normalizer = sum(exp(-k * k / (2 * sigma * sigma))
                     for k in range(-30, 31))
    relative_bound = (4 * exp(-2 * pi * pi * v_squared)
                      / (1 - exp(-2 * pi * pi * v_squared)))
    maximum = 0.0
    for j in range(2001):
        y = (-5 + j / 200) * sqrt(variance)
        mixture = sum(exp(-k * k / (2 * sigma * sigma))
                      * exp(-(y - k) ** 2 / (2 * tau * tau))
                      for k in range(-30, 31)) / (normalizer * tau)
        reference = exp(-y * y / (2 * variance)) / sqrt(variance)
        maximum = max(maximum, abs(mixture / reference - 1))
    assert maximum < relative_bound
    return {"sigma": sigma, "tau": tau,
            "max_relative_deviation": round(maximum, 6),
            "pointwise_bound": round(relative_bound, 6)}


def main():
    cases = [(4, 17, 2, 1), (64, 257, 4, 1),
             (128, 12289, 8, 1), (256, 2013265921, 8, 2)]
    for n, q, h, bound in cases:
        assert isprime(q) and (q - 1) % (2 * n) == 0
        _, _, g, _ = short_filter(q, n, h)
        table = alphabet_table(g, q, bound)
        expected = (2 * bound + 1) ** h
        criterion = 2 * bound * h**0.5 < q ** (1 / h)
        assert not criterion or len(table) == expected
        print({"N": n, "q": q, "h": h, "bound": bound,
               "tuple_count": expected, "image_count": len(table),
               "criterion": criterion})
    print(search_reconstruction_check())
    print(smoothing_density_check())


if __name__ == "__main__":
    main()
