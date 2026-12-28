# Genuine 125 fields through three fixed positive keys: their other four positives never repeat

Zhang, Yongxian

Use the literal good keys (p,S) of a genuine charge-one cost-25 field as in the [all-rank common-key bound](https://github.com/mxym/math/commit/63460a6f34fbcb4c9e9d85c75ad22899b4ec05be). In any hypothetical Conway graph, if two different fields share three such keys, **their entire positive intersection is exactly the three marked centres**. The remaining four positives of each are disjoint from the other field's entire support. Fixing three literal keys therefore gives a family in which all residual positive four-sets are pairwise disjoint. Each pair difference is an actual distinct 016, 018 or 020 line, and the numbers of fields in that family are bounded as follows:

|Size c of the union of the three marked negative six-sets|Maximum proved here|
|---|---:|
|12|8|
|13|4|
|14|2|
|15 or more|1|

These are upper bounds, not existence assertions. They do not bound the multiplicity at a single key or the number of uses of an axis across different triples of keys. The edge-colored pair graph on a single family gives an additional actual charge: its 016 edges form a matching, its 018 edges are triangle-free.

## The two-field step

Let k be half the squared norm of the unit difference. By the preceding paper k=8,9,10. Since the difference is unit there are no simultaneous opposite nonzeros. Write a for the number of positive sites belonging to the first field but not the second, the same in reverse. There are 3 marked common positives, 4−a other common positives, 18−k+a common negatives, and k−a private negatives per field. At least twelve common negatives are already used by the three marks: there are eighteen incidences and at most six pairs of incidences from distinct centres at the same target, by physical codegree. Thus k−6≤a≤4. We eliminate the only cases with a<4: (k,a)=(8,2),(8,3),(9,3).

Partition all vertices into classes (marked common positive, other common positive, common negative, positive only in Y, positive only in U, negative only in Y, negative only in U, common zero), of sizes

    n=(3,4−a,18−k+a,a,a,k−a,k−a,74−k).

The Y signs are (1,1,−1,1,0,−1,0,0), and the U signs are (1,1,−1,0,1,0,−1,0). For a site of class i enumerate all eight nonnegative neighbour counts d with sum 14 and d_j≤n_j−[i=j]. Both signed equations, the complete six-negative/eight-zero marked neighbourhood, and blindness of the marked centres to all private sites apply. A site of sign +,0,− in a genuine 125 sees at most 1,3,4 positives respectively by the [positive matching and zero-centre theorem](../2026-12-27-125-zero-centre-graph/). The last bound also follows from the negative-shore degree limit two. The signed-unit difference has equal exterior heights on its two shores, at most two for a 016 and at most three for a 018. Both shores are independent in either case, including 018 by the [rank-free nine-shore proof](../../short-support-packing/README.md). These are all the filters. The actual neighbour triple at any site cannot have been omitted.

Let X_{i,d} count the resulting stars. The exact linear equations are the class populations, equality of directed i–j edge totals, and the common-neighbour moments for a pair in classes i,j. For equal target classes x the column coefficient is 2 binom(d_x,2)+[i=x]d_x and the total is 4 binom(n_x,2). For unequal x<z the coefficient is d_x d_z+[i=x]d_z with total 2 n_x n_z. These are SRG codegrees 2 off edges and 1 on edges. The last two redundant rows record the two zero same-shore edge totals of the difference. The verifier enumerates the rows without an optimizer and multiplies each column by the stored integer price. Its price versus the claimed population is strictly negative, even though all possible actual stars have nonnegative price:

    (8,2): 184 columns, minimum 0, target −99,999,452;
    (8,3): 148 columns, minimum 3, target −99,998,308;
    (9,3): 218 columns, minimum 0, target −99,998,698.

Thus a=4 in every case. Run python3 -IB verify.py (standard library only).

## Same three keys across a whole family

Let m≥2 fields carry the three keys. All three marked points are mutually nonadjacent. The union of their closed neighbourhoods contains at least 3·15−3·2=39 vertices. Every field has the same trace on that entire union and precisely c of its negatives there. By the two-field step all four unmarked positives for each field lie outside the union and are unavailable to every other field, including as a negative. Thus the m residual negative sets, each of size 18−c, occupy a ground set of size at most R=60−4m. If a pair difference has squared norm 2k then its two residual negative sets have intersection exactly 22−c−k. In particular c≥15 precludes a pair.

Write n8,n9,n10 for the numbers of pairs of the three costs. The edges represent distinct unoriented axes even across disjoint pairs inside this family: on the pairwise disjoint private positive four-sets each difference has sign + on exactly the first endpoint's set, − on the second, 0 on all the others. Two 016 edges incident to i would have scalar product 8+8−k_jl≥6 after orientation away from i. This is impossible for different ordinary axes by the [all-rank high-angle exclusions](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0) together with the [angle-seven/eight cap](../2026-12-25-all-rank-no8-global-consequences/README.md). Three edges all 018 would give ordinary product 9, impossible by the [full 018 triangle exclusion](../2026-12-24-018-A2-twelve-edge-excluded/README.md). Hence n8≤floor(m/2), n9≤floor(m²/4) by Mantel. When c=13 there is no 020 edge, and when c=14 there is no 018 either.

Finally count intersections of residual negatives. At each ground site with multiplicity d, it contributes binom(d,2). Therefore

    (14−c)n8+(13−c)n9+(12−c)n10 ≥ min Σ binom(d,2)

over R integers d≥0 summing to m(18−c). The minimum is achieved by balanced integers. Together with n8+n9+n10=binom(m,2), these inequalities give m≤8,4,2 at c=12,13,14 respectively, as verified by an elementary finite loop. Larger m cannot avoid the loop since disjoint private positive four-sets already give m≤15. These are all-rank bounds on actual families, regardless of 018, 026 or 337 inventory.
