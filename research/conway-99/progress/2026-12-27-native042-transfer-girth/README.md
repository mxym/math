# The physical 042 transfer graph is subcubic and has girth at least five

Zhang, Yongxian · 2026-12-27

The [physical transfer graph](../2026-12-25-rank38-anticomplete-triangle-axis-graph/) joins two structural unoriented 042 axes when they are obtained from two distinct prisms with common native 339 image. All ranks are allowed. By the [three-representation bound](../2026-12-27-native042-at-most-three-representations/), every vertex has degree 0, 1 or 3 (according as its physical representation count is 1, 2 or 3). **There is neither a triangle nor a four-cycle**. Thus for every nontrivial connected component with m vertices of degree 3, l of degree 1 and n=m+l we have n(n−2)≥8m. In particular a component with all degrees three has at least 10 vertices. These are incidence restrictions, not a nonexistence proof for the host graph.

Throughout write a triangle letter for its centered vector E_T=(3I−A)1_T+1/3. It has norm squared 28, and different anticomplete triangles have dot product 7. The positive entries of the uncentered vector recover its physical triangle. A k=3 vertex h has representations h=A_i−B_i for i=1,2,3. Its three neighboring unoriented axes are a_ij=±(A_i−A_j)=±(B_i−B_j); these are all perpendicular to h, and any two of them have inner product of absolute value 21. Thus no two neighbors of a vertex are adjacent, ruling out a triangle.

### A putative four-cycle gives an entire additive three by three array

Suppose a_12 and a_13 are also adjacent to another axis b, different from h. The axis a_12 has its two evident ordered representations A_1−A_2 and B_1−B_2 and must have a third, C_1−C_2, since its degree is at least two. Its neighbors are the three unoriented differences between A_1,B_1,C_1. Without loss (exchange A and B globally if needed and orient b) put b=A_1−C_1. The three triangles A_1,B_1,C_1 are distinct and mutually anticomplete by the same-shore representation theorem. Consequently b·A_1=21 and b·B_1=0. Now a_13 also has a third representation D_1−D_3 besides the A and B ones. As b is its neighbor, D_1 must be A_1±b or B_1±b: taking the difference of the A and B representations would instead give h. The norm-28 condition and b²=42 leave only D_1=A_1−b=C_1. Hence D_3=A_3−b; call it C_3. We have the nine physical triangles
```
 A_i,     B_i=A_i−h,     C_i=A_i−b        (i=1,2,3).
```
In particular b−h=B_i−C_i also has three actual representations. Applying the host-only transfer theorem on each row difference h,b,b−h: same row or same column pairs are anticomplete; pairs in different rows **and** different columns are joined by a prism matching. All nine are distinct and disjoint. This does not infer graph automorphisms.

### The nine fibers force six completed grids

The resulting 27-site set has induced degree 6 everywhere (two triangle mates and four matched neighbors). If d_z is the number of contacts from one of the other 72 sites, then
```
 Σ d_z = 27(14−6)=216,
 Σ d_z² = 27(12+2·27−6−6²)=648.
```
The second identity is the all-ones evaluation of the exterior Gram block 12I+2J−K−K². Thus Σ(d_z−3)²=0. Each z sees exactly three of the nine triangles and exactly one site in each visited triangle. Its 3×3 contact array (w_ri) is additive in the row and column labels by the displayed nine vector equations: E_T(z)=1/3−w_ri. A binary additive array cannot vary in both directions (its range would then have width at least two). With total three contacts, z sees one entire row or one entire column.

Take any two fibers in different rows and different columns. Each of the three matched rung edges needs a common neighbor. Neither of the two fibers supplies it, nor can any outside site see both. Only the unique third fiber not in either row or either column can supply a common neighbor. Each of its sites can see only one site of either of the first two triangles; hence these are exactly the three distinct rung mates. All are mutually adjacent and the three fibers complete a rook grid. This covers all six permutations of three columns. In particular, for each pair i,j of representations of h, the two prism pairs A_i,B_j and A_j,B_i are both completed by the **same** triangle C_k, with k the third column. All three pairs of a k=3 axis would be root-admissible, impossible by the [bad-diagonal / two-root bound](../2026-12-27-two-prism-opposite-physical-receipts/#inverting-an-unoriented-receipt-into-roots). This contradiction excludes a four-cycle.

Finally each distance-two pair has exactly one middle vertex, and is not an edge. A component has (3m+l)/2 edges and 3m distinct distance-two pairs; comparing their sum with binom(n,2) gives the stated component bound. The short verifier checks the additive-array table, six prism-completion transversals, and the scalar equalities only; the exclusion itself is the preceding mathematical proof.
