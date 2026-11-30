#!/usr/bin/env python3
"""Exact Fourier chi-square bound for a cyclotomic block of r CRT slots."""

import argparse
import json
from math import exp, expm1, log, log1p, sqrt

import numpy as np

from split_crt_bias import discrete_gaussian_logphi, primitive_root_of_order_2n


def evaluate(n, q, sigma, r):
    if n < 2 or n & (n - 1) or r < 1 or r & (r - 1) or n % r:
        raise ValueError("N and r must be powers of two with r dividing N")
    rho = primitive_root_of_order_2n(q, n)
    powers = np.array([pow(rho, r * ell, q) for ell in range(n // r)],
                      dtype=np.int64)
    logphi = discrete_gaussian_logphi(q, sigma)
    frequencies = np.arange(1, q, dtype=np.int64)
    residues = (frequencies[:, None] * powers[None, :]) % q
    scores = np.sum(logphi[residues], axis=1)
    best = float(np.max(scores))
    scalar_logchi2 = float(np.logaddexp.reduce(2 * scores))
    scalar_chi2 = exp(scalar_logchi2)
    joint_chi2 = expm1(r * log1p(scalar_chi2))
    raw_tv_bound = 0.5 * sqrt(joint_chi2)
    return {
        "N": n, "q": q, "sigma_std": sigma, "slots": r,
        "max_equal_weight_bias": exp(best),
        "max_joint_character_bias": exp(best),
        "log10_equal_weight_bias": best / log(10),
        "scalar_chi2": scalar_chi2,
        "joint_chi2": joint_chi2,
        "TV_upper_raw": raw_tv_bound,
        "TV_upper_capped": min(1.0, raw_tv_bound),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sigma", type=float, default=1.5)
    parser.add_argument("--N", type=int, nargs="+", default=[8, 16, 32])
    parser.add_argument("--slots", type=int, nargs="+", default=[2, 4, 8])
    args = parser.parse_args()
    default_q = {8: 97, 16: 257, 32: 641}
    for n in args.N:
        q = default_q[n]
        for r in args.slots:
            if r <= n:
                print(json.dumps(evaluate(n, q, args.sigma, r)), flush=True)


if __name__ == "__main__":
    main()
