# No three common neighbors in the Fano four-contact graph

Zhang, Yongxian

On every station-rank-38 palette of a putative SRG(99,14,1,2), **two distinct genuine Fano axes have at most two common four-neighbors**, whether or not the axes and the neighbors all contain a common station. A four-contact means absolute inner product four. Thus in the subgraph on any chosen F axes, with h edges and degrees dᵥ,
~~~
Σᵥ binom(dᵥ,2) ≤ 2(binom(F,2)−h).
~~~
Indeed the [four-contact graph is triangle-free](../2026-12-31-fano-four-contact-triangle-free/), so an adjacent pair has no common neighbor; count the length-two paths by their ends. In particular 4h²+2Fh ≤ 2F²(F−1) (apply Cauchy to the degrees). This is a necessary restriction, not a resolution of Conway's graph problem.

**Physical front.** Use the signed squares, private roots and two-shore matching construction from [the no-four-common-neighbors theorem](../2026-12-31-fano-global-no-k24/), with three chosen common neighbors rather than four. Its pinned verifier supplies these primitives, not a stored list of candidate graphs. The nonadjacent ends f,k can be oriented to inner product j=1 or 2; they share a positive root or an aligned positive–negative edge, respectively. Give each arm u the orientation f·u=4. Each of its two end contact squares determines the status of every end-root with respect to u: the two positive and two negative square roots, one private blind root on each shore, and bright sites elsewhere. The orientation at k is positive exactly when the two squares meet. For each end choose the blind roots relative to the other end and every ordered alignment of the two square sets up to the specified color-preserving relabeling. Apply the common-root, common-blind and class-population upper bounds from the cited construction, and choose every permitted signed product for the three pairs of arms. The result is 642 signed placements at j=1 and 43 at j=2.

The two complete induced Fano graphs have 27 or 26 different sites in their union. All missing edges run between the two exclusive root sets. Each bright exclusive root needs exactly one neighbor of each sign in the opposite end; this gives four matching problems. Enumerating them with exactly the cited necessary bounds gives 147 and 1,796 labeled physical boards. There is no test on an unchosen station yet.

Identify only changes of names: independently apply the invertible binary-linear point-label maps and their contragredient line-label maps fixing the identified site(s), optionally exchange both ends, and in the edge case optionally exchange both shores. The latter simultaneous swap preserves the common edge and reverses all field signs. Exchanging ends reorients the i-th arm by sign(k·uᵢ). Sort the matched square pairs (each square on either end is distinct), keeping their mutual signed products and the blind-root data. Among all maps attaining this least tuple minimize the entire adjacency bitmask. Equality of keys thus exhibits an actual bijection of the labeled data, not just equal local statistics and not an assumed automorphism of the unknown graph. This leaves 59 and 314 representatives.

**Independent outer-site variables.** For each board let L be its set of old sites, including all roots of f and k. For each of the five axes the four classes of all 99 sites are (+,−,blind,bright), of sizes (7,7,15,70). Their exact per-site neighbor counts, with the indicated row and column order, are
~~~
0 4 0 10
4 0 0 10
0 0 0 14
1 1 3  9
~~~
The joint class table of every pair is given by its true signed product and the endpoint table in the preceding proof. Where the common sign at product ±1 is not fixed, try both table choices, retaining every combination dominating the already placed sites. For a real graph at least one such choice yields its true tables on all 99 sites.

Encode a site outside L by its neighbor mask V on L plus classes on the five axes. On either end it is blind with no selected end-roots or bright with exactly one selected root of each sign. The masks on the two ends must agree on their overlap. For every pair of old sites x,y the number of their as yet unused common neighbors is 2−A_xy−|N_L(x)∩N_L(y)|. Do not cover a pair with value zero. The number of common old neighbors of the new site and x must likewise be at most 2−1_{x∈V}. Try all four statuses relative to each arm. The known neighbor counts may not exceed their class budgets above. Two same-sign roots on an axis already have their two common neighbors among the opposite roots. Thus a mask hitting two roots of one sign must have the opposite status; if the new site is itself a root, its common old neighbors with each old root of its sign must all have the opposite status. Finally discard a class-pair cell whose population is exhausted. These conditions overgenerate possibilities: there is no requirement that different outer sites giving the same column be unique or that the columns admit a jointly consistent graph.

Let the unknown nonnegative multiplicity of each remaining column count real outer sites with that mask and those statuses. The following exact 0/1 rows suffice:
* total 99−|L|;
* degrees of all old sites, then all pairwise codegrees, after removing old contributions;
* total remaining sites in each of the first three classes of each axis, and the exact remaining number of neighbors in each such class of each old site;
* exact remaining cell counts for each pair of axes and the first three classes of each. Omitting the fourth class here only weakens the test.

A zero-target row deletes its columns. Rows of identical support must have the same target; if the support of row A lies within B, the target of A cannot exceed B's, and if they agree, B minus A has zero occupancy. The checker repeats these safe rules; its fixed pass limit only retains configurations for an additional exact test. At j=1 they contradict 58 of the 59 representatives; at j=2, 285 of the 314. For each of the remaining 1+29 systems, the supplied finite list of signed integer row coefficients is checked against **every** generated column: the combination is nonnegative on each column and strictly negative on the required target. It therefore cannot be realized even by nonnegative rational multiplicities. The last 30 inputs stored in the price file are required to occur in the regenerated domain and are only used to choose representatives and attach these checked prices. No floating-point bound or cutoff rejects any board.

**Replay:** `python3 -IBu verify.py` when the two published directories are siblings, or `python3 -IBu verify.py /path/to/no-k24-directory`. The final optional argument 1 or 2 selects one endpoint type. Standard library; the K₂,₄ verifier's SHA-256 is checked on load.
