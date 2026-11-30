#!/usr/bin/env python3
"""Bias and search-space tradeoff for power-of-two blocks of CRT slots."""

import argparse
from math import exp, log

import numpy as np

from split_crt_bias import discrete_gaussian_logphi, primitive_root_of_order_2n


def block_bias(n, q, sigma, r):
    if n % r or r & (r - 1):
        raise ValueError("r must be a power of two dividing N")
    zeta = primitive_root_of_order_2n(q, n)
    # The r roots with slots 0,N/r,...,(r-1)N/r differ by r-th roots of
    # unity.  Their equal-weight sum kills coefficients k not divisible r.
    powers = np.array([pow(zeta, k, q) for k in range(0, n, r)], dtype=np.int64)
    logphi = discrete_gaussian_logphi(q, sigma)
    indices = (r * np.arange(1, q, dtype=np.int64)[:, None]
               * powers[None, :]) % q
    scores = np.sum(logphi[indices], axis=1)
    pos = int(np.argmax(scores))
    logmu = float(scores[pos])
    # The omitted candidate-search factor is q^r; this is polynomial in N
    # only for constant r when q=N^Theta(1).
    return {"N": n, "q": q, "sigma_std": sigma, "block_slots": r,
            "best_t": pos + 1, "log10_bias": logmu / log(10),
            "log10_candidates_per_block": r * log(q) / log(10)}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--sigma", type=float, default=1.5)
    args = p.parse_args()
    for n, q in ((8, 97), (16, 257), (32, 641),
                 (64, 257), (128, 257), (256, 12289)):
        for r in (1, 2, 4):
            print(block_bias(n, q, args.sigma, r))

