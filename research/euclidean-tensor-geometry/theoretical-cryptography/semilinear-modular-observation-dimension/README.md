# The modular observation dimension of semilinear differences

We study compressing fixed integer features into bounded additive tags. The input is a finite explicit union of signed affine monoids representing feature differences that must not map to zero. The exact minimum number of cyclic generators is decided by local p-adic row-rank constraints and a finite prime allocation. Full-rank lattices have a predetermined polynomial-bit modulus supporting an optimal tag, even though dimension minimization is NP-complete in that class. Rank-deficient chains exhibit an exact tradeoff between cyclic dimension and prime-power depth, despite every forbidden offset having order p.

Read [PROOF.md](PROOF.md) for the complete argument and [UPSTREAM.md](UPSTREAM.md) for prior modular separability, finite-field critical exponents, and the model-theory input. The proof characterizes bounded finite tags, not unbounded integer tags or arbitrary observations. It does not claim polynomial time for arbitrary dimension minimization.

Reproduce the small algebraic checks using Python 3 (standard library only):

```sh
sha256sum -c SHA256SUMS
python3 -B check_finite_duals.py
python3 -B check_depth_and_colour.py
```

[RESULTS.txt](RESULTS.txt) records expected output. The checks are fixtures, not substitutes for the proof.
