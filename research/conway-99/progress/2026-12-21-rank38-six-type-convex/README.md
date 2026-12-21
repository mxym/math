# Rank 38, no genuine 018 or 026: eighteen more six-type exclusions and size-independent forcing

Zhang, Yongxian

Independent of the proposed global 2,772 cost-21 cap, the same physical quadratic fan inequalities that closed the size-five class eliminate 18 of the previously remaining 23 six-type supports. This changes the six-type census from 103/126 to **121/126**. These cases are a different denominator from the completed 126/126 five-type table. The ordinary upper cap N121≤6802 or N016≤2310 may enter an individual dual under its established scope. The four cases also excluded by a proposed stronger N121≤2772 have not been added a second time.

The five still unexcluded six-type labels all contain {016,127,337}. Their other three selected types are {020,024,121}, {020,125,226}, {024,121,230}, {024,226,230}, {125,226,230}. Thus a rank38 graph with no016, no018 and no026 must have ≥7 selected types. In particular this is not an exclusion of every six-type support, and none of the relaxed survivors is a construction.

The independent graph-wide certificates in this package restrict *only* rank38 with no genuine 018 or 026, not the total number of selected types: N024+N125≥1119 and N016+N024≥224, so 024 or 125 is mandatory, and 016 or 024 is mandatory. Further, N016+N020≥688, N020+N230≥7491, N127≥1861, N337≥49315, N121+N127≥8663 and N024+N127≥18477. See `dedup.py` for exact rational bounds. The two sums involving neutral pairs only are rounded to the next even integer. N337 counts the charge-three orientation, and N127 the charge-one orientation, not their antipodal copies.

Each occurrence of a new nonnegative quadratic is checked on every admissible integer colored-neighborhood signature by `geometry.py`. For details see the [five-cone proof](../2026-12-21-rank38-five-type-closure/README.md): linear and distinct ordered quadratic near/far features come from raw ordered 2- and 3-station atoms with the SRG graph's exact pair/third multiplicities. The 513 graph-wide histograms used under no018/no026 include the raw026 nonunit strata and raw127's possible −2 from 226. The fixed/native C versus W−C distinction is retained. No optimum or solver precision is trusted; every used polynomial is exhaustively checked and the 138-coordinate certificate is combined in rational arithmetic.

Replay: `python geometry.py; python verify.py; python dedup.py`. To compare independently, supply a regenerated original 138-coordinate station chart to `verify.py` and the preceding 103-census's own `summary.json` to `dedup.py`; `verify-shell-meta.py ATLAS_DIR` checks all original raw labels and range bounds. These files include all source rows needed for standalone verification, with the usual python-flint dependency for the geometry.

## Independent replay

Rebuilt the 513 profiles, 201 inherited geometric rows and all 224 nonnegative quadratic occurrences. All 26 rational identities verified against both the packet rows and the independently regenerated chart. The 60 value sets and atom coordinates match the canonical atlas, and the prior 103-census `summary.json` gives exactly the same disjoint update. Archive SHA-256: `2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be`.
