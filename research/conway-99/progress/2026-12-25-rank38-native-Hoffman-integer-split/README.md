# The first twelve integer 026 inventories are impossible by a native Hoffman split

Zhang, Yongxian

In rank 38 assume exactly the same four absences used in the [pure true-026 price](https://github.com/mxym/math/commit/2c975824da638a135d7771a00c023a5ddd717edb): no raw neutral 016 or 024 and no positive-charge 121 or 337. We do not assume absence of 018. Write T for the true **unoriented** 026 count. Then **T≥11,375**: none of the integers 11,363 through 11,374 is attainable. Consequently there are at least **2,947** pure same-residue-direction pairs. This strengthens the previous 11,363 / 2,935 bounds but does **not** eliminate the whole face.

The key is that H=C222, the number of actual original-native Hoffman 22-cocliques, and S=C123, the number of original-native positive-charge cost-23 fields (including the 99 literal stations), are nonnegative **integer** stocks. They are not the averages over 344 determinant extensions. For the normalization of H see [the native Hoffman inventory](../2026-12-21-native042-Hoffman-disjoint-stocks.md); for S see [the native-123 normalization](../2026-12-21-last-six-native339-Hoffman-prices/README.md). Only these definitions, not any result restricted to the last-six face, are used.

For each of the four closed integer sides the following lower bounds apply for all T:
| Native Hoffman count H | Native cost-23 count S | Required T |
|---|---|---:|
| H≤9 | S≤201 | ≥11,402 |
| H≤9 | S≥202 | ≥11,389 |
| H≥10 | S≤201 | ≥11,377 |
| H≥10 | S≥202 | ≥11,375 |

For example the last lower rational price is 266082800231969931733390011/23392035939089858018737, strictly between 11,374 and 11,375. In particular below T=11,377 any remaining candidate must have at least ten native Hoffman cocliques and at least 202 native 123 fields. With H≤9 the entire integer interval below 11,389 is excluded regardless of S. This covers entire disjoint halfspaces, not a test of twelve isolated solutions.

The previous [physical receipt prices](https://github.com/mxym/math/commit/e8a53e5888f42293b99db1af55f0da4c8eb3bce5) remain in force; their T=11,363 endpoint conditions are now vacuous. The 32,100 trimmed-slot excess counts something different from the 2,947 direction pairs.

**Replay:** `python3 -I verify.py ATLAS_DIR BASE_PY` with the same SHA-pinned two-input atlas and physical 221-coordinate base-row generator as in the preceding references. The argument uses only its old four-absence rows plus the stated halfspace rows. The four exact duals assert rational vector identities in all coordinates; no numeric optimization, floating-point decisions or unverified branch residues enter the verifier.

