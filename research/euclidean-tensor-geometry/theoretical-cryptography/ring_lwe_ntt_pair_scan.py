"""Finite exhaustive Fourier-bias scan for pairs of NTT error coordinates."""

from __future__ import annotations

from math import exp, log, log10, pi

from ring_lwe_ntt_marginal_screen import primitive_2n_root


def log_character_table(q: int, sigma: float) -> list[float]:
    denominator = sum(exp(-pi * sigma * sigma * j * j) for j in range(-4, 5))
    return [log(sum(exp(-pi * sigma * sigma * (u / q - j) ** 2)
                    for j in range(-4, 5)) / denominator)
            for u in range(q)]


def scan_pair(n: int, q: int, sigma: float, exponent: int) -> dict[str, object]:
    alpha = primitive_2n_root(n, q)
    rho1, rho2 = alpha, pow(alpha, exponent, q)
    table = log_character_table(q, sigma)
    p1 = [pow(rho1, k, q) for k in range(n)]
    p2 = [pow(rho2, k, q) for k in range(n)]
    best = (-float("inf"), 0, 0)
    for t1 in range(1, q):
        weighted1 = [t1 * x % q for x in p1]
        for t2 in range(1, q):
            value = sum(table[(weighted1[k] + t2 * p2[k]) % q]
                        for k in range(n))
            if value > best[0]:
                best = (value, t1, t2)
    return {"N": n, "q": q, "sigma": sigma, "second_root_exponent": exponent,
            "max_joint_bias_log10": best[0] / log(10),
            "argmax_t1_t2": best[1:]}


def verify_structured_cancellation(n: int, q: int) -> int:
    alpha = primitive_2n_root(n, q)
    checks = 0
    for r in (2, 4, 8):
        if n % r:
            continue
        zeta = pow(alpha, 2 * n // r, q)
        for k0 in range(r):
            roots = [alpha * pow(zeta, j, q) % q for j in range(r)]
            frequencies = [3 * pow(zeta, (-j * k0) % r, q) % q
                           for j in range(r)]
            for k in range(n):
                left = sum(frequencies[j] * pow(roots[j], k, q)
                           for j in range(r)) % q
                right = (r * 3 * pow(alpha, k, q) if k % r == k0 else 0) % q
                assert left == right
                checks += 1
    return checks


if __name__ == "__main__":
    for n, q, sigma in ((8, 97, 2.0), (16, 193, 3.0), (32, 257, 3.5)):
        print({"N": n, "structured_identity_checks": verify_structured_cancellation(n, q)})
        for exponent in (3, n + 1):
            print(scan_pair(n, q, sigma, exponent))
