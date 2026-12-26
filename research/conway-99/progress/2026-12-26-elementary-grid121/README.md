# A direct 180-edge proof that a Conway graph has at most 121 grids, with rigidity at equality

**Scope reconciliation (2026-12-26):** The pre-existing rank-independent [63-grid theorem](https://github.com/mxym/math/blob/main/research/theory-2026-12-13/conway-99/grid-bound-63/README.md) is stronger numerically. This note is retained for its alternative argument and any distinct structural statements, not as a new numerical grid bound. See [reconciliation](../2026-12-26-reconciliation-grid-bounds.md).

Zhang, Yongxian

Let G count physical induced 3-by-3 rook grids of an SRG(99,14,1,2), and q(x) their number through point x. **For every grid Q, Σ_{x∈Q}q(x)≤99. Hence G≤121.** No rank, saturation, full-line classification, numerical computation or previous endpoint enumeration is needed for this bound. If G=121, all 99 points lie on exactly eleven grids; in each grid all three parallel rows have the same grid count and all three columns have the same grid count. In particular no six-grid (full) line can occur at equality. This does not exhibit a 121-grid graph or settle Conway 99.

## Elementary geometry and the edge inventory

The SRG rule is that each edge has one common neighbour and each nonedge two. Two nonadjacent points in a physical grid determine that grid uniquely: their two further rectangle corners are the only two common neighbours, then the four rectangle edges determine their third collinear points by their unique triangle caps, then one final cap forces the ninth site. Thus distinct grids intersect in zero sites, one site, or one triangle (an adjacent common pair includes its cap). Any exterior site has at most one neighbour in a grid Q: an adjacent pair in Q already has its unique cap in Q, and a nonadjacent pair its two witnesses there. There are 9(14−4)=90 edges leaving Q and exactly 90 outside sites, so every one has exactly one Q neighbour, its anchor. The ten exterior sites anchored at a Q site a form its fibre.

For any adjacent pair of anchors a,b in Q, an outside site x anchored at a is not adjacent to b. Of its two common neighbours with b one is a, the other lies outside Q and has anchor b. The argument is symmetric, giving a perfect matching of the 10 sites in each fibre. The 18 edges of Q thus supply a stock of **180 distinct physical exterior edges** whose two Q anchors are adjacent. Call these aligned edges.

## Two kinds of disjoint charges

Let R meet Q only at q. Its four axis sites adjacent to q all anchor at q in Q. The other four R sites (its corners) are nonadjacent to q and already have both common neighbours with q on those axes, outside Q. A corner's Q anchor is therefore neither q nor adjacent to q. The four anchors are different: every point of Q other than q is exterior to R and sees R only once. They are precisely Q's four nonneighbours of q. These four anchor sites form a 4-cycle, as do the four R corners. Under any bijection of the two four-sets, the two 4-cycles have **at least two edges in common** (each uses four of the six possible ones). Thus this R claims at least two actual aligned corner edges. For each, its unique triangle cap in R is on an R axis and anchors at q. Its exterior endpoints are nonadjacent to q. The same edge cannot be claimed by a second one-point grid: its cap anchor recovers q, and q together with either nonadjacent endpoint determines the grid.

Let R instead share a whole triangle S with Q. Its two parallel rows other than S are exterior triangles, each attached by a perfect matching to S. All six of their edges are aligned; in each case the cap's Q anchor is the third site of S, adjacent to both endpoint anchors. This cannot be an edge of the former kind, for which the cap anchor q is nonadjacent to both endpoint anchors. Nor can two different shared-line grids claim the same edge: its unique cap gives the complete outside triangle, and the three anchors give S. These two matched triangles determine at most one grid in which they are parallels: the three matching edges' caps are its forced third row.

If N₁ and L count other grids meeting Q once and on a line, respectively, these disjoint charges give
```
2N₁+6L ≤180,        Σ_{a∈Q}q(a)=9+N₁+3L ≤99.
```
Double counting over all Q now gives Σ_x q(x)²≤99G. Since Σ_x q(x)=9G, Cauchy's inequality on 99 sites gives (9G)²≤99²G, hence **G≤121** (the zero case is immediate).

## Equality makes every physical grid parallel-regular

If G=121, equality holds in Cauchy and in every individual budget. Thus q(x)=11 for every point, each one-point grid claims precisely two aligned edges, and every aligned edge is charged. Two four-cycles on the same four labelled sites with exactly two common edges have those two opposite (they are the perfect matching complementary to their two distinct missing perfect matchings). Consequently the aligned corner edges of a one-point grid are both horizontal in Q's corner square or both vertical; in either case they use both opposite sides in that direction.

Write r_i=g(row i), c_j=g(column j), R₀=Σ_i r_i and C₀=Σ_j c_j, where g(T) counts the physical grids containing that actual triangle. Each Q site (i,j) has exactly h_ij=12−r_i−c_j grids meeting Q only there: the grids through its row or its column account for r_i+c_j−1, including Q. Among those h_ij let a_ij,b_ij count the ones with horizontal and vertical aligned edges in the Q corner square.

Fix i,j and inspect the ten matched fibre edges anchored to the two sites of row i *other than* its column-j site. Each of the r_i−1 other grids sharing row i charges two of these edges, one in each exterior parallel row. A horizontally oriented singleton centred in column j and a row k≠i charges one, and no other grid can charge one. Equality of the budget gives Σ_{k≠i}a_kj=12−2r_i. Summing over i, then subtracting, gives a_ij=6−R₀+2r_i. The same argument with columns gives b_ij=6−C₀+2c_j. Since a_ij+b_ij=h_ij,
```
3(r_i+c_j)=R₀+C₀  for every i,j.
```
It follows that r₀=r₁=r₂ and c₀=c₁=c₂. The row and column values need not be equal to **each other**. If any triangle T were full, each of its six grids would now supply two matched parallel triangles which were full too. The twelve outside rows are distinct (distinct grids on T intersect exactly in T), contradicting the [known actual full matching components](https://github.com/mxym/math/commit/bd10cd46f3ff327d945d3d133a7e6ed134d1304c) of size at most three. Only this final no-full consequence uses that additional theorem.

## Further exact anchor constraints at 121

For every triangle disjoint from a fixed Q, its three anchors are distinct (otherwise an edge would have a second common neighbour). They cannot form a two-edge path in Q: either aligned edge would have a cap anchor adjacent to just one endpoint anchor, whereas one-point charges have it adjacent to neither and shared-line charges to both. If all three anchors lie on a Q line S, the triangle is one of the two outside parallel rows of a genuine grid through S: choose any of its aligned edges; its cap anchor is adjacent to both endpoint anchors, so its required charge must be of shared-line type. In particular on every triangle T belonging to at least one grid, all triangles perfectly matched to T occur in the prism pairs of its g(T) grids, exactly 2g(T) in number. Indeed any such triangle meeting a grid Q on T must be one of its two parallel rows (an external site with anchor on T cannot also see a different Q site); if disjoint from Q its three anchors form T, just handled. These are necessary equalities on hypothetical graphs, not constructions.

The short standard-library `verify.py` checks all 24 bijections of the corner four-sets, the counting constants, and the nine equality identities on the finite row/column domain. The proof above does not require a search.
