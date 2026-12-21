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

They are unexcluded by this chart, not realized. Combined with the [55/56 result with 121](../2026-12-21-rank38-five-support-55.md), the total is **116/126** exactly-five supports excluded at rank 38 without 018 and 026. All ten unexcluded supports contain 127. Larger supports and other branches of rank 38 are not resolved.

## Exact arithmetic

Use the 138-coordinate station chart from the [previous certificates and station atlas](../2026-12-21-rank38-five-support-54/README.md#rebuilding-the-station-chart). In each proposed support, the excluded types are zero graph-wide. The proof writes the graph-wide population sum for some of those absent types as a strictly positive rational constant plus a nonnegative linear combination of chart rows and applicable auxiliary rows. The ordinary coefficients of the unit shells are multiplied by 344 to give graph-wide oriented counts. The extra rows are the rank-free [norm-16 bound](../2026-12-20-no-four-matched-cubes/README.md#6-counting-consequences) and the two conditional [Fano prices](../2026-12-21-rank38-five-support-54/README.md#transferred-physical-rows).

Run `python3 verify.py` with the archive in this folder. It checks the assumptions for each face, applicability of the Fano inequalities, positivity, and cancellation over all coordinates. No linear optimizer is used to verify a certificate. The archive SHA-256 is `f73d1513c03f09dc5534818384b957fa02071e965677643bf7db323fa06b2850`.

For a row-provenance replay, regenerate the station chart using the atlas README and run `python3 verify-chart.py /path/to/rank38-135040-transfer-reduced.json.gz /path/to/atom-index.json.gz`. The selected 733 station rows were compared with the full independent regeneration after an exact rational change of free-coordinate basis.
