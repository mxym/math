# Integer square-root sign fibres

This note proves two exact complexity thresholds for deciding and counting ordinary integer square roots of an upper-triangular integer matrix with distinct positive square diagonal. The same input always has exactly 2^n rational roots; choosing one by spectral signs is easy. Picking signs that make the root integral is different.

- Up to three nonintegral spectral sign coefficients per output entry: solve affine equations over F2. This gives counting and exact rank/unrank.
- If all rational roots lie in the 1/h integer grid, h = 1 or h = 2 is polynomial time. For every fixed h >= 3 the problem is strongly NP-complete and its exact count is #P-complete under metric reductions. Hard inputs attain sign arity four, have a nonnegative depth-two off-diagonal graph with row degree at most four, and entries bounded by a fixed constant times n^2.
- The roots themselves are allowed either sign, and the proof concerns signed integral entries, not nonnegativity or stochastic constraints. The sign-arity threshold is not a graph-outdegree dichotomy.

[PROOF.md](PROOF.md) gives the full result. [UPSTREAM.md](UPSTREAM.md) identifies close prior work and differences. The two small artificial-data checkers are independent of third-party files and only require Python 3.10 or later:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_conjugation.py
python3 -B verify_definitions.py
```

The exact expected output is in [RESULTS.txt](RESULTS.txt). The checks are reproducibility aids, not replacements for the proof.
