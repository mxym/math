# At least 97,150 fields of type 337 and 83,420 rooted high-angle pairs on the last six-type face

Zhang, Yongxian

Assume rank 38 over F7 with genuine 018 and 026 absent, and actual selected support contained in {016,020,125,127,226,337}. These are physical, graph-wide necessary inequalities for this branch, not an exclusion. Let N337,N335 denote actual fields at positive charge three in the indicated short types. An integral cost-35 field at charge three is signed unit, so there is no raw/unit conversion for this joint target.

The exact rational certificates give
```
N337           >=  705555773645879635854344818016 / 7262563989971072945321175
2 N337 - N335  >= 1411111547291759271708689636032 / 7262563989971072945321175 .
```
The first fraction exceeds 97,149, so N337≥97,150. There are only 4,158 physical nonadjacent positive pairs, and each 337 has precisely one such pair. Thus some positive pair carries at least 24 different 337s. They are not asserted to lie in a common marked extension.

By the [previous physical same-star argument](../2026-12-21-last-face-337-rooted-high-angles.md), the number H of unordered 337 pairs of product at least 17 sharing a chosen physical root and its closed star satisfies H≥2 N337−N335−110,880. The second exact fraction above is greater than 194,299. Since H is integral, **H≥83,420**, superseding 43,946. The root is part of the flag; this does not require 83,420 different unrooted field pairs and does not price each angle separately.

## Independent replay

Unpack `replay.tar.gz`; run `python3 replay.py PATH_TO_UNPACKED_SIXSTOCK PATH_TO_RANK38_ATLAS_JSON_GZ` with python-flint. The first input is the [previous six-stock archive](../2026-12-21-rank38-final-six-stock-bounds/README.md), and the second is `rank38-135040-transfer-reduced.json.gz` rebuilt using the [portable station atlas instructions](../2026-12-21-rank38-five-support-54/README.md#rebuilding-the-station-chart). Do not change the atlas basis.

The independent run reproduced the 429 integer separator checks, 109 geometric rows, all 14 occurrences of the rational moment cuts, and both exact 138-coordinate rational combinations, each with 46 nonnegative rows and 90 signed equalities. No optimizer is used to verify the published rationals. Replay archive SHA-256: `a0dae51779dd227a56020f62996c4755d198d2dcb4c830f22c0d237a8965aa82`.
