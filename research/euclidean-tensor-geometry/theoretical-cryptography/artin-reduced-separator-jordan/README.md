# Full Jordan spectra through reduced separators

[PROOF.md](PROOF.md) gives the algorithm and exact scope. Given a
bounded-width finite-algebra system with reduced ambient separators,
it computes the complete block-count profile for multiplication by an
additive observation. The global vector space is never built.

```sh
sha256sum -c SHA256SUMS
python3 verify_quotient_dimensions.py
python3 verify_rational_jets.py
```

See [RESULTS.md](RESULTS.md) and [UPSTREAM.md](UPSTREAM.md). The small
checkers verify the localization and interpolation identities by direct
rational arithmetic; they are not implementations of the full
length-weighted spectrum algorithm.
