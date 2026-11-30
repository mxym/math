#!/usr/bin/env python3
"""Experimental Z[zeta_8]-module reduction of a rank-two q-ary ring lattice.

Run under WSL Python with numpy and fpylll. The block reduction is a valid
module-basis transformation, but its quality criterion is heuristic and no
polynomial Ring-LWE recovery claim follows from the finite comparison.
"""

import argparse
from itertools import product
import json
from math import log, sqrt
from random import Random
from time import perf_counter

import numpy as np
from fpylll import BKZ, IntegerMatrix, LLL


def shift_x(v, exponent, n):
    out = np.zeros(2 * n, dtype=object)
    for block in range(2):
        for i in range(n):
            pos = i + exponent
            out[block * n + pos % n] = (-1 if pos >= n else 1) * v[block * n + i]
    return out


def orbit(v, n):
    step = n // 4
    return np.stack([shift_x(v, k * step, n) for k in range(4)])


def module_vectors(a, q):
    n = len(a)
    one = np.zeros(2 * n, dtype=object)
    one[0] = 1
    one[n:] = a
    qvec = np.zeros(2 * n, dtype=object)
    qvec[n] = q
    r = n // 4
    return [shift_x(one, j, n) for j in range(r)] + [
        shift_x(qvec, j, n) for j in range(r)]


def flattened(vectors, n):
    return np.vstack([orbit(v, n) for v in vectors])


def residual(rows, prior):
    rows = np.asarray(rows, dtype=float)
    if prior.shape[0] == 0:
        return rows
    q, _ = np.linalg.qr(np.asarray(prior, dtype=float).T, mode="reduced")
    return rows - (rows @ q) @ q.T


def cvp4(target, rows):
    gram = rows @ rows.T
    center = np.linalg.solve(gram, rows @ target)
    nearest = np.rint(center).astype(int)
    best = None
    for offset in product((-1, 0, 1), repeat=4):
        c = nearest + np.array(offset, dtype=int)
        diff = target - c @ rows
        score = float(diff @ diff)
        if best is None or score < best[0]:
            best = (score, c)
    return best[1]


def block_log_volume(rows, prior):
    gram_rows = residual(rows, prior)
    gram = gram_rows @ gram_rows.T
    sign, value = np.linalg.slogdet(gram)
    if sign <= 0:
        raise ArithmeticError("block Gram matrix lost positive definiteness")
    return value


def module_reduce(vectors, n, delta=0.99, max_swaps=1000):
    vectors = [np.asarray(v, dtype=object).copy() for v in vectors]
    i = 1
    swaps = 0
    reductions = 0
    while i < len(vectors):
        for j in range(i - 1, -1, -1):
            prior = flattened(vectors[:j], n) if j else np.zeros((0, 2 * n), dtype=object)
            base = residual(orbit(vectors[j], n), prior)
            target = residual(vectors[i][None, :], prior)[0]
            coeff = cvp4(target, base)
            if np.any(coeff):
                for k, value in enumerate(coeff):
                    if value:
                        vectors[i] -= int(value) * shift_x(vectors[j], k * (n // 4), n)
                reductions += 1
        prior = (flattened(vectors[:i-1], n) if i > 1 else
                 np.zeros((0, 2 * n), dtype=object))
        old = block_log_volume(orbit(vectors[i-1], n), prior)
        new = block_log_volume(orbit(vectors[i], n), prior)
        if new < old + 4 * log(delta):
            vectors[i-1], vectors[i] = vectors[i], vectors[i-1]
            swaps += 1
            if swaps >= max_swaps:
                break
            i = max(i - 1, 1)
        else:
            i += 1
    return vectors, swaps, reductions, i == len(vectors)


def quality(rows, n, q):
    norms = np.linalg.norm(np.asarray(rows, dtype=float), axis=1)
    minimum = float(np.min(norms))
    return {"min_row_norm": round(minimum, 5),
            "first_row_norm": round(float(norms[0]), 5),
            "root_hermite_min": round((minimum / sqrt(q)) ** (1 / (2 * n)), 7)}


def fplll_reduce(rows, n, q, beta):
    matrix = IntegerMatrix.from_matrix([[int(x) for x in row] for row in rows])
    start = perf_counter()
    LLL.reduction(matrix)
    if beta:
        BKZ.reduction(matrix, BKZ.Param(block_size=beta, max_loops=4,
                                        flags=BKZ.MAX_LOOPS))
    elapsed = perf_counter() - start
    out = np.array([[int(matrix[i, j]) for j in range(matrix.ncols)]
                    for i in range(matrix.nrows)], dtype=object)
    return {"quality": quality(out, n, q), "seconds": round(elapsed, 3)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, choices=(16, 32), required=True)
    parser.add_argument("--q", type=int, required=True)
    parser.add_argument("--seed", type=int, default=20261130)
    parser.add_argument("--max-swaps", type=int, default=1000)
    args = parser.parse_args()
    if (args.q - 1) % (2 * args.n):
        raise ValueError("q must be split in the 2N-th cyclotomic ring")
    rng = Random(args.seed)
    a = np.array([rng.randrange(args.q) - args.q // 2
                  for _ in range(args.n)], dtype=object)
    vectors = module_vectors(a, args.q)
    original = flattened(vectors, args.n)
    start = perf_counter()
    reduced, swaps, reductions, complete = module_reduce(
        vectors, args.n, max_swaps=args.max_swaps)
    module_seconds = perf_counter() - start
    module_rows = flattened(reduced, args.n)
    result = {"N": args.n, "q": args.q, "seed": args.seed,
              "initial": quality(original, args.n, args.q),
              "F0_module": {"quality": quality(module_rows, args.n, args.q),
                            "seconds": round(module_seconds, 3),
                            "swaps": swaps, "size_reductions": reductions,
                            "complete": complete},
              "Z_LLL": fplll_reduce(original, args.n, args.q, 0),
              "Z_BKZ20": fplll_reduce(original, args.n, args.q, 20),
              "Z_BKZ30": fplll_reduce(original, args.n, args.q, 30),
              "F0_then_Z_BKZ20": fplll_reduce(module_rows, args.n, args.q, 20),
              "F0_then_Z_BKZ30": fplll_reduce(module_rows, args.n, args.q, 30)}
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()

