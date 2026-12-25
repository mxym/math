# No positive-triple endpoint in a minimum-two-root e=4, X=27 axis

Author: Zhang, Yongxian.

Assume a true 026 with four disjoint matched edges in each shore, each edge having its unique triangle cap in the opposite shore. Suppose there are only two eligible roots across both signs and X=27. Then the actual field g=(3I-A)1_E+2 has **no positive triple**. Combined with the [negative-triple exclusion](https://github.com/mxym/math/commit/13aa6e1f94e7518d6ca2fc3abcecbd7a2a43278e), every actual rank-38 candidate in this minimum-root layer has |g|<=2 on the entire graph. The argument below excluding the positive triple itself uses only the physical matching, integral eigenfield identities and common-neighbor counts; no finite-rank assumption enters it. This does not exclude ordinary 339s with three independent positive sites, all X=27 two-root axes, or X=27 positive triples on axes having more than two roots.

## Exact normalization

Let i be the positive triple. Orient u so i belongs to its positive shore. The preceding [true 339 reduction](https://github.com/mxym/math/commit/13aa6e1f94e7518d6ca2fc3abcecbd7a2a43278e) gives b=d_i-g, a genuine signed-unit charge-three norm-39 field. Its three positive sites lie among the five positive singletons, as proved from the charge mass and their total sum. There are no other doubles or triples of g. E consists of the eight positive and eight negative endpoints, with g=4-t on each, t the number of opposite endpoint neighbors. The total of g on each endpoint shore is five. On endpoints other than i we therefore have g=0 or 1. Both endpoint neighbors of i (its positive mate and its unique negative endpoint neighbor) have g=0: on a neighbor b=-1-g, and in the minimum-root case g>=0 on E. Thus the mate has all four opposite endpoint connections.

Number i as the first (0) positive endpoint and its mate 1; number its sole opposite endpoint neighbor 0 in the negative shore. Each pair-to-pair cell is a partial two-by-two matching, since the unique triangle cap is a singleton. Consequently the mate 1 connects to the other negative endpoint 1 in pair zero. Flip each other negative pair so that the mate connects to its odd endpoint as well. This fixes the first cell row: endpoint 0 sees only 0, endpoint 1 sees 1,3,5,7. The three missing opposite endpoints 2,4,6 have exhausted their allowed single deficiency, and endpoint 0 cannot lose a position at all (g=0).

In the remaining three positive matched pairs, exactly two positions are lost relative to the complete matchings on their 12 cells. They must involve distinct positive endpoints (there is no further double), and distinct negative endpoints among 1,3,5,7. Provisionally complete all cells, and flip each of these three positive pairs so its first cell has identity permutation (the completion is arbitrary if a cell is empty; retaining multiple representations cannot remove a case). The nine other cell permutations are arbitrary bits. Enumerate their 512 possibilities and every allowed choice of the two lost edges. Remove only duplicate labeled endpoint boards or boards where two vertices of one shore would already have more than two common neighbors. There are 360 resulting labeled frames.

## Equip them with genuine singleton footprints

The two-root condition forces the four cap singletons of each sign to be distinct, leaving one free singleton on that side. Label these five singleton sites by the opposite matched edges that they cap, and index 4 for the free site. An endpoint with t cross-endpoint neighbors has one mandatory cap incidence plus exactly 4-t further opposite singleton neighbors. Enumerate all such choices; discard a pair of vertices exceeding its allowed common neighbor count (one for a physical matched edge; otherwise two).

For each positive singleton, b=-g=t-2, so its five t-values must be 2,2,3,3,3. Every negative singleton adjacent to i has b=t-3 in {0,-1}, hence t in {2,3}; the one negative singleton not adjacent to i has t=1 or 2 by total 13. Across both sides of all frames 1,422 one-shore footprints survive; only 36 frames admit a footprint on both sides, giving exactly 432 pairs of genuine candidate footprints. No edge between two singletons need be guessed: the full set of neighbors inside the 26 for EACH endpoint is already determined.

For each such pair, read off g on all 26 sites and form b=d_i-g there. For any matched endpoint j, all three positive entries of b are already among the 26. Every outside neighbor of j therefore contributes 0 or -1. The charge identity (Ab)_j=-4b_j-6 requires
[
               \sum_{k\text{ among the 26},\ k\sim j} b_k+4b_j+6\ge0.
]
Every one of the 432 footprint pairs violates this integer inequality at an endpoint. The largest deficit over j is one in 288 footprint pairs and two in 144. This contradiction uses no LP, assumed completion, or numerical spectral sign.

Run `python3 -B verify.py` in this directory for the complete standard-library replay. The result removes this extreme from the still-open X=27 minimum-root layer; the remaining signed-unit/double patterns are not claimed impossible.
