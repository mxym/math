# Exact finite checks

Run with standard-library Python:

    python3 -B check_integer_coverage.py
    python3 -B check_spectral_cut.py

Expected stdout, respectively:

    integer letters / coarse classes / exact energies and determinants: 224 7 9
    projection products / rank splits / spectral pieces / exact cut panels: 25 12 5 160

The first script builds an actual integer alphabet with block ranks 2, 1, 1, 1. It computes fibre covariance and intrinsic difference-lattice covolume directly by exact rational arithmetic, checking the coverage spectra and modular normalized determinants on every ideal. The second independently builds conditional-projection matrices on a separate eight-letter fork example, checks their full product table, tests simultaneous eigenspaces from the short generator list, and compares cut and ideal minima on fixed-seed rational panels.

These are exact finite checks of parts of the construction, not substitutes for the general proofs or a measurement of asymptotic running time.
