# Harmonic unmixing and sharp two-point convolution stability

Suppose a finite observed law is the sum of independent, otherwise unknown two-point increments in real vector space. At any fixed positive nondegenerate configuration, the best local inverse Hölder exponent for comparing arbitrary nearby pairs is 1/m, where m is the largest multiplicity of an identical factor. Compared only to the reference it is 1/2 when m > 1, and 1 when m = 1. These statements hold with Wasserstein-1 loss or finitely many scalar joint moments. Different factors may have arbitrarily coincident subset sums or entire shared harmonic zero sets.

[PROOF.md](PROOF.md) separates stable mixed moments by contour integration, interpolation in odd harmonic number and triangular subtraction. [UPSTREAM.md](UPSTREAM.md) distinguishes this from classical root perturbation and known equal-step Poisson-binomial constructions. It is a local mathematical conditioning theorem, not a sample or bit-complexity claim.

Run `python3 check_harmonic_unmixing.py`, `python3 check_group_moments.py` and `sha256sum -c SHA256SUMS`. Finite checks complement but do not replace the proof.
