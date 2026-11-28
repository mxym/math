# Small commuting families and two-chain lift fibres

This note studies exact simultaneous lifts of commuting matrices along a ring surjection to a field.

- A common anchor with no more than two cyclic blocks in each irreducible primary gives a lift of any finite commuting family. The anchor can be fixed in its canonical primary basis. The new lift is obtained by preserving the minors of the determinantal row coordinates.
- Over every finite chain ring of length two, the whole fixed-anchor fibre has a closed form in the three residual Smith exponents. Its diagonal part depends on whether the residue characteristic is two.
- Every finite commuting family in matrix dimension at most six lifts along every commutative-ring surjection onto the field, without a perfect-field assumption or a bound on the number of matrices.

See PROOF.md for the statements and proofs, UPSTREAM.md for attribution and scope, and RESULTS.md for two exact standard-library replays. The universal dimension bound is not claimed sharp, and the higher-dimensional binary three-matrix question is not settled.

Replay with Python 3.9 or later:
```sh
sha256sum -c SHA256SUMS
python3 -B verify_two_chain_fibres.py
python3 -B verify_small_dimension_lifts.py
```
