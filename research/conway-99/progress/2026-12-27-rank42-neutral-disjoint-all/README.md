# Entire neutral-anchor t=4 subcase of selected E212/r7 excluded

Zhang, Yongxian

Consider the selected no-Fano determinant-49 rank-42 face N333=412, (M,S)=(0,1), E=C=212, (u,m,n,r)=(35,1,36,7), with t=4, *neutral* distinguished p. X comprises the 36 native sites, C the four ordinary p-neighbors, and F=f(C) the four ordinary negative sites. **All cases with C and F disjoint are impossible.** This completes the neutral-anchor t=4 case: overlap 1 [is already excluded](https://github.com/mxym/math/commit/577c96b93b058fac7d17b4d7dc8564243f0d314a), overlap 2 [was exhausted](https://github.com/mxym/math/commit/d8ed1f9ab37193608617ab56c975541690ac81ea), overlap 3 violates the eight-mode 42-point signed closed-star threshold, and overlap 4 [was excluded separately](https://github.com/mxym/math/commit/fe1366e766419c8876089e81874092bc802d7d2f). This result does not settle the positive-anchor case, all t, rank 42, or the graph.

We start with the station, Gram and spectral constraints of the [five shared cases](https://github.com/mxym/math/commit/03f7af183b5e81faf0912b64329805570f0c26c6), with shared size zero. In the current setting B, the number of positive neighbors of p, is 0,1 or 2, and δ=e(C)=e(F) is 0 or 1. Its ten native neighbors U include B positives and B+2 negatives, while its four ordinary neighbors are all neutral. The 44-site Y=X∪C∪F contains the signed support and the complete star, and carries eight true negative modes and one true +3 mode. [The named-endpoint open transfer](https://github.com/mxym/math/commit/cd5542ef5b012549496763a1fbffc50bcf8a1f43) gives R_Y+e_Y≥240. Use that floor and the corresponding rational spectral relaxation, with the same upper convex envelope in degree-square sum and open allowance as before. T_Y−T_X≥8−2δ; no triangle lies entirely in C∪F since a same-shore edge already has its physical common neighbor.

### One shared census for X, Y, and the entire graph

To the original ten classes (p, three U signs, three remote-native signs, C−F, C∩F, F−C, ignoring empty classes), add W=V−Y. Each station column specifies its degree into every class, the new value being 14−d_Y(v). Now represent all colored triangles and all colored chordless squares of the *whole* graph by nonnegative counts, identified by one unordered color multiset of size three or one unordered pair of unordered diagonal-color pairs. A motif belongs to X or Y exactly when all its colors do. Each corner contributes with its actual multiplicity.

Use precisely the open path, spectral and class-specific birth constraints on X and Y proved in the preceding one-overlap residual (577c96b9). On the full graph subtract all triangle and square corners from each real centered two-path bin: **every residual is exactly zero**, since each edge has exactly one common neighbor and each nonedge two. On every endpoint-color pair the number of used triangle edges equals the actual number of those edges, and the number of square diagonals equals the actual number of those nonedges. A nonedge's common neighbors are not adjacent (otherwise their edge would have two common neighbors), so the square really is chordless. Exactly 231 triangles and 2079 squares are present; total auxiliary count is 2310, below the conservative pricing correction 4000. The extra global open-upper row after cancellation merely states 0≤R_Y. All of these equations are identities on the actual graph; there is **no** assumed symmetry of native sites or full-graph motifs. The old partial-set inequalities and the new full-graph equalities are imposed simultaneously on shared variables. Every physical shape fits its color capacities and its observed individual wedge bins. The filters concerning p follow as in the one-overlap proof.

|δ|B|columns|strict residual|
|--:|--:|--:|--:|
|0|0|5534|16281|
|0|1|6468|1345|
|0|2|6602|41469|
|1|0|5475|15074|
|1|1|6310|5642|
|1|2|6422|22938|

These six cases exhaust all disjoint neutral possibilities. Run `OPENBLAS_NUM_THREADS=1 python3 -IB verify.py PATH_TO_2026-12-26-all-minus4-six-at-least33 PATH_TO_2026-12-27-fullstar-open-ladder PATH_TO_03f7af18_FIVE_SHARED`. The checker uses sparse integer matrix arithmetic only, with checked integer bounds and without an optimizer.
