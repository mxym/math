# Filtered radix lifting with sparse corrections

A classical bit-complexity theorem for an explicit structural promise on a factorization of one abstract integer (N). Two polynomially enumerable finite-difference filters convert the one input to an exact evaluation. Sparse impulses are removed before signed digit decoding, or large impulses occupy guessed guarded windows and are decoded without enumerating amplitudes. The filters are divided out in the polynomial ring before extracting a divisor. Fully dense digit streams with small local changes provide a sufficient source even when their unfiltered product has carries on every column. The balanced moderate-base budget family has a sharp exponential size rate.

- `PROOF.md`: theorem, exact decoder, content and bit bounds, digit sources, and counting.
- `UPSTREAM.md`: classical ingredients and scope comparison.
- `check_fixtures.py`: exact signed and wider slots plus two fixed arithmetic illustrations; requires SymPy.
- `check_digit_walks.py`: exact numerical checks of the structured sources; Python standard library.
- `RESULTS.txt`, `SHA256SUMS`: exact standalone replay output and immutable checksums.

Only a proper divisor is guaranteed; full factorization follows for semiprimes. The promise is not asserted for arbitrary inputs or for typical prime factors.
