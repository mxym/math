# Seven further saturated old-rank-36 shells

Research: Zhang, Yongxian.

Use the [preceding saturated star replay](2026-12-20-rank38-saturated-fourth-seven.md) and its [generic driver](2026-12-20-rank38-saturated-1737.md). The indices below are rooted colored shell types, not whole graphs. The exact old relabeling fixing the center and exchanging the two single-station labels was verified on each physical shell; this does not assume any automorphism of a hypothetical completed graph.

| Index | Center | Port | First representatives | Second candidates | Gate counts |
|---:|---:|---:|---:|---:|:---|
|2445|30|31|403|6672|2569806/262/118748/0/0|
|2078|11|13|368|7447|2620030/175/120291/0/0|
|2222|15|18|367|7547|2619385/97/150267/0/0|
|2186|15|18|362|7459|2579928/137/120093/0/0|
|2096|11|13|372|7454|2651356/149/121383/0/0|
|2421|8|9|410|6789|2625710/201/157579/0/0|
|3432|18|19|384|7232|2662951/150/113987/0/0|

The first three disjoint gates account for 19,232,685 representative × matching branches in total, including 18,329,166 rejected at the first gate. No row reaches the final existence or undecided gates. Run `python3 2026-12-20-rank38-saturated-batch-check.py 2026-12-20-rank38-saturated-fifth-seven1.json 2026-12-20-rank38-saturated-fifth-seven2.json` to replay the exact compressed receipt accounting; the generic driver uses the listed explicit matchings and the stated sites and ports for full regeneration.

These seven profiles are distinct from the previous 34, taking the specified old-rank-36 stratum to **41 of 79 excluded**. They do not cover all 155 coarse saturated possibilities, and they do not exclude rank 38.
