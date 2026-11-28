# Sharp carry width of neutral integer recurrences

Fix an integer matrix and finite vector alphabet. At a cut in a fixed-length word, how many distinct states must remember enough of the past to test whether the exact matrix-power digit sum is zero? If the nearer end is at distance m, the sharp width grows as (1+m) raised to the sum of triangular numbers of unit-circle Jordan block sizes. The upper bound holds for every finite alphabet; one explicit integer box makes it sharp even for nondeterministic readers. All algebraic phases, singular transients and defective blocks are included. A separate formula gives the exact completable-cut count and leading constant for the integral size-two shear.

Read [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md). This is a finite-horizon state-width theorem, not a decision theorem for arbitrary regular control. The full pure mathematical proof is self-contained apart from standard linear algebra.

```sh
sha256sum -c SHA256SUMS
python3 -B check_shear_width.py
python3 -B check_rounded_steering.py
```
