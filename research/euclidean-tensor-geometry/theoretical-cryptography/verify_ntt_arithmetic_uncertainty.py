"""Finite checks for the cyclotomic NTT arithmetic uncertainty bound.

For a nonzero Fourier vector with r nonzero slots, inverse-evaluate to a
coefficient vector v modulo q and take centered integer representatives.
The proof predicts ||v||_2 >= q**(1-r/N).  The N=4 run exhausts every
nonzero Fourier vector; the N=8 run exhausts supports of size one or two.
"""

from __future__ import annotations

from itertools import combinations, product
from math import exp, log, pi
import json

from ring_lwe_ntt_marginal_screen import primitive_2n_root


def centered(value: int, q: int) -> int:
    value %= q
    return value if value <= q // 2 else value - q


def negacyclic_matrix(coefficients: list[int]) -> list[list[int]]:
    n = len(coefficients)
    matrix = [[0] * n for _ in range(n)]
    for column in range(n):
        for k, value in enumerate(coefficients):
            position = column + k
            matrix[position % n][column] = value if position < n else -value
    return matrix


def bareiss_determinant(matrix: list[list[int]]) -> int:
    work = [row[:] for row in matrix]
    n = len(work)
    sign, prior = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if work[i][k] != 0), None)
        if pivot is None:
            return 0
        if pivot != k:
            work[pivot], work[k] = work[k], work[pivot]
            sign = -sign
        value = work[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = work[i][j] * value - work[i][k] * work[k][j]
                assert numerator % prior == 0
                work[i][j] = numerator // prior
            work[i][k] = 0
        prior = value
    return sign * work[n - 1][n - 1]


def inspect(n: int, q: int, max_support: int,
            check_sigma: float | None = None) -> list[dict[str, object]]:
    alpha = primitive_2n_root(n, q)
    roots = [pow(alpha, 2 * j + 1, q) for j in range(n)]
    if check_sigma is None:
        log_character = []
    else:
        denominator = sum(exp(-pi * check_sigma**2 * j**2) for j in range(-4, 5))
        log_character = [
            log(sum(exp(-pi * check_sigma**2 * (u / q - j)**2)
                    for j in range(-4, 5)) / denominator)
            for u in range(q)
        ]
    summaries: list[dict[str, object]] = []
    for r in range(1, max_support + 1):
        count = 0
        minimum_norm_squared = None
        minimizing_vector: list[int] = []
        determinant_checks = 0
        gaussian_bound_checks = 0
        for support in combinations(range(n), r):
            for values in product(range(1, q), repeat=r):
                v = [centered(sum(value * pow(roots[j], k, q)
                                  for j, value in zip(support, values)), q)
                     for k in range(n)]
                norm_squared = sum(value * value for value in v)
                # ||v||_2**N >= q**(N-r), without floating point.
                assert norm_squared ** (n // 2) >= q ** (n - r)
                if check_sigma is not None:
                    log_bias = sum(log_character[value % q] for value in v)
                    log_upper_bound = (-pi * check_sigma**2 / 32 * q**(-2 * r / n)
                                       + 3 * n * exp(-pi * check_sigma**2 / 2))
                    assert log_bias <= log_upper_bound + 1e-10
                    gaussian_bound_checks += 1
                if determinant_checks < 3:
                    det = bareiss_determinant(negacyclic_matrix(v))
                    assert det != 0
                    assert det % (q ** (n - r)) == 0
                    assert abs(det) <= norm_squared ** (n // 2)
                    determinant_checks += 1
                if minimum_norm_squared is None or norm_squared < minimum_norm_squared:
                    minimum_norm_squared = norm_squared
                    minimizing_vector = v
                count += 1
        summaries.append({"N": n, "q": q, "support": r, "vectors_checked": count,
                          "minimum_norm_squared": minimum_norm_squared or 0,
                          "minimizing_vector": minimizing_vector,
                          "determinant_checks": determinant_checks,
                          "gaussian_bound_checks": gaussian_bound_checks})
    return summaries


def check_halving_interface(n: int, q: int, c: int, d: int) -> dict[str, object]:
    assert c * c + d * d == q
    alpha = primitive_2n_root(n, q)
    roots = [pow(alpha, 2 * j + 1, q) for j in range(n)]
    inverse_n = pow(n, -1, q)
    frequencies = [inverse_n * (c + d * pow(root, -n // 2, q)) % q
                   for root in roots]
    complementary = [inverse_n * (c - d * pow(root, -n // 2, q)) % q
                     for root in roots]
    support = [j for j, value in enumerate(frequencies) if value]
    other_support = [j for j, value in enumerate(complementary) if value]
    assert len(support) == n // 2
    assert len(other_support) == n // 2
    assert set(support).isdisjoint(other_support)
    assert set(support) | set(other_support) == set(range(n))
    assert (-2 * c * d) % q != 0
    a = [(3 * k + 1) % q for k in range(n)]
    s = [(5 * k + 2) % q for k in range(n)]
    e = [(-1) ** k * (k + 1) for k in range(n)]
    multiplication = negacyclic_matrix(s)
    b = [(sum(multiplication[i][j] * a[j] for j in range(n)) + e[i]) % q
         for i in range(n)]

    def evaluate(coefficients: list[int], root: int) -> int:
        return sum(value * pow(root, k, q)
                   for k, value in enumerate(coefficients)) % q

    left = sum(frequencies[j] * evaluate(b, roots[j]) for j in support) % q
    right = (sum(frequencies[j] * evaluate(a, roots[j]) * evaluate(s, roots[j])
                 for j in support) + c * e[0] + d * e[n // 2]) % q
    assert left == right
    assert left == (c * b[0] + d * b[n // 2]) % q
    complementary_left = sum(complementary[j] * evaluate(b, roots[j])
                             for j in other_support) % q
    assert complementary_left == (c * b[0] - d * b[n // 2]) % q
    for lam, mu in ((1, 0), (0, 1), (1, 1), (1, -1)):
        combined_support = [j for j in range(n)
                            if (lam * frequencies[j] + mu * complementary[j]) % q]
        assert len(combined_support) == (n // 2 if lam == 0 or mu == 0 else n)
        combined = (lam * left + mu * complementary_left) % q
        coefficient_noise = c * (lam + mu) * e[0] + d * (lam - mu) * e[n // 2]
        secret_term = (combined - coefficient_noise) % q
        expected_term = sum((lam * frequencies[j] + mu * complementary[j])
                            * evaluate(a, roots[j]) * evaluate(s, roots[j])
                            for j in combined_support) % q
        assert secret_term == expected_term
    return {"N": n, "q": q, "sum_of_squares": [c, d],
            "frequency_support": len(support),
            "complementary_support": len(other_support),
            "identity_verified": True}


if __name__ == "__main__":
    print(json.dumps({"uncertainty": inspect(4, 17, 4, 3.0) + inspect(8, 97, 2),
                      "halving": [check_halving_interface(4, 17, 4, 1),
                                  check_halving_interface(8, 97, 9, 4)]}, indent=2))
