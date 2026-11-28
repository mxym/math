# Finite rational subspace orbits in dimension four

Under an arbitrary subgroup of GL_4(Q), any finite orbit of rational
lines, two-planes, or hyperplanes either has at most 576 points or
has exactly 1152. Both cardinalities are attained for every rank.
The larger case is a free orbit of a uniquely specified rational
projective conjugacy class, whose group is (S_4 x S_4) semidirect C_2.

The proof first gives the sharp finite-subgroup bound in PGL_4(Q)
without assuming a finite lift over Q.
Although its maximum is 1152, the least common multiple of all
finite subgroup orders is 5760. It then handles possibly
infinite groups with finite Grassmann orbits, using line-configuration
components and the split Pluecker form. The octahedral-quaternion
example and the basic tools are classical; see UPSTREAM.md for scope.

The proof in PROOF.md is self-contained. Two independent standard-library
Python checks verify three exact extremal fixtures, the orientation
split, and the small arithmetic tables. No external inputs are needed.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_matrix_generators.py
python3 -B verify_quaternion_directions.py
```

Compare with RESULTS.txt. This is a dimension-four rational result,
not a classification of projective groups in arbitrary dimension
and not a complexity result.
