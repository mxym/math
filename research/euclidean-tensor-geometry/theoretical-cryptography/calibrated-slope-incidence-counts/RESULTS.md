# Exact finite replay

`python3 check_local_counts.py`

```text
Admissible targets / companion probes / critical observations / nonconstant tests / subcritical observations: 133 2703 6517 53 6517
Exhaustive small kernels and direct-sum depth checks: 76 141
Exact decision trees (leaves, optimum): [(1, 0), (8, 3), (12, 4), (12, 4), (16, 6), (15, 6)]
Dyadic same-residue companion separation at arity four: [16, 4]
Equal-characteristic dual number companion pairs: 16
Plateau observations / nonconstant profiles / first two-centre exponents: (512, 32, [6, 6, 4, 4])
```

This expands the membership rows into ordinary integer congruences and computes exact kernels with modular elimination. At critical arity, 53 tested profiles are nonconstant, and the same test sets are checked after removing one slot. Above critical arity but inside the plateau, the script checks polynomial probes with nonmonic leading coefficient and with an extra coprime residual factor. It also checks the first two-centre profile, exhaustive small kernels, and exact decision-tree minimax over tiny tries. The equal-characteristic check enumerates every image pair for dual-number companions.

`python3 check_balanced_pencils.py`

```text
Balanced determinants / nonzero / sharp degree examples: 525 293 78
Finite-field canonical types / tests / observations / resulting classes: 112 962 25404 832
Z/4 similarity classes / subgroups / Hom probes / profiles: 28 15 244 28
```

This computes determinants in an integer or finite-field polynomial ring by signed column-subset expansion, and checks sharp examples. It checks both directions of the finite-field equivalence against canonical primary types using ordinary field elimination, and computes all similarity classes of two-by-two matrices over Z/4 and their quotient Hom profiles. These are finite replays, not substitutes for the uniform proofs.

`python3 check_calibrated_slopes.py`

```text
Calibrated kernels / arity savings / shared seed packs: 135 32 11
Many-slope determinants / nonzero / nonexceptional rank tests: 500 352 997
Extra-plateau scalar panels / nonconstant, and strict first exits: 110 33
Four-known-slope degree-two example, arity and kernel counts: 3 [625, 25]
```

The additional checker performs mixed-characteristic elimination on the calibrated finite quotients and compares the compressed membership test with independent companion-polynomial evaluations. It records genuine arity savings, shared seeds across companion blocks, random many-slope determinant bounds and the independent nonexceptional rank-defect bound. It also checks the extra length-two scalar plateau, and both kinds of strict exit. The first two scripts are the exact three-known-slope special-case replays.
