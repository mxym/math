# Whole terminal rank-38 lower end: B at least 99,386

Zhang, Yongxian

We exclude B=99,385, strengthening the [preceding lower bound](https://github.com/mxym/math/commit/2d3f5104fb5ff73adc05fd5bd4855f0c67e9d479). The [companion positive-T argument](../2026-12-22-terminal-six-positive-99393/README.md) puts all T>0 at B≥99,393; this package handles *every* T=0 case at the new endpoint, with no assumption on the global 014 population. Native H=0, E=0 and Q=0,3,4,≥5 exclusions at this endpoint remain as in the [original lower branch coverage](../2026-12-22-terminal-six-low-tree-99381/README.md). Unlike the previous integers, Q=2 must be considered and its shared-zero flag may be 0, 1 **or 2**.

On Q=1 the earlier 335 exact affine upper per G, combined with G335≡5B≡2 (mod7) and 5-divisibility below 26, leaves exactly 30 or 37; both are within this test, and in particular 37 is not dropped by rounding a previous endpoint's cap. The positive dual weights do not involve prior B.floor/B.ceil. The four exact interval trees for (G,stock)=(0,30),(0,37),(1,30),(1,37) have 9,1,8,2 nodes. For Q=2, direct trees with G=0,1,2 and unrestricted G335 use 6,8,6 nodes. Every interval empties after conditioning on its explicit physical integers. There are 40 interval nodes in these seven proofs.

    python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT

The checker reconstructs the unmodified source chart separately at the true Q/G values, verifies every coordinate of all bounds and node identities, and enumerates every integer child. The eight input arguments and their SHAs match the 99,381 endpoint package. This is an endpoint exclusion, not nonexistence of the family or the graph.

Extract the attached `terminal-99386.tar.gz` (SHA-256 `91e9d2cc6cd08888030f0064e447646e0e7b106c44d802da76d4015018f64840`). A separate exact replay of the package against the pinned chart sources passed.
