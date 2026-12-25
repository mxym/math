# A used four-edge 028 with a two-path shore costs at most seven records across all roots, or six when nonnative

Zhang, Yongxian

On the rank-38 seven-family face 016,020,121,125,127,226,337, fix a genuine unoriented 028 f used for same-positive-pair exchanges of fourteen negatives by 337s. Suppose one 14-point shore is **two disjoint three-point paths and eight isolates**. Then the total number of such exchanges on f, summed over all physical positive pairs, is at most **seven**. If f has nonzero original seven-residue, the maximum is **six**. No realization is asserted. The proof retains radius-eight cross-root differences as actual 016s; it does not apply the co-positive radius-eight exclusion to different original roots.

## Two-path witnesses and exact distances

Orient f=S−T with T the named shore. As in the [unoriented encoding](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5), x=w+1_S for the 337 w negative on S and zero on T is supported on the exterior 71 stations, has sum −19 and square 23, (Ax)_t=k_t−2 on T, and uniquely encodes the whole unordered exchange. Distances of x are distances of the actual fields w. For any m records choose an integer vector z supported in T that is constant on its eight isolates, four leaves and two path centers. For X the sum of these x and K=Az, use ||X||²=23m²−2 sum r, where r is half squared distance. One knows K exactly on T, and the totals of K on S and the exterior are sum_(i∈T)(4+k_i)z_i and sum_(i∈T)(10−2k_i)z_i. The charge x·K is sum(k_i−2)z_i. Finally ||K||²=12||z||²−z·A_T z+2(sum z)². In ||X+K||², bound S and the exterior by the balanced minimum of integer squares at their respective totals. The following explicit weights suffice:

|m|isolate, leaf, center z|upper bound on sum r|
|---|---|---:|
|2|−1,−1,−2|12|
|7|−3,−5,−6|195|
|8|−4,−7,−9|252|
|9|−4,−7,−9|321|

Thus every two records give a nonzero neutral field of squared norm at most 24. Such a field is signed-unit (an absolute double shifted by its station would violate the charge-one floor 21), and its norm is at least 14. The allowed half-distances on the designated palette are **7,8,10,11**; distances 9 and 12 give absent true 018 and 024. Every difference line on this single f is used by at most one unordered pair of records, even if their positive pairs differ. In fact repeated parallel differences on a common sphere can be oriented identically, and the first endpoints then differ by a vector orthogonal to that common difference. Distinct edges on the same line cannot share a point on a sphere; the longer cross diagonal of the resulting rectangle is at half-distance at least 7+7=14, impossible.

## The actual red, blue and long pair relations

Make pairs of radius seven red, of eight blue, and leave the rest at ten or eleven. There are at most two red edges in the entire family because the palette has [at most two Fano lines, orthogonal when distinct](../2026-12-23-last-seven-fano-016-angle-two-price.md) and no line repeats. Red edges cannot share a vertex: the other endpoints in that case would be at radius fourteen by orthogonality. Two disjoint red edges must be orthogonal, which is checked by their four cross distances.

Every blue edge has at most one common blue neighbor. Indeed for a fixed vertex the 016 differences to its blue neighbors have product eight precisely when the neighbors are blue adjacent. By the [actual 016 angle theorem](../2026-12-21-norm16-long-sum-and-unit028-marks.md), if g' is one product-eight partner of g the only other possible one is g−g'. But the fixed starting vertex, oriented towards those differences (or its centered translate), has product eight with every difference, so does not have product eight with g−g'. This gives the matching property locally; there is no diamond, induced or otherwise, on any blue edge. The two ends of a red edge also cannot share a blue neighbor, since two 016 differences from that neighbor would then have product nine, above the actual angle bound eight.

For m=7,8,9 let e7,e8,e11 count the three named radii. Their energy is 10 binom(m,2)−3e7−2e8+e11. The three bounds above require

    3e7+2e8−e11 ≥ 15,28,39 respectively.

