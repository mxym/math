#!/usr/bin/env python3
"""Finite algebra check of short filters for split cyclotomic subfactors.

Requires sympy.  LLL is used only to exhibit finite examples; the note's
near-entropy asymptotic statement uses exact SVP in logarithmic dimension.
"""

from random import Random

from sympy import Matrix, eye
from sympy.matrices.normalforms import hermite_normal_form


def root_of_order_2n(q, n):
    assert (q - 1) % (2 * n) == 0
    for base in range(2, q):
        rho = pow(base, (q - 1) // (2 * n), q)
        if pow(rho, n, q) == q - 1:
            return rho
    raise AssertionError("no primitive 2N-th root found")


def short_filter(q, n, h):
    assert n % h == 0 and h > 1
    r = n // h
    rho = root_of_order_2n(q, n)
    eta = pow(rho, r, q)
    direction = Matrix([pow(eta, k, q) for k in range(h)])
    basis = hermite_normal_form(Matrix.hstack(q * eye(h), direction)).T
    assert abs(int(basis.det())) == q ** (h - 1)
    g = [int(v) for v in basis.lll().row(0)]
    c = g[0] % q
    assert c != 0, "LLL returned a trivial q-multiple: choose a larger q"
    assert all(g[k] % q == c * pow(eta, k, q) % q for k in range(h))
    support = 0
    for j in range(n):
        x = pow(rho, 2 * j + 1, q)
        value = sum(g[k] * pow(x, k * r, q) for k in range(h)) % q
        assert (value != 0) == (pow(x, r, q) == pow(eta, q - 2, q))
        support += value != 0
    assert support == r
    return rho, eta, g, c


def project(v, eta, h, q):
    n = len(v)
    r = n // h
    return [sum(pow(eta, k, q) * v[j + k * r] for k in range(h)) % q
            for j in range(r)]


def filter_coeffs(v, g, q):
    n, h = len(v), len(g)
    r = n // h
    return [sum(g[k] * v[j + k * r] for k in range(h)) % q
            for j in range(r)]


def product(a, b, q, twist):
    r = len(a)
    out = [0] * r
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            pos = i + j
            out[pos % r] += (1 if pos < r else twist) * ai * bj
    return [x % q for x in out]


def check_case(n, q, h):
    _, eta, g, c = short_filter(q, n, h)
    r = n // h
    rng = Random(20261130 + n + h)
    for _ in range(40):
        a = [rng.randrange(q) for _ in range(n)]
        s = [rng.randrange(q) for _ in range(n)]
        e = [rng.randrange(-3, 4) for _ in range(n)]
        b = [(x + y) % q for x, y in zip(product(a, s, q, q - 1), e)]
        a_out = project(a, eta, h, q)
        s_out = [c * x % q for x in project(s, eta, h, q)]
        b_out = filter_coeffs(b, g, q)
        e_out = filter_coeffs(e, g, q)
        expect = [(x + y) % q for x, y in zip(
            product(a_out, s_out, q, eta), e_out)]
        assert b_out == expect
    # Each output error coordinate uses a disjoint set of input coordinates.
    for k in range(n):
        unit = [0] * n
        unit[k] = 1
        assert all(x == 0 for j, x in enumerate(filter_coeffs(unit, g, q))
                   if j != k % r)
    return {"N": n, "q": q, "h": h, "rank_out": r,
            "g": g, "norm_sq": sum(x * x for x in g),
            "norm_lt_q": sum(x * x for x in g) < q * q,
            "crt_support": r, "identity_trials": 40}


def main():
    for n, q, h in [(4, 17, 2), (8, 97, 4), (16, 97, 4),
                    (64, 257, 4), (128, 12289, 8)]:
        print(check_case(n, q, h))


if __name__ == "__main__":
    main()
