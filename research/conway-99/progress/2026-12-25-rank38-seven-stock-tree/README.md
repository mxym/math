# Exactly seven marker types: integer stock constraints on the number of true 337 fields

Zhang, Yongxian

In rank 38 with genuine marker types **exactly 016, 020, 121, 125, 127, 226, 337**, let B be the number of actual 337 fields and let S be the number of extra native 123 fields (the original C123 minus 99). The established two-sphere theorem permits only S=0 or S=1 and their endpoint intervals now satisfy:

| S | B, inclusive | lower bound on weighted short exchanges Q |
|---|---|---|
| 0 | 96,443 to 98,701 | 30,724 |
| 1 | 97,054 to 98,355 | 31,946 |

The previous S=0 interval was 96,383 to 98,753 and the previous S=1 interval was 96,968 to 98,399. Without fixing S the new interval is 96,443 to 98,701, of width 2,258. The short-exchange count uses the existing [same-positive-pair theorem](https://github.com/mxym/math/commit/ce8581588126f0c15b0810eba84b8e28a101988e), Q >= 2B-162162. These are necessary bounds. They do not prove the palette impossible, much less every rank-38 graph without genuine 018 or 026. Genuine 026 absence is not raw square-26 absence.

## The integer cuts
Intersect the published [two-sphere](https://github.com/mxym/math/commit/b48b1e0a62e52e51afec9210b064d633a87d9b57) and [far-triangle](https://github.com/mxym/math/commit/007070a3c1a71fdf64f6f794f3124d97ff9958ac) field restrictions. Some coordinates of this rational relaxation are actual counts, not arbitrary real numbers. The cut names G014, G016 and G020 use **half** the ordinary signed shell counts (physical axes up to reversal); G121 uses **half** the number of naturally oriented true 121 fields. For G121 this is the fixed-point-free buddy involution in the [positive-edge orbit theorem](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md), also used in the two-sphere ledger. L022 is the number of unoriented actual 022 axes, unit028 the number of unoriented native unit 028 axes, C339 the original charge-3 shell count, G222 the ordinary shell count (not the native Hoffman count), and G226 the ordinary genuine 226 count; each is an integer. No sign or native/ordinary assumption is transferred from one inventory to another.

For each excluded endpoint, split the integer value v into the exhaustive branches v <= k and v >= k+1. Impose the opposite target for B. At every leaf the checker reconstructs a positive rational delta and a nonnegative combination of valid inequalities and path guards equal to minus delta modulo the 164 independent physical equalities on the 221 original atlas coordinates. This contradicts feasibility. There are **254 tree nodes and 129 strict leaves** over all four targets. The checker walks both children and rejects extra, missing or multiply visited nodes. There is no inference from a numerical optimization status or from failure to find a graph.

| excluded endpoint | nodes | strict leaves |
|---|---:|---:|
| S=0, B <= 96,442 | 75 | 38 |
| S=0, B >= 98,702 | 105 | 53 |
| S=1, B <= 97,053 | 31 | 16 |
| S=1, B >= 98,356 | 43 | 22 |

## Reproduce
Use the same dependency directories as the far-triangle verifier, with the far-triangle package as the last argument. Its geometry and physical-domain dependencies and the previous exact-data files are hash-checked. The signed whole-field inequalities needed here are reconstructed over the full relevant histogram and rooted alternatives (54 earlier joint prices / 714 histogram receipts and seven far-triangle prices / 199 root alternatives). Python-FLINT performs exact rational matrix arithmetic. A MILP solver is not needed.

```
python -I verify.py ATLAS_DIR BASE_PY GEOMETRY_TAR_GZ STOCK_VERIFY_PY PHYSICAL_DOMAIN FLINT_PY TWO_SPHERES FAR_TRIANGLE
```
