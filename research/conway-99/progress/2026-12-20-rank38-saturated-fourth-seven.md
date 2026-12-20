# Seven more saturated triangle shells — complete ten-neighbor star replays

Zhang, Yongxian.

Same schema and driver as the earlier saturated additional batches. The chart index is the zero-based index in the colored cubic-multigraph list, not an unrooted 99-graph count. Reproduce using the prior saturated shell/star driver with the three explicit matchings and optional site/port in each JSON input. The compressed rows are plain JSON after base64 and zlib decoding, not executable. Each raw candidate first cap has one representative in the recorded orbit/weight data; the ordered site and its marked port have a shore-preserving-or-swapping stabilizer of size two (since on this connected cubic core a chosen station image plus the shore permutation determines all images). Work uses only the existing common-neighbor, real Gram, and mod-7 star gates, with no automorphism of the full graph.
  
Index, center, distinguished port, first caps / symmetry representatives, second caps, gate totals (cannot extend anything at gates 3,4):
```
1738 11 13 692 351 7296 2417686/91/143119/0/0
1744 20 21 705 355 7308 2453356/103/140881/0/0
2223 15 18 709 357 7313 2470027/141/140573/0/0
2102 5 7 745 378 6725 2426302/217/115531/0/0
1739 11 13 702 356 7269 2444463/111/143190/0/0
2250 15 18 705 355 7338 2464712/121/140157/0/0
2505 27 38 705 362 7283 2493741/111/142594/0/0
```

The complete orbit rows and their raw multiplicities are in [2026-12-20-rank38-saturated-fourth-seven1.json](2026-12-20-rank38-saturated-fourth-seven1.json) and [2026-12-20-rank38-saturated-fourth-seven2.json](2026-12-20-rank38-saturated-fourth-seven2.json). The full first representative (not just the total) was separately regenerated from the listed inputs for all seven to check the center/port choice. The [receipt checker](2026-12-20-rank38-saturated-batch-check.py) takes both JSON files as arguments. For full replay, use the [generic star driver](2026-12-20-rank38-saturated-1737.md) with each exact input and no cutoff.

Together with the [previously published 27](2026-12-20-rank38-saturated-first-additional.md) this records 34 of the specified 79 saturated old-rank-36 charts. Not a full enumeration of all ordinary roots or a contradiction for rank 38.
