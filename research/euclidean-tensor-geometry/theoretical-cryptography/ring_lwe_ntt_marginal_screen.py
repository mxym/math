"""Reproducible finite Fourier-bias screen for split cyclotomic Ring-LWE.

The Poisson-summation theta series is truncated at j=-4,...,4. For sigma >=
1.5, the omitted terms have negligible absolute size for the cases below.
This script measures one NTT error coordinate, not the full error vector.
"""

from __future__ import annotations

from math import ceil, exp, log, pi, sqrt


def primitive_2n_root(n: int, q: int) -> int:
    assert n > 0 and n & (n - 1) == 0
    assert (q - 1) % (2 * n) == 0
    return next(x for x in range(2, q) if pow(x, n, q) == q - 1)


def log_discrete_gaussian_character(residue: int, q: int, sigma: float) -> float:
    x = residue / q
    numerator = sum(exp(-pi * sigma * sigma * (x - j) ** 2)
                    for j in range(-4, 5))
    denominator = sum(exp(-pi * sigma * sigma * j * j)
                      for j in range(-4, 5))
    return log(numerator / denominator)


def direct_marginal_tv(powers: list[int], q: int, sigma: float) -> float:
    # A separate cyclic-convolution check, with an 8 sigma cutoff. It is
    # numerically useful until the TV approaches double-precision roundoff.
    cutoff = ceil(8 * sigma)
    weights = [(e, exp(-pi * e * e / (sigma * sigma)))
               for e in range(-cutoff, cutoff + 1)]
    mass = sum(weight for _, weight in weights)
    distribution = [0.0] * q
    distribution[0] = 1.0
    for power in powers:
        updated = [0.0] * q
        for residue, probability in enumerate(distribution):
            for error, weight in weights:
                updated[(residue + power * error) % q] += probability * weight / mass
        distribution = updated
    return 0.5 * sum(abs(probability - 1 / q) for probability in distribution)


def inspect(n: int, q: int, sigma: float) -> dict[str, float | int]:
    alpha = primitive_2n_root(n, q)
    powers = [pow(alpha, k, q) for k in range(n)]
    log_phi = [0.0] * q
    for t in range(1, q):
        log_phi[t] = sum(log_discrete_gaussian_character(t * power % q, q, sigma)
                         for power in powers)
    max_log = max(log_phi[1:])
    # Parseval: TV(P_E, uniform) <= 1/2 sqrt(sum_{t != 0} |Phi(t)|^2).
    parseval_tv_bound = 0.5 * sqrt(sum(exp(2 * x) for x in log_phi[1:]))
    # Multiplication of t by alpha permutes the half-orbit up to signs.
    # A symmetric Gaussian characteristic is unchanged by those signs.
    max_coset_deviation = max(abs(log_phi[t] - log_phi[t * alpha % q])
                              for t in range(1, q))
    assert max_coset_deviation < 1e-10
    answer = {
        "N": n, "q": q, "sigma": sigma, "alpha": alpha,
        "max_log10_fourier_bias": max_log / log(10),
        "parseval_tv_upper_bound": parseval_tv_bound,
        "correlation_inverse_bias_squared_log10": -2 * max_log / log(10),
        "max_coset_log_deviation": max_coset_deviation,
    }
    if n <= 16:
        direct_tv = direct_marginal_tv(powers, q, sigma)
        assert direct_tv <= parseval_tv_bound + 1e-12
        answer["direct_marginal_tv"] = direct_tv
    return answer


if __name__ == "__main__":
    for case in ((4, 17, 1.5), (8, 97, 2.0),
                 (16, 193, 3.0), (32, 257, 3.5)):
        print(inspect(*case))
