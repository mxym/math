#!/usr/bin/env python3
"""Search low-support CRT characters that retain Ring-LWE error bias."""

import argparse
from itertools import combinations, product
from math import exp, log

import numpy as np

from split_crt_bias import discrete_gaussian_logphi, primitive_root_of_order_2n


def search(n, q, sigma, support):
    if support > n:
        raise ValueError("support exceeds N")
    zeta = primitive_root_of_order_2n(q, n)
    roots = [pow(zeta, 2 * j + 1, q) for j in range(n)]
    evals = np.array([[pow(root, k, q) for k in range(n)]
                      for root in roots], dtype=np.int64)
    logphi = discrete_gaussian_logphi(q, sigma)
    weights = np.array(list(product(range(1, q), repeat=support)), dtype=np.int64)
    best = (-float("inf"), None, None)
    for slots in combinations(range(n), support):
        submatrix = evals[list(slots), :]
        for batch in np.array_split(weights, max(1, (len(weights) + 49999) // 50000)):
            values = (batch @ submatrix) % q
            scores = np.sum(logphi[values], axis=1)
            idx = int(np.argmax(scores))
            if scores[idx] > best[0]:
                best = (float(scores[idx]), tuple(slots), tuple(map(int, batch[idx])))
    score, slots, coeffs = best
    return {"N": n, "q": q, "sigma_std": sigma, "support": support,
            "best_slots": slots, "best_weights": coeffs,
            "log10_bias": score / log(10),
            "bias": exp(score) if score > -700 else 0.0}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=8)
    p.add_argument("--q", type=int, default=17)
    p.add_argument("--sigma", type=float, default=1.5)
    p.add_argument("--max-support", type=int, default=3)
    args = p.parse_args()
    for r in range(1, args.max_support + 1):
        print(search(args.n, args.q, args.sigma, r))

