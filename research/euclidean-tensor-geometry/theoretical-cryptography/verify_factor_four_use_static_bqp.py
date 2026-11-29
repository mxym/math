#!/usr/bin/env python3
"""Exact independent subcalculations for FactorFourUseStaticBQP.md."""
from itertools import product
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Run without Python -O.")


def phase_and_instrument():
    phases = [1, 1j, -1, -1j]
    for a, b, t in product((0, 1), repeat=3):
        exp = t - (t ^ a) - (t ^ b) + (t ^ a ^ b)
        assert exp == -2 * a * b * (-1) ** t

    def amplitudes_twice(z, a, b):
        # Initial |+> and final H, with both factors sqrt(1/2)
        # removed. z denotes exp(2 i theta), equivalently a four-grid value.
        p, q = z ** ((-a * b) % 4), z ** (a * b)
        return (p + q, p - q)

    n = 0
    for a, b, c, d, s, t in product((0, 1), repeat=6):
        raw = sum(amplitudes_twice(z, a, b)[s] *
                  amplitudes_twice(z, c, d)[t].conjugate() for z in phases)
        # Divide by 4 (two amplitudes) and by 4 (grid average).
        intended = (0 if a * b != c * d else
                    8 * (s == t) if a * b else 16 * (s == t == 0))
        assert raw == intended
        n += 1
    print("instrument:", n, "basis entries")


def combiner_table():
    def B(x, y, coin):
        return x & y & coin

    for x, y, z in product((0, 1), repeat=3):
        observed = [x ^ B(x ^ y, x ^ z, c) for c in (0, 1)]
        majority = int(x + y + z >= 2)
        assert observed == ([x, majority] if x != majority else [x, x])
    assert sum(x ^ y ^ B(x, y, c) for x, y, c in product((0, 1), repeat=3)) == 5

    def F_update(p):
        out = F(0)
        for x, y, z, c in product((0, 1), repeat=4):
            odds = (p ** (x + y + z)) * ((1 - p) ** (3 - x - y - z)) / 2
            out += odds * (x ^ B(x ^ y, x ^ z, c))
        return out

    for q in range(65):
        p = F(q, 64)
        out = F_update(p)
        assert out == p + p * (1 - p) * (2 * p - 1) / 2
        assert out + F_update(1 - p) == 1
        if p >= F(5, 8):
            assert 1 - out <= F(59, 64) * (1 - p)
    print("logic: 8 truth assignments and 65 exact bias checks")


def pa(v, w):
    return (v & w).bit_count() & 1


def element(k, x):
    return [int(j == x) for j in range(1 << k)]


def gate(g, old):
    name, a, b = g
    out = [0] * len(old)
    for word, amp in enumerate(old):
        bit = (word >> a) & 1
        if name == "H":        # sqrt(2) times the gate
            out[word & ~(1 << a)] += amp
            out[word | (1 << a)] += amp * (1 - 2 * bit)
        elif name == "S":
            out[word] += amp * (1j) ** bit
        elif name == "Sd":
            out[word] += amp * (-1j) ** bit
        elif name == "CX":
            out[word ^ (bit << b)] += amp
        elif name == "CZ":
            out[word] += amp * (1 - 2 * (bit & ((word >> b) & 1)))
        elif name == "SWAP":
            case = bit ^ ((word >> b) & 1)
            out[word ^ (case << a) ^ (case << b)] += amp
        else:
            raise AssertionError(g)
    return out


def transform(gates, v):
    for g in gates:
        v = gate(g, v)
    return v


def conjugate_list(gates):
    return [(("Sd" if g == "S" else "S" if g == "Sd" else g), a, b)
            for g, a, b in reversed(gates)]


def bell():
    cases = [
        (1, []),
        (1, [("H", 0, 0)]),
        (1, [("S", 0, 0)]),
        (1, [("S", 0, 0), ("H", 0, 0), ("Sd", 0, 0), ("H", 0, 0)]),
        (2, [("CX", 0, 1)]),
        (2, [("CZ", 0, 1)]),
        (2, [("SWAP", 0, 1)]),
        (2, [("H", 0, 0), ("S", 1, 1), ("CX", 1, 0), ("H", 1, 1)]),
    ]
    tests = 0
    for k, gs in cases:
        d = 1 << k
        gd = conjugate_list(gs)
        hscale = 1 << sum(1 for g, _, _ in gs if g == "H")
        direct = [transform(gs, element(k, x)) for x in range(d)]
        for u, v in product(range(d), repeat=2):
            # Build the rotated Bell ket in full D x A coordinates.
            # Keep integer numerators; common (d hscale)^(-1/2) is omitted.
            cols = [[0] * d for _ in range(d)]
            for x in range(d):
                col = transform(gd, element(k, x))
                for z in range(d):
                    cols[x ^ u][z] += col[z] * (1 - 2 * pa(v, x))
            assert sum((x.real ** 2 + x.imag ** 2) for col in cols for x in col) == d * hscale

            # Conjugate basis back to standard and test eigenvalues of
            # the entire commuting Bell subgroup.
            standard = [transform(gs, col) for col in cols]
            for j in range(k):
                z_expected = 1 - 2 * (u >> j & 1)
                x_expected = 1 - 2 * (v >> j & 1)
                for a, i in product(range(d), repeat=2):
                    assert standard[a][i] * (1 - 2 * (((a ^ i) >> j) & 1)) == z_expected * standard[a][i]
                    assert standard[a ^ (1 << j)][i ^ (1 << j)] == x_expected * standard[a][i]

            for a in range(d):
                # Contract the original data basis input and EPR Alice half.
                # Bob has X^u Z^v C|a>; apply its ordinary Pauli inverse.
                out = [cols[b][a].conjugate() for b in range(d)]
                corrected = [out[i ^ u] * (1 - 2 * pa(i, v)) for i in range(d)]
                assert corrected == direct[a], (k, gs, u, v, a)
                tests += 1
    print("rotated Bell:", tests, "basis/outcome branches")


def distill():
    # Use the CSS amplitudes themselves, not the published recurrence
    # for the Steane logical density matrix.
    masks = [0b0001111, 0b0110011, 0b1010101]
    S = [0]
    for x in masks:
        S += [x ^ s for s in S]
    assert len(set(S)) == 8
    logical = [S, [s ^ 127 for s in S]]
    for i in range(15):
        t = F(i, 20)
        rho = (((1 + t) / 2, t / 2), (t / 2, (1 - t) / 2))
        def coeff(x, y):
            v = F(1, 8)
            for j in range(7):
                v *= rho[x >> j & 1][y >> j & 1]
            return v
        M = [[sum(coeff(x, y) for x in a for y in b) for b in logical] for a in logical]
        s = M[0][0] + M[1][1]
        assert s == (1 + 14 * t ** 4) / 64
        assert M[0][1] == M[1][0]
        assert (M[0][0] - M[1][1]) / s == M[0][1] * 2 / s == t ** 3 * (7 + 8 * t ** 4) / (1 + 14 * t ** 4)
    # Right-end derivative: G(t)-t = t P(t^2)/(1+14 t^4).
    y = F(1, 2)
    assert 1 + 2 * y * (24 * y * y - 28 * y + 7) / (1 + 14 * y * y) == F(7, 9)
    print("Steane:", 15, "exact CSS density computations")


if __name__ == "__main__":
    phase_and_instrument()
    combiner_table()
    bell()
    distill()
    print("PASS")
