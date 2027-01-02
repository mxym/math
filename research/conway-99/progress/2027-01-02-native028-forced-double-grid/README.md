# A forced matching double grid at the F0/N749 boundary

**Zhang, Yongxian.** This is a necessary condition for the rank-38 L+226 endpoint F=0,N=749 (103d5e2f). There must be an actual native 028 whose four positive and four negative matching edges have two disjoint C4 components in their anticompleteness graph. In particular its two matching-octad splits must coexist on this axis. If any fully paying C8 axis occurs there must be **at least three** such double-grid axes. We do not rule out that configuration or the endpoint itself.

Use the matching-boundary invoice (corrected 1787b3cd), the [C8 bound](../2027-01-02-native028-four-pivot-cycles/), the [reciprocal one-hole theorem](../2027-01-02-native028-one-hole-spokes/), and the nonmatching bound 59fb8fc2. The total required paid flags are 1290 among 302 unoriented axes. There are g1+g3=30 high native 339s. A physical flag is counted by marking its actual edge on the axis and orienting it positively there.

## The last nonmatching four-flag roles

We improve 59fb8fc2 from four to **at most three flags per nonmatching axis**. Recall its exact formula h=2e−p−2d−c, with e edges in each 14-point shore, p paths in both shores, d one-hole vertices per shore, c isolated unpaid two-hole vertices. Only one path on each shore with (e,d,c)=(4,1,0) or (5,2,0) can still pay four. We give a small exhaustive check of these cases. Nothing numerical or time-limited is used.

The core of each shore has n=2e−1 points, the path (x,a,y) and e−2 matched edges. The remaining r=14−n are isolates. As proved in 59fb8fc2, on *either* physical path the fourteen opposite masks on x,a,y (x low bit, the central high-positive, not the path center) have populations (1,3,4,1,3,1,1,0); the opposite core contains exactly one each of mask edges (1,1),(4,4),(0,1), no (0,4). The path edges have respectively one and two holes. No path point can cap two opposite edges: the seven-pair physical neighborhood would force those edges disjoint and anticomplete. For S their four ends and their common negative cap in the orientation with positive edges, the nonpositive native 446 R=−1−D_S+z forbids a fifth positive neighbor of the cap, whereas the cap is on a path and has at least five. This argument only needs the induced graph on S (two triangles sharing just their cap), not isolation of these edges in the entire shore.

Generate both path strips on 3+n vertices, order the e−2 interchangeable edges by their unordered pairs of masks, and keep all matching transposes. Let i count the residual-residual crossings, j and k the opposite residual neighbors of the two path centers, l their adjacency. The weighted core-core link sum counting each center twice is C=18e−52+i−j−k+l; the unweighted one is 18e−64+i, since the positive core sends 10e−4 links and the opposite residual receives 4r−i from it. The number of singleton two-by-two edge blocks is δ=2(e²−2e+d)−C. The signed field v=D(α−β)−ez for the two within-shore degree vectors has cost 14(C−2e²+4e+2), with respective signed center values 10−e−j+l and 10−e−k+l. Exclude negative cost and 14, and use vanishing or unithood at cost 0 or 28. Each residual neighbor of the first center spends at least three common-neighbor slots against other old roots, less its residual degree, hence these sites together spend ≥3j−i. Add at least d_A(t)−1 from each opposite old neighbor t, where d_A is its number of positive core neighbors. The other center has d_A=6−k. Any other such t with within-shore degree u among 1,2 has
~~~
d_A(t) ≥ 4+u − (r−k) − (2−[t adjacent to its center]).
~~~
Indeed outside the core k residuals see that center and t can share at most the displayed codegree with it. Also count all already named path contacts of t. The entire first-center budget is 2(n−1)−2=4e−6. Repeat at the opposite center.

After this filter there are 9 and 94 joined strip records respectively, including both transposed orders, and with all possible i and δ. Complete the (e−2)-by-(e−2) unassigned blocks. Try both choices of ordering of all positive and negative endpoints in every block with prescribed holes and 1 or 2 links. Equivalently enumerate every 2×2 bit mask of weight 1 or 2 on occupied blocks; zero on holes. No end-order symmetry is used in this completion. For c=0 each isolated degree-two edge is paid and each degree-one edge unpaid. Check named codegrees, station-specific remaining degree bounds, the known entries of v (the sum of their squares cannot exceed its cost), and the same old-root two-step budget using all named neighbors. The exact remaining core counts are 24 and 400.

For each surviving board, every new isolated point chooses a subset M of the opposite old roots; put f=4−|M|, its remaining residual neighbors. Thus 0≤f≤i. Its signed v-coordinate is |M|+[opposite center in M]−e. Respect each old root's remaining degree and each pair's remaining common-neighbor slots, including the already named same-shore two-step paths. Generate unordered multisets of r such subsets, allowing repeats when |M|≤2. Enforce the exact remaining fourteen-mask population, and require exactly one opposite cap for each paying isolated edge and none for an unpaid one. A full family with all demands filled is necessary even on just one side; none of the 424 boards has one. This proves h≤3.

