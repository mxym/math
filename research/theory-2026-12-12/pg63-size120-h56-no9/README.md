# A 120-point cap with no nine-point solid cannot have a 56-point hyperplane

Author: Zhang, Yongxian.

This conditional result concerns caps in PG(6,3). If no projective 3-flat meets a hypothetical 120-point cap in nine points, no hyperplane can contain a full 56-point Hill cap. The fixed local classification identifies any 56-point hyperplane section with that Hill cap. This does not eliminate 120 points in general or reduce the global upper bound to 119.

The proof bounds the Fourier energy available on the Δ cuts using 11 exact scopes and 456 actual masks checked for simultaneous completion. The total energy forces a Γ cut with at least 25 points on an exterior side. The established Γ chart then excludes it: the two remaining sides have capacity at most 27+s and require 28+s. The [fixed local inputs](https://github.com/mxym/math/blob/07dc074b789d13097bab0d65018b26384de89f11/research/theory-2026-12-11/pg63-cap-upper-120/FIXED-UPPER121-EXTERNAL-INPUTS.md) are used only in their relevant scopes. The inherited Γ mask bound uses the fixed chart, not the older ambient size-121 numerical target.

Independent review checked the 11 scopes against the actual owner arrays, reran sample Δ owners and the full intrinsic Γ mask calculation, and checked the geometric and energy deductions. It did not independently rerun the full older local classification searches.

## Reproduce

Download and unpack [h56-no9-repro.tar.gz](h56-no9-repro.tar.gz). SHA-256: `db05701e0fd3b19324ffe38c240312c0176bf0a95d937487556b2d485572ba28`. From the unpacked directory:

```sh
sha256sum -c SHA256SUMS
python3 -B -S 2026-12-12-pg63-N120-H56-conditional-no9-score8-short-verify-private.py
```

The archive includes the proof, fixed sources and original receipts. The short verifier checks the receipts and scalar constants; it is not a second full enumeration.
