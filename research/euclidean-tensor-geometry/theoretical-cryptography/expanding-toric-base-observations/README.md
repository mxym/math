# Rational observations under mixed toric substitutions

This note computes exactly the rational monomials in a normalized multiplicative formal system. It allows genuine mixing of the base variables, arbitrary signed integer output coupling, and some inseparable base maps. The original torus need not be preserved as a finite map of affine neighborhoods; a generic-weight lemma first recovers regularity at the formal centre. Reduced Laurent widths, variable ramification and a finite Sylvester test then give the lattice without polynomial factorization.

For fixed base matrix and fixed iterate satisfying the explicit expansion margin, the computation is deterministic bit-polynomial in dense rational labels and binary output matrix. Compact polynomial powers and substitutions need not be densely expanded. An additional no-root-of-unity condition in characteristic zero (no characteristic-prime power eigenvalue up to powering in positive characteristic) gives the entire relation ideal and a purely transcendental observation field. The lattice algorithm does not need that output spectral condition.

Read [PROOF](PROOF.md), [UPSTREAM](UPSTREAM.md), and [RESULTS](RESULTS.txt). The finite replays use Python 3:

```sh
python3 check_laurent_norm_ramification.py
python3 check_toric_formal_observations.py
```
