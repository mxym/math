#!/usr/bin/env python3
"""Finite checks for cyclotomic orbit, phase, chirp, and split-lattice claims.

This is a verifier for finite identities and a seeded toy frequency check;
it does not implement an LWE attack or an SOS solver.
"""

from itertools import product
from math import cos, gcd, log2, pi, sqrt
from random import Random
import cmath


def mul(a, b, q):
    n = len(a)
    out = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            k = i + j
            out[k % n] += (-1 if k >= n else 1) * x * y
    return tuple(z % q for z in out)


def rot_x(a, q):
    return ((-a[-1]) % q,) + tuple(a[:-1])


def centered(x, q):
    return x if x <= q // 2 else x - q


def check_orbit_holevo():
    print("ORBIT COSET AND HOLEVO")
    n, q, K = 4, 17, 8
    zero = (0,) * n
    for w in product(range(q), repeat=n):
        seen = set()
        z = w
        for _ in range(K):
            seen.add(z)
            z = rot_x(z, q)
        assert z == w
        assert len(seen) == (1 if w == zero else K)
    group_size = q**n
    chi_two = 1 - 1 / group_size
    chi_orbit = chi_two * log2(K)
    assert chi_orbit > chi_two
    print(f"N={n}, q={q}: chi_2={chi_two:.8f} bit, "
          f"chi_orbit={chi_orbit:.8f} bit, necessary two-branch copies >= {log2(K):.0f}")


def check_split_lattice_bound():
    print("SPLIT RING q-ARY MINIMUM")
    n, q, m, d, B = 2, 17, 3, 1, 1
    # q=17 splits X^2+1.  The theorem's union bound is valid independent
    # of the sampling experiment below.
    h = (q**d - 1) * ((2 * B + 1) / q) ** m
    union_bound = min(1.0, (1 + h) ** n - 1)
    rng = Random(20261130)
    x_all = list(product(range(q), repeat=n))[1:]
    trials = 3000
    short = 0
    for _ in range(trials):
        A = [tuple(rng.randrange(q) for _ in range(n)) for _ in range(m)]
        found = False
        for x in x_all:
            ys = [mul(a, x, q) for a in A]
            if any(any(z != 0 for z in y) for y in ys) and all(
                abs(centered(z, q)) <= B for y in ys for z in y
            ):
                found = True
                break
        short += found
    observed = short / trials
    # Fixed-seed empirical check only; the theorem is the algebraic union bound.
    assert observed < union_bound
    print(f"N={n}, q={q}, m={m}, rank={d}, B={B}: "
          f"frequency={observed:.5f}, proved bound={union_bound:.5f}")


def check_phase_resolution():
    print("FINITE PHASE RESOLUTION")
    q, B = 1009, 8
    cs = range(-B, B + 1)
    overlap = abs(sum(cmath.exp(-2j * pi * c / q) for c in cs) / (2 * B + 1))
    lower = cos(2 * pi * B / q)
    assert overlap >= lower
    success_one = (1 + sqrt(1 - overlap**2)) / 2
    # For t identical copies, replace overlap by overlap**t.
    copies_for_3_4 = int((log2(3 / 4) / (2 * log2(lower))) + 0.999999)
    print(f"q={q}, B={B}: adjacent-state overlap={overlap:.8f}, "
          f"one-copy Helstrom success={success_one:.5f}, "
          f"necessary copies for success 3/4 >= {copies_for_3_4}")
    # Full support is a counterexample to a universal Euclidean RMS floor.
    full = range(-(q - 1) // 2, (q - 1) // 2 + 1)
    full_overlap = abs(sum(cmath.exp(-2j * pi * c / q) for c in full) / q)
    assert full_overlap < 1e-12


def check_quadratic_chirps():
    print("QUADRATIC GAUSS SUMS")
    for D in (8, 16):
        for a in (0, 1, 2, 3, 4):
            g = gcd(a, D)
            a0, D0 = a // g, D // g
            support = (g // 2) if ((a0 * D0) % 2) else 0
            for y in range(D):
                S = sum(cmath.exp(1j * pi * (a * k * k + 2 * k * y) / D)
                        for k in range(D))
                expected = sqrt(D * g) if y % g == support else 0
                assert abs(abs(S) - expected) < 1e-8
            if a in (1, 2):
                print(f"D={D}, a={a}: gcd={g}, support y mod {g}={support}, "
                      f"nonzero |S|/D={sqrt(g / D):.5f}")


def check_real_quotient_triviality():
    print("LITERAL SOS QUOTIENT RELAXATION")
    rng = Random(17)
    n, q, sigma, m = 4, 17, 1.5, 2
    s = tuple(rng.randrange(q) for _ in range(n))
    wrong = tuple((z + 1) % q for z in s)
    nonintegral = 0
    for _ in range(m):
        a = tuple(rng.randrange(q) for _ in range(n))
        e = tuple(round(rng.gauss(0, sigma)) for _ in range(n))
        ans = mul(a, s, q)
        b = tuple((ans[i] + e[i]) % q for i in range(n))
        wrong_ans = mul(a, wrong, q)
        k_real = tuple((centered(b[i], q) - centered(wrong_ans[i], q)) / q
                       for i in range(n))
        assert all(abs(centered(b[i], q) - centered(wrong_ans[i], q)
                       - q * k_real[i]) < 1e-12 for i in range(n))
        nonintegral += sum(abs(z - round(z)) > 1e-12 for z in k_real)
    assert nonintegral > 0
    print(f"N={n}, q={q}, m={m}: wrong secret has e=0 with real k; "
          f"{nonintegral}/{m*n} quotient coordinates are nonintegral")


if __name__ == "__main__":
    check_orbit_holevo()
    check_split_lattice_bound()
    check_phase_resolution()
    check_quadratic_chirps()
    check_real_quotient_triviality()

