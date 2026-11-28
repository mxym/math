# Exact deterministic verification

Using standard-library Python 3:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_canonical_values.py
python3 -B verify_lambert_area.py
```

The first program forms exact rational outputs from signed shifted
sectors, verifies the alternative inverse-layer description, and checks
direct scalar counts in the explicit example. The second clips rational
triangles directly along the first polygon's upper boundary, and
checks the closed-form excess, layer separation, and finite Lambert
identities for several bases. The proof of irrationality is imported
from Borwein, rather than inferred from numerical tests.

Expected stdout:

```
130 signed and noncoprime-phase horizons, 20 irrational-coefficient budget checks PASS
176 exact clipped polygon areas, scale-separation and finite Lambert identities PASS
```
