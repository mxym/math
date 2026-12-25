# An exterior incidence rearrangement and 754 impossible 022 support boards

Zhang, Yongxian

We continue the [full 5,196-board classification](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) on the same rank-42 no-Fano, determinant-49, N=412 endpoint with one extra 123. Assume a true 022 whose eleven-point shores P,Q each induce two disjoint edges. Only its 22-vertex induced support graph C is initially specified. The exterior incidence test below excludes **754** of these boards, including **68** of the [previous 73](https://github.com/mxym/math/commit/04af20b8e2155648a3575ebf9bd13a27e6e95560); this is **686 new board exclusions** and leaves **4,437**. None of those 4,437 is claimed to occur in a 99-graph; the e=2 family and the entire endpoint remain open.

## The exterior mixes the two shores

For each of the 77 exterior vertices x let F_x be the neighbor footprint of x in the 22 sites. Its number of neighbors in each shore is the same because Aq=−4q. In this e=2 case the established height distribution is one empty footprint (the center), fifty of height one (one site in each shore) and 26 of height two (two sites in each). Write Y with these 77 incidence columns. Then G=YYᵀ=12I+2J−C−C² by the SRG equation. The key point is that the **26 actual positive pairs must be paired with the 26 actual negative pairs**, not merely accounted for independently. A same-shore pair ij occurs in precisely G_ij height-two footprints (counting individual vertices). The number of height-one footprints at i is G_ii minus the sum of G_ij over the ten other sites on that same shore.

Take arbitrary U⊂P, V⊂Q. The values of |F_x∩U| in each height layer have a completely determined multiset: the single-site and pair multiplicities are given above. The corresponding two multisets for V are determined in the same way. Their actual mixed sum over all exterior vertices is exactly M=Σ_{u∈U,v∈V}G_uv. For each of the two layers sort its two lists in the same order for an upper bound, and in opposite orders for a lower bound, adding the two layers. This is the elementary rearrangement inequality: swapping an inverted pair changes the total by the product of the two corresponding differences. No graph relaxation or solver is used in this inequality.

There are **744 canonical boards** with recorded choices of U,V for which M violates the indicated bound: 630 miss by one, 105 by two, nine by three. As a concrete example, board 381 is excluded by two actual shore subsets; their masks, direction, mixed moment, and limit appear in the certificate table. Every row can be verified by sorting just four short integer lists. We do not need an assertion that the searches for good U,V were exhaustive.

## Weighted pairs and scarce triples

Ten further, distinct boards have integer inequalities valid for every possible footprint. Attach signed prices to selected pairs, nonnegative prices to triples, and a common signed price to every height-two footprint. For each height-one or height-two footprint F, the price of its pairs and triples plus the applicable height-two price must be nonnegative. This is verified simply by testing all one-plus-one and two-plus-two subsets for which every pair has positive entry in G; there is **no** spectral, adjacency-budget, or floating-point pruning.

Sum across the hypothetical exterior. Each pair ij occurs G_ij times, and each triple occurs at most once: two distinct exterior vertices sharing three support neighbors would violate both the adjacent and nonadjacent common-neighbor limits. Exactly 26 vertices have height two. These totals give a strictly negative integer upper bound on a sum of nonnegative prices. The certificate is thus unconditional given each of those ten boards. This argument shows why some obstructions are invisible when the two shores' pair deficits are matched without the mixed entries or the limited three-site capacities.

## Replay

First produce OUT with the 5,196-board predecessor's command `python3 -I -B verify.py OUT` (or reuse that run's output). Then run `python3 -I -B verify.py OUT` from this directory; Python 3.10+ suffices. The two board inputs are pinned by SHA-256. `moment.txt` has zero-based board ID, positive gap, the two binary shore masks, sign (+1 upper, −1 lower), observed mixed sum, and bound. `covers.json` contains the ten signed price certificates. `previous-ids.txt` only records the 73 earlier IDs to check overlap, not as substitutes for those previous certificates.
