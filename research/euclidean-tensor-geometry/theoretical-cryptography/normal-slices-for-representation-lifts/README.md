# Exact normal slices for representation lifts

Given an abstract algebra and a residue representation taking values
in a fixed saturated matrix subalgebra \(P\), the normal coefficient
space is the bimodule \(N=\operatorname{Mat}_n(k)/\bar P\).
Vanishing of its first Hochschild cohomology gives two exact
coordinate descriptions on every finite Artinian thickening:
one for the full framed fibre and one for all marked lifts of a
\(P\)-reduction (in particular, invariant flags). This applies
without a coefficient field or separability.

For a split residue, the directed cross-extension graph determines
the finest universal block support and the exact minimum universal
triangular block size, even with a choice of order at each lift.
For cross-orthogonal blocks with disjoint indecomposable types,
ordinary similarity classes split and stabilizers acquire an
explicit factor from free cross intertwiners. For nonsplit
residues, arbitrarily late flag obstructions distinguish first-order
and all-depth existence.

No statement is made about general unmarked nonsemisimple flag
orders, or about using the adaptive bound only on exact DVR arcs.
See PROOF.md for the sharp hypotheses and UPSTREAM.md for the
equal-characteristic deformation antecedents.

## Replay

Run with Python 3.10 or newer and no dependencies:

```sh
sha256sum -c SHA256SUMS
python3 verify_finite_slices.py
python3 verify_patterns.py
```

Expected output is in RESULTS.txt.
