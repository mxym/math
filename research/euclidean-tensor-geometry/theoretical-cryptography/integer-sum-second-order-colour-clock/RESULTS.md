# Exact finite checks

Run with Python 3 and the standard library:

    python3 check_intrinsic_covariance.py
    python3 check_relative_row_sampling.py
    sha256sum -c SHA256SUMS

First:

    simplex covariances / unimodular shears: 13 48
    mixed-period row variances / common annihilator panels: 288 39
    fixed-marginal overlap tables / centering identities: 2 1062
    selective row centering / off-flat / in-flat off-lattice: 988 458 30
    strict oblique slopes / vanishing-mass variance panels: 24 100

This checks the simplex determinant and basis invariance, the Bernoulli covariance and common-period elimination, the fixed-margin mean and the selective-exposure identity (11) with genuinely changed residual colour counts, including two different reasons a row target may be incompatible. The last line checks the tied grid and the variance normalization in the vanishing-mass example.

Second:

    single panels / histogram ratios / marginal sums / convolution panels / relative image bounds: 25 345 275 100 8300
    selective exposure cells / incompatible affine target / positive collision: 656 382 179

This independently enumerates hypergeometric and categorical image masses and verifies the relative estimates under convolution. A second, independently computed exposure panel compares direct ambient row subsets with the product of grouped selection counts, with exact affine-target tests. Neither program substitutes for the asymptotic concentration, local estimate, or clock law.
