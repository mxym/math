# Entropy and ambiguity of monomial observations

Uniform positive integer inputs, rectangular height bounds, and any fixed integer exponent matrix. The products within equal nonzero column classes contain all but a bounded amount of the input's conditional uncertainty. Distinct nonzero columns have a finite limiting fibre-size law, with both singleton and non-singleton mass when the columns are dependent. A zero or repeated column instead forces the fibre size to diverge in probability, without comparable heights.

This is a counting and distribution theorem, not a procedure to find alternate inputs from a given observation. See [proof](PROOF.md), [prior context](UPSTREAM.md), and [expected exact replay](RESULTS.md).

Run `python3 -B verify_monomial_fibres.py`, `python3 -B verify_ratio_limit.py`, and `sha256sum -c SHA256SUMS`. The checkers use the standard library only.
