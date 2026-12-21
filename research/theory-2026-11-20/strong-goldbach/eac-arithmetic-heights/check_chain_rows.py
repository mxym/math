"""Exact residual exponent lists for ChainRows.md."""
from itertools import combinations
from math import gcd

from check_four_sqrt import F, certificate, require


def tests(A, w):
    x, y, r, s = w
    e, g, h, f, k = A[0][1], A[1][0], A[1][2], A[2][3], A[3][0]
    require(all(sum(t*u for t, u in zip(row, w)) == 1 for row in A))
    if min(r, s) < max(x, y) or max(r, s) < F(1, 2) or x == y:
        return False
    if x+y <= 1-s or k*x <= 1-s:
        return False
    if f == 1:
        v = 1-s
        if x+y+max(v+x, r) <= 1:
            return False
        if h == 1 and x+y+max(g*x+v+x, y) <= 1:
            return False
    for p, q in combinations(range(4), 2):
        t = max(w[p], w[q])
        shared = sum(min(a, b)*u for a, b, u in zip(A[p], A[q], w))
        support = sum(u for a, b, u in zip(A[p], A[q], w) if a != b)
        if shared >= t or support + t <= 1:
            return False
        d = gcd(*(a-b for a, b in zip(A[p], A[q])))
        if d > 1 and t <= 1-F(1, d):
            return False
    return True


def remaining(multiple):
    limit = 5 if multiple else 15
    for e in range(3, limit+1):
        y = F(1, e)
        for ell in range(e):
            for k in range(2, limit-ell+1):
                x = (1-ell*y)/k
                if min(x, y) <= F(1, limit+1) or (not multiple and x >= y):
                    continue
                for h in range(1, (1 if multiple else limit)+1):
                    for g in range(max(0, 2-h), limit-h+1):
                        r = (1-g*x)/h
                        if r < max(x, y):
                            continue
                        for f in range(2 if multiple else 1, (limit if multiple else 1)+1):
                            for i in range(0 if multiple else 1, limit-f+1):
                                for j in range((limit-f-i if multiple else 0)+1):
                                    s = (1-i*x-j*y)/f
                                    A = ((0, e, 0, 0), (g, 0, h, 0),
                                         (i, j, 0, f), (k, ell, 0, 0))
                                    w = x, y, r, s
                                    if tests(A, w):
                                        yield A, w


def check(multiple):
    count = 0
    levels = []
    for A, w in remaining(multiple):
        for height in (20, 44, 72, 110):
            try:
                D, level, order, coeff = certificate(A, w, height, 8)
                break
            except ArithmeticError as error:
                if error.args[0][0] != "no vanishing polynomial":
                    raise
        else:
            raise ArithmeticError(("missing certificate", A, w))
        require(order > 0 and coeff != 0)
        print(A, D, level, order, coeff)
        count += 1
        levels.append(level)
    print("multiple", multiple, "count", count, "max level", max(levels))
    return count


if __name__ == "__main__":
    require(check(True) == 8)
    require(check(False) == 136)
