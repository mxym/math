# The complete three-site flag invoice for genuine 337 fields without a genuine 026

Zhang, Yongxian. Count actual fields of positive charge three and squared norm 37, not signless classes and not records in one selected extension. Let B be their number and Θ their total number of all-negative triangles. For every ordered triple of distinct graph vertices with specified adjacency mask and colours −1,0,+1, its incidence sum over the B fields is an explicit integer linear form in B and Θ. The four standard labelled host graphs have 108 signatures and yield 53 distinct W coordinate invoices on the rank-38 chart, nine identically zero; the geometric identities themselves need no rank restriction. We assume no genuine 026, not the absence of 018 or 337.

**No hidden nonunit subtraction.** Every raw 337 is genuine. At a site x with b(x)≥2, subtracting the site vector produces charge two of norm 37+23−2(7b(x)+6)≤20, below the charge-two floor 22. At a site with b(x)≤−2, adding the site vector produces charge four of norm at most 44, its signed-sum floor; equality forces a nonpositive unit vector but the distinguished site becomes +1. Strictly below −2 gives strict inequality. Hence the two positives, 35 negatives and 62 zeros exhaust the physical graph.

**Two local tables.** The [026/337 transfers](../2026-12-20-unit-26-37-transport.md) show that the two positives are nonadjacent, their two common neighbours are negative when no genuine 026 exists, and no positive vertex is on a triangle with two zeros. If r=b(x) and t counts positive neighbours of x, the negative-neighbour count is t+4r+6 and the zero-neighbour count 8−2t−4r. The diagram gives the following station populations for each b:
```
(r,t)  (-1,0) (-1,1) (-1,2)  (0,0) (0,1) (+1,0)
count      17     16      2      54     8      2
```
Indeed the two positives have 20 edges to negatives and eight to zeros; the two double counts are negative. Write θ for the all-negative triangles of b. The [unmarked triangle partition](../2026-12-20-337-all-zero-triangles.md) has sorted types
```
---   --0    -00      000     --+   -0+
 θ    39−3θ  147+3θ   31−θ     6     8
```
and [0≤θ≤7](../2026-12-20-337-negative-triangles.md).

**Whole three-site census.** For a fixed ordered colour word first ignore all absent edges. With no required edge, take the corresponding falling-factorial product of the three colour populations. With exactly one edge uv, multiply its count from the local table by the number of sites of the third colour after deleting u,v. With two edges, sum over the middle vertex the product of the two colour-degrees, subtracting one from the second degree when the leaf colours coincide. For a triangle multiply its unmarked count by the factorials of its three colour multiplicities. Inclusion–exclusion over forbidden edges now gives all induced graphs. All expressions are affine in θ; summing over actual b replaces the constant term by its coefficient times B, and θ by Θ. For coefficient extraction it suffices to run θ=0,1.

**Chart lookup.** Run `python3 -IB flags.py`, optionally followed by the path to the checksum-pinned station replay.tar.gz. Use a path and `--dump` to export the complete equations: entry i:[n,a,b] means n·atom_i=a·B+b·Θ. The file canonizes all marked triples, including chart sign and translation and all adjacency-preserving relabellings, against the original shell atlas. No matching C atom is present. The multiplier n is 344 times the number of ordered copies of the fixed three-site shape (590436, 99792, 16632, 1386 respectively); the factor 344 converts the W average to actual physical fields. For T2 the centre is site 1. In particular 8316·344·a2813=0 (the vanishing does not depend on the choice of doubled path orientation), and 693·344·a3703=0. The older physical equations 693·344·a3957=39B−3Θ and 8316·344·a3488=77B−3Θ are recovered. The 53 equations are a complete ledger, not 53 independent cuts.
