# No four genuine equitable 333 marks share 17 vertices on the selected rank-42 face

Zhang, Yongxian

Under the same rank-42 determinant-49 selected three-type and distance hypotheses as the [four-core profile theorem](https://github.com/mxym/math/commit/04cba9bbea9bf0bd7b42a438651202c17a668a85), **every 17-set belongs to at most three distinct actual 333 marks**. This closes the one remaining four-mark profile. It does not rule out triples, the selected face, rank 42, or the graph.

## The only possible four-mark profile, and why it has tiny actual matchings

Suppose four distinct 33-sets T₀,…,T₃ contain K of size 17. We take their established unique profile: K contains one edge; the mark pairs 01 and 23 meet in 19, and the four cross pairs in 20. Outside K, no site is in three marks. Each outside mark contains 16 independent vertices, all with two K-neighbours. The four single-label cells have size eight each; the six double-label cells D_ab have sizes 2 for ab=01,23 and 3 otherwise. The remaining 34 *empty* sites have heights h(x)=|N(x)∩K| equal to three (3 sites), four (24) or five (7). Write H for the three height-three empty sites and J for the seven height-five empty sites. Let E be the two endpoints of the only edge of K.

A double site x of label ab cannot be adjacent to any other occupied exterior site sharing a label, since outside K that would be an edge inside one of the independent sixteen-sets. Its only possible double neighbours are of the complementary label cd. Write u(x) for their number and U=Σu(x) over the sixteen double sites; it is twice the number of actual double-double edges. Each of the two missing labels c,d has four neighbours outside K, so x has 4−u(x) single neighbours of each of the two labels and 4+u(x) empty neighbours. Let γ(x)=|N(x)∩E|. From A²1_K(x)=34−2=32,
```
|N(x)∩H|−|N(x)∩J| = 2u(x)+γ(x).
```
Indeed the K neighbours contribute γ to the sum of their heights, the occupied outside neighbours contribute 2(8−u), and the empty neighbours contribute 4(4+u)−|N(x)∩H|+|N(x)∩J|. Thus u≤1. If two such sites x,y are adjacent each sees at least two of H. Neither can see all three: they would then have at least two common neighbours, impossible for an edge of a (99,14,1,2) graph. Both see exactly two, missing **different** sites of H; γ=0 and neither sees J.

The total common-neighbour tickets of pairs of H is six minus its induced edge count e_H. Every endpoint of such a complementary edge uses one, so U≤6−e_H. Two exact certificates on the 1,847 genuine base columns exclude U=0,2; these two do not presume any bound on how many H-neighbours an arbitrary vertex has. Thus U=4 or 6. No vertex can see all three H: an edge endpoint cannot, and an extra such vertex would spend three more tickets beyond the four already consumed. When U=6, e_H=0 and only its six endpoints may see two H vertices. When U=4, e_H≤2; the third integer row in pre.jsonl excludes e_H=2, after the preceding local restrictions. This leaves (U/2,e_H)=(3,0),(2,1),(2,0).

## All possible labelled seven- or nine-vertex induced subgraphs

Name the three actual vertices of H and the two endpoints of each complementary edge. Each endpoint has a two-mark label and a single omitted H vertex. The two labels of a bond are complements, and the two omitted H vertices must differ. Among H number the vertices 0,1,2, taking 01 as the edge when e_H=1. The graph induced on the named set S is **completely determined**: there is the H graph, the matching of bonds (each endpoint has u=1), and exactly the two recorded adjacencies to H for each endpoint. The number of endpoints of a mark label cannot exceed its entire cell size. The number omitting H vertex j cannot exceed the common-neighbour budget 2−[edge] of the other two vertices; no restriction is asserted in the other direction.

Enumerate multisets of the bonds, subject to these necessities. Sort the two ends of each bond, the bonds, and take the least encoding under the permutations preserving the two mark pairs as a partition and the allowed permutations of H. This is only relabeling known objects, not a graph-automorphism assumption. It gives respectively **9, 13, 12** possible encodings in the three cases. Seven encodings already overspend the common neighbours of two named sites in the induced graph itself.

## The other 27 encodings contradict the whole-graph station equations

Use the same seventeen physical cells as the preceding theorem: E, the other 15 core sites, the five empty-height cells indexed 2…6 (two are empty), the four single-label and six double-label cells. An eligible base column (w,h) names the cell of a vertex and its full neighbour histogram; its exact construction, including the vertex-by-vertex A²1_K equation, is regenerated in verify.py. Impose the proven H-neighbour and bond restrictions above.

For each such column distinguish whether it is at a particular named vertex a, or outside S. Its adjacency to S is a 0/1 vector y. If named, y is its induced-graph row, and its cell and neighbour counts must accommodate all named incidences, including the entire H and all its bond adjacencies. All H and all vertices with positive u must be named, exactly one actual vertex per label. For an outside station enumerate every binary vector y:
* For each named a the common neighbours **within S** of the station and a are at most 2−y_a. If two named sites have spent all their common-neighbour tickets inside S, the outside station cannot meet both.
* The selected named neighbours in each physical cell fit under its recorded histogram. In H the count is exact. An unnamed double site has no double neighbours, hence cannot meet a named bond endpoint.

These are necessary filters on the full physical columns, not search samples. Let X be the nonnegative populations, and denote by [mode=a] the named-column indicator. Besides the original population, reciprocity, A², U, and e_H rows, the following equalities apply with the indicated sums over all columns. For each named a and physical cell j of size n_j, and for distinct named a,b, they are
```
Σ [mode=a] X                                   = 1,
Σ ([w=j] y_a − [mode=a] h_j) X                = 0,
Σ (h_j+[w=j]) y_a X                           = 12[cell(a)=j]+2n_j,
Σ y_a y_b X                                    = 2−[a~b].
```
These count a real station, edges to it, and A² between it and whole cells or other individual vertices. All integer combinations in the three board files yield **nonnegative** coefficients on every admissible physical column and a **negative** prescribed total. Thus none of the 34 possible induced graphs extends to the true four-mark configuration.

Replay from this directory: `python3 -I -B verify.py`. The standard-library checker regenerates the initial 1,847-column mother set, all bond encodings up to the stated relabelings, the seven immediate failures and all named binary adjacency masks. Exact integer arithmetic checks each certificate against all its regenerated columns. A numerical solver is not required, and a status code from one is not used as a proof.
