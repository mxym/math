# Deterministic exact checks

Run from this directory with Python 3 and the standard library:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_thin_cells.py
python3 -B verify_log_normal_forms.py
```

The first script compares raw finite integer slices to the exact
affine and congruence-preserving Pell-unit and parabola recovery
for independent synthetic examples. The second compares actual
four-by-four rational products to the two local-algebra normal
forms, and tests signed digit carries against direct integer
evaluation. The test ranges illustrate the problem and are not
a completeness assumption in the proof.

Expected stdout:

```
60 shifted Pell norm and residue fixtures, 72 parabolic thin-slice fixtures PASS
315 cyclic length-four and 315 Hilbert-layer (1,2,1) product checks; 2200 signed carry identities PASS
```
