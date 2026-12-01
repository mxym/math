#!/usr/bin/env python3
"""Exact checks for FactorSoftMarkerMagicCut.md, using Q(sqrt(2))."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt

ZERO = (F(0), F(0))
ONE = (F(1), F(0))
ROOT = (F(0), F(1))
INVROOT = (F(0), F(1, 2))


def q(x):
    return F(x), F(0)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[0], -a[1]


def mul(a, b):
    return a[0] * b[0] + 2 * a[1] * b[1], a[1] * b[0] + a[0] * b[1]


def power(a, n):
    out = ONE
    for _ in range(n):
        out = mul(out, a)
    return out


def sign(a):
    x, y = a
    if not x:
        return (y > 0) - (y < 0)
    if not y or x * y > 0:
        return (x > 0) - (x < 0)
    diff = x * x - 2 * y * y
    return ((diff > 0) - (diff < 0)) * ((x > 0) - (x < 0))


def absolute(a):
    return neg(a) if sign(a) < 0 else a


def total(values):
    a = ZERO
    for b in values:
        a = add(a, b)
    return a


def add_to(d, key, a):
    d[key] = add(d.get(key, ZERO), a)


def tensor(factors):
    for terms in product(*(tuple(f.items()) for f in factors)):
        c = ONE
        for _, a in terms:
            c = mul(c, a)
        yield ''.join(s for s, _ in terms), c


def norm(dictionary):
    return total(absolute(a) for a in dictionary.values())


# Local exact Pauli conjugation by TH in the ordinary physical frame.
TR = {
    "I": {"I": ONE},
    "X": {"Z": ONE},
    "Y": {"X": INVROOT, "Y": neg(INVROOT)},
    "Z": {"X": INVROOT, "Y": INVROOT},
}


def diagonal_ref(W):
    # Character masks as binary bitmasks; only I/Z affect the diagonal.
    out = {}
    for p, c in W.items():
        if all(t in "IZ" for t in p):
            add_to(out, sum(int(t == "Z") << i for i, t in enumerate(p)), c)
    return {s: a for s, a in out.items() if a != ZERO}


def physical_ref(Wrot):
    # Product-state response to each physical Pauli, independent of TR.
    out = {}
    for p, c in Wrot.items():
        if "Z" in p:
            continue
        m = sum(int(t != "I") << i for i, t in enumerate(p))
        add_to(out, m, mul(c, power(INVROOT, m.bit_count())))
    return {s: a for s, a in out.items() if a != ZERO}


def weighted(coeffs):
    return total(mul(power(ROOT, s.bit_count()), absolute(c)) for s, c in coeffs.items())


def rotated(W):
    out = {}
    for p, a in W.items():
        for s, b in tensor([TR[t] for t in p]):
            add_to(out, s, mul(a, b))
    return out


def test_character():
    for m in range(1, 6):
        pin = dict(tensor([{"I": q(F(1, 2)), "Z": q(F(1, 2))}] * m))
        diag = {p: mul(q(F(1, 2)), a) for p, a in pin.items()}
        nond = dict(diag)
        for j in range(m):
            # Noncommuting off-diagonal terms, with total operator budget <=1/4.
            p = "".join("X" if i == j else "Y" if i == (j + 1) % m else "I"
                        for i in range(m))
            add_to(nond, p, q(F((-1) ** j, 4 * m)))
        for W, expect_equal in ((diag, True), (nond, False), (pin, True)):
            regular = diagonal_ref(W)
            Q = rotated(W)
            assert physical_ref(Q) == regular
            weight = weighted(regular)
            assert sign(add(norm(Q), neg(weight))) >= 0
            if expect_equal:
                assert norm(Q) == weight
        assert weighted(diagonal_ref(pin)) == power((F(1, 2), F(1, 2)), m)
    print("weighted character contraction including noncommuting tests, widths 1 to 5")


def checkpoint_growth():
    w = 8
    a, s = F(98, 1649), F(560, 1649)
    pure0 = {"I": q(F(1, 2)), "Z": q(F(1, 2))}
    magic = {"I": q(F(1, 2)), "X": (F(0), F(1, 4)), "Y": (F(0), F(1, 4))}
    for r in range(w + 1):
        rho = dict(tensor([magic] * r + [pure0] * (w - r)))
        kappa_r = power((F(1, 2), F(1, 2)), r)
        assert norm(rho) == kappa_r
        op = {"XI" + "I" * w: ONE}
        for p, c in rho.items():
            add_to(op, "XI" + p, mul(q(-a), c))
            add_to(op, "ZZ" + p, mul(q(s), c))
        expected = add(q(1 - a * F(2, 1 << w)), mul(q(a + s), kappa_r))
        assert norm(op) == expected
        assert norm({p: c for p, c in op.items() if p.startswith("ZZ")}) == mul(q(s), kappa_r)
    print("complete primitive norm and marker block formulas, all 9 prefix cuts")


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def cheb(x, d):
    if not d:
        return F(1)
    a, b = F(1), x
    for _ in range(1, d):
        a, b = b, 2 * x * b - a
    return b


def test_filters():
    for m in (2, 8, 32, 50, 128):
        d = 2 * (isqrt(m) + 1)
        den = cheb(F(m + 1, m - 1), d)
        by_weight = [(cheb(F(m + 1 - 2 * k, m - 1), d) / den)**2
                     for k in range(m + 1)]
        assert by_weight[0] == 1
        assert 0 <= min(by_weight[1:]) <= max(by_weight[1:]) <= F(1, 16)
        # Fourier coefficients for an arbitrary mask of each given weight
        # from the independent signed intersection-count formula.
        fhat = [
            sum(f * sum((-1)**ell * binomial(j, ell) * binomial(m-j, k-ell)
                        for ell in range(j+1)) for k, f in enumerate(by_weight)) / (1 << m)
            for j in range(m + 1)
        ]
        assert sum(fhat[j] * comb(m, j) for j in range(m + 1)) == 1
        assert sum(fhat[j] * (binomial(m-1, j) - binomial(m-1, j-1))
                   for j in range(m + 1)) == by_weight[1]
        assert all(a == 0 for a in fhat[2*d + 1:])
        spec = total(mul(q(abs(fhat[j]) * comb(m, j)), power(ROOT, j)) for j in range(m + 1))
        assert sign(add(q(81**d), neg(spec))) >= 0
    print("Chebyshev isolation and weighted-norm budget at widths 2, 8, 32, 50, 128")


if __name__ == "__main__":
    test_character()
    checkpoint_growth()
    test_filters()
