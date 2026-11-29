# Relative Artin–Schreier–Witt descent in Hahn inclusions

For the ordinary equal-characteristic Hahn inclusion with exponent groups B ≤ A and the same (possibly imperfect) coefficient field, every relative Artin–Schreier–Witt kernel has unique representatives supported on negative primitive exponents that really have all divisions by p in A, with coefficients in the perfect core. This gives the maximal relative abelian pro-p group and an exact criterion for when no wild separable element, even in a nonnormal extension, can exist. It also specifies the maximal possible wild support directions when the kernel does not vanish. Identical exponent quotients can carry radically different relative fields.

[PROOF.md](PROOF.md) contains the theorem and the scalar finite-input bit result. [UPSTREAM.md](UPSTREAM.md) records the known Hahn summation and Witt principles, and the fixed Hahn tame normal-closure lemma used by the threshold result. This is not a classification of arbitrary nonabelian wild extensions or an algorithm for unrestricted infinite series.

Run the two exact standard-library checks:

```sh
python3 check_scalar_divisibility.py
python3 check_witt_identities.py
sha256sum -c SHA256SUMS
```

The [results](RESULTS.txt) concern finite coefficient and negative exponent tails and literal integer ghost identities. The infinite summability and all-level field statements are established in the proof, not by testing.
