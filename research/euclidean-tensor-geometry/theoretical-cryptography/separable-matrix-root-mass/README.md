# Deep congruence masses for a separable matrix equation

For every monic polynomial separable over the fraction field of a complete DVR with finite residue field, the number of matrix solutions at all sufficiently deep finite levels is an exact sum of geometric sequences. If \(E\) is the least exponent clearing the inverse of \((f')^2\) in the monogenic algebra \(\mathcal O[T]/f\), every level \(L>E\) is covered; \(E\) is bounded by the discriminant valuation and by twice the corresponding exponent for \(f'\).

Every deep approximate root has a unique commuting exact center with a linear centralizer lattice as its normal parameter. A class contributes its integral conjugacy orbit mass times the correction
\[
q^{\sum_{i<j}(r_i-r_j)^2v(\alpha_i-\alpha_j)}.
\]
Here the \(r_i\) include zero multiplicities for missing geometric roots. Conditioned on the exact center class, the residual, up to its chart conjugator, is precisely additive Haar on the deep centralizer lattice. There is a finite-depth class determination algorithm, not a bit-polynomial claim for variable data.

The separate cutoff \(L>v(N)+v(p)/(p-1)\) applies to \(T^N-1\) in mixed characteristic. For all separable monic quadratics the cutoff \(L>v(\Delta)\) is sharp uniformly and the class factors are explicit via split lattice gluing or quadratic overorders. This includes residue characteristic two and equal characteristic two. It recovers previously known good-reduction and dyadic involution counts; those special cases are not claimed new. The conditional deep law does not answer the unconditioned cokernel distribution or arbitrary finite-ring similarity classification.

## Replay

Use Python 3.9 or later, with no dependencies. From this directory:

    sha256sum -c SHA256SUMS
    python3 verify_counts.py
    python3 verify_centralizer_residuals.py

The first program directly enumerates the entire small finite matrix spaces using matrix Horner evaluation, including truncated characteristic-two series rings. The second uses Cayley–Hamilton polynomial remainders rather than matrix Horner evaluation, separately calculates exact integral centralizer reductions and determinant corrections, and verifies the class-by-class rank law at the next layer. Output is in RESULTS.md. Proof and prior scope are in PROOF.md and UPSTREAM.md.
