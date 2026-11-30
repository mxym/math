#!/usr/bin/env python3
"""Finite arithmetic checks for the two stated distribution interfaces.

These checks do not sample an LWE instance or certify computational hardness.
"""

from collections import Counter
from decimal import Decimal, localcontext
from itertools import product


def spherical_bounds():
    print("SPECTRAL SPHERICALIZATION")
    with localcontext() as ctx:
        ctx.prec = 80
        two = Decimal(2)
        for n, m, delta, displayed in (
            (64, 1000, Decimal("0.01"), Decimal("94.57")),
            (1024, 16384, Decimal("0.001"), Decimal("1203.39")),
        ):
            dimensions = Decimal(n * m)
            v_over_L = dimensions.sqrt() / (two * two.sqrt() * delta)
            beta_over_sqrt_L = v_over_L.sqrt()  # alpha = 0
            x = 1 / v_over_L
            exact_kl = dimensions / two * (x - (1 + x).ln())
            pinsker = (exact_kl / two).sqrt()
            # Product-Gaussian Bhattacharyya coefficient, then TV <= sqrt(1-BC^2).
            log_bc = dimensions * ((1 + x).ln() / 4 - (1 + x / 2).ln() / 2)
            hellinger_tv = (1 - (2 * log_bc).exp()).sqrt()
            assert abs(beta_over_sqrt_L - displayed) < Decimal("0.005")
            assert pinsker <= delta
            assert hellinger_tv <= delta
            print(
                f"n={n} m={m} delta={delta}: "
                f"beta/sqrt(L)={beta_over_sqrt_L:.5f}, "
                f"Pinsker={pinsker:.8f}, Hellinger={hellinger_tv:.8f}"
            )

        # The negative side needs the extra 1/(1-rho) in the centered bound.
        rho = Decimal("0.8")
        for x in (Decimal("-0.8"), Decimal("-0.5"), Decimal("0"),
                  Decimal("0.25"), Decimal("4")):
            assert x - (1 + x).ln() <= x * x / (2 * (1 - rho))
    print("PASS: Gaussian KL, both TV bounds, and centered inequality")


def kernel_batch():
    print("PUBLIC KERNEL ELIMINATION")
    q = 5
    a_drop = (1, 2, 3)
    U = ((-2, 1, 0), (-3, 0, 1))
    assert all(sum(u_i * a_i for u_i, a_i in zip(row, a_drop)) % q == 0
               for row in U)
    counts = Counter(
        tuple(sum(u_i * a_i for u_i, a_i in zip(row, a_keep)) % q
              for row in U)
        for a_keep in product(range(q), repeat=3)
    )
    assert len(counts) == q * q and set(counts.values()) == {q}

    # Covariance H=UU^T has eigenvalues 1 and 14.  Adding C=14I-H
    # gives exactly 14I, with C positive semidefinite and correlated rows.
    H = tuple(tuple(sum(U[a][i] * U[b][i] for i in range(3))
                    for b in range(2)) for a in range(2))
    assert H == ((5, 6), (6, 10))
    C = ((14 - H[0][0], -H[0][1]), (-H[1][0], 14 - H[1][1]))
    assert C == ((9, -6), (-6, 4))
    assert C[0][0] >= 0 and C[1][1] >= 0
    assert C[0][0] * C[1][1] - C[0][1] * C[1][0] == 0
    assert all(H[a][b] + C[a][b] == (14 if a == b else 0)
               for a in range(2) for b in range(2))

    # A modulo-q zero vector is a kernel vector, but cannot give a
    # uniform kept coefficient.  This tests the missing surjectivity condition.
    collapsed = tuple(sum(q * a_i for a_i in a_keep[:1]) % q
                      for a_keep in product(range(q), repeat=3))
    assert set(collapsed) == {0}

    # A fixed unimodular row u=(1,-1,0) has kernel probability 1/q
    # for one random dropped column.  Duplicate rows make L(u)=2
    # independent of the number of appended, unused input rows.
    successes = sum(1 for a in product(range(q), repeat=3) if a[0] == a[1])
    assert successes == q * q
    assert 2 < 1000 * q ** (2 / 1000)
    print("PASS: exact coefficient uniformity, covariance padding, and kernel count")


def shared_prior_obstruction():
    print("SHARED PRIOR")
    H = ((5, 6), (6, 10))
    # A fixed public matrix C cannot make both X=1 and X=2 produce
    # a scalar covariance: their difference is H, which is not scalar.
    assert H[0][1] != 0
    assert H[0][0] != H[1][1]
    # Even for one output (H scalar), two latent widths cannot both
    # become one fixed width under the same public additive variance.
    c = 5
    assert 1 * c != 2 * c
    print("PASS: fixed public padding cannot erase a nondegenerate latent width")


if __name__ == "__main__":
    spherical_bounds()
    kernel_batch()
    shared_prior_obstruction()
