# Vertical conic projections in a single quadratic field

This independent theoretical note gives an exact normal form for the set of integers `x` for which a Boolean combination of rational bivariate quadratic signs has an integer `y`-witness, allowing fixed polynomial congruences. It retains the original `x` coordinate. The model excludes degree-one discriminants in the witness variable, and requires a shared real quadratic field for irrational slopes.

The output is a residue-refined irrational rotation test, finite corrections, and finitely many explicitly filtered add/delete Pell trace tails. It decides emptiness, finiteness, and the two `forall-exists` / `exists-forall` sentences for this matrix class, and gives exact tail densities. The headline identity tests every candidate correction against all affine asymptotes in the shared field, not just against the conic that produced it. A one-field example needs infinitely many sparse removals; a two-field example has degree-four density and cannot fit the same output form.

See [the proof](PROOF.md), [source and scope notes](UPSTREAM.md), and [check counts](RESULTS.md). Replay with Python 3, no dependencies:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_cells.py
python3 -B verify_trace.py
```

The checks are finite independent exact-arithmetic fixtures, not a general implementation. No polynomial-time claim, no integer-factorization algorithm, and no practical cryptographic conclusion. This is a new scoped normal-form argument, not a claim to discover Pell reduction, real cell decomposition, or quadratic scalar decidability.
