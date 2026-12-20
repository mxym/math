# All six pure-H individual binary directions excluded

Zhang, Yongxian.

For each direction, all 209 scalar charts and all 400 marked ten-point frame choices at each chart were covered. There are no feasible frames and no search caps. These are six exclusions of individual binary annihilator directions throughout H+B at shared F7 harmonic dimension one. They do not independently exclude any new entire F7 scalar chart. In the rank-six outward case any remaining nontrivial binary relation must mix H and B; rank seven has no individual relation. No inference is made here about the 31 mixed directions.

| Binary direction | Scalar charts | Frames/chart | Feasible / capped | Total nodes | Max nodes per chart |
|:--|--:|--:|:--|--:|--:|
| 10 | 209 | 400 | 0 / 0 | 156207173 | 3037775 |
| 12 | 209 | 400 | 0 / 0 | 157377147 | 2959393 |
| 17 | 209 | 400 | 0 / 0 | 142983753 | 2891031 |
| 29 | 209 | 400 | 0 / 0 | 146038298 | 1662764 |
| 35 | 209 | 400 | 0 / 0 | 147522049 | 2611534 |
| 41 | 209 | 400 | 0 / 0 | 139669494 | 2879401 |

Total frame tests: 501,600. The raw per-chart receipts are supplied as base64-encoded gzip streams. To unpack one, use e.g. `base64 -d pure-h-10.tsv.gz.b64 | gzip -dc`. Full independent recomputation: `python3 replay.py 10 12 17 29 35 41` with the inputs and dependencies listed in METHOD.md; each generated frame count and site label is checked rather than trusted as an unverified orbit.
