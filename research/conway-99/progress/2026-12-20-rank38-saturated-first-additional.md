# Twelve further complete saturated triangle-shell exclusions

Zhang, Yongxian · 2026-12-20

Rank 38 excludes the twelve specified 39-site shells below, in addition to [#1737](2026-12-20-rank38-saturated-1737.md). All are connected inputs with old finite rank 36 in the [saturated triangle catalogue](2026-12-20-rank38-saturated-triangle-reduction.md). This gives thirteen complete exclusions within the catalogue's 79 old-rank-36 types, not an exclusion of all 155 saturated shapes or a proof that a saturated triangle must occur.

The [first seven cases](2026-12-20-rank38-saturated-first-additional.json) and [next five](2026-12-20-rank38-saturated-next-five.json) give all physical matchings, root sites, and compressed per-word receipts. Use the compulsory-word and adjacent-mate argument in #1737. All old/site common-neighbour bounds, finite residual frames (including isotropic alternatives in split planes), and compatible choices of the other eight stations with a four-edge matching are tested. Orbit reductions are for the partial input, not an assumed symmetry of the putative whole graph.

| Chart | Old Gram discriminant class | Compulsory words / reps | Mates per rep | Initial gate | Insufficient sites or ports | No four matching pairs |
|---|---|---:|---:|---:|---:|---:|
| 2514 | square | 835 / 222 | 6906 | 1467180 | 99 | 65853 |
| 2468 | square | 855 / 228 | 6858 | 1494120 | 132 | 69372 |
| 2268 | square | 851 / 228 | 6866 | 1495118 | 92 | 70238 |
| 2249 | nonsquare | 873 / 233 | 7291 | 1604939 | 33 | 93831 |
| 2510 | nonsquare | 889 / 236 | 7315 | 1634510 | 48 | 91782 |
| 3077 | square | 597 / 305 | 6470 | 1884438 | 162 | 88750 |
| 2998 | nonsquare | 603 / 306 | 6482 | 1870746 | 180 | 112566 |
| 2989 | nonsquare | 633 / 323 | 6146 | 1877803 | 155 | 107200 |
| 3172 | square | 659 / 336 | 6133 | 1982296 | 259 | 78133 |
| 2185 | nonsquare | 659 / 336 | 6749 | 2144299 | 150 | 123215 |
| 2991 | square | 615 / 311 | 6476 | 1922764 | 183 | 91089 |
| 3019 | nonsquare | 715 / 364 | 6186 | 2127770 | 204 | 123730 |

All rows have zero unresolved or cutoff branches. The [receipt checker](2026-12-20-rank38-saturated-batch-check.py) checks the integer receipts and orbit weight sums with the Python standard library. For a full reproduction, extract the desired case's `input` object and use the [generic bank and search scripts](2026-12-20-rank38-saturated-1737.md), in the half-open range from 0 to the corresponding representative count, with no candidate cutoff. For example:

```sh
python3 2026-12-20-rank38-saturated-batch-check.py 2026-12-20-rank38-saturated-first-additional.json 2026-12-20-rank38-saturated-next-five.json
python3 -c 'import json; print(json.dumps(json.load(open("2026-12-20-rank38-saturated-first-additional.json"))[0]["input"]))' > input.json
OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-any-triangle-star-bank.py < input.json | node 2026-12-20-rank38-any-triangle-star-check.js 0 222 0
```
