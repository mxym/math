# Exact finite checks

Run with the Python 3 standard library.

```sh
python3 verify_neutral_jets.py
python3 verify_triangular_gluing.py
```

The first script checks the balanced monic boundary jets and inverse leading-coefficient linear forms, then verifies the double-root correction exactly on rational synthetic coefficient cosets and independently checks the lower-bound telescoping inequality. Expected stdout:

```text
Hermite panels, balanced columns, and exact leading forms: 77 77 1309
wide-gap layouts, rounded rows, and separation panels: 700 18315 700
```

The second script tests the integral simultaneous triangular gluing with exact arithmetic in `Q(sqrt(5))`. The two local matrices are prescribed for this test; no claim is made that this real quadratic field has a mixed neutral and expanding root. A separate integer matrix calculation tests denominator-ideal indices for the actual nonmonic all-neutral example. Expected stdout:

```text
integral gluing panels, triangular entries, and weighted norms: 168 1344 336
nonmonic denominator-ideal indices: 120
```

These checks illustrate individual mechanisms; the asymptotic and the mixed Salem example are proved independently in the text.
