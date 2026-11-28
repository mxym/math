# Exact deterministic verification

Run with Python 3 and its standard library:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_value_sets.py
python3 -B verify_interval_integral.py
```

The first program directly forms finite exact scalar value sets. It
checks the unipotent normal form, the square/line obstruction, two
phase triangles, bounded-versus-unbounded predecessor tests for mixed
windows, and the families with noncommon origins. The second uses
rational endpoint intersections and exact integration independently,
and compares its computed coefficient to raw sector enumeration.

Expected stdout:

```
169 exact matrix products, 90 square/line budgets, 180 phase-triangle counts; 61 mixed horizons, 3721 full-versus-bounded lookback columns, 40 missing-origin counterexamples PASS
exact finite arrangements C=1/3, 86/315, 9/8; two cutoffs and six mixed raw-sector error checks PASS
```

These finite checks are illustrative; they are not hypotheses or
inputs to the proof.
