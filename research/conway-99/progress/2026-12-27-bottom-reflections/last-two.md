# Every positive-edge reflection of a bottom source goes to a loose two-edge source

Zhang, Yongxian. This is a theorem about the three bottom classes 101, 160, 211 in the two rank-38 fourth supports with a true 125 and without 230. A source is **tight** when its number of distinct clean square keys is exactly two; otherwise it is loose. It is not a theorem that every genuine 125 is loose, nor that either support is empty.

The [371 tight-recipient screen](https://github.com/mxym/math/commit/41c02ea2e21be34a9ec8488673bb0deb0016987f) and [eight exact marginal prices](https://github.com/mxym/math/commit/f331d5ad5a2db15a83ca637b8c2686a32c33f72f) leave only a type 160 bottom reflecting to a tight 135 or 147. Neither is possible. Writing L2 for the number of loose genuine 125 fields with two positive edges, we obtain

    L2 ≥ B101 + 2 B160 + 2 B211.

Indeed all bottom reflections go to loose two-edge fields, and the [two-step result](https://github.com/mxym/math/commit/ba444dc28425a0003cdd6af6139f571db4039c6e) proves that those reached from a 160 or 211 are private, while those reached from 101 can count at most twice. In particular the former relaxation allowing an additional A1 or two tight recipient types is not needed. The bound counts fields (not short paths with multiplicity) and is not an extra stock to add to earlier prices for the same fields.

**Complete local certificate.** In either case the two supported 25-vertex fields meet in the known 13-vertex signed chart. Both choices of source edge are equivalent: the verifier builds an automorphism of the entire 160 support carrying the two rooted overlap gluings onto each other. The 37-vertex union already contains both full 14-neighbourhoods of the pivot endpoints. Its only unknown edges connect the two private blocks of size 12. Each block splits into the six neighbours of each pivot, and the degrees in each of the resulting four block pairs are exactly the remaining common-neighbour demands with the opposite pivot. In the two cases these demands are 0 or 1 on each side, so it suffices to exhaust the four partial matchings, respecting all degree/codegree upper bounds. There are exactly 2,304 labelled completions per target. Factoring by the 16 compatible pairs of full rooted board automorphisms gives 144 representatives each.

On **every** 37-site completion, the sole positive pair missing one common neighbour on the 160 side is (4,5) and on the recipient side (11,12), in the union numbering. All other positive-pair demands are filled. On either side the 12 sites belonging only to the other support consist of 11 with one positive neighbour and one with two. Since each board has a=2,h=0, its zero-site moments give precisely two two-positive centres and no three-positive centre. We must mark the missing two-positive site on either side. Enumerate full masks on both 25-site supports, with identical restriction on the overlap and no pivot neighbours; each has k positive and k+2 negative neighbours and respects the degree/codegree bounds of the union. The first missing centre has two masks, the second has 16. Testing joint identification, adjacency and common-neighbour bounds leaves 20 pairs: they are always distinct and nonadjacent. After these two are installed every further external site has at most one neighbour on each positive shore; apply this only to the **60 remaining sites**, not the 37 private sites or the two new centres.

For every actual induced adjacency matrix A, the integer matrix Q=27I+J−9A is positive semidefinite. On the complete 99-site graph this follows from the two restricted eigenvalues 3 and −4 and the degree 14, and passes to principal submatrices. On each 37- and 39-site board use fraction-free symmetric Schur elimination, requiring a zero diagonal to have entire row zero. A final external adjacency mask m gives cross column w=1−9m and diagonal 28. For any integer matrix R and positive L, the vector (−Rw,L) in this extended Gram proves

    w^T [L(R+R^T)−R^T Q R] w ≤ 28 L².

Use L=1024 and R the nearest-integer matrix to L²(I+LQ)^{-1}, calculated by integer elimination. The determinant is odd so no rounding ties occur. This is a necessary cut, not an assumption of positive definiteness or exact Schur inversion of Q. Propagate also all common-neighbour upper bounds with the new candidate, discard masks on already filled pairs, and test that every outstanding pair has some mask available. For a remaining 39-site board the demanded vector consists of the number 60 of unmarked points, all 39 residual degrees, and all 741 residual pair codegrees. A column for one possible external site records 1, its individual incidences and all pairwise products. The supplied signed integers have nonnegative price on every column and strictly negative price on the demanded vector; hence no physical completion exists.

| target | 37 orbits passing Gram | 39 compatible orbits after passing the 37 Gram | 39 passing Gram | remaining-mask contradictions | strict prices | priced columns |
|---|---:|---:|---:|---:|---:|---:|
| 135 | 66 | 188 (3,008 labelled) | 26 | 14 | 12 | 13,137 |
| 147 | 100 | 336 (5,376 labelled) | 70 | 30 | 40 | 41,111 |

All 52 prices have exact right hand side between −2,933 and −11. Replay with the previously checked 371-board generator and the seven accompanying price files:

    node tight-decks.cjs | python3 -IB last-two.py

NumPy is used only to batch checked-width integer products. The replay does not run any numerical solver or floating-point PSD tests, and needs neither network access nor a candidate 99-graph.
