#!/usr/bin/env python3
"""Independent full-frequency check of the r=4 CRT chi-square factorization."""

from itertools import product
from math import exp, isclose

from block_crt_chi2_factorized import evaluate
from split_crt_bias import discrete_gaussian_logphi, primitive_root_of_order_2n


def main():
    n, q, sigma, r = 8, 17, 1.5, 4
    rho = primitive_root_of_order_2n(q, n)
    omega = pow(rho, 2 * n // r, q)
    roots = [(rho * pow(omega, h, q)) % q for h in range(r)]
    evals = [[pow(root, k, q) for k in range(n)] for root in roots]
    logphi = discrete_gaussian_logphi(q, sigma)
    direct = 0.0
    max_bias = 0.0
    for weights in product(range(q), repeat=r):
        if not any(weights):
            continue
        logbias = 0.0
        for k in range(n):
            residue = sum(weights[h] * evals[h][k]
                          for h in range(r)) % q
            logbias += logphi[residue]
        bias = exp(logbias)
        direct += bias * bias
        max_bias = max(max_bias, bias)
    factorized_report = evaluate(n, q, sigma, r)
    factorized = factorized_report["joint_chi2"]
    assert isclose(direct, factorized, rel_tol=1e-11, abs_tol=1e-11)
    assert isclose(max_bias, factorized_report["max_joint_character_bias"],
                   rel_tol=1e-11, abs_tol=1e-11)
    print({"N": n, "q": q, "sigma": sigma, "slots": r,
           "direct_chi2": direct, "factorized_chi2": factorized,
           "direct_max_bias": max_bias,
           "factorized_max_bias": factorized_report["max_joint_character_bias"]})


if __name__ == "__main__":
    main()
