# At most six angle-ten neighbours and six angle-ten root incidences per genuine 018

Zhang, Yongxian

This is an all-rank restriction in a hypothetical SRG(99,14,1,2), not a graph nonexistence claim. Let N be the number of true unoriented 018 lines, a_j their pair stock at absolute scalar product j, and C_j the count of all their common root/four-neighbour slots at this product, counted per pair per slot. Then

    a10 <= 3 N,     C10 <= 3 N.

These are separate ceilings, not additive. In particular the missing part of a 018/018 repeat cannot be filled by freely choosing the charge-one cost-51 inventory. Also let d_x be the actual angle-ten graph degree and L_s the number of physical unoriented neutral axes of squared norm s (at 26, raw including nonunit). Then

    sum_x binom(d_x,2) <= min(a3,71 L20) + min(a4,16 L22)
                         + min(a5,16 L24) + min(a6,21 L26).

The last term is NOT zero merely because unit 026 is absent. One can also apply each of its four component inequalities separately. In the absence of a particular cost 20/22/24, the corresponding steps disappear.

**The actual endpoint and its two halves.** Orient the endpoints y,z of an angle-ten two-step at x so that x.y=x.z=10. The outgoing q=x-y, r=x-z are true 016 axes, oriented with x.q=x.r=8. Write t=q.r, giving y.z=2+t. The [physical two-step lemma](../2026-12-24-true018-no-fourcycle/README.md) leaves endpoint products 0,3,4,5,6,7,8,10. The value 0 would make y+z-x a 014 with product -6 with q, impossible by the [all-rank Fano/016 terminal](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7). The established [all-rank exclusion of 016 product five](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513), [six](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0), and [larger products](../2026-12-25-all-rank-no8-global-consequences/README.md) gives |q.r|<=4. Hence t is 1,2,3 or 4. No two such endpoints can share the same slot with x, since all three would then be aligned at that root and y.z would have to be at least seven. Thus the angle-ten pairs in any true 018 slot are a matching.

Each q uses a half H of four sites of each sign on x and eight private sites off x; on x all signs of q agree with x. For the corresponding half K of r put b=|H intersect K|. On x, y,z coincide on 2+b signed sites, since both vanish on their own half. If b>=5 then in order to have y.z<=6 the endpoints must have at least b-4 opposite overlaps outside x. Their full support intersection is therefore at least 2b-2. The [exact support table](../2026-12-25-all-rank-018-slot-and-support/README.md) has maximum eight for any endpoint product 3 through 6. Thus only b=5, k=8 is left, with exactly one opposite overlap and no further like overlaps. This gives y.z=6, but at six the support intersection is at most six. Hence b<=4. In particular the halves are distinct.

If b=0, a private site common to q and r cannot have equal signs. Indeed it has positive x-height by the [physical 4+4 half analysis](../2026-12-24-four-product-four-star/README.md). At a positive private site for q, all its negative x-neighbours are in H: being negative on y=x-q, it cannot touch a negative x site outside H (also negative on y). When the sign is negative, use the positive x-neighbours instead. A same-sign overlap would therefore touch H intersect K. With empty intersection we would have q.r<=0, contradicting t>=1. All distinct halves in a physical star consequently meet in **one to four sites**.

**The small exhaustive census.** Generate both shores of the actual signed 018 support as a 4-regular bipartite graph on 9+9 vertices, with every same-shore pair having at most two common neighbours. The generator is the short catalog prelude of [four-product-four star](../2026-12-24-four-product-four-star/verify.cjs). It adds the nine 4-subsets on the named opposite shore, canonicalizing the incidence matrix of every prefix by partition refinement and individualization. This only identifies graphs isomorphic preserving shores. The check for each opposite-column pair gives 26 complete boards out of 68 one-sided candidates. We make no sufficiency claim about these boards.

On each board take all 4+4 halves with 11 or 12 opposite edges and maximum occupied internal degree three, as established [here](../2026-12-24-018-angle10-low-crossing-excluded/README.md). A complementary x site p has q-height equal to its number of x-neighbours in H (they all have sign opposite x(p); q and y are unit, all four opposite neighbours of x account for the options). It must be at most two. Its four-neighbour slot is shared by y precisely when that number is zero: all four opposite x-neighbours must remain in y, and hence are exactly its four opposite y-neighbours. The single-half [dual-blind proof](../2026-12-24-angle10-dualblind/README.md) permits at most one such root at e=11; e=12 requires exactly two, one per complementary shore by the private height sum (see [three-product-four star](../2026-12-24-three-product-four-star/README.md), final section). No source can occur twice at the same half by b<=4. Take all subsets such that the half intersections are 1..4 and the slot-root sets are disjoint, as just proved. A depth-first traversal, without a cutoff, gives:

|maximum on a board|0|1|2|3|4|5|6|
|---|---:|---:|---:|---:|---:|---:|---:|
|number of boards by degree maximum|4|1|2|3|5|6|5|
|number of boards by total slot-root maximum|7|0|8|0|9|0|2|

Summing either local maximum across the N actual lines counts each pair, or each pair-slot, **twice**. This proves the two displayed first-moment inequalities.

**Physical price for the two-step itself.** The unoriented neutral line W=y+z-x has squared norm 18+2t, and its sign is fixed by x.W=2 once x is oriented. Fix one orientation per W instead. Every assigned step uses two different 016 fields q,r satisfying W+q and W+r both genuine 018s, q.r=t and W+q+r equal to its central 018. This inverse is unique up to interchanging q,r; simultaneous reversal was removed by the orientation of W. A pair of endpoints of absolute product 2+t has at most one center by the physical angle-ten C4 exclusion.

For all 016 fields q with W+q a genuine 018 one has W.q=-(8+t). Different fields here come from different lines and have pair-product at most four. Their projections perpendicular to W in the 44-dimensional negative eigenspace therefore have pair-product at most 4-(8+t)^2/(18+2t)<0. At most 44 such vectors exist: given more than dimension+1 vectors, affine dependence separates the balanced sum-zero coefficients into disjoint nonempty positive and negative parts; their equal sums would have negative mutual product, impossible. With m their count and e the number of assigned steps,

    (8+t)^2 m²/(18+2t) <= ||sum(q)||²
                           <= 4m²+12m-2(4-t)e.

Use also e<=binom(m,2). Optimizing over the 45 possible integers 0<=m<=44 gives e<=71,16,16,21 for t=1,2,3,4 respectively. Combining with the endpoint-pair bound gives the stock inequalities as stated.

Run `node verify.cjs` (standard Node, no dependencies or downloads) to regenerate the support census, all clique covers, and the four integer price bounds.
