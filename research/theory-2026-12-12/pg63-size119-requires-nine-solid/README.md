# Any 119-point cap in PG(6,3) has a solid with at least nine points

A cap of 119 points in PG(6,3), if it exists, has a projective 3-space containing at least nine of its points. This excludes the alternative where every solid contains at most eight. It does **not** rule out a 119-point cap or improve the [global interval 112–119](https://github.com/mxym/math/blob/7e8547b4e749a5557d1a1871fa0cc9df7fe424bf/research/theory-2026-12-12/pg63-cap-upper-119/README.md).

The proof and its dependency order are in [PROOF.md](PROOF.md). The check uses size-119 counts throughout; the older size-120 solid bound is not a premise. Independent review checked the final two widths' quadratic ranks, odd and even lifts, and four residual physical cut tests.

Download and extract [the replay bundle](pg63-n119-requires-nine.tar.gz) into an empty writable directory. SHA-256: `d25279b320fbc8a031d96946f4772d323205f92bece54b6c5850d0777ee639d5`.

```sh
sha256sum -c SHA256SUMS
python3 -B -S -u verify.py
```

The ordinary verifier checks 21 archives and includes exact new enumerations as well as source-bound historical terminal records. See the proof for optional longer replays and platform prerequisites.
