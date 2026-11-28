# Exact finite replay

Python 3 standard library only. No floating-point arithmetic, machine-dependent tolerance, target inputs or external data.

```text
Pell full-unit raw cells 100000; removed 26
shifted two-phase/three-phase raw cells 600000; removed 26
strict/closed narrow raw cells 100000; strict-only removed 18
```

The first checker compares direct signed-square tests against independently generated norm-one orbits. It includes strict/open boundary choices, a shifted and subsampled parameter and an independent witness residue.

```text
quadratic trace identities 9180; repeated phase checks 8542
exact orbit-cell occupations 4698; conjugated tail 2352
cell discrepancies removed 304; added 306
```

The second checker computes integral basis trace cancellation and congruence phases directly on shifted Pell seed orbits, checks both exponent directions and multiple distinct slopes in each field, and independently compares exact finite candidate tests with the minimum integer computed from the raw radical endpoint. It includes zero-nominal-width additions and unit-width removals. The mathematical proof, not these sample counts, gives the finite tail filters and statements for all admissible inputs.
