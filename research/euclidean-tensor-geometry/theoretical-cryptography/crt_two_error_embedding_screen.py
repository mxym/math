#!/usr/bin/env python3
"""Finite Kannan-embedding screen for the two-row CRT Ring-LWE normal form.

Requires fpylll. This is a heuristic experiment, not an asymptotic algorithm.
"""

import argparse
import json
from math import ceil, exp, log, sqrt
from random import Random
from time import perf_counter

from fpylll import BKZ, GSO, IntegerMatrix, LLL


def root_2n(q, n):
    if (q - 1) % (2 * n):
        raise ValueError("q must split X^N+1")
    for g in range(2, q):
        rho = pow(g, (q - 1) // (2 * n), q)
        if pow(rho, n, q) == q - 1:
            return rho
    raise RuntimeError("primitive 2N-th root not found")


def sample_discrete_gaussian(rng, sigma, count):
    bound = ceil(10 * sigma)
    values = list(range(-bound, bound + 1))
    weights = [exp(-(v * v) / (2 * sigma * sigma)) for v in values]
    return rng.choices(values, weights=weights, k=count)


def instance(n, q, sigma, r, seed, null):
    rng = Random(seed)
    rho = root_2n(q, n)
    slots = sorted(rng.sample(range(n), r))
    c = [rng.randrange(1, q) for _ in slots]
    rows = []
    for j, cj in zip(slots, c):
        point = pow(rho, 2 * j + 1, q)
        powers = [pow(point, k, q) for k in range(n)]
        rows.append([(-cj * x) % q for x in powers] + powers)
    planted = sample_discrete_gaussian(rng, sigma, 2 * n)
    if null:
        target = [rng.randrange(q) for _ in slots]
    else:
        target = [sum(a * x for a, x in zip(row, planted)) % q
                  for row in rows]
    return rows, target, planted


def embedding(rows, target, q, sigma, n, scale_override, last_override):
    r = len(rows)
    d = 2 * n
    scale = scale_override or ceil(10 * sigma * sqrt(d))
    last = last_override or ceil(sigma * sqrt(d))
    basis = []
    for i in range(d):
        first = [0] * d
        first[i] = 1
        basis.append(first + [scale * rows[j][i] for j in range(r)] + [0])
    for j in range(r):
        syndrome = [0] * r
        syndrome[j] = scale * q
        basis.append([0] * d + syndrome + [0])
    basis.append([0] * d + [-scale * v for v in target] + [last])
    return IntegerMatrix.from_matrix(basis), scale, last


def homogeneous_lattice(rows, q, sigma, n, scale_override):
    r = len(rows)
    d = 2 * n
    scale = scale_override or ceil(10 * sigma * sqrt(d))
    basis = []
    for i in range(d):
        first = [0] * d
        first[i] = 1
        basis.append(first + [scale * rows[j][i] for j in range(r)])
    for j in range(r):
        syndrome = [0] * r
        syndrome[j] = scale * q
        basis.append([0] * d + syndrome)
    return IntegerMatrix.from_matrix(basis), scale


def babai_candidate(matrix, rows, target, q, scale, n, sigma):
    d = 2 * n
    r = len(rows)
    goal = [0] * d + [scale * value for value in target]
    gso = GSO.Mat(matrix)
    gso.update_gso()
    coeff = gso.babai(goal)
    nearest = [sum(int(coeff[i]) * int(matrix[i, j])
                   for i in range(matrix.nrows))
               for j in range(matrix.ncols)]
    gap = [nearest[j] - goal[j] for j in range(matrix.ncols)]
    if any(gap[d:]):
        return [], round(sqrt(sum(x * x for x in gap[d:])), 4)
    candidate = gap[:d]
    if any((sum(a * x for a, x in zip(row, candidate)) - t) % q
           for row, t in zip(rows, target)):
        raise ArithmeticError("Babai candidate did not satisfy syndrome")
    return [{"norm": round(sqrt(sum(x * x for x in candidate)), 4),
             "short": sum(x * x for x in candidate) <= 2 * d * sigma * sigma,
             "coefficients": candidate}], 0


def find_candidates(matrix, rows, target, q, sigma, n, last):
    d = 2 * n
    r = len(rows)
    out = []
    for i in range(matrix.nrows):
        if abs(int(matrix[i, d + r])) != last:
            continue
        if any(int(matrix[i, d + j]) for j in range(r)):
            continue
        sign = 1 if int(matrix[i, d + r]) > 0 else -1
        candidate = [sign * int(matrix[i, k]) for k in range(d)]
        if any((sum(a * x for a, x in zip(row, candidate)) - t) % q
               for row, t in zip(rows, target)):
            raise ArithmeticError("embedding candidate did not satisfy syndrome")
        out.append({"norm": round(sqrt(sum(x * x for x in candidate)), 4),
                    "short": sum(x * x for x in candidate) <= 2 * d * sigma * sigma,
                    "coefficients": candidate})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--sigma", type=float, required=True)
    ap.add_argument("--r", type=int, required=True)
    ap.add_argument("--seed", type=int, default=17)
    ap.add_argument("--beta", type=int, default=0)
    ap.add_argument("--method", choices=("embedding", "babai"),
                    default="embedding")
    ap.add_argument("--scale", type=int, default=0)
    ap.add_argument("--last", type=int, default=0)
    ap.add_argument("--null", action="store_true")
    args = ap.parse_args()
    if not 1 <= args.r <= args.n:
        raise ValueError("r must lie between 1 and N")
    rows, target, planted = instance(args.n, args.q, args.sigma,
                                     args.r, args.seed, args.null)
    if args.method == "embedding":
        matrix, scale, last = embedding(rows, target, args.q,
                                        args.sigma, args.n,
                                        args.scale, args.last)
    else:
        matrix, scale = homogeneous_lattice(rows, args.q, args.sigma,
                                            args.n, args.scale)
        last = 0
    start = perf_counter()
    LLL.reduction(matrix)
    if args.beta:
        BKZ.reduction(matrix, BKZ.Param(block_size=args.beta, max_loops=4,
                                        flags=BKZ.MAX_LOOPS))
    elapsed = perf_counter() - start
    if args.method == "embedding":
        candidates = find_candidates(matrix, rows, target, args.q,
                                     args.sigma, args.n, last)
        syndrome_gap = 0
    else:
        candidates, syndrome_gap = babai_candidate(
            matrix, rows, target, args.q, scale, args.n, args.sigma)
    print(json.dumps({"N": args.n, "q": args.q, "sigma": args.sigma,
                      "r": args.r, "seed": args.seed, "null": args.null,
                      "beta": args.beta, "method": args.method,
                      "embedding_dim": matrix.nrows,
                      "seconds": round(elapsed, 3),
                      "true_norm": round(sqrt(sum(x * x for x in planted)), 4),
                      "candidate_count": len(candidates),
                      "short_candidate_count": sum(x["short"] for x in candidates),
                      "planted_recovered": (not args.null and any(
                          x["coefficients"] == planted for x in candidates)),
                      "candidate_norms": [x["norm"] for x in candidates],
                      "scale": scale, "last": last,
                      "syndrome_gap": syndrome_gap,
                      "entropy_ratio": round(args.r * log(args.q) /
                                             (2 * args.n * log(sqrt(2 * 3.141592653589793 * exp(1)) * args.sigma)), 3)},
                     sort_keys=True))


if __name__ == "__main__":
    main()

