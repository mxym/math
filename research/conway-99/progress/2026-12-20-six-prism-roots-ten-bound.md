# At most ten six-prism root triangles

Research progress, 2026-12-20. Zhang, Yongxian.

In a hypothetical SRG(99,14,1,2), let h be the number of triangles whose cubic wings are six isolated triangular prisms. Then **h≤10**. If h≥7, no grid contains two of these triangles. This improves the [bound of twelve](2026-12-20-six-prism-roots-twelve-bound.md), without any rank or symmetry assumption or any claim of nonexistence.

Call the h triangles marked. As before, their grid degree is six, and at a point on a marked line the clean graph of its seven incident lines is a six-edge star with at most one extra edge ([saturated-axis restriction](../grid-bound-64/pairs.md#1-local-inputs)). The marked lines are therefore pairwise disjoint. In any grid all marked lines, if any, are parallel. Also a marked line lies in at most one parallel triple containing another marked line, by the [one-axis theorem for saturated wing faces](2026-12-20-saturated-grid-face-one-axis.md).

Write b and c for physical grids with exactly two and three marked lines. In any such grid H let k∈{2,3} be the number of marked lines. Let R be any marked line other than those k lines. We claim that R sends exactly one edge to each marked line of H.

If R is disjoint from H, its three vertices each have exactly one neighbor in H, by the one-contact rule for an induced rook grid. The three contacted sites are distinct, since adjacent vertices of R already have their triangle mate as common neighbor. No parallel line of H can receive exactly two edges from R. The two contacted sites would lie in different physical wings of R and be joined by a transverse edge; saturation of R then forces their triangle to use another wing site and gives the third crossing. If a parallel line receives all three edges, it is a prism partner of R and hence shares a full grid with R, since R has six complete prism components. But each parallel line of H already has a saturated face in H, including the unmarked line when k=2. By the one-axis theorem its additional saturated face cannot lie in a different grid. As R is outside H, this case is also impossible. The three crossings therefore distribute one to each parallel line.

If R meets H, its intersection is a single point x on the unmarked parallel line (so k=2). It cannot contain an edge of H because the unique triangle on such an edge lies in H. Both other vertices of R lie outside H and already see x as their unique H-neighbor. The point x sees exactly one site in each marked line of H along its perpendicular line. This also gives exactly one edge from R to each marked line.

Consequently each ordered pair (H,R) above contributes k incidences (R,y) where y lies on a marked line of H and is adjacent to a site of R. Since y is in one wing of R, it belongs to a grid with R. This is an extra grid at y, not containing its own marked line A: a grid containing both A and R would be a second parallel triple with a saturated partner for A, which already has such a triple in H. At each marked y there is at most one grid not containing its marked line, by the star bound. There is also at most one H in this counting for which y is on a marked line, by the one-axis theorem.

Thus each of the 6b+9c eligible marked points can contribute once, with at most one extra incidence if its extra grid has two marked lines. Such a grid can give extra incidences only on its three unmarked points, so all b of them supply at most 3b additional incidences. An extra grid cannot contain three marked lines, as then every point would be on one of them. This proves
```
2b(h−2)+3c(h−3) ≤ 9b+9c,
b(2h−13)+c(3h−18) ≤ 0.
```
When h≥7 both coefficients are positive, forcing b=c=0. In that range, the 6h marked line/grid incidences then use different grids. Hence 6h≤g≤64, giving h≤10. If h=10, necessarily g≥60; the [crossing bound with a full uncovered-diagonal charge](2026-12-20-crossing-bound-1623.md) also gives 16n≥20790+90g, whence n≥1638 using 3|n. These conditions do not assert that equality can occur.
