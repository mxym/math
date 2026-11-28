# Exact finite checks

Run with standard-library Python:

    python3 -B check_flag_coefficients.py
    python3 -B check_direct_covariances.py

Expected stdout, respectively:

    group panels / quota constants / flag entries / tied panels: 128 223 4880 61
    direct covariance / chart invariance panels / moment phase samples: 40 40 80

The first check independently enumerates minimum colored bases and verifies their leading coefficient ratios against the compressed determinant in adapted rational coordinates. The second computes covariances directly from conditional means, verifies exact chart-invariant generalized coefficients, and checks the two-flag-matching and rank-one moment-switch examples at finite parameters. The moment samples use integer orders within the proved positive-real range. These finite checks do not replace the general proofs.
