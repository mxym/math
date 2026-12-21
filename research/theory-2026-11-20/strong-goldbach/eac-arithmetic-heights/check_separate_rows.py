"""Rational vanishing-polynomial checks for the remaining pure third rows."""
from check_four_sqrt import F, certificate, require


def pure_third():
    # a^3 = N-c, c^2 = N-b, y > 1/6
    for m in (0, 1):
        for k in range(3):
            for ell in range(1, 6):
                if k + ell + m < 2:
                    continue
                y = (1 - F(k, 3) - F(m, 2)) / ell
                if not F(1, 6) < y <= F(1, 2):
                    continue
                for e in (1, 2):
                    if e*y > F(1, 2):
                        continue
                    A = ((0, e, 0, 1), (0, 0, 2, 0), (3, 0, 0, 0),
                         (k, ell, m, 0))
                    w = (F(1, 3), y, F(1, 2), 1 - e*y)
                    yield A, w


def check(cases, height, tail):
    count = 0
    for A, w in cases:
        require(all(sum(t*u for t, u in zip(row, w)) == 1 for row in A))
        D, level, order, coeff = certificate(A, w, height, tail)
        require(order > 0 and coeff != 0)
        print(A, D, level, order, coeff)
        count += 1
    return count


if __name__ == "__main__":
    require(check(pure_third(), 72, 6) == 13)
