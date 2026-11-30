#!/usr/bin/env python3
"""Fast finite rank-three Ring-SIS LLL probe; run where fpylll is installed."""

import argparse
import json
from math import ceil, exp, log, pi, sqrt
from random import Random
from time import perf_counter

from fpylll import BKZ, IntegerMatrix, LLL

from rank3_sis_lll_probe import kernel_basis, mul


def shortest_nontrivial_row(basis, q, n):
    rows = [[int(basis[i, j]) for j in range(3 * n)] for i in range(3 * n)]
    nontrivial = [row for row in rows if any(x % q for x in row)]
    assert nontrivial
    candidate = min(nontrivial, key=lambda row: sum(x * x for x in row))
    return candidate, rows[0]


def logsumexp(values):
    peak = max(values)
    return peak + log(sum(exp(value - peak) for value in values))


def exact_discrete_log_moment(candidate, q, sigma):
    """Poisson theta expression, truncation error below 1e-14 for sigma >= 0.5."""
    decay = 2 * pi * pi * sigma * sigma
    radius = max(2, ceil(sqrt(log(1e16) / decay) + 1))
    log_theta = logsumexp([-decay * k * k
                           for k in range(-radius, radius + 1)])
    total = 0.0
    for c in candidate:
        ratio = c / q
        nearest = round(ratio)
        total += logsumexp([-decay * (k - ratio) ** 2
                            for k in range(nearest - radius,
                                           nearest + radius + 1)]) - log_theta
    return total


def probe(n, q, sigma, seed, delta, bkz_block, bkz_loops, precision,
          q_first):
    rng = Random(seed)
    a1 = [rng.randrange(q) for _ in range(n)]
    a2 = [rng.randrange(q) for _ in range(n)]
    rows = kernel_basis(a1, a2, q)
    if q_first:
        rows = rows[2 * n:] + rows[:2 * n]
    basis = IntegerMatrix.from_matrix(rows)
    t0 = perf_counter()
    LLL.reduction(basis, delta=delta)
    lll_candidate, _ = shortest_nontrivial_row(basis, q, n)
    if bkz_block:
        BKZ.reduction(basis, BKZ.Param(block_size=bkz_block,
                                       max_loops=bkz_loops,
                                       flags=BKZ.MAX_LOOPS),
                      float_type="mpfr" if precision else None,
                      precision=precision)
    elapsed = perf_counter() - t0
    bkz_candidate, first_row = shortest_nontrivial_row(basis, q, n)
    candidate = min([lll_candidate, bkz_candidate],
                    key=lambda row: sum(x * x for x in row))
    u1, u2, u3 = (candidate[i * n:(i + 1) * n] for i in range(3))
    v1, v2 = mul(u1, a1, q), mul(u2, a2, q)
    assert all((v1[j] + v2[j] + u3[j]) % q == 0 for j in range(n))
    norm2 = sum(x * x for x in candidate)
    budget = q * q * log(n) / (2 * pi * pi * sigma * sigma)
    theta_tail = exp(-2 * pi * pi * sigma * sigma)
    theta_upper = 1 + 2 * theta_tail / (1 - theta_tail)
    log_bias_bound = (-2 * pi * pi * sigma * sigma * norm2 / (q * q)
                      - 3 * n * log(theta_upper))
    log_exact_bias = exact_discrete_log_moment(candidate, q, sigma)
    return {"N": n, "q": q, "sigma": sigma, "seed": seed,
            "delta": delta, "bkz_block": bkz_block,
            "bkz_loops": bkz_loops, "precision": precision,
            "q_first": q_first,
            "reduction_seconds": round(elapsed, 3),
            "norm": round(sqrt(norm2), 3), "Q": norm2,
            "Fourier_budget": round(budget, 3),
            "log_bias_bound": round(log_bias_bound, 3),
            "log_exact_bias": round(log_exact_bias, 3),
            "bias_bound": round(exp(log_bias_bound), 6),
            "exact_bias": round(exp(log_exact_bias), 6),
            "passes_budget": norm2 <= budget,
            "beats_trivial_q_vector": norm2 < q * q,
            "first_row_norm": round(sqrt(sum(x * x for x in first_row)), 3)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", type=int, default=32)
    parser.add_argument("--q", type=int, default=257)
    parser.add_argument("--sigma", type=float)
    parser.add_argument("--seeds", type=int, default=3)
    parser.add_argument("--delta", type=float, default=0.99)
    parser.add_argument("--bkz-block", type=int, default=0)
    parser.add_argument("--bkz-loops", type=int, default=2)
    parser.add_argument("--precision", type=int, default=0)
    parser.add_argument("--q-first", action="store_true")
    args = parser.parse_args()
    if args.N < 2 or args.N & (args.N - 1):
        parser.error("N must be a power of two and at least 2")
    if args.q <= 2 or (args.q - 1) % (2 * args.N):
        parser.error("q must satisfy q ≡ 1 (mod 2N)")
    if args.precision and args.precision < 64:
        parser.error("precision must be 0 or at least 64 bits")
    sigma = args.sigma if args.sigma is not None else log(args.N)
    if sigma < 0.5:
        parser.error("sigma must be at least 0.5 for theta truncation")
    for seed in range(args.seeds):
        print(json.dumps(probe(args.N, args.q, sigma, seed, args.delta,
                               args.bkz_block, args.bkz_loops,
                               args.precision, args.q_first)), flush=True)


if __name__ == "__main__":
    main()
