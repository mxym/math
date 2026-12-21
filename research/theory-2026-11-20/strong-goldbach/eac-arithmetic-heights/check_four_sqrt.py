"""Exact signature enumeration and series rank certificates for FourSqrt.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def require(ok):
    if not ok:
        raise ArithmeticError("failed certificate")


def row_shapes(size):
    return [t for t in product(range(7), repeat=size) if 2 <= sum(t) <= 6]


def common_tests(A, w):
    if min(w) < F(1, 6) or max(w) > F(1, 2):
        return False
    if len(set(tuple(v % 2 for v in row) for row in A)) < 4:
        return False
    require(all(sum(v * q for v, q in zip(row, w)) == 1 for row in A))
    for i, j in combinations(range(4), 2):
        t = max(w[i], w[j])
        shared = sum(min(a, b) * q for a, b, q in zip(A[i], A[j], w))
        support = sum(q for a, b, q in zip(A[i], A[j], w) if a != b)
        if shared >= t or support + t < 1:
            return False
        if gcd(*(a - b for a, b in zip(A[i], A[j]))) > 1:
            return False
        if w[i] * (w[i] / w[j]).denominator < 1 - max(w):
            return False
    return True


def signatures():
    pairs = row_shapes(2)
    triples = row_shapes(3)
    for e in range(3, 7):
        y = F(1, e)
        for g, h in pairs:
            if not h:
                continue
            for k, l, m in triples:
                det = h * k - g * m
                if not det:
                    continue
                x = (h - m - h * l * y) / det
                r = (1 - g * x) / h
                if x < F(1, 6) or r < max(x, y) or r > F(1, 2):
                    continue
                for i, j, f in triples:
                    if not f:
                        continue
                    s = (1 - i * x - j * y) / f
                    if s < max(x, y) or (m and r > s) or x + y < 1 - s:
                        continue
                    A = ((0, e, 0, 0), (g, 0, h, 0), (i, j, 0, f), (k, l, m, 0))
                    w = (x, y, r, s)
                    if common_tests(A, w):
                        yield "A", A, w

    for g, h in pairs:
        if not h:
            continue
        for i, j in pairs:
            for k, l, m in triples:
                C, B, H = h * k - m * g, h * l, h - m
                det = i * B - j * C
                if not det:
                    continue
                x, y = F(B - j * H, det), F(i * H - C, det)
                z = (1 - g * x) / h
                if min(x, y) < F(1, 6) or z < max(x, y) or z > F(1, 2):
                    continue
                for e, f in pairs:
                    if not f:
                        continue
                    t = (1 - e * y) / f
                    if t < z or x + y < 1 - t:
                        continue
                    A = ((0, e, 0, f), (g, 0, h, 0), (i, j, 0, 0), (k, l, m, 0))
                    w = (x, y, z, t)
                    if common_tests(A, w):
                        yield "B", A, w


def inverse(A):
    n = len(A)
    rows = [list(map(F, row)) + [F(i == j) for j in range(n)]
            for i, row in enumerate(A)]
    for i in range(n):
        p = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[p] = rows[p], rows[i]
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [v - rows[j][i] * a for v, a in zip(rows[j], rows[i])]
    return [r[n:] for r in rows]


def mul(f, g, n):
    out = [F(0)] * (n + 1)
    for i, a in enumerate(f[:n + 1]):
        if a:
            for j, b in enumerate(g[:n + 1 - i]):
                if b:
                    out[i + j] += a * b
    return out


def monomial(e, ys, n):
    p = [F(1)] + [F(0)] * n
    for j, exp in enumerate(e):
        for _ in range(exp):
            p = mul(p, ys[j], n)
    return p


def jets(A, d, D, n):
    inv = inverse(A)
    ys = [[F(1)] + [F(0)] * n for _ in A]
    for t in range(1, n + 1):
        rhs = []
        for i, row in enumerate(A):
            c = monomial(row, ys, t)[t]
            if t >= D - d[i]:
                c += ys[i][t - D + d[i]]
            rhs.append(-c)
        for i in range(4):
            ys[i][t] = sum(b * a for b, a in zip(inv[i], rhs))
    for i, row in enumerate(A):
        poly = monomial(row, ys, n)
        for t in range(D - d[i], n + 1):
            poly[t] += ys[i][t - D + d[i]]
        require(poly == [1] + [0] * n)
    return ys


def certificate(A, w, height=44, tail=6):
    D = lcm(*(q.denominator for q in w))
    d = [int(q * D) for q in w]
    n = height + tail
    ys = jets(A, d, D, n)
    terms = sorted((sum(a * b for a, b in zip(d, e)), e)
                   for e in product(*(range(height // v + 1) for v in d)))
    pivots = {}
    for degree, e in terms:
        if degree > height:
            break
        shift = height - degree
        col = [F(0)] * shift + monomial(e, ys, degree + tail)
        for i in range(n + 1):
            if not col[i]:
                continue
            if i > height:
                return D, degree, i - height, col[i]
            if i not in pivots:
                pivots[i] = [v / col[i] for v in col]
                break
            col = [v - col[i] * b for v, b in zip(col, pivots[i])]
    raise ArithmeticError(("no vanishing polynomial", A, w))


if __name__ == "__main__":
    total = {"A": 0, "B": 0}
    for case, A, w in signatures():
        D, height, first, coeff = certificate(A, w)
        print(case, " ".join("".join(map(str, row)) for row in A),
              "D", D, "height", height, "first", first, "coefficient", coeff)
        total[case] += 1
    print(total)
