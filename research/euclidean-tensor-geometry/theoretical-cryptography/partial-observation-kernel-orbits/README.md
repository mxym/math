# Local kernel orbits for partial arithmetic observations

For an arbitrary fixed linear recurrence over a number field, with a partial linear readout and finite words, finite memory for **every** finite digit alphabet is equivalent to two conditions. At every place the part of the readout kernel in the expanding subspace must have finite orbit; at every infinite place the **whole generalized unit-modulus space** must be invisible. A transient observed summand is handled exactly by its fixed finite history, including the singular part of any matrix.

The finite-place criterion can obstruct even when the real one does not. A moving global kernel can still have finite memory. For an observed neutral space there are linearly many distinguishable prefixes within a length budget, even for a single fixed integral alphabet. For the fully expanding rational-data subclass, the least kernel period in binary is computable in deterministic bit-polynomial time without expanding a huge power. The automaton itself is not claimed polynomial size.

See [PROOF.md](PROOF.md), [UPSTREAM.md](UPSTREAM.md), and [RESULTS.txt](RESULTS.txt). Run `sha256sum -c SHA256SUMS`, `python3 -B verify_small_power_algebras.py`, and `python3 -B verify_moving_kernels.py`.

Standard library only; no arbitrary switched, infinite-stream, or point-to-target orbit theorem is asserted.
