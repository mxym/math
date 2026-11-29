# Affine-code sections of contact zeta functions

A single private uniformizer variable per observation makes the local linear forms independent, but does not remove residue-level dependencies. It turns any affine code-coset zero-pattern enumerator into a joint local contact zeta function by a fixed rational substitution.

The simple denominator factors are easy to list. The positive radial order is nevertheless NP-complete to test, and even a known exact order can have a counting-hard leading constant. One fixed interior value is counting-hard even for homogeneous systems, where order and leading constant are easy. A binary coordinate tree with small syndrome cuts gives exact computation at fixed residue size. Over explicitly written fields of characteristic five, width one is already enough for hardness, whereas width zero is bit-polynomial.

Read [PROOF.md](PROOF.md) for precise promises and reductions; [UPSTREAM.md](UPSTREAM.md) distinguishes the classical finite-field incidence, coding complexity, and trellis results used here. The tests use only abstract synthetic systems.

```sh
sha256sum -c SHA256SUMS
python3 verify_private_rows_raw.py
python3 verify_private_rows_codes.py
```

Both checkers use Python 3 and its standard library. [RESULTS.txt](RESULTS.txt) gives the exact expected replays.
