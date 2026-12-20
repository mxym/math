# At most twelve six-prism root triangles

Research progress, 2026-12-20. Zhang, Yongxian.

In any hypothetical strongly regular graph with parameters (99,14,1,2), at most **twelve** triangles have a six-prism wing. This improves the earlier [bound of 21](2026-12-20-saturated-grid-face-one-axis.md); in particular its 21-line equality case cannot occur. No automorphism or rank assumption is used.

Call these h triangles marked and let g count the induced 3×3 rook grids. A marked line belongs to six grids: the other two parallel lines of a grid form an isolated prism component of its wing, and conversely such a component supplies the other two parallel lines. At any point on a six-grid line, the local grid graph on its seven lines is the six-edge star with at most one additional edge, by [the saturated-axis local input in the 64-grid proof](../grid-bound-64/pairs.md#1-local-inputs). Thus two marked lines cannot intersect. In particular a physical grid has marked lines in at most one of its two parallel directions.

Let a, b, c count parallel triples in grids containing exactly one, two, or three marked lines. It follows that a+b+c≤g. A marked line is saturated in prism partners; by [the no-threshold single-axis theorem](2026-12-20-saturated-grid-face-one-axis.md) it can appear in at most one parallel triple containing any other marked line. Hence 2b+3c≤h. Counting all marked grid incidences now gives
```
6h = a+2b+3c ≤ g+b+2c ≤ g+(2/3)h.
```
By [the upper bound g≤64](../grid-bound-64/README.md), h≤12. Equality requires g=64, a=60, b=0 and c=4. These are necessary counts only.

For an additional conditional consequence, let n count the disjoint triangle pairs with exactly two edges between them. The [uncovered-diagonal charge](2026-12-20-crossing-bound-1623.md) gives 2U≤9(2n−2772−8g), and U≥n+9g−2079. Thus 16n≥20790+90g. If h=12, g=64, so n≥1662 using 3|n. Equivalently, n≤1659 implies h≤11. None of these deductions claims that a marked line, or a graph, exists.
