# Every solid of a 120-cap in PG(6,3) has at most eight points

If a cap in `PG(6,3)` has 120 points, each projective 3-space contains at most eight of them. No symmetry is assumed. This is a restriction on a hypothetical cap, **not** a global upper bound of 119.

The proof first excludes a ten-point solid, then rules out a four-space of size at least 19 carrying a nine-point solid. A separate implication shows that any nine-point solid would force some such incident pair. These are independent of the cases for large hyperplanes in any proposed global proof.

## Proof and verification

Download [the complete proof archive](pg63-120-no-nine-solid.tar.gz), SHA-256 `3f64e6c7b2a31474277e2412da57e11cb6d0112196e710406e5e8f4ec00d838d`. Extract into an empty writable directory. Read `README.md` and `TOTAL-INDEX.md`, then run:

```sh
sha256sum -c SHA256SUMS
python3 -B -S -u verify.py
```

The independent review checked coverage and the short verifiers for all six components, including the nine-group type-19 entrance, and separately checked the geometric transfers and cuts. The long original terminal receipts are included; the short verifier does not repeat all long runs. Each component gives its full replay procedure. In component 06, the reduction by one point retains a 44-point subset in the same hyperplane with the inherited forbidden-incidence property; it does not assume a second hyperplane of width 44.
