# Three prescribed complete prism axes admit at most five joint-monochrome exterior triangles

Zhang, Yongxian · 2026-12-27

**Theorem.** Let L be any triangle in an SRG(99,14,1,2) and designate any three distinct complete triangular-prism components of its 36-site wing (equivalently three different rook grids with L as a parallel line). Among the 60 far vertices, at most **five** actual triangles have all three vertices contacting the same face of each designated prism. The count is over all eight choices of signs together, not five per sign cell. There is no assumption on the other eighteen wing sites, graph rank or automorphisms. This does not exclude the three grids or the Conway graph.

The previous [two-axis theorem](../2026-12-20-arbitrary-shell-exterior-triangle.md) allows eight triangles after signs are forgotten (and at most two per individual two-sign cell). The [four-axis obstruction](../2026-12-20-four-prism-monochromatic-obstruction.md) proves that no single exterior triangle is monochrome in four axes. The latter already applies to arbitrary roots; its scope is not a new result here. We prove a different bound: a multiplicity cap for a *fixed triple* of axes.

### The 60-site sign table

Write H for the far graph. It is 8-regular: each far vertex has two common neighbors with each root site, giving six wing neighbors. Every far vertex visits exactly one site of a given complete prism. Indeed any two sites in that prism have already used their common-neighbor quota in the prism and the root triangle; its six sites give six times ten far incidences. Each prism face therefore selects thirty far vertices. For two prisms, any specified pair of their sites has one far common neighbor if the sites are in the same root wing and two otherwise. The two sites are nonadjacent, have no common wing vertex in their separate components, and share a root neighbor exactly in the former case. Hence each pair of selected faces meets in fifteen vertices.

At each far vertex y exactly three of its H-neighbors agree with its sign at a prescribed prism. One verification: the vector taking values +1 and −1 on the two prism faces and zero elsewhere in the wing is an eigenvector with wing eigenvalue 1. Its far contact values are the signs s. The wing-to-far block of the SRG identity A²+A=12I+2J gives Hs=−2s (the possible root term vanishes); degree eight gives three agreements. In the matched neighborhood of y its unique contact a in that prism must pair with a far vertex, since y has no other contact in the same component and all wing neighbors of a are in it. This far vertex is the *pivot* for that coordinate at y. Pivots at y for distinct axes are distinct: if two coincided, that edge at y would have two common wing neighbors.

The three signs index eight cells. Writing one cell size d, the three neighboring cells obtained by flipping one sign all have size 15−d by the pair margins, and all sizes alternate around the cube. Thus there are four cells of each size.

For any fully monochrome exterior triangle T in a cell X, the two triangle mates of each y in T already use two of the three matching-sign neighbors at each coordinate. Neither is the pivot (the edge in T already has its common neighbor inside T). The three pivots are distinct and each therefore agrees with y at exactly its own coordinate and disagrees at the other two. The three remaining exterior neighbors of y outside T disagree at all three coordinates. The six T-external neighbors per y are disjoint over the three vertices of T, by the unique common neighbor on a T-edge. In particular the opposite sign cell contains at least nine sites. Thus X has size at most six. Distinct whole triangles in X are disjoint (one shared vertex would have four same-sign neighbors, while sharing an edge is impossible). All whole triangles are in the same four small-parity cells; each such cell contains at most two. If there is a double, the complementary cell sizes are exactly six and nine.

### The odd nine-point cost

Assume for contradiction that at least six whole triangles occur. There are at least two small cells containing two triangles and filled by their six vertices; call any such cell a *full cell*. The 24 small-cell sites outside all whole triangles, called *unused*, number at most six.

Fix a full cell X. Every vertex in its nine-site opposite cell has exactly two neighbors in X, one per triangle, since each triangle supplies nine distinct such contacts. For each of the other three small cells Y, the edges from X to Y form a perfect matching: each vertex of X sends to Y just its pivot at the unique agreeing sign. A given y in Y can receive at most one such edge, since all senders must share y's unique site a in the agreeing prism, and the edge ya has only one common neighbor. Both cells have size six.

At any vertex let e count neighbors in its own sign cell, b those in the other three cells of its parity (one sign agreement), p those in its antipodal cell, and q those in the remaining three cells (two sign agreements). Then
```
e+b+p+q = 8,      3e+b+2q = 9,
q = 1−2e+p,       b = 7+e−2p .
```
At each y in the opposite nine-cell of X one has p=2, so e is zero or one and q=3−2e. The number of vertices with e=1 is even by the handshake lemma within this nine-cell. Consequently at least one vertex has e=0, and the sum of q over this cell is at least 11. All of these q edges end at unused small sites: a vertex in any whole monochrome triangle sends its *only* large-cell edges to its own antipode. Two full cells therefore need at least 22 such edges, with distinct large-side endpoints sets.

Conversely any unused small site is in a non-full cell and has b≥2 by the perfect matchings from the two full cells. Thus 2p≤5+e, and q=1−2e+p≤3 by integrality and e≥0. It supplies at most three edges in total to large cells other than its own antipode, hence at most three toward the demands counted above. The at most six unused sites supply at most 18, contradicting 22. This proves the theorem.

**Inventory use.** For a root with g complete prisms, let m(T) count the monochrome prisms of an exterior triangle T. Double-counting fixed triples gives Σ_T binom(m(T),3)≤5 binom(g,3). In particular, for g=3 at most five far triangles are partners of three of its six chosen faces. No conclusion about triangles monochrome only on one or two of these axes is implicit.

`verify.py` checks the integer neighbor census, the nine-site handshake lower bound, and all eight-cell multiplicity profiles. The geometric pivot and matching arguments above are essential; the script does not simulate or construct a 99-graph.
