# Effective semilinearity for flat integer power observations

A fixed list of repeated digit blocks is read with the same integer matrix at each position, and one asks which repetition vectors give a specified observed value. When the root-of-unity primary factors of the matrix are semisimple, all solutions are effectively semilinear, allowing arbitrary other Jordan blocks and Salem conjugates. The proof bounds the exponent span of minimal full-vector cancellations without discarding repeated factors. It gives an NP-complete decision problem with binary matrix and explicit digit blocks, and a polynomial-time decision algorithm when the matrix and number of repetition blocks are fixed.

Across a finite list of schemes the number of distinct outputs at each input length is an effective eventual quasi-polynomial with rational series. Once defective periodic blocks are allowed, recognizing this property, rationality, or even D-finiteness becomes undecidable for one fixed matrix and just two binary-digit schemes.

Read [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md). This is a statement for flat path schemes, not for arbitrary regular control. Digit strings in the supplied blocks are explicit, not compressed in a separate representation.

```sh
sha256sum -c SHA256SUMS
python3 -B check_module_divisibility.py
python3 -B check_flat_segments.py
```

The exact finite tests use Python 3, with expected results in [RESULTS.txt](RESULTS.txt).
