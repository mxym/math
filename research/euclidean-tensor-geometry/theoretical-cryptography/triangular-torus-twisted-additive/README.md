# Rational gauges and exact relations for triangular dilation observations

When an additive formal solution is driven by a Laurent polynomial in independent multiplicative functions, all of its rational gauges still split into Laurent characters. An exact finite divisor bound solves each resulting twisted rational equation. In positive characteristic an injective Frobenius descent aligns each entire character ray at one input height, yielding the exact compact ideal of algebraic relations and a rational field presentation.

[PROOF.md](PROOF.md) gives the precise hypotheses and bit-size conventions. For fixed base-variable count, polynomial bit time charges the explicitly expanded twists and aligned input coefficients; this is not a claim about arbitrary compressed enormous twists or evaluations of the formal functions. [UPSTREAM.md](UPSTREAM.md) records the established rational Mahler and additive tools separately.

Run using Python 3.8+ and its standard library:

```sh
python3 -B check_rational_envelopes.py
python3 -B check_triangular_frobenius.py
sha256sum -c SHA256SUMS
```

[RESULTS.txt](RESULTS.txt) gives exact replay output. The original examples independently test finite rational solution identities, repeated-root fibres, rational Frobenius descent and the triangular formal gauges.
