#!/usr/bin/env python3
"""Finite exhaustive check of the MSKE binary-collision interface.

The subset-sum search is exponential. This verifies the algebra and noise
criterion at a toy parameter; it is not a polynomial-time Ring-LWE attack.
"""

from math import ceil, exp, log, log2
from random import Random


def mul_negacyclic(a, b, q):
    n = len(a)
    out = [0] * n
    for i in range(n):
        for j in range(n):
            pos = i + j
            out[pos % n] += (-1 if pos >= n else 1) * a[i] * b[j]
    return tuple(v % q for v in out)


def find_binary_collision(rows, q):
    n = len(rows[0])
    seen = {}
    for mask in range(1 << len(rows)):
        value = [0] * n
        for i, row in enumerate(rows):
            if mask & (1 << i):
                for j in range(n):
                    value[j] = (value[j] + row[j]) % q
        key = tuple(value)
        if key in seen:
            old = seen[key]
            u = [((mask >> i) & 1) - ((old >> i) & 1)
                 for i in range(len(rows))]
            return u, mask + 1
        seen[key] = mask
    raise AssertionError("pigeonhole guarantee violated")


def main():
    n, q, sigma, seed = 2, 97, 1.5, 20261130
    m = ceil(n * log2(q)) + 1
    rng = Random(seed)
    rows = [tuple(rng.randrange(q) for _ in range(n)) for _ in range(m)]
    u, examined = find_binary_collision(rows, q)
    support = sum(x * x for x in u)
    assert support > 0
    assert all(sum(u[i] * rows[i][j] for i in range(m)) % q == 0
               for j in range(n))
    assert any(abs(x) == 1 for x in u)  # surjective over the whole ring

    tail = ceil(12 * sigma)
    choices = list(range(-tail, tail + 1))
    weights = [exp(-x * x / (2 * sigma * sigma)) for x in choices]
    secret = tuple(rng.randrange(q) for _ in range(n))
    trials = 5000
    accepted_lwe = accepted_uniform = 0
    for _ in range(trials):
        e = [tuple(rng.choices(choices, weights=weights, k=n))
             for _ in range(m)]
        b = [tuple((mul_negacyclic(rows[i], secret, q)[j] + e[i][j]) % q
                   for j in range(n)) for i in range(m)]
        output = [sum(u[i] * b[i][j] for i in range(m)) % q
                  for j in range(n)]
        noise = [sum(u[i] * e[i][j] for i in range(m)) % q
                 for j in range(n)]
        assert output == noise
        centered = [min(y, q - y) for y in output]
        accepted_lwe += all(y <= q / 4 for y in centered)
        uniform = [rng.randrange(q) for _ in range(n)]
        accepted_uniform += all(min(y, q - y) <= q / 4 for y in uniform)

    exact_uniform_acceptance = ((2 * (q // 4) + 1) / q) ** n
    sufficient_noise_condition = q * q >= 64 * sigma * sigma * support * log(4 * n)
    print({"N": n, "q": q, "m": m, "examined_subsets": examined,
           "u": u, "L_u": support, "kernel_exact": True,
           "surjective": True, "noise_condition": sufficient_noise_condition,
           "lwe_acceptance": accepted_lwe / trials,
           "uniform_acceptance_empirical": accepted_uniform / trials,
           "uniform_acceptance_exact": exact_uniform_acceptance})


if __name__ == "__main__":
    main()

