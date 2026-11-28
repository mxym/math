# Length-weighted spectra over Artin separator networks

A bounded-width finite-algebra network can encode a coordinate algebra of exponential dimension. Under the monogenic ambient-separator condition, this theorem computes the distinct complex values of an additive observable and the sum of scheme lengths at each value, in polynomial time in the input and the actual number of values. There is no promised support bound, no real-value condition, and no common splitting field. It also gives the multiplication operator's characteristic polynomial in a compressed factored form.

The support and multiplicity passes deliberately differ: the first uses reduced geometric points and an exact Vandermonde span; the second uses the original possibly nonreduced constraints and primary kernel traces through non-flat tensor joins.

See [PROOF.md](PROOF.md) for the exact model and [UPSTREAM.md](UPSTREAM.md) for source distinctions. This is not an integer-factorization result and does not separate distinct points on a common fibre.

Replay with only the Python standard library:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_split_weighted.py
python3 -B verify_nonsplit_weighted.py
```

The checkers are finite exact comparisons, not implementations of the general complexity theorem.
