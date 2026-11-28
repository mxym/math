# Exact replay

```text
minimum-height and shortest-width graph fixtures: 5
exact layered-fibre counts / nonempty / empty: 540 273 267
integer drift panels / mixed Smith panels / Gram-order-distinguishing panels: 190 152 152
inverse-gap near-singular tents / omitted-tail boundary checks: 60 60
exact one-factor Blaschke norm formulas: 523
exact two-sided Hankel-rank panels: 432
rational Blaschke slices / adjacent coefficient checks / tensor L1 identities: 44 1320 132
```

The first checker compares history-state paths to direct finite integer convolution, including empty boxes, optional local constraints and large exact rational offsets. The independent second checker multiplies and transforms exact polynomial fixtures; it directly checks that the largest Smith multiplicity differs from the determinant order, constructs bounded-output integer words of polynomial amplitude, checks the padding requirement, and tests an exact Wiener coefficient identity. The third checker builds both Fourier Hankel compressions in exact rational arithmetic, independently expands the rational Blaschke layer coefficients in two ways, and checks the layer recurrence and tensor-product norm identities. The finite replays are supplementary to the proof; they do not perform arbitrary algebraic root isolation or arbitrary rational linear programming.
