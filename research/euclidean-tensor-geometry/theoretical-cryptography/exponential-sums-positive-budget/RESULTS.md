# Deterministic checks

Run from this directory with standard-library Python 3:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_scalar_sectors.py
python3 -B verify_overlap_polytopes.py
```

`verify_scalar_sectors.py` computes exact rational outputs directly from
the raw parameters. It compares them to independent finite formulas
for the signed two-term examples, the two-sector parity overlap, the
rank-zero cancellation, the nonnormal sector, and the split for zero
and negative bases. It also checks the exact second differences on each
of six budget residue classes in the asymmetric example, and checks the
zero-indicator construction with and without a removed ordered solution.

`verify_overlap_polytopes.py` clips rational polygons and checks their
normalized overlap areas. It constructs the nonnormal example by
augmented generator increments, testing all explicit slices against
the outer lattice points and the inset conductor, independently of the
first script's cost-minimization formula.

Expected stdout, one line per program:

```
44 budgets each: direct signed, parity-overlap, canceled, nonnormal and zero-base sectors; 6 exact leading residues; 16 zero indicators PASS
exact overlap volumes 5/12, 1/2, 3/10; 40 disjoint cosets; 45 conductor slices, 44 nonnormal boundary slices PASS
```

These exact finite checks are not used in the theorem's proof.
