# Dominant pole phases from an affine minimizing lattice

The first-circle rate of a positive polyhedral series is a real
optimization value. Its maximum-order phases are instead controlled
by the affine lattice of the minimizing set. The proof computes
one exact normal-lattice sum per affine residue class, including
one-sided boundaries and weights on actual equality walls.

For ordinary common-depth triple determinant tests with one primitive
anchor, this gives explicit treewidth-three masks with exactly \(k\)
first-circle poles for every \(k\ge2\) and all sufficiently large
residue sizes. There are also masks with all \(k\) phases and an
integer exponent for the radius. A chain of core cycles further
realizes \(2^m\) such poles using only linearly many columns, both
with a radius exponent of exact denominator \(2^m\) and with an
integer radius exponent. A matching exponential size class for
all candidate pole denominators follows from sparse forest
exchange cells. The masks have no zero guards.

Read [PROOF.md](PROOF.md) for the theorem and both graph families,
and [UPSTREAM.md](UPSTREAM.md) for the exact relation to the earlier
threshold and nonleading-pole results. The three checkers are exact
finite controls, not proofs of the asymptotics.

Run:
```sh
python3 check_anchor_counts.py
python3 check_normal_phases.py
python3 check_dyadic_masks.py
sha256sum -c SHA256SUMS
```
