# A nine-unit deficit on every multiply used ordinary edge

Zhang, Yongxian.

Work at station rank 38 in the hypothetical SRG(99,14,1,2). Assume there is **no ordinary light pair** (a pair sharing a full square and having absolute product two). No particular shell is required to be absent. For an edge traversed by exactly t ordinary axes, let y be the number for which it is peripheral, and let c_j count the full squares on the edge occupied by j of these axes. With the notation of [the nonuniform-square theorem](../2027-01-02-ordinary-no-uniform-four-edge/README.md), put

    δ = Σ j(4−j)c_j.

If (t,y)=(1,1), δ=6. At **every other active edge δ≥9**. In addition y≤2 at t=12, and y=0 at t≥13. In particular the following coupled rows are valid, with L the total number of active edges, D the ordinary population and b₄ its number of unordered heavy pairs:

    13δ ≥ 72+3(t+y),
    13b₄+9L ≤ 372D,          13Pₓ+18kₓ ≤ 93mₓ.

Here Pₓ is the heavy-square pair count at x, and kₓ,mₓ are its active degree and ordinary count. These bounds by themselves are not rank-38 nonexistence.

## The two shores of an edge

Fix the common edge pq, orient axes positively at p, and remove the triangle cap. Each of the 12 exclusive neighbors v of p has, with q, a second common neighbor besides p. It is an exclusive neighbor w of q: the triangle cap cannot be adjacent to v, since p's neighborhood is a matching and the cap is mated to q. Symmetrically w determines v. This is a physical matching across the edge, not an assumption that the two internal mate matchings coincide. Index the p and q wings by the same 12 labels using this bijection.

In a given through-axis, a label belongs to both three-tip sets exactly when the axis contains the square p-v-w-q. A peripheral axis has a single private label on each shore, and the two are distinct. Neither private label is a full label of any of the through-axes: if a second axis used the very same tip on that shore, it would have to share the square by the same-shore theorem from the upstream proof. Thus if exactly 11 labels are full and y=1, the only remaining label would be private on both sides for that one axis, a contradiction. In particular all t=14,y=1 profiles are impossible; the verifier checks this is the whole domain rather than just a cheap instance.

## Checking the remaining small deficits

On the s full labels let H consist of the y peripheral two-label blocks and G consist of the pairs used by no block. They are simple disjoint graphs. Write j_i for the occupancy of label i. Each incident central block gives two neighbors in the used-pair graph, each peripheral one. Consequently

    deg_G(i) = s−1−2j_i+deg_H(i).

G contains a matching of size at least s−6, obtained by restricting the six physical mates on the twelve tips. The triangles of the central blocks exactly decompose the complement of G ∪ H. As in the upstream theorem all signed products are 4 on meeting blocks and 0,1,2 on disjoint ones. The proof only needs these necessary conditions; no design is assumed realizable.

The table gives (t,y,s), the list of all occupancies different from four, and the numbers of marked missing graphs and triangle decompositions before the finite scalar-product test. The twelve explicit rows also remove all t=12,y=3 and all t=13,y=2 configurations; these include some deficits equal to nine.

|t|y|s|non-four occupancies|graphs|decompositions|
|--:|--:|--:|:---|--:|--:|
|12|2|9|3,3|1|18|
|12|3|9|2,3|7|30|
|12|3|9|3,3,3|82|368|
|13|0|10|3|1|144|
|13|1|10|2|1|36|
|13|1|10|3,3|11|292|
|13|2|10|1|2|18|
|13|2|10|2,3|103|674|
|13|2|10|3,3,3|538|3106|
|14|0|11|2|6|204|
|14|0|11|3,3|44|1184|
|15|0|12|2,3|2378|14604|

**Coverage of graph generation.** Mark all exceptional labels (j_i≠4) and both endpoints of every H edge. There are at most twice y additional marked labels. Try all H on the marked set up to permutations among equally loaded exceptions and among newly marked regular labels. The remaining unmarked vertices have G-degree s−9. Their induced graph B has maximum degree at most s−9≤3 and minimum degree at least s−9 minus the marked count. The independent C++ generator grows all simple bounded-degree graphs by adding a new vertex with every eligible neighbor subset, then deduplicates by a canonical code. For that code it refines ordered cells by counts into the current cells, then tries all individualizations in the first smallest nonsingleton cell. Exact twins have identical remaining branches by the transposition, so only they may be merged in this step. Degree lower bounds apply only at the requested order, not at intermediate orders.

For every B, assign to each of its vertices exactly its degree deficit in distinct marked neighbors. Attachment choices for exact twins can be sorted. For each resulting prescribed marked degree sequence, choose all neighbors of one positive-degree marked vertex in turn, avoiding H and exhausted endpoints. Once G has the required matching, canonicalize the whole two-colored graph (G,H) before decomposing unused pairs into triangles; the occupancies are recoverable from the two graph degrees. No heat-map ordering, random sampling, cap on the search, or physical existence assumption is used. The strict four-anchor finite test is the unchanged upstream gram.cpp. Cases with duplicate abstract representations do not invalidate coverage.

**Three reductions.** A singleton label may be forgotten without changing the intersection graph on the remaining blocks. The mate bound on the retained labels still holds since they occupy actual slots among 12 tips.
* At (13,0,11) with exceptional degrees 1,2, forget the singleton. Its old triple becomes a pair. This is the explicit abstract (13,1,10; 2) case, already impossible by the one-shore finite test, not by the physical two-shore argument.
* At (14,0,12) with degrees 1,1, if their blocks differ, forgetting both gives the abstract upstream all-four (14,2,10) design. If they belong to one block, drop that entire axis and its two private labels. The other thirteen triples are the tested (13,0,10; 3) case.
* At (15,0,12) with degree 1, forgetting it gives the abstract all-four (15,1,11) case of the upstream finite proof.

Finally the checker rebuilds every original scalar row without taking the minimum at fixed (t,y). All unlisted cases with δ<9 are either (1,1) or covered by the physical and abstract reductions above. It checks both the numerical inequality on every surviving row and the upper bounds on y. Summing over active edges uses Σδ=240D−8b₄, Σt=32D, Σy=16D; summing around x uses Σδ=30mₓ−4Pₓ, Σt=4mₓ, Σy=2mₓ. Empty stations add nothing.

**Replay:** Python 3.10+ standard library and a C++17 compiler. Run `python3 -IBu verify.py` beside the upstream public directory, or supply `--prior PATH` to its complete checkout. An optional `--case i` checks one of the twelve finite rows; only the full default run checks the complete theorem.


**Last peripheral at thirteen.** The auxiliary check `python3 -IB last13.py` (or pass the same upstream directory as a positional argument) strengthens the general y bound printed by the scalar test using no further geometric search. Of the nine original rows at t=13,y=1, seven have s=11, impossible by the two-wing private label argument. The other two have s=10 and exceptional degrees (2) or (3,3): precisely diagrams 5 and 6 above. Thus all axes through an edge used by thirteen or more are central.