For m=7 one additional four-field test is used. In a blue four-cycle, the two opposite pairs are neither blue nor red because they share two blue neighbors. If they both have radius ten, the sum of one pair of opposite vertices minus the other pair is an integral neutral field of square 2(4·8−10−10)=24. It is therefore an absent genuine 024. Thus at least one diagonal in every blue four-cycle must have radius eleven. This test is not needed for m=8,9.

## Exhaustion of the graph shapes (before finite rank)

A red choice is any matching of ≤2 previously nonblue pairs with no common blue neighbors; the checker allows every such choice. It labels any of the remaining pairs eleven subject to the integer energy, the four-cross-distance orthogonality of two red edges and, for m=7 only, the previous four-cycle condition. All others are ten.

For seven sites we generate all unlabeled diamond-free blue graphs by vertex augmentation, beginning with one site and allowing every neighbor subset on adding a site. The test is hereditary. Our canonical label sorts vertices by degree and minimizes the edge-mask over all permutations within the degree classes; any two isomorphic graphs thereby obtain the same representative. At the end require at least five blue edges by energy. This is independent of all later red choices.

For eight or nine sites at least eleven or seventeen blue edges are required. The following shorter generator is exhaustive; counts below refer to the displayed labeled representatives after the stated reductions, not to isomorphism classes. A blue triangle can have only one or zero attachments to each outside vertex by the no-diamond property. Relabel this triangle as the first three sites, enumerate every graph on the remaining 5 or 6 vertices (up to all permutations), then assign each outside vertex to no triangle point or one of the three. The triangle point names can be allocated in order of first appearance. For triangle-free bipartite graphs, enumerate subgraphs of a complete bipartition, with smaller part of size 2..4 on eight, 3..4 on nine; smaller parts cannot reach the required number of edges. For a triangle-free nonbipartite graph use a shortest odd cycle, necessarily chordless. A shortest seven-cycle on eight vertices can have only three more edges through the remaining vertex; on nine at most seven more edges from or between the two remaining vertices. A shortest nine-cycle itself likewise falls short. Hence there is a five-cycle. At eight test every triangle-free graph on the other three (all subsets of up to two edges) and all allowed zero, one or two nonconsecutive attachments to the five-cycle. At nine, seventeen edges is the absolute maximum with a five-cycle: five in the cycle, at most eight crossing, and at most four among the four outside points. Equality requires two nonconsecutive attachments each and all four edges of an outside four-cycle; test these, discarding triangles. The common final diamond check applies to all three generators. No station samples or external graph lists are inputs.

## Rank tests on every final matrix

In the original regular six-dimensional space over F7 the centered 337 norm is 5 (its ordinary centered norm is 37−11=26), with product 5−r for every pair, regardless of its two roots. The space has square discriminant; see the [original Gram theorem](../2026-12-20-rank38-337-seven-common-pair.md). Any full-rank six-dimensional restriction thus also has square discriminant. If f is nonnative, its nonzero residue is isotropic, all these labels lie in its perpendicular because w·f=−14, and quotienting by this one radical gives a regular four-space of **nonsquare** discriminant (remove a hyperbolic plane from the square six-space; −1 is nonsquare). Hence rank at most four, nonsquare when four.

|m|blue representatives reaching colored search|red choices within energy|matrices after required tests|low-rank final outcomes|
|---|---:|---:|---:|---|
|9|1,670|2,681|3,137|all have rank ≥7|
|8|11,963|46,633|159,747|159,745 rank ≥7; both remaining rank 6 with nonsquare discriminant|
|7|236|3,113|271,352|271,326 rank ≥5; all remaining 26 rank 4 with square discriminant|

The x86-independent checker uses integer arithmetic, eliminating only modulo seven and computing **every principal minor of the appropriate full rank** on every survivor. At eight the two survivor masks have nonzero six-minors in {3,5,6}. At seven no surviving four-minor is a nonsquare. This excludes eight records for every original f and seven for nonnative f; the separate nine-point calculation provides a second check. Existence of seven records even for native f is not implied.

Run `python3 -B verify.py` with a C++17 compiler. The finite masks are numbered by lexicographic site pairs. No solver, graph library or external download is required.
