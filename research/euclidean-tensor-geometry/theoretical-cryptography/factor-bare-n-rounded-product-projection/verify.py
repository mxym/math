"""Finite mathematical fixtures only; no supplied input or factoring routine."""
from fractions import Fraction as F
from itertools import product
from math import prod


def log1to2(z, error):
    """Rational enclosure, z in [1,2]."""
    assert 1 <= z <= 2 and error > 0
    w = (z - 1) / (z + 1)
    total, term, j = F(0), w, 0
    while True:
        tail = 2 * term / ((2 * j + 1) * (1 - w * w))
        if tail <= error:
            return total, total + tail
        total += 2 * term / (2 * j + 1)
        term *= w * w
        j += 1


def log_bounds(z, bits):
    assert z > 0
    if z < 1:
        lo, hi = log_bounds(1 / z, bits)
        return -hi, -lo
    k = z.numerator.bit_length() - z.denominator.bit_length()
    if z < 1 << k:
        k -= 1
    z /= 1 << k
    err = F(1, 1 << (bits + (k + 2).bit_length()))
    lo, hi = log1to2(z, err)
    if k:
        lo2, hi2 = log1to2(F(2), err)
        lo, hi = lo + k * lo2, hi + k * hi2
    assert hi - lo <= F(1, 1 << bits)
    return lo, hi


def quotient_bounds(n, d):
    assert d[0] > 0
    values = [x / y for x, y in product(n, d)]
    return min(values), max(values)


# (4)--(6), checking a bounded handful of PoE centers that happen to be rational.
# An independent rational factor r is the tiny (nonzero allowed) residual multiplier.
nc = 0
for m in (8, 13, 101, 10**6 + 3):
    for frac in (F(0), F(1, 5), F(3, 4)):
        for other in (m, 3 * m + 1):
            U = (m + frac, F(other) + F(1, 11), F(2 * m) + F(1, 7))
            nn = m * other * 2 * m
            Phi = prod(U)
            dlo, dhi = log_bounds(Phi / nn, 48)
            assert 0 <= dlo <= dhi <= F(3, m)
            for lam in (-4, -1, 0, 1, 4):
                for r in (1 - F(1, 7 * m), F(1), 1 + F(2, 7 * m)):
                    elo, ehi = log_bounds(r, 48)
                    K = (m + 1) * (abs(lam) * dhi + max(abs(elo), abs(ehi)))
                    if K >= F(m + 1, 2):
                        continue
                    Y = U[0] * (nn / Phi)**lam / r
                    assert abs(Y - U[0]) <= 2 * K
                    assert abs(Y - m) <= 2 * K + 1
                    assert 1 < m < nn and nn % m == 0
                    nc += 1

# Exact fourth-power controls for the nonmonotone rounded product.
assert 3**4 <= 2 * 3**4 < 4**4
assert 7**4 <= F(3,4) * 8**4 < 8**4
assert (3 * 8, 3 * 7, 6 * 6) == (24, 21, 36)

# A canceled column and a near-one pivot. Hidden directions are not evaluated.
nm = 0
for A in (3, 20, 199, 10**8 + 123, (1 << 130) + 123):
    for J in (A*A, A*A + 1, 6*A*A//5, 3*A*A//2):
        W = A**4 // J
        N = A * J * W
        R = 1 << N.bit_length()
        b = F(R + 1, R)
        table = ((b, F(1)), (F(2), F(2)), (b**4 / 2, F(1, 2)))
        ag = tuple(prod(col) for col in zip(*table))
        assert ag == (b**5, F(1)) and table[0][0]**5 == ag[0]
        assert all(table[i][1] != 1 for i in (1, 2))
        assert A <= min(J, W)
        assert (A - 1)**5 < N <= A**5
        assert A**5 - F(3, 2)*A**3 < N
        assert N % A == 0 and 1 < A < N
        nm += 1

# Polynomials in the bit precision suffice even if the pivot log is tiny.
np = 0
for bits in (5, 17, 63, 127, 200):
    b = F((1 << bits) + 1, 1 << bits)
    for m in (-7, -2, 0, 1, 4):
        ell = log_bounds(b, 4 * bits + 100)
        rlo, rhi = quotient_bounds(log_bounds(b**m, 4 * bits + 100), ell)
        assert ell[0] > F(1, 1 << (bits + 1))
        assert rlo <= m <= rhi and rhi - rlo < F(1, 1 << 64)
        np += 1

# Cancellation test of the obstruction without an approximate floating exponent.
# t0=-delta/log pivot is in (-5/6,-2/3), also making the second center large.
nz = 0
for A in (256, 1024, 1 << 55, 1 << 100):
    c1, c2 = F(A) + F(1, 2), F(2*A) + F(3, 2)
    N = A * (2*A + 1)
    pivot = F(A + 1, A)
    prec = 4 * A.bit_length() + 80
    rlo, rhi = quotient_bounds(log_bounds(c1*c2/N, prec), log_bounds(pivot, prec))
    assert F(2, 3) < rlo <= rhi < F(5, 6)
    # 2**(-2/3)<2/3, and (2/pivot)**(2/3)>4/3.
    assert F(1, 4) < F(2, 3)**3
    assert (2/pivot)**2 > F(4, 3)**3
    assert c1 * F(2, 3) < F(3, 4) * A
    assert c2 * F(4, 3) > F(4, 3) * (2*A + 1)
    nz += 1
print("PASS: exact finite rounding / mixed directions / tiny pivots / cancellation =", nc, nm, np, nz)
