# Integral similarity genera for split rational matrices

For integer matrices whose characteristic polynomial splits over \(\mathbb Q\), this gives a deterministic polynomial-bit decision algorithm for integral similarity and computes the invariant factors and size of a whole local similarity genus. The inputs include the prime support of the determinants of explicitly computed integral Jordan basis matrices; the proof does not compute that prime support in general. The algorithm requires no finite-field factorization, primitive-root search or finite-field discrete logarithm, and does not claim to construct a global conjugator in the same complexity.

The key step is local: get the determinant image modulo the bad prime powers by computing module ranks over the center of a finite semisimple quotient without enumerating its fields, then use its radical and congruence layers for principal units. Orthogonal-idempotent lifts ensure no transvection can contribute an extra determinant at deeper precision, including the \(2\)-adic rank-two case. Across primes the only remaining global ambiguity is one common sign per primitive Jordan component.

For homogeneous nilpotent rational Jordan type \(h^r\), this proves the sharp possible genus groups: they are trivial for \(h=1,2\), and for \(h\ge3\) they are exactly the finite abelian groups of exponent dividing \(r\). A dimension-six example reduces the elementary modular square decision to integral similarity of two matrices already known to be locally similar. This is not a solver for square residues without the stated prime support.

- [PROOF.md](PROOF.md) contains the statements and proofs.
- [UPSTREAM.md](UPSTREAM.md) specifies the earlier results, especially the reduced-norm algorithm being specialized.

## Replay

The two stand-alone Python programs check separate exact components on synthetic examples. They are not a general implementation of the similarity decision theorem.

```sh
python3 -B verify_local_images.py
python3 -B verify_block_genera.py
sha256sum -c SHA256SUMS
```

The expected output is recorded in [RESULTS.txt](RESULTS.txt).
