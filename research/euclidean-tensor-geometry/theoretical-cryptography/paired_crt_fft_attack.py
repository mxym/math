#!/usr/bin/env python3
"""Recover all split-CRT secret slots with a two-slot FFT correlation.

This is a finite-parameter conditional attack.  Its sample complexity is
polynomial only if the joint error-character bias stays inverse polynomial.
The supplied N=8,q=97,sigma=1.5 experiment does not establish that trend.
"""

import argparse
from math import pi

import numpy as np

from split_crt_bias import primitive_root_of_order_2n


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=8)
    p.add_argument("--q", type=int, default=97)
    p.add_argument("--sigma", type=float, default=1.5)
    p.add_argument("--t", type=int, default=4)
    p.add_argument("--samples", type=int, default=3000000)
    p.add_argument("--batch", type=int, default=100000)
    p.add_argument("--seed", type=int, default=20261130)
    args = p.parse_args()
    n, q, t = args.n, args.q, args.t
    if n & (n - 1) or n < 2:
        raise ValueError("N must be a power of two")
    zeta = primitive_root_of_order_2n(q, n)
    roots = [pow(zeta, 2 * j + 1, q) for j in range(n)]
    evals = np.array([[pow(root, k, q) for k in range(n)]
                      for root in roots], dtype=np.int64)
    bound = int(12 * args.sigma + 10)
    values = np.arange(-bound, bound + 1, dtype=np.int64)
    probs = np.exp(-values.astype(float) ** 2 / (2 * args.sigma ** 2))
    probs /= probs.sum()
    rng = np.random.default_rng(args.seed)
    secret = rng.integers(q, size=n)
    hists = np.zeros((n // 2, q, q), dtype=np.complex128)
    roots_of_unity = np.exp(2j * pi * np.arange(q) / q)
    remaining = args.samples
    while remaining:
        size = min(args.batch, remaining)
        remaining -= size
        # Uniform CRT a is exactly uniform ring a under the CRT isomorphism.
        a = rng.integers(q, size=(size, n), dtype=np.int64)
        e_coeff = rng.choice(values, size=(size, n), p=probs)
        e = (e_coeff @ evals.T) % q
        b = (a * secret + e) % q
        for j in range(n // 2):
            v = j + n // 2
            u0 = (t * a[:, j]) % q
            u1 = (t * a[:, v]) % q
            phase = roots_of_unity[(t * (b[:, j] + b[:, v])) % q]
            idx = u0 * q + u1
            real = np.bincount(idx, weights=phase.real, minlength=q * q)
            imag = np.bincount(idx, weights=phase.imag, minlength=q * q)
            hists[j] += (real + 1j * imag).reshape(q, q)

    recovered = np.zeros(n, dtype=np.int64)
    reports = []
    for j, H in enumerate(hists):
        score = np.fft.fft2(H).real / args.samples
        z0, z1 = np.unravel_index(np.argmax(score), score.shape)
        recovered[j], recovered[j + n // 2] = z0, z1
        reports.append({"slots": (j, j + n // 2),
                        "true": (int(secret[j]), int(secret[j + n // 2])),
                        "recovered": (int(z0), int(z1)),
                        "true_score": float(score[secret[j], secret[j + n // 2]]),
                        "max_score": float(score[z0, z1])})
    print({"N": n, "q": q, "sigma_std": args.sigma, "t": t,
           "samples": args.samples, "seed": args.seed,
           "all_slots_correct": bool(np.array_equal(recovered, secret)),
           "reports": reports})


if __name__ == "__main__":
    main()

