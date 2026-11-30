#!/usr/bin/env python3
"""Probe ordinary integer LLL on a three-row cyclotomic Ring-SIS lattice.

Finite diagnostic only: LLL is polynomial time, but its generic approximation
guarantee does not establish the asymptotic Fourier norm threshold here.
"""

import argparse
import json
from math import exp, log, pi, sqrt
from random import Random
from time import perf_counter

from sympy import Matrix, Rational


def mul(a, b, q):
    n = len(a)
    out = [0] * n
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            k = i + j
            out[k % n] += (-1 if k >= n else 1) * ai * bj
    return [x % q for x in out]


def center(x, q):
    x %= q
    return x - q if x > q // 2 else x


def kernel_basis(a1, a2, q):
    n = len(a1)
    eye = [[int(i == j) for i in range(n)] for j in range(n)]
    rows = []
    for j in range(n):
        rows.append(eye[j] + [0] * n +
                    [center(-x, q) for x in mul(a1, eye[j], q)])
    for j in range(n):
        rows.append([0] * n + eye[j] +
                    [center(-x, q) for x in mul(a2, eye[j], q)])
    for j in range(n):
        rows.append([0] * (2 * n) + [q * int(i == j) for i in range(n)])
    return rows


def probe(n, q, sigma, seed, delta):
    rng = Random(seed)
    a1 = [rng.randrange(q) for _ in range(n)]
    a2 = [rng.randrange(q) for _ in range(n)]
    t0 = perf_counter()
    reduced = Matrix(kernel_basis(a1, a2, q)).lll(delta=delta)
    elapsed = perf_counter() - t0
    rows = [[int(x) for x in reduced.row(j)] for j in range(3 * n)]
    nontrivial = [row for row in rows if any(x % q for x in row)]
    assert nontrivial
    candidate = min(nontrivial, key=lambda row: sum(x * x for x in row))
    u1, u2, u3 = (candidate[i * n:(i + 1) * n] for i in range(3))
    assert all((mul(u1, a1, q)[j] + mul(u2, a2, q)[j] + u3[j]) % q == 0
               for j in range(n))
    norm2 = sum(x * x for x in candidate)
    budget = q * q * log(n) / (2 * pi * pi * sigma * sigma)
    theta_tail = exp(-2 * pi * pi * sigma * sigma)
    theta_upper = 1 + 2 * theta_tail / (1 - theta_tail)
    log_bias_bound = (-2 * pi * pi * sigma * sigma * norm2 / (q * q)
                      - 3 * n * log(theta_upper))
    return {"N": n, "q": q, "sigma": sigma, "seed": seed,
            "delta": str(delta),
            "LLL_seconds": round(elapsed, 3), "norm": round(sqrt(norm2), 3),
            "Q": norm2, "Fourier_budget": round(budget, 3),
            "log_bias_bound": round(log_bias_bound, 3),
            "bias_bound": round(exp(log_bias_bound), 6),
            "passes_budget": norm2 <= budget,
            "beats_trivial_q_vector": norm2 < q * q,
            "first_row_norm": round(sqrt(sum(int(x) ** 2 for x in reduced.row(0))), 3)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", type=int, default=8)
    parser.add_argument("--q", type=int, default=97)
    parser.add_argument("--sigma", type=float)
    parser.add_argument("--seeds", type=int, default=3)
    parser.add_argument("--delta", type=str, default="0.75")
    args = parser.parse_args()
    if args.N < 2 or args.N & (args.N - 1):
        parser.error("N must be a power of two and at least 2")
    if args.q <= 2 or (args.q - 1) % (2 * args.N):
        parser.error("q must be an odd split modulus: q ≡ 1 (mod 2N)")
    sigma = args.sigma if args.sigma is not None else log(args.N)
    delta = Rational(args.delta)
    if not Rational(1, 4) < delta < 1:
        parser.error("delta must lie strictly between 1/4 and 1")
    for seed in range(args.seeds):
        print(json.dumps(probe(args.N, args.q, sigma, seed, delta)))


if __name__ == "__main__":
    main()
