#!/usr/bin/env python3
"""Finite rank screen for an implicit dense Ring-LWE Fourier statistic.

The input is two rank-one Ring-LWE samples with one public row normalized to 1.
After eliminating a uniform secret, the residual is e1-a*e2. This script
examines the Fourier tensor of its exact mod-q coefficient distribution.
"""

import argparse
import json
from itertools import product
from math import ceil, exp, pi
from random import Random

import numpy as np
from sympy import Poly, gcd, symbols


def negacyclic_matrix(a):
    n = len(a)
    matrix = np.zeros((n, n), dtype=np.int64)
    for j in range(n):
        for i, value in enumerate(a):
            pos = i + j
            matrix[pos % n, j] += -value if pos >= n else value
    return matrix


def random_unit(n, q, seed):
    rng = Random(seed)
    x = symbols("x")
    modulus = Poly(x**n + 1, x, modulus=q)
    while True:
        a = [rng.randrange(q) for _ in range(n)]
        polynomial = Poly(sum(a[i] * x**i for i in range(n)), x, modulus=q)
        if gcd(polynomial, modulus).degree() == 0:
            return a


def gaussian_character(q, sigma):
    radius = ceil(12 * sigma)
    errors = np.arange(-radius, radius + 1, dtype=np.float64)
    weights = np.exp(-errors * errors / (2 * sigma * sigma))
    weights /= np.sum(weights)
    values = np.array([np.sum(weights * np.cos(2 * pi * errors * t / q))
                       for t in range(q)])
    assert np.min(values) > 0
    assert abs(values[0] - 1) < 1e-12
    return values


def verify_character_by_direct_residual(sigma):
    """Independent N=2, q=5 enumeration of e1-a*e2 and its inverse DFT."""
    q, n = 5, 2
    matrix = negacyclic_matrix([1, 1])
    radius = ceil(12 * sigma)
    errors = np.arange(-radius, radius + 1, dtype=np.float64)
    weights = np.exp(-errors * errors / (2 * sigma * sigma))
    weights /= np.sum(weights)
    probabilities = np.array([np.sum(weights[(errors.astype(int) % q) == t])
                              for t in range(q)])
    direct = np.zeros((q, q))
    for e2 in product(range(q), repeat=n):
        e2 = np.asarray(e2, dtype=np.int64)
        pe2 = float(np.prod(probabilities[e2]))
        ae2 = (matrix @ e2) % q
        for r in product(range(q), repeat=n):
            r = np.asarray(r, dtype=np.int64)
            direct[tuple(r)] += pe2 * float(np.prod(probabilities[(r + ae2) % q]))
    coords = np.indices((q, q), dtype=np.int64).reshape(n, -1).T
    fourier = fourier_values(coords, matrix, gaussian_character(q, sigma), q)
    recovered = np.fft.fftn(fourier.reshape(q, q)).real / (q * q)
    assert np.max(np.abs(direct - recovered)) < 1e-12


def fourier_values(coords, matrix, phi, q):
    transformed = (coords @ matrix) % q
    return np.prod(phi[coords] * phi[transformed], axis=1)


def rank_report(matrix):
    singular = np.linalg.svd(matrix, compute_uv=False)
    squares = singular * singular
    total = float(np.sum(squares))
    results = {
        "shape": list(matrix.shape),
        "singular_max": float(singular[0]),
        "singular_min": float(singular[-1]),
        "relative_min": float(singular[-1] / singular[0]),
        "numerical_rank_rel_1e-10": int(np.count_nonzero(
            singular > singular[0] * 1e-10)),
    }
    for tolerance in (1e-2, 1e-3, 1e-4, 1e-6):
        tail = np.concatenate((np.cumsum(squares[::-1])[::-1], [0.0]))
        rank = next(i for i in range(len(singular) + 1)
                    if tail[i] <= tolerance * tolerance * total)
        results[f"frobenius_rank_{tolerance:g}"] = rank
    return results


def full_cut(n, q, matrix, phi):
    coords = np.indices((q,) * n, dtype=np.int64).reshape(n, -1).T
    values = fourier_values(coords, matrix, phi, q)
    assert abs(values[0] - 1) < 1e-12
    values[0] = 0.0  # remove the constant Fourier mode
    cut = q ** (n // 2)
    report = rank_report(values.reshape(cut, cut))
    report["chi_squared_from_full_spectrum"] = float(values @ values)
    return report


def sampled_cut(n, q, matrix, phi, seed, side):
    half = n // 2
    pool = list(product((-2, -1, 0, 1, 2), repeat=half))
    assert side <= len(pool)
    rng = Random(seed + 10_000)
    rng.shuffle(pool)
    selected = [tuple([0] * half)] + [v for v in pool if any(v)][:side - 1]
    selected = np.array(selected, dtype=np.int64) % q
    left = np.repeat(selected, side, axis=0)
    right = np.tile(selected, (side, 1))
    coords = np.concatenate((left, right), axis=1)
    values = fourier_values(coords, matrix, phi, q)
    values[0] = 0.0
    report = rank_report(values.reshape(side, side))
    report["coordinate_half_window"] = [-2, 2]
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", type=int, choices=(4, 8), required=True)
    parser.add_argument("--q", type=int, default=17)
    parser.add_argument("--sigma", type=float, required=True)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--sampled-side", type=int, default=200)
    args = parser.parse_args()
    assert (args.q - 1) % (2 * args.N) == 0
    verify_character_by_direct_residual(args.sigma)
    phi = gaussian_character(args.q, args.sigma)
    random_a = random_unit(args.N, args.q, args.seed)
    monomial = [0] * args.N
    monomial[1] = 1
    results = {}
    for name, a in (("random_unit", random_a), ("monomial_X", monomial)):
        matrix = negacyclic_matrix(a)
        result = (full_cut(args.N, args.q, matrix, phi)
                  if args.N == 4 else sampled_cut(args.N, args.q, matrix,
                                                   phi, args.seed,
                                                   args.sampled_side))
        results[name] = {"a": a, **result}
    print(json.dumps({"N": args.N, "q": args.q,
                      "sigma": args.sigma,
                      "full_frequency_space": args.N == 4,
                      "results": results}, sort_keys=True))


if __name__ == "__main__":
    main()
