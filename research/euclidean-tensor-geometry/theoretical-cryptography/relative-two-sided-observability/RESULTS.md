# Exact finite replay

`python3 check_group_masks.py`

```text
Signed group rewrite / block commutation / explicit actions / zero actions: 1728 216 576 237
Middle antichain branches / indispensability witnesses: 42 42
```

This expands the left/right operator directly with signed group words and compares its cancellation with the mask test for different moduli, support duplicates, singleton and nonsingleton cyclic root axes, mixed Laurent exponents and repeated multiplier words. The middle-layer branches check sharpness through dimension six.

`python3 check_relative_tensors.py`

```text
Twisted double-coset panels / nonzero tensors / folded coordinates: 297 270 28941
Symmetric observation cross relation in exact characteristic: 6
```

This computes directly with signed lattice powers in positive diagonal semidirect products and independently with common-coordinate coefficient matrices. The outer subgroups need not be convex and the left and right quotients differ. It also verifies the symmetric observation relation over six characteristics as a formal sparse polynomial identity, not just numerical evaluations. The mathematical proof gives all infinite-support and arbitrary-coefficient statements; the replay is not a replacement for the proof.
