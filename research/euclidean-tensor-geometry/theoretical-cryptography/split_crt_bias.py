#!/usr/bin/env python3
"""Exact finite Fourier-bias diagnostic for one split CRT coordinate.

The error law is iid discrete Gaussian coefficients with integer mass
proportional to exp(-x*x/(2*sigma*sigma)).  This computes a diagnostic, not a
general Ring-LWE solver.  Its bias is the signal used by the conditional
scalar-recovery algorithm in the accompanying note.
"""

import argparse
from math import ceil, exp, log, pi

import numpy as np


def primitive_root_of_order_2n(q, n):
    if (q - 1) % (2 * n):
        raise ValueError("q must be 1 modulo 2N")
    for z in range(2, q):
        if pow(z, n, q) == q - 1 and pow(z, 2 * n, q) == 1:
            return z
    raise ValueError("no primitive 2N-th root; q should be prime")


def discrete_gaussian_logphi(q, sigma):
    # Poisson summation gives a positive wrapped Gaussian.  With sigma>=1,
    # the omitted tails |ell|>=3 are below double precision for the inputs.
    if sigma < 1:
        raise ValueError("this finite-tail diagnostic requires sigma>=1")
    t = np.arange(q, dtype=float)
    ell = np.arange(-2, 4, dtype=float)
    terms = -2 * pi * pi * sigma * sigma * (t[:, None] / q - ell[None, :]) ** 2
    denom = -2 * pi * pi * sigma * sigma * ell ** 2
    return np.logaddexp.reduce(terms, axis=1) - np.logaddexp.reduce(denom)


def diagnostic(n, q, sigma):
    zeta = primitive_root_of_order_2n(q, n)
    powers = np.array([pow(zeta, k, q) for k in range(n)], dtype=int)
    logphi = discrete_gaussian_logphi(q, sigma)
    indices = (np.arange(1, q)[:, None] * powers[None, :]) % q
    logproducts = np.sum(logphi[indices], axis=1)
    best_t = int(np.argmax(logproducts)) + 1
    logmu = float(logproducts[best_t - 1])
    mu = exp(logmu) if logmu > -700 else 0.0
    # A Hoeffding/union-bound sufficient sample count for all Nq candidates,
    # using the true-real-score gap mu and failure probability 0.01.
    prefactor = 32 * log(4 * n * q / 0.01)
    log10_samples = log(prefactor) / log(10) - 2 * logmu / log(10)
    m_sufficient = ceil(prefactor / (mu * mu)) if log10_samples < 12 else None
    return {"N": n, "q": q, "sigma_std": sigma, "zeta": zeta,
            "best_character_t": best_t, "max_abs_bias": mu,
            "log10_bias": logmu / log(10),
            "simple_sufficient_samples": m_sufficient,
            "log10_sufficient_samples": log10_samples}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sigma", type=float, default=1.5)
    args = parser.parse_args()
    for n, q in ((4, 17), (8, 17), (8, 97), (8, 257), (32, 641)):
        print(diagnostic(n, q, args.sigma))

