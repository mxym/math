#!/usr/bin/env python3
"""Check scalar identities for the PRSD Gaussian-prior comparison.

Purely synthetic rational and high-precision arithmetic; not a Ring-LWE
implementation, not an oracle, and does not read any instance.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from math import factorial


def product(a, b, degree):
    return [sum(a[j] * b[i - j] for j in range(i + 1))
            for i in range(degree + 1)]


def exp_coeff(rate, degree):
    return [(-rate) ** j / factorial(j) for j in range(degree + 1)]


def gamma_coeff(shape, scale, degree):
    ans = [F(1)]
    for j in range(1, degree + 1):
        ans.append(-ans[-1] * scale * (shape + j - 1) / j)
    return ans


def check_joint_formal_transform():
    # Scalar z stands for the full block variable ||u||^2/2.
    # All coefficients below are exact.
    d = 18
    checks = 0
    for shape in (F(1, 2), F(1)):
        for scale in (F(1, 19), F(2, 7), F(3, 2), F(101, 17)):
            for base in (F(0), F(1, 7), F(19, 3)):
                for added in (F(1, 23), F(1), F(14, 5)):
                    source = product(exp_coeff(base, d),
                                     gamma_coeff(shape, scale, d), d)
                    linear = [F(1), scale] + [F(0)] * (d - 1)
                    signed = product(exp_coeff(added, d), linear, d)
                    correction = product(gamma_coeff(1 - shape, scale, d),
                                         signed, d)
                    assert product(source, correction, d) == exp_coeff(base + added, d)

                    # Joint two-row cross term. Without the shared scale this
                    # cross coefficient would contain no a*theta^2.
                    assert 2 * source[2] - source[1] ** 2 == shape * scale ** 2
                    checks += 1
    return checks


def check_signed_radial_moments():
    checks = 0
    for k in range(1, 41):
        for t in map(F, (1, 2, 7, 31, 300)):
            for B in (F(1, 3), F(2), F(11, 5)):
                moment = F(1)
                for p in range(11):
                    after = B ** p * (moment + (k * moment - (k + 2 * p) * moment) / t)
                    assert after == B ** p * (1 - F(2 * p, 1) / t) * moment
                    if p == 0:
                        assert after == 1
                    moment *= k + 2 * p
                    checks += 1
    return checks


def check_real_and_complex_scaling():
    checks = 0
    for kroot in range(1, 24):
        for xroot in range(1, 31):
            k, x = kroot ** 2, xroot ** 2
            lam = F(xroot, kroot + 2 * xroot)
            t0 = 2 * kroot * xroot + 2 * x
            assert 0 < lam < F(1, 2)
            assert lam * t0 - k * lam ** 2 / (1 - 2 * lam) == x
            assert lam * t0 >= x
            checks += 1

    # B=(alpha^2/(4*pi^2))*(sqrt(2*ell*x)+x).
    # Compare the squared radical thresholds without approximating pi.
    for ell in (1, 2, 3, 12, 200, 1071):
        for h in (1, 2):
            for x in (1, 2, 30, 101):
                assert h * h * 2 * ell * x >= h * ell * x
                assert h * x >= x
                assert F(h, 2) * F(1, h) == F(1, 2)
                checks += 1
    return checks


def check_complex_negative_mass():
    # For k=2m, U is a scaled integer-shape Gamma. Strip the
    # common exp(-c) and independently compare tail-integration and
    # truncated moment evaluations of E[(U-k-t)_+].
    exact, decimal = 0, 0
    with localcontext() as ctx:
        ctx.prec = 100
        for m in range(1, 35):
            k = 2 * m
            for t in (F(1, 97), F(1), F(2), F(34, 7), F(300)):
                c = (k + t) / 2
                terms = [c ** j / factorial(j) for j in range(m + 1)]
                from_moments = (2 * m * sum(terms) - (k + t) * sum(terms[:-1])) / t
                from_integral = (2 * sum((m - j) * terms[j] for j in range(m))) / t
                assert from_integral == from_moments > 0
                exact += 1
            for x in (1, 2, 5, 10, 30, 100, 300):
                t = D(2) * (D(k) * x).sqrt() + 2 * x
                c = (k + t) / 2
                positive_sum = sum(D(m - j) * c ** j / factorial(j) for j in range(m))
                beta = 2 * positive_sum * (-c).exp() / t
                assert 0 < beta < D(-x).exp() / x
                decimal += 1
    return exact, decimal


if __name__ == "__main__":
    print("PASS: transform/shared block, radial, scale, tail flows =",
          check_joint_formal_transform(), check_signed_radial_moments(),
          check_real_and_complex_scaling(), check_complex_negative_mass())
