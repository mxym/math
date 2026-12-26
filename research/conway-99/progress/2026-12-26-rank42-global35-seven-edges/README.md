# Any 35-vertex container of seven true −4 modes has at least 114 more edges than triangles

Zhang, Yongxian

Let S be any set of 35 vertices in a hypothetical SRG(99,14,1,2) supporting at least seven linearly independent real −4 eigenvectors of the whole graph. If e is the number of edges induced by S and T its number of triangles, then
```
114 + T ≤ e ≤ 119.
```
In particular there are at most five induced triangles. There is no rank, automorphism, Fano or marker restriction for this assertion.

## Complete fixed-graph moment check

Apply the [two-sided Perron and centred four-walk tests](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055). First a deliberately coarse exact one-sided fourth-moment envelope at scale 128 puts e in [110,119]. For its implementation, write n=35, k=7, r=n−k−1. The elementary upper bounds on squared degree sum M are the same degree/mixing and complementary-variance inequalities in the cited source. The top eigenvalue lies between max(2e/n,sqrt(M/n)) and 3+n/9. Split this interval into mesh cells with *outward* rational endpoints. After removing that eigenvalue and k copies of −4, use trace powers 1,2,3 and the fourth-trace bound 3M−4e−6T. With the remaining r numbers in [−4,3], apply moment Hankel and the localizing polynomials x+4, 3−x and (3−x)(x+4). In particular for their power sums s_j, v=r s₂−s₁² and d=r s₄−s₂² are nonnegative and v d≥(r s₃−s₁s₂)². The upper bound on M at any mesh cell gives a safe upper bound for s₄. This screen uses the widest lower M whenever necessary, never a tightened lower endpoint for an existence claim.

Since each edge belongs to exactly one triangle of the ambient graph, 3T≤e and T≤39. For each T=0..39, rerun the cited integer two-sided checks on *all* e in [110,min(119,113+T)]. The exceptional and complementary degree-square sums, cycle counts and outside third/fourth walk windows are linked exactly as in that reference. There are 895 state tuples after the two-sided eigenvalue tests, split by T=0..7 as 184/176/162/139/117/78/37/2 (higher T none). All 895 fail the two-sided centred four-walk test. The mesh is used only with outward exact integer endpoints; no graph conclusion follows from a numerical eigentest. This proves the stated inequality for every graph.

## Two fixed rank42 physical boards

For the selected rank-42 no-Fano N412, (M,S)=(0,1), determinant-49 frame at E=212, if *radial* C=198 and dim im K=7, the [five actual unsigned-frame orientation candidates](https://github.com/mxym/math/commit/2eb0e4db2316fe5c2ff3bcbc18910ce460e2e4d3) have u=33 and can occur on exactly 35 stations. Indeed two anchors carrying the same s would place their native difference in the seven-dimensional −4 space, forcing support ≥38 by the [true station-difference theorem](https://github.com/mxym/math/commit/0b8776526dbc2dcd99cb02db0c7647b98f14d489); the radial cap with at most one extra s leaves 35. Thus in addition to 33 nonzero sites (all Q=6) there are just two extra zero-residue vertices in the container. They can conservatively be treated as an unlabelled two-set Z. This part is initially a necessary test only for the seven-dimensional E212/C198 case.

In the eight-color orientation order (2,3),(2,4),(3,2),(3,5),(4,2),(4,5),(5,3),(5,4), this excludes the two boards with populations respectively (2,3,7,4,2,7,4,4) and (2,3,9,2,5,4,3,5). It does not exclude the other three boards here, or the two eliminated boards at other real dimensions.

Starting with the earlier scalar and joint rows at every center, append j, the number of its neighbors in Z, and split each potential zero-residue center according as it is ordinary or itself in Z. In all cases j≤2−1_Z and j+deg_H≤14. The old symmetric edge and length-two count rows apply also to Z, including sum j=28 and sum(j(j−1)+1_Z j)=4. For any distinct color class H_i, edge reciprocity gives sum 1_{H_i} j=sum 1_Z q_i; the SRG square identity gives sum(q_i j+1_Z q_i)=4|H_i|. Thus every physical graph induces nonnegative populations in this expanded exact table. Its inner degrees d are known columnwise at the marked sites; sum d=2e and sum d²=M. Impose the outward fourth-moment envelope for these two observables and the proven edge floor 114. In N(x) the seven matched pairs guarantee at least max(0,d−7) completely internal triangles at x, whence sum_S max(0,d−7)≤3T≤3(e−114). The attached two integer prices are valid on every expanded column, with strict positive margin against the required entire population. The residual orientations are unknown.

### Reproduction

Download the previously published verifier folders for [six-dimensional support](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055), [price156](https://github.com/mxym/math/commit/1b0c07f6f256d866e063ad2b587a865c6b1ff456), and [radial170ends](https://github.com/mxym/math/commit/2da9b9047b2864545748a0919a253a5f143d1225). Use
```
python3 -I -B edge.py PATH_TO_SIXMODE
python3 -I -B prices.py PATH_TO_PRICE156 PATH_TO_RADIAL170ENDS
```
The graph theorem requires only Python standard library; the separate price replay uses NumPy and the original data in the price-156 folder. No numerical solver is required.