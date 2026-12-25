# Every bad 337 has at most three opposite-hat eight-switches, and a triple pays genuine 020

Zhang, Yongxian

In any SRG(99,14,1,2), at every Seidel rank and with every palette, Z unordered radius-eight exchanges between bad 337s missing opposite hats satisfy
~~~
             2Z ≤ 2H + min(H,W10),           2Z ≤ 3H.
~~~
H counts the actual bad 337s. W10 counts the real width-ten diagonals made by two opposite-hat eight steps. By the physical Sidon and 230 inverse, W10≤min(E10,ss, U230·min(L020,b6)), where E10,ss counts same-hat bad pairs, L020 genuine unoriented 020s, b6 unordered actual 016-line pairs of absolute product six, and U230 true 230 colors. If no genuine 020 occurs then Z≤H, regardless of 018 or 022. The result is not an upper bound on all bad–bad exchanges.

The [true 016 angle theorem](../../unpublished-neighbor-sieve/norm16-packing.md#a-bound-on-the-overlap-of-two-norm-sixteen-vectors) already forbids absolute seven *without* a color assumption. This confirms that no two actual eight-switches at any source make a width-nine diagonal, even in the presence of many true 018s. The [all-palette Fano matching](https://github.com/mxym/math/commit/998773d701e1ca98061b302847fe150025719db5) also already implies 2E7≤B−H, stronger than a finite-space estimate alone. The new argument concerns *eight* switches and does not take any finite-lattice rank as input.

## The sixteen actual sites

Fix a bad source b, with positive nonadjacent roots P and missing common neighbor h (b(h)=0); the other hat k is negative. The hats are nonadjacent since an adjacent pair cannot have two common neighbors. Let A be the eight negatives of b among the twelve private neighbors of h, and B the eight zeros among the twelve private neighbors of k. Their sizes follow directly from Ab=−4b−6. There are four additional negatives C among the private neighbors of k. In the bipartite graph Gamma on A,B each vertex has degree at most two: its common neighbors with the other hat total two. There is no four-cycle, since two A sites would then have those two neighbors and h in common. Write t1,t2 for the mates of the two roots in the matching on N(h). They belong to A: in the genuine marked 026 b−D1_(P union {h}), either mate has value b(t)+2, which must be a signed unit. Here D=3I−A, and the [marked bad-source theorem](../2026-12-25-rank38-two-physical-026337-marks/README.md) is the actual path reflection, not an assumption that all 026s are bad sources. Both tips have degree at most one in Gamma, since each shares a root with k. The corresponding k-side mates are denoted u1,u2; their values at b need not be negative.

Each opposite switch has genuine positive shore containing k, the four A sites A_i adjacent to h, and three other sites; its negative shore contains h, four B sites B_i adjacent to k, and three others. This is the [four physical pools](https://github.com/mxym/math/commit/60bd4e1de88bcbb0ba576f38e5ae604358f4117d). The induced 4-by-4 chart is the one read from an actual 016 core at its nonadjacent opposite sites h,k. The unique 8-by-8 core up to relabelling, reversal allowed, has [row masks 53,77,83,106,154,166,169,212](../2026-12-20-rank-free-44/); the script checks all 32 nonedges and the transposed deck. They give four 4-by-4 charts up to row/column permutations.

A crucial restriction comes from the [genuine 230 midpoint](../2026-12-20-conway-337-common-pair-midpoint/README.md): a common negative of both endpoints cannot be a height-two zero of the switch, because its 230 entry would be −2. Thus
* No vertex of A outside A_i can neighbor B_i, since it already sees the negative switch site h.
* No site of C can neighbor A_i, since it is a common negative already seeing the positive switch site k.

In particular, every vertex a selected at least once in A_i has **exactly** 2−1_(a in {t1,t2}) neighbors in Gamma. Among its exactly two common neighbors with k, any outside B would be a root or a C site; the C sites are all forbidden. This is stronger than just a bound on the size of each A_i.

## Pair compatibility and physical mate slots

Different switches at the same source agree in sign wherever their supports overlap. At these overlaps, neither like-signed shore intersection can reach four: the overlap inequality in the [all-rank 016 packing](../../unpublished-neighbor-sieve/norm16-packing.md#a-bound-on-the-overlap-of-two-norm-sixteen-vectors) would force at least four on the other, while [absolute products eight](https://github.com/mxym/math/commit/4bb935c3e54cd4da7ce2c55e4407d96ceafb1f89), seven and larger are impossible. Since h and k are shared, both |A_i∩A_j|, |B_i∩B_j|≤2. In particular no two directions use the same chart positions.

When both equal two, the signed overlap is exactly six, its three sites on each shore being the two hats and the four near sites. By the [J7 theorem](https://github.com/mxym/math/commit/4e26d49ec36f0f1ca6aeb43f6be9c656cfc643b8) it is K3,3 minus two disjoint edges. One missing edge is hk, so exactly three edges lie between the two pairs of shared near sites. Conversely any product-six pair necessarily has both near intersections two: the two remaining opposite-sign sites of this J next to h or k must be their neighbors. The width-ten difference is an actual 020 whose two shores are independent by the [one-edge exclusion](https://github.com/mxym/math/commit/25bf1b1b847a020cd4c118370303aae4e2843623). Thus there is no edge from A_i outside A_j to B_j outside B_i, nor with i,j interchanged.

The chosen A_i must each be independent, and so must each B_i. A possible mate pair among A cannot be in any A_i, cannot contain either root mate tip, and cannot have a common B neighbor (an adjacent pair already has h in common). Apart from the two tips the other six A sites lie in the remaining five mate pairs at h, so at least one actual mate edge is necessary. On the k side suppose l of u1,u2 are currently zero and therefore in B. Each must lie in every B_i, since at the other endpoint k is the missing hat and both its mate tips must be negative by the same genuine-026 argument. These l sites have Gamma-degree at most one. The other 8−l B sites must lie in five remaining mate pairs, requiring a matching of at least 3−l real edges. Each such edge must avoid the l tips, all B_i pairs, and common A neighbors. The verifier tests these as necessary conditions only. It does not postulate a particular full graph on either neighborhood.

## Finite classification and division of the global bill

An unlabeled Gamma, preserving the two named shores, is exhausted by its multiset of path and even cycle components. Isolates and odd-vertex paths have two possible majority colors, even paths only one colored class up to reversal. The minimum cycle has six sites. Retain two shores of eight sites, at least two A sites of degree ≤1, and at least six edges (the smallest 016 chart). There are 562 such component multisets. Enumerate actual chart placements with the common-negative condition, then tuples of distinct mutually compatible placements by intersections and the J7 and independent-020 tests. Before the tip and mate conditions there are 17 four-tuples and 214 triples (labelled placements per canonical Gamma, without quotienting by its automorphisms). **All four-tuples fail**. Exactly 104 triples satisfy the displayed tests; these are necessary profiles, not constructions. Of them 24 have precisely one pair with near overlaps (2,2), and 80 have precisely two; none has three or zero.

Every source of opposite-eight degree three therefore spends at least one width-ten remote pair, while no degree exceeds three. Every such pair has at most one middle over the entire graph: its positive pair fixes the root, and two different middles would require disjoint switch supports by the [physical Sidon transfer](https://github.com/mxym/math/commit/68c894405e364862f64083233f6c5e1167f6a1a1), whereas both hats are shared. The displayed degree sum and [true 230/angle supply](https://github.com/mxym/math/commit/578108eaf4380680be563f6f7df46e9eafa2e7bc) follow.

There is also a simultaneous refinement of the 32D-key physical rectangle theorem in that reference; it and its proof require no native rank for these new coefficients:
~~~
2 T(Z,32D) ≤ E16,opp + 3 sum_(t=9..14) E_t,ss + 2E15,ss + E16,ss + E17,ss .
~~~
Indeed the common direction count per true t-side is now at most three. At t=15 two such directions must overlap in at least t−9=6 sites by the true width bound of 25 on diagonally opposite corners; a triple would have three overlap-six pairs, excluded by the table. For t≥16 two directions would need overlap ≥7, impossible. At t=8 both real E16,opp diagonals recover the same square as in the cited theorem.

One conditional sharpened bill is included for reuse: **if distinct true 016s cannot have absolute product five**, a triple cannot contain near intersections (2,1) or (1,2): overlap would be at least five, with six possible only at (2,2). Exactly 48 of the 104 triples meet this added condition and each has two forced ten-pairs. Hence 4Z≤4H+min(2H,W10), and the t=14 coefficient decreases from three to two (all three pair overlaps would have to be ≥5, hence six). This implication is independent of how the angle-five premise is certified.

Run python3 -IB verify.py. No optimizer, external packages, source programs or floating arithmetic.
