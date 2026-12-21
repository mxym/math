# Rank 38: 61 of 70 five-type supports without 121 are excluded

Zhang, Yongxian

Assume rank 38 and no signed-unit 018, 026, or 121 graph-wide. Among supports with exactly five of the twelve selected marking types, the [three-family cover](../2026-12-20-three-family-cover/README.md) forces 337. There are 70 possible choices for the other four types. Strict positive rational bounds exclude **61**. The remaining extra quadruples are:

| Extra types (together with 337) |
| --- |
| 016 / 020 / 024 / 127 |
| 016 / 020 / 125 / 127 |
| 016 / 024 / 127 / 230 |
| 016 / 125 / 127 / 230 |
| 016 / 127 / 226 / 230 |
| 020 / 024 / 125 / 127 |
| 020 / 024 / 127 / 226 |
| 020 / 125 / 127 / 226 |
| 020 / 125 / 127 / 230 |

They are unexcluded by this chart, not realized. **Subsequent result:** the [modular Fano packing theorem](../2026-12-21-rank38-fano-upper-support/README.md) excludes 020/024/127/226/337, leaving eight with no 121 and nine in the full exactly-five branch. Its row below records a necessary bound in the older relaxation, not a remaining candidate. Combined with the [55/56 result with 121](../2026-12-21-rank38-five-support-55.md), the total is **116/126** exactly-five supports excluded at rank 38 without 018 and 026. All ten unexcluded supports contain 127. Larger supports and other branches of rank 38 are not resolved.

## Exact arithmetic

Use the 138-coordinate station chart from the [previous certificates and station atlas](../2026-12-21-rank38-five-support-54/README.md#rebuilding-the-station-chart). In each proposed support, the excluded types are zero graph-wide. The proof writes the graph-wide population sum for some of those absent types as a strictly positive rational constant plus a nonnegative linear combination of chart rows and applicable auxiliary rows. The ordinary coefficients of the unit shells are multiplied by 344 to give graph-wide oriented counts. The extra rows are the rank-free [norm-16 bound](../2026-12-20-no-four-matched-cubes/README.md#6-counting-consequences) and the two conditional [Fano prices](../2026-12-21-rank38-five-support-54/README.md#transferred-physical-rows).

Run `python3 verify.py` with the archive in this folder. It checks the assumptions for each face, applicability of the Fano inequalities, positivity, and cancellation over all coordinates. No linear optimizer is used to verify a certificate. The archive SHA-256 is `f73d1513c03f09dc5534818384b957fa02071e965677643bf7db323fa06b2850`.

For a row-provenance replay, regenerate the station chart using the atlas README and run `python3 verify-chart.py /path/to/rank38-135040-transfer-reduced.json.gz /path/to/atom-index.json.gz`. The selected 733 station rows were compared with the full independent regeneration after an exact rational change of free-coordinate basis.

## Exact population floors for the nine unexcluded supports

All counts are graph-wide. The last column is a lower bound on the number of distinct 337 fields on **one** positive pair; divide the graph-wide 337 floor by the 4,158 nonedges and round up.

| Extra marking types | 337 minimum | 127 minimum | 337 on one pair |
| --- | ---: | ---: | ---: |
| 016 / 020 / 024 / 127 | 106,759 | 185,115 | 26 |
| 016 / 020 / 125 / 127 | 139,507 | 179,748 | 34 |
| 016 / 024 / 127 / 230 | 76,832 | 162,304 | 19 |
| 016 / 125 / 127 / 230 | 76,832 | 149,740 | 19 |
| 016 / 127 / 226 / 230 | 59,160 | 61,184 | 15 |
| 020 / 024 / 125 / 127 | 123,896 | 199,983 | 30 |
| 020 / 024 / 127 / 226 | 160,075 | 45,593 | 39 |
| 020 / 125 / 127 / 226 | 102,566 | 49,869 | 25 |
| 020 / 125 / 127 / 230 | 118,560 | 167,540 | 29 |

These are lower bounds, not exact minima. In particular the 39-field concentration is conditional on the extra types 020 / 024 / 127 / 226, not all nine. None of these counts alone proves nonexistence for a remaining support.

Run `python3 verify-floors.py` to replay all 33 exact positive population bounds, including the two columns above; the archive SHA-256 is `28892523bb7002699640add837f4d7d36dbb76c3d12bc82212ea217f9431cc1a`. For the basis check, use the same `verify-chart.py` command with `--archive floors.json.gz`; 587 ordinary station rows matched the regenerated chart exactly.
