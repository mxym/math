#!/usr/bin/env python3
"""Reproduce a GSA/GH BKZ block-size proxy for the rank-three SIS target.

This is a heuristic quality estimate, not a solver or a running-time lower bound.
The closed-form delta is used only for block sizes at least 50.
"""

import argparse
from math import e, log, pi, sqrt

from sympy import isprime


def nearby_split_prime(n, ratio):
    center = round(ratio / 2)
    for distance in range(1000):
        for k in (center - distance, center + distance):
            q = 2 * n * k + 1
            if k > 0 and isprime(q):
                return q
    raise RuntimeError("no split prime found in search window")


def log_delta_proxy(block):
    return (log(block / (2 * pi * e)) + log(pi * block) / block) / (2 * (block - 1))


def screen(n, ratio):
    q = nearby_split_prime(n, ratio)
    sigma = log(n, 2)
    target = q * sqrt(log(n)) / (sqrt(2) * pi * sigma)
    D = 3 * n
    budget_log = log(target / q ** (1 / 3))
    block = next((k for k in range(50, D + 1)
                  if D * log_delta_proxy(k) <= budget_log), None)
    return n, q, round(q / n, 3), round(target, 3), block


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", nargs="+", type=int,
                        default=[64, 128, 256, 512, 1024])
    parser.add_argument("--ratio", type=float, default=100.0)
    args = parser.parse_args()
    print("N q q/N beta_target proxy_block_at_least_50")
    for n in args.N:
        if n < 2 or n & (n - 1):
            parser.error("each N must be a power of two and at least 2")
        print(*screen(n, args.ratio))


if __name__ == "__main__":
    main()
