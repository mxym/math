# Joint polynomial gcd census

Several tuples of coprime-as-a-group multivariate integer polynomials are evaluated at the same integer parameter vector. For each tuple record the gcd of its values. This note counts the distinct resulting positive vectors under a fixed weighted product bound, not how often a parameter box produces each vector.

Outside the finite-image case the count is of order

    X^(1/L) (log X)^(delta-1),

with a positive leading constant and a relative O(1/log X) error for fixed data. The smallest visible exponent determines L. A Chebotarev mean that deduplicates equal directions determines delta. Both exponents can be read from ordinary geometric Taylor-order strata, without using resolution; strict log principalization gives the complete good-prime local supports. The exact local-to-global criterion follows from the coprime polynomial sieve. Restricting parameters to a fixed congruence class affects only the finite Euler correction and can change the leading constant, not the two exponents.

Two coprime output coordinates already give delta=2 when their weights tie. A separate quadratic pair illustrates why visible valuation directions cannot always be added. Reusing the same direction on two strata is likewise not a reason to count it twice.

- **PROOF.md:** theorem, local and global proofs, and examples.
- **UPSTREAM.md:** prior results and precise scope.
- **verify_local_supports.py, verify_support_convolution.py:** finite exact checks supporting the examples, not proofs of the asymptotics.
- **RESULTS.txt, SHA256SUMS:** replay output and integrity manifest.

This is an abstract value-set counting result. It does not provide an integer-factoring algorithm or a uniform computational complexity guarantee for the finite membership test.
