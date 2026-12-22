# Exact lower endpoint 99,381 on the terminal six-family rank-38 face

Zhang, Yongxian.

The whole terminal-six interval for the number (B=G337) is now **99,381 ≤ B ≤ 100,202** (endpoint difference **821**). The new exact lower proof excludes the twenty integers 99,361 through 99,380. It also excludes the next four integers on the Q=2 zero-T, zero-E branch, but not yet for every Q. This is not an exclusion of the terminal face or of rank 38.

## Complete coverage

Start with the [earlier lower endpoint 99,361](../2026-12-22-terminal-six-low-tree-99361/README.md) and [upper endpoint 100,202](../2026-12-22-terminal-six-upper-tree-100202/README.md). By the [positive-T envelope](../2026-12-22-terminal-six-positive-T-envelope/README.md), all cases with T>0 have B≥99,385. At T=E=0 the previously certified Q=0,3,4 bounds are 99,508, 99,479 and 99,654, respectively. The earlier branch reductions exclude Q≥5 and native H≥1. Thus only Q=1 and Q=2 need new trees over this interval. The integer G counts the applicable shared-zero flag and is between zero and Q. All two Q=1 roots and all three Q=2 roots are checked. No root fixes the separate global directed neutral count G014 to zero.

The trees add the [full-private marked receipt inequalities](../2026-12-22-D0-full-side-no-EX.md) and use the physical integer forms of the previous lower proof. Five additional primitive integral coordinates PP, PU, PV, PI, PL are independently verified by `verify_primitive.py`, using the original station atlas, the terminal family absences and T=0. The native count C014 is zero by the [original-at-seven Fano exclusion](../2026-12-20-rank38-original-fano/README.md), not by a global G014 assumption. The native C222=H vanishes by the [no-native-Hoffman exclusion](../2026-12-21-last-six-no-native-Hoffman/README.md) and the earlier H≥2 reductions. No tree uses the new fifth-edge price or any signed guard.

| Q | G | Integer range | Binary splits | Interval nodes | SHA-256 of gzip |
|--:|--:|:--|--:|--:|:--|
| 1 | 0 | 99,361–99,380 | 3 | 2,416 | `cee1691766154ddb118425adefff1df59f0c177c141f050fd00f4bbd94f103a3` |
| 1 | 1 | 99,361–99,380 | 0 | 2,483 | `68cd9fdd1105c18744369be3ab9cfc95da5f7c278dece780e4e74216527ed3d5` |
| 2 | 0 | 99,361–99,384 | 0 | 16 | `35e2f82a8cee696c011b670f511524dadff0383e79a2289382546fb4a5039aea` |
| 2 | 1 | 99,361–99,384 | 0 | 20 | `2d6dcee584c086fea928f4e78f97b517224852d1ece07e3ac9c04181d7e7fe01` |
| 2 | 2 | 99,361–99,384 | 0 | 31 | `9b6806833d052135064db34079f4bae5912dae57d593aa1be3161222cfb20784` |

## Independent replay

Use the [original SHA-pinned low-tail verifier](../2026-12-22-terminal-six-low-tail-envelope/verify.py) as OLD and the [same six original inputs](../2026-12-22-terminal-six-exact-tree-100248/README.md) in the order TRANSFER, STATION, UNRES, CONVEX, STOCK, JOINT. The STATION tar archive contains `stable38.json`. Each coefficient and interval is exactly checked, with FLINT optional for rational row reduction.

```sh
tar -xOzf STATION stable38.json > stable38.json
python3 verify_primitive.py OLD stable38.json
python3 verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT \
    Q1-G0.json.gz Q1-G1.json.gz Q2-G0.json.gz Q2-G1.json.gz Q2-G2.json.gz
```

The full independent replay checked the five primitive coordinates and all five exact tree keys. Its checker rejects guard nodes and extra or missing tree keys.
