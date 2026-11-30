"""Exact checks for ring-lwe-luo-module-tower-interface-audit.md.

Uses only Python's standard library. All arithmetic is integral or in
F_5[X]/(X^8+1); no numerical lattice reduction is involved.
"""

from __future__ import annotations

import json
from math import gcd, sqrt


def bareiss_det(matrix: list[list[int]]) -> int:
    """Fraction-free determinant of a small square integer matrix."""
    a = [row[:] for row in matrix]
    size = len(a)
    sign = 1
    prior = 1
    for k in range(size - 1):
        if a[k][k] == 0:
            pivot = next((r for r in range(k + 1, size) if a[r][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % prior == 0
                a[i][j] = numerator // prior
        for i in range(k + 1, size):
            a[i][k] = 0
        prior = pivot
    return sign * a[-1][-1]


def module_basis(n: int, q: int, a: int, orthogonal_lines: bool) -> list[list[int]]:
    """Columns are shifts of (1,a),(0,q) or (1,a),q(-a,1)."""
    out = [[0 for _ in range(2 * n)] for _ in range(2 * n)]
    for j in range(n):
        out[j][j] = 1
        out[n + j][j] = a
        if orthogonal_lines:
            out[j][n + j] = -q * a
            out[n + j][n + j] = q
        else:
            out[n + j][n + j] = q
    return out


def polynomial_mul(u: tuple[int, ...], v: tuple[int, ...], q: int) -> tuple[int, ...]:
    n = len(u)
    assert len(v) == n
    out = [0] * n
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            k = i + j
            out[k % n] = (out[k % n] + (1 if k < n else -1) * x * y) % q
    return tuple(out)


def polynomial_power(base: tuple[int, ...], exponent: int, q: int) -> tuple[int, ...]:
    result = (1,) + (0,) * (len(base) - 1)
    while exponent:
        if exponent & 1:
            result = polynomial_mul(result, base, q)
        base = polynomial_mul(base, base, q)
        exponent >>= 1
    return result


def main() -> None:
    examples = []
    for n, q, a in [(4, 5, 1), (4, 17, 16)]:
        d = 1 + a * a
        assert gcd(q, d) == 1
        det_m = abs(bareiss_det(module_basis(n, q, a, False)))
        det_s = abs(bareiss_det(module_basis(n, q, a, True)))
        assert det_m == q**n
        assert det_s == (q * d) ** n
        assert det_s // det_m == d**n
        examples.append(
            {
                "N": n,
                "q": q,
                "a": a,
                "det_M": det_m,
                "det_orthogonal_sum": det_s,
                "index": det_s // det_m,
                "line_only_ratio_lower_bound": sqrt(d / 2),
            }
        )

    # ξ_7 = 1+X+X²+X³-X⁵-X⁶-X⁷ in F_5[X]/(X⁸+1).
    xi7 = (1, 1, 1, 1, 0, 4, 4, 4)
    one = (1,) + (0,) * 7
    assert polynomial_power(xi7, 13, 5) == (3,) + (0,) * 7
    assert polynomial_power(xi7, 26, 5) == (4,) + (0,) * 7
    assert polynomial_power(xi7, 52, 5) == one
    assert polynomial_power(xi7, 4, 5) != one
    assert all(polynomial_power(xi7, 2**b, 5) != one for b in range(1, 16))

    q_mlkem = 3329
    root = 2699
    xi7_at_root = sum(c * pow(root, j, q_mlkem) for j, c in enumerate((1, 1, 1, 1, 0, -1, -1, -1))) % q_mlkem
    assert pow(root, 8, q_mlkem) == q_mlkem - 1
    assert xi7_at_root == 183
    assert pow(xi7_at_root, 104, q_mlkem) == q_mlkem - 1
    assert pow(xi7_at_root, 208, q_mlkem) == 1
    assert pow(xi7_at_root, 16, q_mlkem) != 1

    print(json.dumps({"modules": examples, "xi7_order_mod_5": 52, "xi7_order_mod_3329_component": 208}, indent=2))


if __name__ == "__main__":
    main()
