# Exact finite checks

Run with Python 3, no additional packages:

    python3 check_gaussian_square_identity.py
    python3 check_index_sharpness.py
    sha256sum -c SHA256SUMS

The first script computes the four conditional covariance determinants directly from rational tables, then recomputes the three Gaussian factors through independent Gram submatrices. Its two-class, two-dimensional residual fixtures cover conditional products and genuinely dependent rectangular tables with nontrivial complementary feature blocks:

    Gram panels / independent / dependent / positive partial defect: 48 24 24 48

The second script uses paired differences instead of Gram centering. It independently checks the pure arithmetic construction for scalar cyclic factors, including nonsaturated projections in both directions, and the exact determinant ratios of the separate pure Gaussian and binary dependence examples:

    pure finite index panels, including nonsaturated projections: 33
    pure Gaussian / binary dependence loss determinant ratios: 64 64

The checks are exact arithmetic only. The general finite-abelian construction and uniform dependence bound are proved in the text, not inferred from these samples.
