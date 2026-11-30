#!/usr/bin/env python3
"""Exact Fourier chi-square bound for one pair of CRT error coordinates."""

import argparse
from math import exp, log

import numpy as np

from split_crt_bias import discrete_gaussian_logphi, primitive_root_of_order_2n


def bound(n, q, sigma):
    zeta = primitive_root_of_order_2n(q, n)
    root = zeta
    other = (-zeta) % q
    V0 = np.array([pow(root, k, q) for k in range(n)], dtype=np.int64)
    V1 = np.array([pow(other, k, q) for k in range(n)], dtype=np.int64)
    logphi = discrete_gaussian_logphi(q, sigma)
    terms = []
    for t0 in range(q):
        t1 = np.arange(q, dtype=np.int64)
        freq = (t0 * V0[None, :] + t1[:, None] * V1[None, :]) % q
        logbias = np.sum(logphi[freq], axis=1)
        if t0 == 0:
            logbias[0] = -float("inf")
        terms.append(np.logaddexp.reduce(2 * logbias))
    logchi2 = float(np.logaddexp.reduce(np.array(terms)))
    return {"N": n, "q": q, "sigma_std": sigma,
            "log10_chi2": logchi2 / log(10),
            "TV_upper": 0.5 * exp(logchi2 / 2) if logchi2 > -700 else 0.0}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--sigma", type=float, default=1.5)
    args = p.parse_args()
    for n, q in ((8, 97), (16, 257), (32, 641)):
        print(bound(n, q, args.sigma))

