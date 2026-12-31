# No genuine 024: a red 026 owner admits at most six genuine 018 splits

Zhang, Yongxian

At station rank 38, with no genuine 024, an individual 026 has at most **eight** unordered genuine 018 splits. If there is even one pair of splits giving a (16,26,30) box at this owner, the bound becomes **six**. This permits arbitrary ordinary 016 and genuine 020, and puts no condition on the 337 family. In the notation of the [thirteen-split theorem](../2026-12-31-neutral026-thirteen-splits/), globally
~~~
 a₅ ≤ 8T,     2B ≤ a₅ + 3T,     2a₅ + B ≤ 16T.
~~~
Here B counts physical (16,26,30) boxes, not 337 fields.

As in that theorem use the doubled midpoint matrix d, diagonal 23, and call pairs with |d|=7 red. Magnitude one gives a transverse cost-24 field which must be signed-unit: a double shifts to absolute charge one with squared norm at most 19. Hence all other magnitudes are three. At any vertex orient its red neighbors to have doubled product +7 with it. Every pair among them has doubled product −1 or −7, hence −7. Red triangles are isolated by the same ordinary 016 argument. Thus the red graph consists of isolated vertices, single edges, and triangles. It has at most one triangle: the [two-triangle calculation](../2026-12-31-neutral026-twelve-on-small-shores/) requires at least two magnitude-one pairs across two of them.

Consider seven selected splits including a red edge, allowing even two triangles in the test. The upper triangle of d modulo seven has zero on red pairs and ±3 elsewhere. Its diagonal is two. It must have rank at most five, since the [nondegenerate six-space](../2026-12-20-rank38-337-seven-common-pair.md) for twice the product has an orthogonal owner of doubled norm 52. At rank five its nonsingular part must have nonsquare determinant, the ambient determinant being square and 52 nonsquare. This applies to every principal submatrix even when larger blocks are singular. Indeed a five-dimensional nonsingular subspace fills the entire owner-perpendicular.

Order the singletons first, then each edge and then each triangle. When adjoining a vertex, normalize its first nonzero product with earlier vertices to +3 by reversing its midpoint. An all-zero earlier column needs no sign choice. There is no condition on the signs of the actual red products in this finite relaxation. After testing rank and determinant the surviving normalized prefixes are:
~~~
triangles edges   orders 1 through 7
    0       1      1 1 2 8 26 60 0
    0       2      1 1 2 8 12  6 0
    0       3      1 1 1 4 14 16 0
    1       0      1 1 2 8 26  6 0
    1       1      1 1 2 4 12 16 0
    1       2      1 1 2 4 28 66 0
    2       0      1 1 1 1  4  3 0
~~~
This excludes every seven containing a red pair. With no red edge the same test at orders one through nine gives 1,1,2,8,26,60,105,105,0, recovering [the monochromatic bound](https://github.com/mxym/math/commit/5dfbb54aa4a57282919a97cad5e52a5ab64c0276).

For n splits let b be their red edge count. If b>0 then n≤6 and the components include at most one triangle. Thus b≤4 and 2b≤n+3 (the triangle can add three to twice the edge count beyond the number of vertices). Also 2n+b≤16, including b=0. Sum over unoriented owners. The checker uses only congruence elimination over the field of order seven; the rank-five test is on the nondegenerate quotient, not an assumption that low-rank labels are independent. Run `python3 -IB verify.py`.
