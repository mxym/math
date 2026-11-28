# Separator boundary for full Jordan spectra

The positive result for reduced separators has an exact complexity
counterpart. [PROOF.md](PROOF.md) shows that any fixed nonreduced
separator already gives a hard family with no constraints, width one,
and only a single visible eigenvalue. Total length stays known.

```sh
sha256sum -c SHA256SUMS
python3 verify_unprojected_jordan.py
python3 verify_indexed_digit_reduction.py
```

See [UPSTREAM.md](UPSTREAM.md) for the previous positive theorem and
the standard counting reduction. The scope is finite algebra and
ordinary matrix rank at a succinct input, not tensor rank or any
cryptographic object.
