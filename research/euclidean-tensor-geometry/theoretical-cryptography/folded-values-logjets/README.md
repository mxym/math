# Folded values and log jets

At any nonzero interior algebraic point, this companion classifies all
algebraic relations among unweighted product values and any selected
logarithmic derivatives of products with arbitrary positive integer weights.
A sum of sparse folded ranks gives the exact transcendence degree, and
the full ideal has the corresponding binomial and affine-linear generators.
Different derivative orders with the same equation multiplier do not mix.

The multipanel theorem allows arbitrary finite lists of radices and points.
For one equivalence class, finite forward shifts and a common radix reduce
the problem to an explicit finite torsion-divisor matrix. Distinct classes
separate by Adamczewski–Faverjon's linear-disjointness theorem. The sparse
bit-polynomial bound applies to the single-radix written-binomial case;
the multiple-panel construction uses expanded labels. Weighted raw
product values are not included.

```sh
python3 verify_folded_logjets.py
python3 verify_torsion_panel_reduction.py
sha256sum -c SHA256SUMS
```

[PROOF.md](PROOF.md) contains the complete proof and [UPSTREAM.md](UPSTREAM.md)
distinguishes the prior methods and the precise increment.
