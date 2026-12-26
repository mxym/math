"""Finite algebra checks for the generator shift in proof.md.

All variables are exact integers in the polynomial certificates. Each
cleared identity has degree at most two separately in each variable.
Agreement on a three-point grid in each variable proves the identity
by repeated univariate interpolation. No numerical sampling is required.
"""

from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O so assertions are checked")


def parallel_shift():
    # x = delta*h, U = s'+c*t', v = t', b = d' dot e, q = q(t,s).
    # Multiply both coordinates by q to clear h'/h = b*U/q.
    # Rows below also cover q=0 as formal polynomial evaluations.
    for x, U, v, b, q in product((-1, 0, 1), repeat=5):
        shifted = (q * U + x * b * U, q * (q + x * b) * v)
        target = ((q + x * b) * U, (q + x * b) * q * v)
        assert shifted == target


def contact_determinant():
    # At contact q2=q+x*b, s'=m and t'=v at the first point, s'=n and
    # t'=w at the second. The tangent columns in the common (d,e) frame
    # have determinant det. J is the Jacobian determinant in (t,s) of
    # the two matching equations, multiplied by q.
    for x, b, q, c, m, v, n, w in product((-1, 0, 1), repeat=8):
        U = m + c * v
        det = U * (q + x * b) * w - (n + c * w) * q * v
        J = -q * v * n + (q * m + x * b * U) * w
        assert J == det


if __name__ == "__main__":
    parallel_shift()
    contact_determinant()
    print("Generator shift and contact determinant identities verified")
