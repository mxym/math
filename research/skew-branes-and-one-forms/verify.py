"""Exact finite algebra checks for proof.md. Standard-library Python 3.

The differential topology, strict convexity arguments, movement of circles
and global existence arguments are in the text.
"""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O so assertions are checked")


def mat(n, f):
    return tuple(tuple(f(i, j) for j in range(n)) for i in range(n))


def transpose(A):
    return tuple(zip(*A))


def product_matrix(A, B):
    n = len(A)
    return mat(n, lambda i, j: sum(A[i][k] * B[k][j] for k in range(n)))


def symmetric_test(n):
    # Equations saying B L is symmetric for every symmetric L. Reduce
    # over Q and check that the solution space consists of scalars.
    basis = [mat(n, lambda i, j: int((i, j) == (r, s)))
             for r, s in product(range(n), repeat=2)]
    syms = [mat(n, lambda i, j: int((i, j) in [(r, s), (s, r)]))
            for r in range(n) for s in range(r, n)]
    equations = []
    for L in syms:
        assert transpose(L) == L
        images = [product_matrix(B, L) for B in basis]
        for i in range(n):
            for j in range(i):
                row = [Q(A[i][j] - A[j][i]) for A in images]
                assert sum(row[i * n + i] for i in range(n)) == 0
                equations.append(row)
    pivots = {}
    for row in equations:
        for i in range(n * n):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = [x / row[i] for x in row]
                break
            row = [x - row[i] * y for x, y in zip(row, pivots[i])]
    assert len(pivots) == n * n - 1


def affine_pair_checks():
    # Check the product-rule reductions componentwise on polynomial grids.
    # For the scalar case S=(1+b)A/2, R=(1-b)A/2.
    for b, A, dG, dphi in product(
            [-1, -Q(1, 2), 0, Q(1, 2), 1], range(3), range(-2, 3), range(-2, 3)):
        S, R = (1 + b) * Q(A, 2), (1 - b) * Q(A, 2)
        assert S * (dG + dphi) - R * (-dG + dphi) == A * (dG + b * dphi)
    # For equal operators the ambient linear derivative cancels.
    for S, P, Q0, dG, dsigma, ambient in product(range(-1, 2), repeat=6):
        at_p = S * (dG + P * dsigma) + ambient
        at_q = S * (-dG - Q0 * dsigma) + ambient
        assert at_p - at_q == 2 * S * (dG + Q(P + Q0, 2) * dsigma)


def correction_check():
    # Equality of degree-at-most-two polynomials in each of x, C and e
    # follows from three distinct rational values in each variable.
    for x, C, e in product([Q(0), Q(1, 3), Q(1)], repeat=3):
        assert x*x - e*C*x == (x - e*C/2)**2 - e**2*C**2/4


if __name__ == "__main__":
    for n in (1, 2, 3, 5):
        symmetric_test(n)
    print("Scalar-operator test matrices passed for dimensions 1, 2, 3 and 5")
    affine_pair_checks()
    print("Scalar and equal-operator reductions passed")
    correction_check()
    print("Completing the square in the flat-direction estimate passed")
