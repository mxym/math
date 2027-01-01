# Orthogonal ordinary axes on one or two common edges pay genuine 127 fields

Zhang, Yongxian

**The counts (rank 38, all palettes).** Let I₁ and I₂ count unordered pairs of different ordinary 016 axes of product zero sharing exactly one, respectively exactly two, physical edges. Two such shared edges form an induced 2K₂, not an alternating square. For all genuine positive-charge 127 fields let E* be the number of isolated edges of their positive graphs whose unique physical cap is negative, counted once per (field,unordered edge). Let Bₑ,Bₙ count near/far light pairs of ordinary axes: product of absolute value two and a shared alternating square, with the two opposed sites adjacent/nonadjacent. Then

    2I₁ + 4I₂ ≤ min(2E*, E* + 2Bₑ).

This is an inequality on actual fields and marked edges. It is not an assertion that E* is an independent extra bank in a price already using the same 127s.

**Geometry of the intersection.** By the [same-shore theorem](../2026-12-28-rank38-ordinary-016-cap142/README.md), two sites in one sign cell of two ordinary axes force the two actual common neighbours into the opposite cell. There are at most two sites in any sign cell (the three-site formula in the same reference). A zero-product pair cannot be copositive at two sites, by the [zero-angle theorem](../2026-12-26-zero-016-no-copositive/README.md). Orient the axes to agree at both ends of one common edge ab, positive at a. The (++),(−−) cells now already have one site each. To obtain product zero the other two cells must each have one site: there are exactly four common sites. Any physical edge on these sites must switch *both* signs, hence can only join (++),(−−) or (+−),(−+). If both occur they form an induced matching.

**Two invoices per common edge.** With f,g oriented positive at a and negative at b, put W=f+g. Its only nonunit coordinates are +2 at a, −2 at b, and its cost is 32. Both Y=d_a−W and its reflection Y'=d_b+W are integer charge-one fields of cost 27: d_a has cost 23 and d_a·W=14. Each is signed-unit. At the poles both have value +1. Elsewhere W is 0 or ±1; in N(a) no positive private coordinate is possible by shore independence, and in N(b) no negative private coordinate is possible. Every other positive site of Y is a private negative station and is outside N(a); independent negative shores make it also outside N(b). The argument for Y' reverses both signs. Hence ab is an isolated positive edge; its cap is zero for both ordinary fields and negative in the corresponding 127s. Count a mark (Y,a) and (Y',b).

For fixed Y and marked positive vertex a one recovers the signed W=d_a−Y. A different ordinary decomposition of W would write 16=f·W=f·f'+f·g'≤8, since distinct ordinary axes have absolute product at most four. If one oriented constituent is already shared, its complement is fixed; an opposite sign of a shared axis is impossible by its positive product with W. Thus the inverse is unique. The other endpoint is recognizable in W and in the isolated edge. This proves the first, 2E*, cap.

**When both ends of one (Y,ab) are marked.** Use the same orientation positive at a for all four lines, so write

    f₁+f₂=d_a−Y,     g₁+g₂=Y−d_b.

The signed sum of the four cross products is −4: d_a·d_b=−5, d_a·Y=d_b·Y=9 and Y²=27. Each cross pair already agrees at a,b. Any negative cross product must equal −2: there must be at least three oppositions, giving two in one sign cell and therefore an entire square of four oppositions. The agreements must then be exactly a,b, since three would likewise force four. This is precisely a near light pair on opposed pole edge ab. In particular the two decompositions share no line (a shared oriented line contributes 16, with the other three cross products each ≥−2). The [fixed-pole-edge matching](../2027-01-01-ordinary-near-edge-matching/README.md) gives at most two negative cross products, occurring at disjoint row and column indices. Hence there are exactly two, and the other two cross products are zero.

The two near pairs determine one another: their four lines sum to d_a−d_b. Subtract one known near pair; the remaining sum has norm 28 and at most one decomposition as another near pair, by exactly the same argument now with 14>8. For this matched pair of near pairs, ordering a,b once, there are at most four double marks: choose which one constituent of either near pair belongs to d_a−Y. This fixes Y and the complementary two constituents. Each double mark belongs to two near pairs, so their number is ≤2Bₑ. Each E* entry normally offers one mark plus a second only when both endpoints pay. This proves the second cap. No absence of genuine 018,024,026 or 127 is used.

**Link to actual edge loads.** Let r_e count the ordinary axes passing through a physical edge, let D count the unoriented ordinary axes, and b₄ the unordered pairs of absolute product four. Put C=Σ_e binom(r_e,2). A heavy pair has four shared edges; a near light pair has five and a far light pair four. All other pairs share at most one edge, except the I₂ orthogonal pairs just classified, which have two. Indeed a pair without a shared square has at most one site in each of its four sign cells, so two edges require all four cells and product zero. Consequently

    I₂ ≥ C − binom(D,2) − 3b₄ − 4Bₑ − 3Bₙ,
    4C + 2I₁ ≤ 4 binom(D,2) + 12b₄ + 18Bₑ + 12Bₙ + E*.

With no light or heavy pairs and D=73 the 32D edge incidences on 693 physical edges force C≥2850 by integer convexity, hence I₂≥222 and E*≥888. This last specialization is conditional, not an exclusion of D=73.

Run `python3 -IB verify.py` for the signed-cell bounds, the four cross products and recovery ledger, the numerical example and the induced edge-pair count on the ordinary 16-site core.
