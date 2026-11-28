# Exact finite checks

Run independently with Python 3:

    python3 -B check_fibre_covariance.py
    python3 -B check_determinant_squares.py

Expected stdout:

    letters / atoms / two-chart ideal panels: 224 3 14
    square panels / equalities / shared atoms / modular laws / rounded comparisons: 2750 2716 34 20 192
    independent interaction fixtures: 2

The first script enumerates an integer realization, compares every matrix obtained from a direct finite conditional observation to its predicted matrix, and checks that the spectrum is unchanged by a different compatible triangular chart. It includes a rank-two nonprincipal matrix and distinct principal matrices. The second script directly uses exact rational symmetric matrices and determinant ratios, checking the square decomposition's equality criterion, endpoint modularity, both kinds of inverse-metric interaction, and the preservation of submodularity and strict comparisons by dyadic rounding. The finite checks are not substitutes for the proofs.
