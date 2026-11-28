# Factoring integers under a piecewise-polynomial carry promise

Fix a radix b, a degree bound D, and a number of pieces K. For an integer N, multiply the base-b digit polynomials of all its prime factors, with their multiplicities, before carrying. Assume that the outgoing carries, as a function of digit position, can be covered by at most K contiguous pieces, each of polynomial degree at most D.

Only N is supplied. The proof gives an unconditional deterministic polynomial-bit-time algorithm for recognizing this class and factoring its members. It allows long stretches of nonzero carry and begins with no carry values or breakpoints. Nonnegative raw coefficients and the zero top carry make backward interpolation bound all carry values by a polynomial in the input length. A polynomial-size list of corrected product polynomials then reduces the problem to ordinary deterministic polynomial factorization over Q.

This is not a theorem on ordinary unrestricted factorization or on the density of this promise. The base and both bounds are fixed; no factor proximity, actual data or auxiliary oracle is used. Two fixed Python 3 scripts with no inputs check arithmetic certificates, not a solver for arbitrary input. Run `sha256sum -c SHA256SUMS`, `python3 -B verify_carry_examples.py`, and `python3 -B verify_segment_bounds.py`. See PROOF.md and UPSTREAM.md.
