# A collision above the balanced load at 22 ordinary lines and 38 full pairs

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) at station rank 38, fix a star of 22 ordinary 016 lines using thirteen active tips and 38 full pairs. On every palette we have **P≥107**, where P is the sum of binomial(load,2) over its full pairs. This concerns the 38-pair case only. It makes no assertion that a star reaching 107 exists.

## One load pattern

Use the [ordinary block rules](../2026-12-28-rank38-ordinary-016-cap142/). Each line marks four tips in different mate pairs, using five full pairs and one private pair. A private pair is in no other block; a triple cannot recur. The 38 full pairs have 110 uses. For an edge of load n the excess binom(n,2)−2n+3 is nonnegative, vanishing exactly at two and three. Thus P≥106, and equality forces **four pairs of load two and 34 of load three**. Throughout the rest of the argument we assume this equality.

The tips comprise six mate pairs and one singleton q, whose mate is inactive. Write a,b,c for the number of blocks using a tip, the number of these with that tip on the private pair and its number of distinct full neighbors. Each of these b private occurrences contributes two incident full uses instead of three. The number of incident load-two edges is consequently 3c−3a+b.

The [saturated-star count](../2027-01-01-ordinary-saturated-thirteen-121/) adapts with **two** unoccupied positive labels: there are 38+44=82 of 84 possible labels. The inactive tip can be used only as the other endpoint of a private extra positive label, and has twelve admissible partners, all paired. It therefore receives at least ten transfers. By the [third-point inequality](../2027-01-01-ordinary-triangle-price-59-630/) the singleton has a≥22+10−24=8. At most two paired tips have b=0. We do not require the other ten to be named in advance.

## The endpoint test

With e=1 on a paired tip and e=0 on q, we use c≥2, c+b≤12−e, and 0≤b≤a. Put L(s)=binom(s,2)−max(0,s−6). Since all partners belong to at most six mate groups and no triple recurs,

    3a ≤ L(c+b),      3a−2b ≤ L(c).

Each through-block gives three pairs among its three other tips, and among full neighbors it gives three if the tip is central, one if private. For a full pair of load n at this tip, let x count its uses on which this tip is private. Then

    l=max(0,2n+1−c,n−a+b) ≤ x ≤ u=min(n,b),    Σ x=2b.

There are 2n distinct corners; all but x are full partners, apart from the endpoint on the given edge. If the mate of that endpoint is a full partner too, increase the 2n+1−c bound by one. At least 2 max(0,c−6) such increments are mandatory. Take the cheapest feasible ones, as in the saturated-star count.

The verifier forms every singleton type and multiset of twelve paired types with totals 88,44,76 on a,b,c and eight incident load-two slots. Extra bounding coordinates in the recursion are linear combinations of the same totals; a suffix of the type list must fit the corresponding minimum and maximum times the remaining count. It leaves 330,142 populations. A separate coefficient count grouped by singleton type gives identical counts on all 29 remaining singleton types.

## Propagating full-neighbor sets

Use the [full-row computation](../2027-01-01-ordinary-saturated-thirteen-121/), with only loads two and three permitted. Nonfull pairs may be private or unused (including mates). Enforce the prescribed counts at each vertex by the subset-of-colors test: the number of pairs confined to a subset must fit that subset's total, and at equality its colors are exhausted. A possible private pair requires two possible common full neighbors joined by a possible full edge. For a full pair the local private minima at both ends must sum to at most n. The corners include at least n common full neighbors and enough possible one-sided private-to-full contacts to support each minimum, with at least 2n corners overall. When counting a potential corner twice only the upper bound is relaxed.

At a tip t try every prospective full-neighbor set S of size c consistent with its domains. Within S we need at least 2a−b full pairs and **a−b private pairs**, not just nonfull pairs. These are supplied without repetition by the blocks at t. If equality holds in either availability bound every possible pair of that kind is required. Keep only consequences shared by all surviving sets. Each member j of S must admit an edge load no larger than the number of its possible full neighbors within S.

There is a further two-sided test. On tj with a proposed load n tighten each end's interval [l,u] by subtracting all other incident bounds from the required private sum 2b at that end. This depends only on the multiset of incident loads. The upper endpoint for the number private at j cannot exceed n minus the lower bound at t. Take the smallest lower and largest upper count for j over all remaining load choices on tj. Their sums over j in S must enclose **2(a−b)**: the blocks with t central each have two private ends in S, whereas a block private at t has none there. It is safe to retain earlier looser extrema during a propagation pass.

As in the saturated argument a tip with c=4 and a=b=6 uses each of the six pairs of its full neighbors once and has a different private partner for each, necessarily full to both ends of that pair. Check this by matching. Its incident full edges all have load three. A tip full to r such rigid tips needs at least 3r−min(binom(r,2),floor(3r/2)) central occurrences: duplicates would need two rigid tips paired privately in the same block, never twice on that pair.

Branch on one entire full-neighbor set at a time. Among remaining tips of identical type with identical full incidences to previously chosen rows, permutations preserve the abstract problem with those rows fixed. With the pivot fixed, try one choice for each vector of selected counts in these classes. The four-bit counters in that key cannot carry. We only require an exhaustive test of these necessary data; a complete set of rows would be counted as unexcluded without trying to construct the full graph.

## Verification

The replay starts with 330,142 tip populations. After the initial propagation 105,190 enter the row search, which visits 8,804,876 nodes. No complete full-neighbor system survives. The separate `python3 -IB census.py` reconstructs the counts of all 29 singleton classes by coefficient counting and compares each with the main generation.

Run `python3 -IBu verify.py` (Python 3.10+ and GNU C++17). No numerical solver, node budget or imported case data enter the public replay.

