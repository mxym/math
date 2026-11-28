# Exact equal-time graph lattices from a duration kernel

A strongly connected rational affine-time graph has a precise lattice of equal-duration observation differences when the linear step has roots of unity. The differences themselves are closed under addition, not just dense in their rational span.

This work computes the exact lattice and the endpoint congruence in polynomial bit time, even when times are written in binary. It replaces the infinite positive loop language by a small group generating list and an explicit duration kernel. It does not decide exact positive path membership at a specified time.

See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md) for definitions, proofs and scope. The scripts use only Python's standard library:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_true_loop_lattices.py
python3 -B verify_compressed_duration.py
```
