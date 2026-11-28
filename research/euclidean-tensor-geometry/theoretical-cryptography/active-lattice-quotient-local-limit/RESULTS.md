# Finite checks

Run with Python 3:

    python3 -B check_conditioned_quotients.py
    python3 -B check_deletion_envelopes.py
    python3 -B check_information_limits.py

Expected stdout:

    conditioned panels / branches / evaluated masses / pair checks / mixed quotients: 14 444 1333 294 8
    activity panels / deletion panels / exact residue characters / anisotropic peaks: 40 200 600 4
    entropy panels / joint masses / exact powers / scale sanity / divergence bounds: 24 2592 72 18 100

The first check independently convolves complete finite laws, then reconstructs them by actual coset conditioning and defective letters. It checks the activity estimates and the simultaneous free-and-torsion quotient example. The other check uses pair covariance determinants, exact residue characters and finite point-probability tables after different deletions, including singular tails. It also tests central probabilities for widely separated active-coordinate variances. All calculations in these two scripts are rational.

The third script checks exact power sums, peaks and centered second moments of finite mixed-quotient anisotropic panels with genuine physical shifts. It also checks rational lower bounds for the all-success contribution for twenty Rényi orders above one. Its separate Gaussian-constant sanity panel uses floating-point binomial masses for six entropy orders, including below one and infinity. The checks are not substitutes for the asymptotic proofs.
