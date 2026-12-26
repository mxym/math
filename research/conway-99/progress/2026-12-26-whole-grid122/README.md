# A single aligned-edge budget on a triple-full grid: at most 121 grids on this branch and 122 in the whole graph

**Scope reconciliation (2026-12-26):** The pre-existing rank-independent [63-grid theorem](https://github.com/mxym/math/blob/main/research/theory-2026-12-13/conway-99/grid-bound-63/README.md) is stronger numerically. This note is retained for its alternative argument and any distinct structural statements, not as a new numerical grid bound. See [reconciliation](../2026-12-26-reconciliation-grid-bounds.md).

Zhang, Yongxian

**Theorem.** If a physical nine-point rook grid Q in an SRG(99,14,1,2) has a full parallel class, then the number of grid incidences on its nine sites is at most **99** (in fact at most **33 on each of its three full rows**). In this entire branch the whole graph has at most **121** such grids. Consequently **every** SRG(99,14,1,2) has at most **122** grids, at every rank. These bounds do not settle existence of the graph or of the 122 endpoint.

## The ninety available edges

Take the full parallels as the rows of Q and write S_i for its three columns, t_i=g(S_i), where g counts actual grids through a triangle. Every vertex outside Q has a unique neighbour in it; call it the anchor. Each Q site a has 14−4=10 exterior vertices anchored there. For distinct Q sites a,b on one column, consider an exterior x anchored at a. It is nonadjacent to b, with a already a common neighbour. Its exactly one other common neighbour with b is necessarily exterior, anchored at b. The reverse argument holds too. These two 10-site fibres have exactly ten actual edges between them. Over the nine unordered choices of a,b in a common column there are thus **90 edges**. Call them aligned exterior edges.

Every triangle has sum zero of its three ternary row-colour labels: on Q this is its row, outside Q the row of its unique anchor. This follows from [saturation of the marked parallels](https://github.com/mxym/math/commit/0b0eaf58fda2dc4cfe842de866f7a82792dc702a). We use also the elementary [grid intersection closure](https://github.com/mxym/math/commit/4d3f1b98b234fe4fd1c0603edc0e5f92e7d8d1aa): two nonadjacent vertices determine at most one physical nine-grid. Indeed their two common neighbours form its other rectangle corners; the unique caps of the four edges and one last edge reconstruct the full grid. Distinct grids therefore meet in zero points, one point or a triangle (an adjacent pair forces its cap).

## Each one-point grid consumes two aligned edges

Let R meet Q only at q. In R put q at its origin. Its four axis sites through q all have anchor q. Its four other sites (corners) are not adjacent to q and have their two common neighbours with q already on the R axes, both outside Q. Hence the Q-anchor of a corner is neither q nor adjacent to q: otherwise it would be a third common neighbour. These four anchors are different (every Q site other than q is exterior to R and sees R only once), so they are **precisely** the four positions in Q off the row and column of q.

Subtract q's row label in F₃. Its R axes now have label zero. Applying the triangle-sum rule to the two remaining rows and columns forces the four corner labels to alternate in the array (d,−d;−d,d), with d nonzero because their anchors avoid the row of q. Thus for each of the two Q columns other than q's there are two R corners anchored at its two available sites, of different row labels. They are adjacent in R: the two pairs of equal row colour are the diagonal pairs of the 2-by-2 rectangle. R consequently uses exactly **one aligned corner edge per such column**, two in total. Their third triangle points in R lie on the R axes, with Q-anchor q.

There is **no repeated charge** of such an edge. Its endpoints fix the edge's unique third graph-triangle point, whose Q anchor therefore fixes q. Either of these two corners is nonadjacent to q, so the fixed corner and q fix the whole grid by the preceding intersection fact.

## Each further grid on a Q column consumes six other aligned edges

A grid on S_i different from Q meets Q exactly in S_i. Its two parallel rows other than S_i are exterior triangles and each of them is matched perfectly to S_i. Its three point anchors are the three different sites of column i. Thus it supplies six aligned edges, whose third points have anchors **in the same column** as their endpoints. This disallows overlap with the previous charges, where the third point anchors at the centre q in a different column. No such edge is charged twice in this second case either: an edge determines the full outside triangle by its unique cap; its anchors determine S_i; these two matched triangles have at most one common grid in which they are parallels, since the caps of their three matching edges fix the third row.

Write t=t_0+t_1+t_2, and N₁ for the number of grids meeting Q only once. Summing these charges gives
```
2N₁ + 6(t−3) ≤ 90,       N₁ ≤ 54−3t .
```
Precisely 15+(t−3)=12+t other grids share a line with Q: the three full rows each supply five, the three columns their t_i−1 each. Therefore
```
Σ_{a∈Q} q(a) = 9+3(12+t)+N₁ ≤ 99 .
```
Here q(a) is the actual number of grids through a. More finely, fix a centre row B and name the site in its column j as B_j. Write h_j for the number of one-point grids centred at B_j. On the two *other* row fibres in column i there are just ten aligned edges. Each grid on S_i other than Q uses two of these edges, one in each exterior triangle. Each one-point grid centred at B_j, j≠i, charges one here. Thus Σ_{j≠i} h_j+2(t_i−1)≤10, or after q(B_j)=5+t_j+h_j,
```
Σ_{j≠i} q(B_j) ≤ 22+t−3t_i .
```
Summing over i gives Σ_{a∈B}q(a)≤33.

## Consequences for the whole graph

Every full triangle meets any triple-full Q by the [integral excess theorem](https://github.com/mxym/math/commit/79510ea3bed8a2ed47446c205d0e804de5d5cce4), and lies inside it by the [external-third-row exclusion](https://github.com/mxym/math/commit/3f4a08ce989154709c100b093d7be3548aa4659b). Thus every site outside Q has f=0, where f counts incident fulls, and q=11+2f−s≤11 from the same integral excess theorem. So
```
9G = Σ_{a∈Q}q(a)+Σ_{a∉Q}q(a) ≤ 99+90·11 = 1089,
G ≤121 whenever there is any triple-full Q.
```
At 121 on that branch there is equality in both terms. In particular all outside sites have q=11. Since each physical grid Y satisfies (A−3I)1_Y=1, the field h=q−11 satisfies (A−3I)h=0 at G=121. At an exterior point its unique Q anchor is the only possible nonzero term in Ah. Thus every point of Q also has q=11. The three individual pair-of-fibres bounds must then all be equalities, giving t=3t_i for all three columns: their grid counts agree. An exterior triangle matched to S_i has all three anchors in column i and so uses aligned edges whose caps anchor there too. At equality these edges must already belong to the two matched exterior rows of actual grids on S_i (not to the one-point charges), leaving no unpaired extra triangle matched to S_i. This is a necessary condition, not an assertion of attainability.

Previously G≤123 and [all remaining 123-grid possibilities require a triple-full Q](https://github.com/mxym/math/commit/f29673e043d36d18fdf26aa9ce2bc6a5cb8d4817). In fact that reduction still allowed three rows plus a full transverse, but the present count covers either case and does not depend on excluding the latter. Since 123>121, **G≤122 unconditionally**. No independence, group action or rank restriction was required.
