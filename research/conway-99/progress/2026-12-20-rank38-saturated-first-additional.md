# Four further complete saturated triangle-shell exclusions

Zhang, Yongxian · 2026-12-20

In addition to [#1737](2026-12-20-rank38-saturated-1737.md), rank 38 excludes the four specified 39-site shells #2514, #2268, #2468 and #2249 in the [saturated triangle catalogue](2026-12-20-rank38-saturated-triangle-reduction.md). All have old finite rank 36. This gives five full exclusions among the catalogue's 79 local-rank-36 types, not an exclusion of all 155 saturated shapes or a proof that a saturated triangle must occur.

The [input and full receipts](2026-12-20-rank38-saturated-first-additional.json) specify the three physical matchings and the selected wing site and old port for each case. Use the same compulsory-word and adjacent-mate argument as in #1737. All old-site and new-to-old common-neighbor bounds, finite residual frames, and compatible ways to choose the other eight stations with a four-edge matching are tested. The orbit reductions concern actual automorphisms of the old 39-site graph preserving the selected unordered old pair. None assumes graph-level symmetry.

| Chart | Compulsory words / orbit representatives | Candidate mates per representative | Initial gate | Insufficient sites/ports | No four matching pairs | Unresolved |
|---|---:|---:|---:|---:|---:|---:|
| 2514 | 835 / 222 | 6,906 | 1,467,180 | 99 | 65,853 | 0 |
| 2268 | 851 / 228 | 6,866 | 1,495,118 | 92 | 70,238 | 0 |
| 2468 | 855 / 228 | 6,858 | 1,494,120 | 132 | 69,372 | 0 |
| 2249 | 873 / 233 | 7,291 | 1,604,939 | 33 | 93,831 | 0 |

The [receipt checker](2026-12-20-rank38-saturated-batch-check.py) checks every compressed row and the orbit weight sums with the Python standard library. To regenerate the search independently, extract the desired chart's physical `input` object as a JSON file and run the generic star bank and checker published with #1737, with half-open representative range `0 222`, `0 228`, or `0 233` as indicated and final argument `0` (no cutoff). For example:

```sh
python3 -c 'import json; print(json.dumps(json.load(open("2026-12-20-rank38-saturated-first-additional.json"))[0]["input"]))' > input.json
OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-any-triangle-star-bank.py < input.json | node 2026-12-20-rank38-any-triangle-star-check.js 0 222 0
```
