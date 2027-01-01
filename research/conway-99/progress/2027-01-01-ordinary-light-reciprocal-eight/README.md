# Eight light partners overall, four at a prescribed site

Zhang, Yongxian

In a rank-38 SRG(99,14,1,2), on any palette, let f be an ordinary 016 axis. **At most eight** other ordinary axes share an alternating square with f at absolute inner product two. **At most four** of those shared squares, counted with their partners, can pass through any one specified support site of f. Both opposition-edge types and repeated use of a square are included. Consequently

    2(Be+Bn) ≤ 8D,        b4(x) ≥ P_x − 2m_x.

Here D counts ordinary axes, Be, Bn are the two light-pair stocks, m_x counts axes through x, P_x counts all pairs whose common alternating square contains x, and b4(x) counts the heavy ones among them. We do not count ordinary pairs which have product two but no common square. The [square classification](../2026-12-31-ordinary-square-palette/README.md) gives precisely the heavy and light alternatives for a pair counted by P_x.

## Starting domain

The checker is self-contained. It generates all 1,820 labelled ordinary hosts, their 163 physical orbits, 80 named light signatures, and all labelled induced 26-site boards just as in [the earlier signed-exterior proof](../2027-01-01-ordinary-light-signed-exteriors/README.md). In such a host all 83 outside sites are distinguished and their exact neighborhoods on the sixteen f-sites are fixed. Each partner g has three positive and three negative sites already named in f, with five additional sites of each sign. Two sites in the same signed intersection cell force their common neighbors, as in that proof. The one-sided board front leaves 839 sets of nine signatures or 2,450 sets of five signatures whose squares have a common prescribed site. In the latter census the common site ranges over all sixteen f-sites; duplicates within a host need only be tested once.

## Reverse test for one partner

Choose the ten g-exclusive sites among the very same 83 physical positions, with signs and exact core neighborhood masks as in the one-sided front. For every potential internal adjacency matrix on those ten, retain not only the matrix but a map from the ordered six common sites followed by the ordered ten exclusive sites to the canonical 16-site ordinary graph. The matrix rows distinguish the ten names. All permutations of names within each (sign, six-neighborhood) class are generated. If two maps give this same labelled graph, their composition is a physical automorphism of the whole canonical graph: every adjacency among the sixteen is specified by the common core, the masks and the matrix. Therefore any one such map suffices when compared with **all 1,820 labelled reverse hosts** (not just representatives).

For g to be a line, the 83 sites outside g must have the exact multiset of 16-neighborhoods of some one reverse host. Two necessary tests on this same host are used:

1. The ten sites in f but outside g have ten specific full masks on g. These must occur with the required multiplicities.
2. On the ordered six common sites, the histogram of the 64 possible masks over **all 99 physical sites** must agree with the histogram from the given f-host. Both computations use sixteen internal sites plus 83 outside sites. Orientations and the order of the six names travel with the particular board.

The reverse host for distinct partners need not be the same; this test imposes no such assumption. Failing either test on every reverse host excludes the individual board, not the entire family unless no options survive its subsequent simultaneous search.

## One actual adjacency relation, not independent boards

Fix one of the complete signed-support choices for each selected candidate. Any two must satisfy the signed intersection cell, inner-product and square rules in the preceding proof. For each partner there is a finite table of its remaining 10-by-10 internal matrices. Initially require all edges from the f-host, all crossing edges of compelled shared squares, and all adjacencies present in every available matrix for the individual partner. Forbid same-shore edges, f-incidences absent in the host, and all adjacencies absent from every matrix of an individual partner. No optional edge is asserted without justification.

Maintain symmetric lower (required) and upper (possible) neighbor sets for each of the 99 names. Repeatedly apply only these necessary implications:

* Remove matrices of a chosen partner that contradict any fixed edge or nonedge. Intersect the surviving matrices' required edges, and take their union for possible edges.
* Every vertex has degree 14. Its number of neighbors in the known neighborhood of a fixed f-site j is exactly 2 minus its adjacency to j (for a vertex outside f).
* A site on a chosen ordinary axis has exactly four neighbors of opposite sign and none on its own shore. Outside the axis its positive and negative neighbor counts are equal and in 0,1,2. Intersect their allowed intervals.
* For distinct i,j there are exactly two common neighbors when nonadjacent, one when adjacent. Lower and upper neighbor sets give lower and upper counts of possible common neighbors. Two required common neighbors force a nonedge; just one possible common neighbor forces an edge. At a saturated upper count, an additional site known adjacent to one endpoint cannot be adjacent to the other. When all possible common neighbors are required, impose both of their incidences.

For a prescribed cardinality interval, if the lower known set already fills the upper bound, drop the remaining optional elements; if even the possible set only just attains the required lower bound, force them. Empty intervals or empty board tables reject. No conclusion depends on finding a completion of these constraints.

## Finite enumeration

Choose the next signed support from a smallest remaining domain; eliminate incompatible support choices for other signatures. At each node permuting external sites with the same f-mask and **identical signs on every already chosen support** preserves the entire partial problem. Within each such class, two choices for the next single support are equivalent precisely when their counts of positives and negatives agree. Apply that orbit reduction only within the same next signature, host and prefix. Because we have *not fixed any particular internal matrix* for a previous partner, permuting equivalent sites preserves its full table of allowed matrices. Previously forced signs from the signature front were imposed by membership in complete f-mask classes, so no added name is lost. In particular the reduction does not move a named f-site or swap different partners. The code records class counts via two masks of initial segments; those masks are keys, not literal choices of overlapping signs.

Every surviving orientation and signed support is either considered or represented by a proven relabelling. The finite assignment ceiling aborts rather than returning a negative if reached. Run `python3 -IBu verify.py` (Python standard library and a C++17 compiler). The program rebuilds both domains and compares the literal one-sided table with the matrices carrying the reverse labels. The terminal search requires no graph solver. A residual tuple would be reported, not taken for a graph.
