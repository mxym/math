#!/usr/bin/env python3
"""Finite oversampling screen for rank-one Ring-SIS with arbitrary ring-row count."""

import argparse
import json
from math import exp, log, pi, sqrt
from random import Random
from time import perf_counter

from fpylll import BKZ, IntegerMatrix, LLL
from sympy import Poly, invert, isprime, symbols

from rank3_sis_fpylll_probe import exact_discrete_log_moment
from rank3_sis_lll_probe import center, mul


def basis_rows(a_rows, q, q_first, shuffle_seed):
    n = len(a_rows[0])
    m = len(a_rows) + 1
    q_rows = [[0] * ((m - 1) * n) +
              [q * int(k == j) for k in range(n)]
              for j in range(n)]
    relation_rows = []
    for i, a in enumerate(a_rows):
        for j in range(n):
            blocks = [[0] * n for _ in range(m - 1)]
            blocks[i][j] = 1
            relation_rows.append(
                [x for block in blocks for x in block] +
                [center(-x, q) for x in mul(a, [int(k == j)
                                                for k in range(n)], q)])
    if shuffle_seed is not None:
        Random(shuffle_seed).shuffle(relation_rows)
    return q_rows + relation_rows if q_first else relation_rows + q_rows


def best_nontrivial(basis, q):
    rows = [[int(basis[i, j]) for j in range(basis.ncols)]
            for i in range(basis.nrows)]
    good = [row for row in rows if any(x % q for x in row)]
    assert good
    return min(good, key=lambda row: sum(x * x for x in row))


def ring_inverse(a, q):
    n = len(a)
    X = symbols("X")
    polynomial = Poly.from_list(list(reversed(a)), X, modulus=q)
    modulus = Poly(X ** n + 1, X, modulus=q)
    inverse = invert(polynomial, modulus)
    coefficients = [int(c) % q for c in reversed(inverse.all_coeffs())]
    coefficients += [0] * (n - len(coefficients))
    assert mul(a, coefficients, q) == [1] + [0] * (n - 1)
    return coefficients


def probe(n, q, sigma, m, seed, block, loops, precision, q_first,
          shuffle_seed, pivot):
    rng = Random(seed)
    original_a = [[rng.randrange(q) for _ in range(n)]
                  for _ in range(m - 1)] + [[1] + [0] * (n - 1)]
    pivot = pivot % m
    inverse = ring_inverse(original_a[pivot], q)
    order = [i for i in range(m) if i != pivot]
    a_rows = [mul(original_a[i], inverse, q) for i in order]
    basis = IntegerMatrix.from_matrix(
        basis_rows(a_rows, q, q_first, shuffle_seed))
    started = perf_counter()
    LLL.reduction(basis, delta=0.99)
    lll_candidate = best_nontrivial(basis, q)
    if block:
        BKZ.reduction(basis,
                      BKZ.Param(block_size=block,
                                max_loops=loops,
                                flags=BKZ.MAX_LOOPS),
                      float_type="mpfr" if precision else None,
                      precision=precision)
    candidate = min([lll_candidate, best_nontrivial(basis, q)],
                    key=lambda row: sum(x * x for x in row))
    elapsed = perf_counter() - started
    assert any(x % q for x in candidate)
    parts = [candidate[i * n:(i + 1) * n] for i in range(m)]
    original_parts = [None] * m
    for index, part in zip(order + [pivot], parts):
        original_parts[index] = part
    block_norms = [sum(x * x for x in part) for part in original_parts]
    check = parts[-1][:]
    for u, a in zip(parts[:-1], a_rows):
        product = mul(u, a, q)
        check = [(x + y) % q for x, y in zip(check, product)]
    assert all(x % q == 0 for x in check)
    original_check = [0] * n
    for u, a in zip(original_parts, original_a):
        product = mul(u, a, q)
        original_check = [(x + y) % q
                          for x, y in zip(original_check, product)]
    assert original_check == [0] * n
    Q = sum(x * x for x in candidate)
    B = q * q * log(n) / (2 * pi * pi * sigma * sigma)
    moment = exact_discrete_log_moment(candidate, q, sigma)
    return {"N": n, "q": q, "sigma": sigma, "ring_samples": m,
            "seed": seed, "q_first": q_first,
            "shuffle_seed": shuffle_seed, "pivot": pivot,
            "bkz_block": block,
            "bkz_loops": loops, "precision": precision,
            "seconds": round(elapsed, 3),
            "Q": Q, "Q_over_budget": round(Q / B, 3),
            "block_Q": block_norms,
            "active_blocks": sum(bool(value) for value in block_norms),
            "log_exact_bias": round(moment, 3),
            "passes_budget": Q <= B}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", type=int, default=64)
    parser.add_argument("--q", type=int, default=6529)
    parser.add_argument("--sigma", type=float)
    parser.add_argument("--samples", type=int, default=3)
    parser.add_argument("--seeds", type=int, default=3)
    parser.add_argument("--bkz-block", type=int, default=0)
    parser.add_argument("--bkz-loops", type=int, default=2)
    parser.add_argument("--precision", type=int, default=0)
    parser.add_argument("--q-first", action="store_true")
    parser.add_argument("--shuffle-seed", type=int)
    parser.add_argument("--pivot", type=int, default=-1)
    args = parser.parse_args()
    if args.N < 2 or args.N & (args.N - 1):
        parser.error("N must be a power of two at least 2")
    if args.samples < 2:
        parser.error("samples must be at least 2")
    if args.q <= 2 or (args.q - 1) % (2 * args.N) or not isprime(args.q):
        parser.error("q must be a split prime congruent to 1 modulo 2N")
    sigma = args.sigma if args.sigma is not None else log(args.N, 2)
    if sigma < 0.5:
        parser.error("sigma must be at least 0.5")
    for seed in range(args.seeds):
        print(json.dumps(probe(args.N, args.q, sigma, args.samples,
                               seed, args.bkz_block, args.bkz_loops,
                               args.precision, args.q_first,
                               args.shuffle_seed, args.pivot)), flush=True)


if __name__ == "__main__":
    main()
