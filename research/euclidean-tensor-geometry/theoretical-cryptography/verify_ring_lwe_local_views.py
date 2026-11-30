"""Exact finite checks for ring-lwe-local-view-independence.md.

Only standard-library integer arithmetic is used. The N=8 check enumerates
every square minor of the constructed negacyclic multiplication matrix.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations, product
import json


def negacyclic_matrix(secret: tuple[int, ...], q: int) -> list[list[int]]:
    n = len(secret)
    out = [[0] * n for _ in range(n)]
    for column in range(n):
        for k, value in enumerate(secret):
            position = column + k
            out[position % n][column] = (value if position < n else -value) % q
    return out


def determinant_mod(matrix: list[list[int]], rows: tuple[int, ...], columns: tuple[int, ...], q: int) -> int:
    size = len(rows)
    work = [[matrix[i][j] % q for j in columns] for i in rows]
    det = 1
    for k in range(size):
        pivot = next((i for i in range(k, size) if work[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            work[pivot], work[k] = work[k], work[pivot]
            det = -det
        value = work[k][k]
        det = det * value % q
        inverse = pow(value, -1, q)
        for i in range(k + 1, size):
            factor = work[i][k] * inverse % q
            for j in range(k, size):
                work[i][j] = (work[i][j] - factor * work[k][j]) % q
    return det % q


def cauchy_secret(n: int, q: int) -> tuple[int, tuple[int, ...], list[list[int]]]:
    assert (q - 1) % (2 * n) == 0
    alpha = next(x for x in range(2, q) if pow(x, n, q) == q - 1 and pow(x, 2 * n, q) == 1)
    omega = alpha * alpha % q
    secret = tuple(pow(alpha, k, q) * pow((pow(omega, k, q) - alpha) % q, -1, q) % q for k in range(n))
    matrix = negacyclic_matrix(secret, q)
    for i in range(n):
        for j in range(n):
            # M = D H D^{-1}, H_ij = 1/(omega^(i-j)-alpha).
            denominator = (pow(omega, (i - j) % n, q) - alpha) % q
            expected = pow(alpha, i, q) * pow(denominator, -1, q) * pow(pow(alpha, j, q), -1, q) % q
            assert matrix[i][j] == expected
    return alpha, secret, matrix


def count_zero_minors(matrix: list[list[int]], q: int) -> list[dict[str, int]]:
    n = len(matrix)
    result = []
    for size in range(1, n + 1):
        choices = list(combinations(range(n), size))
        zeros = sum(determinant_mod(matrix, rows, columns, q) == 0
                    for rows in choices for columns in choices)
        result.append({"size": size, "total": len(choices) ** 2, "zero": zeros})
    return result


def exact_local_failure_and_uniformity() -> dict[str, int]:
    # N=4, q=17, S={0,1}, T={0}. Enumerate every secret.
    n, q = 4, 17
    failures = 0
    for secret in product(range(q), repeat=n):
        matrix = negacyclic_matrix(secret, q)
        if all(determinant_mod(matrix, (0, 1), pair, q) == 0
               for pair in combinations((1, 2, 3), 2)):
            failures += 1
    assert failures == q * q

    # For a good secret, condition on a_0=7. The q^3 possible remaining
    # public coordinates map equally to all q^2 response pairs, even after
    # adding fixed error coordinates (1,-1).
    secret = (1, 2, 3, 4)
    matrix = negacyclic_matrix(secret, q)
    counts: Counter[tuple[int, int]] = Counter()
    for tail in product(range(q), repeat=n - 1):
        a = (7, *tail)
        pair = ((sum(matrix[0][j] * a[j] for j in range(n)) + 1) % q,
                (sum(matrix[1][j] * a[j] for j in range(n)) - 1) % q)
        counts[pair] += 1
    assert len(counts) == q * q
    assert set(counts.values()) == {q}
    return {"N": n, "q": q, "fixed_S_T_rank_failures": failures,
            "all_secrets": q**n, "outputs_per_pair_given_a0": q}


def main() -> None:
    constructions = []
    for n, q in ((4, 17), (8, 97)):
        alpha, secret, matrix = cauchy_secret(n, q)
        counts = count_zero_minors(matrix, q)
        assert all(row["zero"] == 0 for row in counts)
        constructions.append({"N": n, "q": q, "alpha": alpha,
                              "secret": secret, "minors": counts})
    print(json.dumps({"cauchy_negacyclic": constructions,
                      "local_view": exact_local_failure_and_uniformity()}, indent=2))


if __name__ == "__main__":
    main()
