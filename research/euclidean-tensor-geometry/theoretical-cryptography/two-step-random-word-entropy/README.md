# Entropy of a rational two-step random word

For independent finite increments of a rational step-two nilpotent group, the random endpoint has Shannon and min-entropy `E log n + O(1)`. The exponent has an abelian covariance term and separate central quadratic and drift-generated terms. Every rational Lie quotient gives the difference of two such exponents for both conditional Shannon and average conditional min-entropy. Section 7 gives the exact determinant crossover uniformly for laws bounded away from zero, including singular values near the inverse-square-root time scale.

The proof conditions by composition in disjoint blocks, uses a continuous area limit only for a characteristic contraction per scale, and bounds the discrete Fourier integral with a scale-dependent block budget. No pointwise local limit theorem or reachability oracle is assumed. No general Markov model or nilpotency class greater than two is stated.

See [proof](PROOF.md), [prior context](UPSTREAM.md), and [expected exact replay](RESULTS.md). Run `python3 -B verify_distributions.py`, `python3 -B verify_composition_covariance.py` and `sha256sum -c SHA256SUMS`. The checkers use only the Python standard library.
