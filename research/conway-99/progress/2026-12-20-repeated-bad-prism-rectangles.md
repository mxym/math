# A bad prism must be used by more than one rectangle near the crossing bound

Zhang, Yongxian · 2026-12-20. Purely combinatorial necessary condition for an SRG(99,14,1,2), no symmetry or rank restriction. Notation: n counts two-cross disjoint triangle pairs, P counts prisms, g counts grids, B=P−6g counts bad prisms. R counts four-cycles of triangle prism partners, not physical four-cycles. Each such four-cycle has anticomplete diagonal pairs and four disjoint fibers.

**Completing two opposite good edges.** If AB and CD are opposite good edges in a rectangle A–B–C–D–A, call their completing triangles E,F. Using the usual marks with Gram 3I−A_graph+J/9, write e=−a−b and f=−c−d. For disjoint lines the inner product is 1 minus their number of cross edges. In particular e·f=1−2−2+1=−2, so EF is a prism; also e·c=e·d=f·a=f·b=1, hence those pairs are disjoint and anticomplete. (Intersecting distinct triangles have mark inner product zero.) Thus the two disjoint parallel blocks (A,B,E) and (D,C,F) have a matching of three cross prisms with all nonmatched pairs anticomplete. Call such an unordered pair of blocks a carrier. Not all three cross prisms of a carrier can be good, by [the three-parallel-good obstruction between disjoint grids](../rook-array-exclusion/disjoint-grids-cross-line-cap.md). Every cross prism belongs to two rectangles made from this carrier: pair it with either one of the other two cross prisms and use the edges inside both blocks. The two rectangles are different.

In particular, the presence of any rectangle with two opposite good edges guarantees a bad prism on two different rectangles. If no bad prism is used twice, no rectangle has opposite good edges, so each rectangle uses at least two bad edges, and 2R≤B. The [all-rectangle ledger](2026-12-20-all-prism-rectangles.md), with its integer tangent before rounding, gives
    R−B/2 ≥ 5P+2V+9g−4620 = 4389−8n/3+U+V.
This is positive for every n≤1644. Thus anywhere in that entire interval there is a bad prism belonging to two different rectangles, independently of the 1641 endpoint sieve. No claim on n>1644 follows from this formula alone if U+V is small.

**Counting repeated uses.** For each bad prism e let r_e be the number of rectangles on e and set D=Σ_e max(0,r_e−1). Let R4 be the all-good rectangle count. Let R_a count the rectangles without opposite good edges. Each remaining rectangle comes from exactly one carrier if it is not all-good (its sole pair of opposite good edges determines the two completing blocks), and exactly two carriers if it is all-good. If N is the carrier count, R=R_a+3N−R4. Write j∈{1,2,3} for a carrier's number of bad cross edges. Exactly the carriers with j=1 produce an all-good rectangle, one each, so N_1=2R4.

For a bad edge e let t_e count carriers in which it is a cross edge, and a_e its rectangle incidences from R_a. Then r_e=a_e+2t_e: each such carrier supplies precisely two distinct rectangles containing e, and any bad-containing rectangle with opposite good edges has a unique carrier. Hence R_a≤Σ a_e/2, and Σ t_e≤D. Across carriers 3≤3j/2+3[j=1]/2 gives 3N≤3Σt_e/2+3R4. Consequently
    R ≤ (Σ r_e)/2+(Σt_e)/2+2R4 ≤ B/2+D+2R4.
All-good rectangles use four different parallel blocks per isolated component, so R4≤floor(g/2), by the [rectangle isolation theorem](../grid-isolated-rectangles/isolated-rectangle.md).

At n=1641 the published [39-group endpoint](2026-12-20-good-angle-stock/README.md) has the following bounds. Each uses R≥6g+2V−5, B=839−6g and D≥ceil(R−B/2−2 floor(g/2)).

|g|minimum V in that group|minimum R|minimum repeated-use D|
|---:|---:|---:|---:|
|51|39|379|63|
|52|36|379|64|
|53|30|373|61|
|54|27|373|62|

These are incidences beyond the first use per bad prism, not 61 distinct bad prisms or graphs. In particular Σ_e binom(r_e,2)≥D≥61 at this endpoint.

**What geometry is forced?** Two distinct rectangles on AB correspond to two distinct edges C–D and C′–D′, with C,C′ prism partners of A anticomplete to B and D,D′ prism partners of B anticomplete to A. If one of these edges shares an endpoint with the other, their five triangle lines form a K₂,₃; the common-mate table makes each shore anticomplete. Otherwise the six triangle lines are pairwise disjoint: C and C′ are distinct partners of A, D and D′ distinct partners of B, and C cannot meet D′ since every point of C sees A while D′ is anticomplete to A (likewise for D and C′). The two added off-diagonal cross pairs and the pairs C–C′,D–D′ are not assumed anticomplete. Call the latter a marked double rectangle on a bad central edge. For K₂,₃ count N3 and double-rectangle count Y in this convention,
    6 N3 + Y ≥ 61
at the published endpoint, since a given K₂,₃ yields at most three rectangle pairs and two choices of their common bad edge. In particular either a K₂,₃ or an 18-site double rectangle on a bad central edge is forced; if no K₂,₃, there are at least 61 marked configurations of the latter kind. This does not force a K₃,₃, does not assert 61 different underlying 18-site sets, and does not exclude n=1641.
