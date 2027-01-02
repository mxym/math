# A twelve-tip star with 22 ordinary axes has at most 37 full labels

Zhang, Yongxian

**Scope.** In a hypothetical SRG(99,14,1,2) of station 7-rank 38, at a vertex on 22 ordinary 016 axes using twelve active tips, the number s of distinct full pairs of tips satisfies **36≤s≤37**. The [previous twelve-tip theorem](../2027-01-01-ordinary-twelve-22-requires-36/) gives the lower bound. The upper bound here is not an exclusion of either remaining case or of the 22-axis layer in general.

## A forced edge of load nine

Orient the axes positively at the vertex p. Its fourteen neighbors are the tips. By the [inactive-mates exclusion](../2027-01-01-ordinary-twelve-tips-inactive-mates/) the two inactive tips u and v are not mates. Each therefore has an active mate, and the twelve active tips have five complete mate pairs. Among the active tips there are 61 nonmate pairs. Across the 22 blocks, exactly s+22 of these pairs are used: s full and 22 private.

A different count uses the 84 nonneighbors of p. Each has a label given by its two neighbors among the tips. Exactly s+44 labels occur on the positive shores, namely the s full labels and two distinct extra labels per axis. Each extra label has exactly one tip selected by its axis. For w=u,v let a_w be the number of positive labels involving w. Such a label cannot involve both u and v and is positive on just one axis. It follows that

    a_u+a_v ≥ s+44−61 = s−17.

Let t_w be the number of axes through the edge from p to the mate of w. Sum their eigen-equations at w over **all 22 axes**. The contribution from p is 22, from the mate −t_w and from positive remote occurrences a_w. The remaining negative remote occurrences consequently number 22−t_w+a_w. The [opposite-nonedge theorem](../2027-01-01-ordinary-no-opposite-triple/) bounds this by 2·12=24, including at the label {u,v}. Thus t_u+t_v≥s−21.

Suppose s≥38. By the [nine-occupant bound](../2027-01-02-ordinary-twelve-active-edge-cap-nine/), both t values are at most nine. One is exactly nine. Denote the corresponding active tip by q, so **q's mate is inactive**. At most 61−22−s≤1 active nonmate pair is not used by any block. Since q has eleven active nonmate partners, the nine blocks containing q use either ten or eleven distinct partners. This is why the calculation must include both domains but need not treat nine partners.

## Incidence and extension test

Use the [endpoint method](../2027-01-02-ordinary-eleven-edge-excludes-twenty-two/) with nine old axes through pq, and thirteen more axes through p. The twelve exclusive tips have an unknown perfect matching. The nine old triples on them are linear (no repeated pair); their distinct labels have positive degrees at most five and total degree 27. A fivefold label needs ten other labels; it is possible only in the eleven-label case, when its mate must be the missing twelfth. Hence there can be at most one fivefold label.

Generate all such degree histograms, root at a maximum-degree label with its partners grouped into disjoint pairs, and use the pinned [rooted, screening and three-anchor routines](../2027-01-02-ordinary-twelve-endpoint/) with nine blocks on twelve labels. The screen keeps all lists lacking four anchors; the three-anchor routine checks that a triple exists. The minimum aggregate cancellation is now zero. The per-axis bound of eight is unchanged. Canonicalization individualizes all labels before sorting the block masks.

| Labels | Fivefold | Canonical lists | Gram rank 4 | Rank 5 | Rank 6 |
|:--|--:|--:|--:|--:|--:|
|10|0|108|0|1,926|3,567|
|11|0|3,007|59|15,134|286,200|
|11|1|13|0|356|0|

New blocks are four-sets of exclusive tips. They cannot contain q or its mate. The union of all exclusive tips actually used across the old and new blocks must have size at most eleven. The perfect matching on the twelve labels must simultaneously avoid every pair in a block. The [same through-star product tests](../2027-01-02-ordinary-maximum-star-fourteen/) include the possible +2 with zero common tips, as well as −1. The separate positive and negative budgets are retained. In any partial selection of l blocks with pair union A we require |A|−l≤39, since {u,v} is not positive. As in the endpoint method each selected block needs a still-unique private option and the remaining blocks must have enough distinct new options. The independent color classes merely give a clique bound. The target is thirteen further compatible blocks.

## The residual plane at rank four

At ranks five and six use precisely the one-dimensional or zero-dimensional extension rule of the endpoint method. At rank four a single forced product row is **not** justified. We describe the separate routine in detail. Work over the field of seven elements in the nondegenerate six-space of square determinant. Write G for the old Gram, choose four independent columns I and check the invertible principal block H. The part orthogonal to these four chosen vectors is a nondegenerate plane of square class det(H). All nine old residual vectors have zero products with themselves and one another, since the Schur complement of H in G is zero. The chosen four have residual vector zero.

For a proposed new block enumerate every permitted old-product row w. With v=w[I], subtract its predicted products obtained by projection onto the chosen four, and compute the remaining norm:

    d = w − v H⁻¹ G[I,:],     r = 2 − v H⁻¹ vᵀ.

When det(H) is a square the plane has form a²+b², anisotropic since −1 is not a square. Every old residual is zero. Require d=0 and retain every (a,b) of norm r. For nonsquare determinant use the split form 2ab. In this case we also try all old residuals zero, again requiring d=0 and enumerating all tails of norm r.

In the only other case all old residuals lie in the same isotropic line. By a choice of hyperbolic basis they are (c_i,0), with the first nonzero c_i normalized to 1. All chosen anchors have c_i=0. For a new residual (a,b), necessarily d=b c. If d is nonzero, b is its first nonzero entry, c=d/b and a=r/(2b). Group the candidate by the **entire** c. If d=0, require r=0 and allow all (a,0) in every such group. Test one group at a time, using the mutual tail contribution a b′+b a′. Testing only group labels occurring at a nonzero d misses nothing: if all new rows have d=0, resetting the old residuals to zero preserves every required product. This is a relaxation on the physical configurations, not a claim that any projected candidate is an actual axis.

## Replay

Run `python3 -IBu verify.py` with the upstream directories alongside this one or pass their common parent as the first argument. Python 3.10+ and a C++17 compiler supporting 128-bit integers suffice. The input digests are checked after regeneration. There are 307,242 Gram records in the three domains. No record admits thirteen further axes, contradicting s≥38.
