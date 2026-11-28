# Finite exact replay

Run the two standard-library checkers listed in README.md. They verify finite examples, not a computation over all groups.

```text
shear exact horizons, central distortion, and degree-three fibre: [65, 65] [1, 2, 3, 5, 7, 10, 13, 17, 21, 26] [4, 10, 20, 35, 56, 84, 120, 165, 220, 286, 364, 455, 560, 680, 816, 969]
two-vertex fixed-endpoint observations: [80, 64]
positive free observations and signed kernel boundary: 2048 (0, 0, 6)
exact log/power/commutator fixtures: [(2, 4, 0, 159), (2, 5, 1, 196), (8, 1, 0, 22), (16, 1, 0, 35)]
```

The first checker enumerates raw legal affine states, including the two gauges, a rank-one central kernel with a quadratic largest fibre, a rank-two degree-three fibre, and a high-spectral-radius free positive monoid with a nonzero signed translation. The second uses fraction-exact group and Lie calculations: the listed tuples are (grade group order, Lie dimension, translation kernel rank, exact observations tested). Abelian examples also compare the two Lie-generation methods and test the phase-free linear solve on a deterministic spread; the nonabelian dihedral example uses only Schreier.
