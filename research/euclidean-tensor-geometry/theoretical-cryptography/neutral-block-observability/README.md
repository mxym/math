# The neutral-block boundary for finite-state integer observations

Every position applies the same integer matrix to the observation. The question is whether two distinct accepting paths can agree both on their visible word and this observation. When all unit-circle eigenvalues are semisimple roots of unity, a finite carry/phase reduction and one fixed-dimensional integer-counter argument give effective eventual periodicity of collision lengths and NL-completeness at fixed matrix and digits. Even a fixed nonnegative unipotent matrix with square-zero shear, fixed binary digits and two traces per word can instead make collision recursively enumerable complete, with flat control. A single shear is treated separately using known Heisenberg membership results; it already admits a nonperiodic collision-length spectrum in a flat graph.

[PROOF.md](PROOF.md) gives the exact statements and proofs. [UPSTREAM.md](UPSTREAM.md) distinguishes the result from classical digit division, existing integer-counter reachability and earlier affine undecidability with optional identity updates. No assertion is made for other unit-circle roots or a complete classification by the number of shear blocks.

Reproduce the finite checks:

```sh
sha256sum -c SHA256SUMS
python3 -B check_split_carries.py
python3 -B check_shear_clocks.py
```

The two exact checkers use Python 3 and its standard library. [RESULTS.txt](RESULTS.txt) records expected output. They check finite identities and path panels, not the ambient computability theorems.