If p≤3 on such an axis, its flag deficit 4−h is at least p/3. If p=4 then e≤5 and d≥2 give h≤2 directly. The 2g1 actual path components on all axes (each has two forced nonisolated edge flags) consequently cost at least ceil(2g1/3) flags *below* the four-per-axis baseline.

## A single invoice for all matching C6 components

We extend the old three-matching inverse to **any C6 component** in the zero-block graph of an axis with matching shores, with no assumption that either of the three other edges or six other roots exhaust a shore. Write A,B for the six positive and six negative matched roots in this component. Between their three edge groups on either side, only three nonzero blocks occur, forming a permutation. The identity
~~~
||D_A−D_B−3z||² =14(C−6)
~~~
uses only these six disjoint edges and their crossing size C, not the remainder of the graph. Each two-by-two block has at most two links. Therefore C=6 and D_A−D_B=3z; each of these nonzero blocks is a perfect matching by evaluating at its four named roots.

For a paid E_i in this component, put Y=D_Ei−z and let F_i be its unique nonzero-block opposite edge **within** the component. Besides E_i, the seven positives of Y are the two missed opposite edges and one extra negative t outside B missing E_i. It is isolated in the seven, even when it has a same-shore mate outside B, since all four other negative points are already matched internally. The genuine-or-literal native 339 fold G=D_{Y⁺}−2Y has G(t)=1 and
~~~
G=D_B+2z−D_{E_i∪F_i}+d_t,     X=G−d_t=D_{A minus E_i}−D_Fi−z .
~~~
The matching assumption and t outside B ensure t has no B neighbor. Thus it sees exactly three roots of A, all in the other two edge groups. If u is the fourth, then G(u)=1, G(mate of u)=0. The two distinct positives u,t are nonneighbors with that common G-zero, so the fold cannot be the literal triangle and is type g1. The four roots in A minus E_i consist of one mixed positive edge and one all-zero positive edge in the spoke X: here “mixed” and “all-zero” refer to the endpoints' values in G.

Conversely, given (G,t) and those two edges with union L, recover D_L−X=D_Fi+z. Its positives are F_i and the sites on the other shore missing F_i, the four sites of L and at most one more. On deleting L the only edge is F_i: the possible spare vertex misses F_i. Recover z and then, *within the C6 component containing F_i*, recover E_i as its only non-hole positive group. This is one inverse globally, not one per matching size or per shore. At each g1 the central spoke has two mixed edges and one all-zero edge; each peripheral spoke has one of each. Thus all paid flags in such cycles, across both signs and all matching axes, share one capacity 4g1.

## Charge the entire surplus

On any matching axis with more than four paid flags, the published matching and one-hole classifications leave exactly the following banks:

* Three matching edges; or four with P2+C6 zero graph; or five with two isolated K2s and a C6. In each case every paid edge lies in the single C6. The remaining one-hole vertices cannot pay. The number of flags h on each such axis is 5 or 6, hence its surplus h−4≤h/3. These three cases **combined** contribute at most floor(4g1/3).
* Four with C8 zero graph and 16 crossings. These contribute at most 12, and even one requires g3≥8 (eight different high folds).
* Four with P4+C4 or P8; or five with zero or one isolated K2. Each has at most six flags so surplus ≤2. Each uses at least two different physical isolated peripheral g1 flags by the one-hole theorem. There are only 2g1 such flags globally, so all these axes together contribute at most 2g1. This does not deduct any of those flags twice: the proof uses two *simultaneously true upper bounds* on the sizes of two disjoint classes of paying axes.
* Four with two C4s, a genuine matching double grid; its exact surplus is 4.

Let Dg be the number of unoriented axes of the last class. If the C8 stock is empty then
~~~
82=1290−4·302 ≤ 4Dg + floor(4g1/3)+2g1−ceil(2g1/3) ≤ 4Dg+80 .
~~~
If C8 occurs then g1≤22 and the right side increases by at most twelve but is bounded by 4Dg+70. Thus Dg≥1, and in the latter case Dg≥3. Any other below-average matching axis can only improve these claims. This is a true-axis necessity, not an upper bound on Dg or a construction.

**If any g3 field occurs.** The simple cubic graph on g3 fields in the [reciprocal one-hole theorem](../2027-01-02-native028-one-hole-spokes/) then has at least four vertices. Hence g1≤26. Without a heavy C8 the surplus bound apart from double grids drops to 34+52−18=68, requiring at least four double-grid axes. With a heavy C8 we already require three. In particular if there are only one or two double grids, then all 30 high fields must be g1.

**Replay.** In a clean copy of these four files run `python3 -IB verify.py` (C++17 compiler, standard libraries only). The driver regenerates all masks and both transposed strip lists, compiles the exact search, insists on a receipt for every strip record and on zero extensions, and checks the integer surplus for all 31 counts g1=0,…,30.
