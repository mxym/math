# At most four six-prism root triangles

Research progress, 2026-12-20. Zhang, Yongxian.

In a hypothetical SRG(99,14,1,2), let h count the triangles whose cubic wings are six isolated triangular prisms. Then **h≤4**. This improves the [bound of six](2026-12-20-six-prism-roots-at-most-six.md) and uses no rank or symmetry assumption.

If h≤3 there is nothing to prove, so assume h≥4. Call those lines marked. No two intersect, by the [clean star at a six-grid line](../grid-bound-64/pairs.md#1-local-inputs). Every physical grid contains at most one marked line, by the [restriction on marks outside a home grid](2026-12-20-six-prism-private-faces.md). A marked point can lie in at most one grid not containing its own marked line.

Fix two distinct marked lines R,T. The line T cannot have exactly two cross edges to a disjoint triangle: the two opposite points on that triangle adjacent across to distinct points of T give a transverse edge in the wing at T, so the third point on their wing triangle is also a contact. This is the saturation property; all cross edges between two disjoint triangles are a matching. In particular R,T cannot have exactly two crossings. They cannot have three either, since every prism with a marked face belongs to a full grid and this would give two marks in a grid.

They cannot be anticomplete. Indeed the nine pairs with one point of R and one of T would each have two common neighbors. Every such neighbor lies in the wing of R and contacts exactly one point of R, so the three points of T send exactly 18 edges into that wing. Its 36 vertices are partitioned into twelve wing faces. A wing face S cannot have two crossings to T, by saturation. It cannot have three: its prism with T would belong to a full grid through S. If that grid is the original one through R, it has two marks; if not, S has saturated faces on two different grid axes, contradicting the [one-axis theorem](2026-12-20-saturated-grid-face-one-axis.md). Thus T can send at most one edge to each of the twelve faces, fewer than 18.

Every pair of distinct marks therefore has exactly one cross edge. Such edges form a matching on the marked points: any marked point adjacent to a point of another marked line belongs to a grid on that other line (its wing is the union of the six complete prism components). That grid avoids the point's own marked line; only one such grid is allowed, and it can carry only one mark. Contact with a fixed triangle is at most one edge per point. Consequently a marked line has at most three edges to all other marks. Since it must have one to every other mark, h−1≤3.

If h=4, the interline graph is K4 and the six crossings form a perfect matching of the twelve marked points. Equivalently the twelve points induce a truncated tetrahedron: each vertex of K4 is replaced by a triangle, joined to the other triangles by a matching with one edge per pair. This is a restriction, not an assertion that this boundary occurs.
