# Sharp triangle tariffs for privately marked diamonds on ten vertices

Zhang, Yongxian

Let H be a simple graph on at most ten vertices and with at most 27 edges. A marked diamond consists of four vertices spanning five edges, its private pair being the missing edge. In a family of diamonds, require different private pairs and prohibit two diamonds from sharing three vertices. If H supports n diamonds, the number of triangles in the **whole graph**, selected or not, satisfies

    n ≥      10    11    12    13    14    15
    triangles ≤ 35    32    32    31    29    impossible

The five upper bounds are attained by ordinary abstract graphs, as witnessed in examples.tsv. This does not realize any putative strongly regular graph.

## Why the finite domain is complete

For each threshold choose only the indicated number of diamonds (at most 15). Pad to ten vertices and add edges other than those diamonds' private nonedges until there are 27 edges; this is possible since 45−15≥27. Every chosen block still has its five edges and one nonedge, and the triangle count cannot fall. Each diamond contains two full triangles, and none is shared. In particular 15 diamonds would imply at least 30 triangles, contradicting the bound for 14.

Every graph on 27 edges with at least 28 triangles contains a four-clique. For a short proof, give each vertex weight one and let E and T be the edge and triangle sums of products of the corresponding weights. For two nonadjacent vertices of positive weight both polynomials are affine functions of these two weights, with no mixed term. A vertex of zero weighted neighbor sum can be discarded. Otherwise move their two weights along the nonnegative segment preserving E and pick an endpoint not decreasing T. Iterate until positive weights span a clique. If the graph is four-clique-free the final clique has at most three vertices, and AM–GM on xy,yz,zx gives T²≤(E/3)³. Thus at E=27 the original triangle count was at most 27.

Designate any one four-clique. On the six remaining vertices enumerate all 2^15 graphs up to the full 6! relabellings; there are 156. Encode the four clique vertices' cross-neighborhoods as four sorted six-bit masks (equal masks are allowed). Their popcounts plus the six internal clique edges and the number of residual six-graph edges must total 27. This gives 12,220,960 marked boards before triangle filtering; graphs may occur more than once, but none are missed. Triangles are counted as four internal, the triangles of the six-graph, one internal six-graph edge for each pair inside a mask, and one for each common set bit of each pair of masks. For every board exceeding the proposed bound, generate all four-subsets with one missing edge and search for a compatible family: two sets are compatible if and only if their missing edges differ and their intersection has at most two vertices. The recursion tries every possible next candidate in increasing order, terminating a branch if too few distinct private pairs are still available. Equal 45-bit keys are equal complete adjacency matrices after explicit relabelling; unequal keys may still describe isomorphic boards. No solver, external orbit algorithm or unofficial graph catalogue is required by the verifier.

The four necessary searches are (n, minimum triangle count)=(10,36),(11,33),(13,32),(14,30); the 12 upper bound follows from the 11 one. The positive examples certify sharpness by direct labelled incidence checks. As an independent discovery check, the author's [nauty geng](https://users.cecs.anu.edu.au/~bdm/nauty/) version 2.8.9 enumerated all 596,191 unlabelled 10-vertex graphs with 27 edges; an independent recursion assigning at most one block to each nonedge found the same thresholds. That auxiliary catalogue is not needed for proof replay.

## Transfer back to real ordinary 016 stars

In a twelve-tip ordinary star, H is the true graph of s full edges. Each of its m selected 4-tip blocks is a marked diamond, with distinct private pair and no repeated triple; see the [ordinary full-edge theorem](../2027-01-01-ordinary-star-full-edge-23/README.md). Write c_i for full degree, a_i for block incidence and b_i for occurrences as a private endpoint. Delete two distinct tips x,y. Let k be the number of blocks containing both (zero for mate or gap, one for private xy). If xy is full, let j count occurrences of those k blocks having a private endpoint at x or y; it cannot be both ends. The result has

    E = s−c_x−c_y+[xy full] full edges,
    n = m−a_x−a_y+k surviving blocks,
    t ≥ 2m−(2a_x−b_x)−(2a_y−b_y)+[xy full](2k−j) full triangles.

Indeed each selected diamond contains two full triangles: a private endpoint occurs in one and a nonprivate tip in both. When xy is full the triangles counted at both ends contribute 2k−j; when nonfull no triangle is double-counted. If E≤27 the finite table applies to this t and n. The same test applies when fewer than ten tips remain, by padding.

In particular at (k_tips,m,s)=(12,22,35), two degree-four tips all of whose occurrences are private cannot be full neighbors: if they meet then they are each private and form the unique private pair. Deleting such tips leaves 27 full edges. If their numbers of occurrences are 5 and 5, at least 12 diamonds and 34 full triangles remain. With 5 and 6, at least 11 and 33 remain. Both cases are impossible. This alone does not exclude a six-private tip or the entire 22-line layer.

Run python3 -IBu verify.py. It uses the Python standard library and a C++17 compiler. Set --case 11 for the main mixed-anchor cutoff, or run without a case for the full table.
