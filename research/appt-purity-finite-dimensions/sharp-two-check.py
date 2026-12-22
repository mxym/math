"""Exact integer cover for the two largest negative eigenvalues, equal weights."""

from math import isqrt

U = 10**10
C = isqrt(U**2 // 2)  # C/U <= 1/sqrt(2) < (C+1)/U
K = U - C


def excluded(h, H, z, Z, d, D):
    # Lowercase variables are lower endpoints, uppercase are upper endpoints.
    # All box coordinates are in units of 1/U.
    if 2 * Z * (U - 2 * h) < 2 * (d * U + d * d + h * h) or 4 * z + 6 * h > U:
        return 1
    a, A = U // 2 - H, U // 2 - h
    P2 = U**2 // 8 - h * h // 2 + A * Z
    P = isqrt(P2) + 1
    if 2 * P2 < (U // 2 + d) ** 2:
        return 1

    # The scaled first-row inequality. Both sides are in units of 1/U^4.
    rhs = (H * H + 2 * Z * Z - d * d) * U**2
    rhs += ((C + 1) * (4 * K * U + K * K) * D * H + U - 1) // U
    rhs += 4 * K * D * max(0, U * P - C * (U // 2 + d))
    if C * h * U**2 // 4 > rhs:
        return 2

    w = U // 2 - D
    F = max(0, C * (U // 2 - H + 2 * z) - P * U)  # F/U^2 <= f
    if w * F > U * (U // 4 + H // 2 + 1 - z) ** 2:
        return 3

    # cap/U^2 bounds a^2+b^2+t^2-c(q^2+w^2) from above.
    s = C * (U**2 // 2 + 2 * d * d) // U
    cap = 3 * U**2 // 8 - h * U // 2 + (3 * H * H + 1) // 2 + 2 * Z * Z - s
    if cap * U < w * F:
        return 4
    g = (H * U + U // 2 + H - 1) // (U // 2 + H)
    u = max(0, U // 2 - isqrt(g * U) - 1)
    gain = (C + a - U) ** 2 * w * u // ((U - a) * U)
    if cap * U < w * F + gain * U:
        return 5
    return 0


def main():
    stack = [(0, 147 * U // 1000, U // 1000, U // 4, 0, 208 * U // 1000)]
    counts = [0] * 6
    while stack:
        box = stack.pop()
        i = excluded(*box)
        counts[i] += 1
        if i:
            continue
        j = max((0, 2, 4), key=lambda k: box[k + 1] - box[k])
        mid = (box[j] + box[j + 1]) // 2
        if not box[j] < mid < box[j + 1]:
            raise ArithmeticError(box)
        stack.extend((box[:j + 1] + (mid,) + box[j + 2:],
                      box[:j] + (mid,) + box[j + 1:]))
    print("Denominator", U)
    print("Exclusions by test", counts[1:])
    print("PASS. Boxes", sum(counts), "excluded leaves", sum(counts[1:]))


if __name__ == "__main__":
    main()
