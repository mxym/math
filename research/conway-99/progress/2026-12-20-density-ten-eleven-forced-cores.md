# Edge density on ten and eleven vertices; two forced thirty-three-vertex equality prefixes

Zhang, Yongxian · 2026-12-20

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2), and s the indicator of an m-point set spanning e edges. Put t=(A−3I)s−1. Direct expansion of A²=12I−A+2J gives
    sum t=11m−99,   t·t=2m²−m+99−14e,   (A+4I)t=(2m−18)1.
No modular rank or automorphism is assumed.

For m=10, t·t≥|sum t|=11 gives e≤19. At 19 edges every internal degree is positive (removing a vertex of degree zero would leave a 9-set with 19 edges) and no degree equals two (the [previously proved 9-set exclusion](./2026-12-20-density-nine-seventeen-impossible.md) forbids 17 edges). A degree-one vertex leaves the nine-point rook grid; adjoining any external point to such a grid gives 19 edges. Otherwise every degree is at least three. In that case the entries of t are ≥−1, both on and off the set. Since sum t(t−1)=12, a positive entry at least two would leave negative mass ≤5, yet At at that vertex is ≤−6. Thus t has six negative ones and seventeen positive ones.

For m=11, t·t≥22 gives e≤22. At equality t·t=sum t=22, so t takes only values zero and one. Each internal degree is at least four and their sum is 44, hence each is four and t vanishes on the set S. The 22-point set I supporting t is an independent set, since At=4(1−t). Every vertex outside I sees four of I. An element of I sees two of S; each of the remaining 66 external sites sees just one of S (six such sites per member of S). The known 2-(22,4,2) design on I is not new and does not imply that every such design can arise from the graph. See [Lou and Murin](https://math.mit.edu/research/highschool/primes/materials/2014/Lou-Murin.pdf).

Write B=A[S,S]. For each unordered pair i,j in S, the number of I vertices that have exactly i and j as their S-neighbors is 2−B_ij−(B²)_ij. This already specifies all adjacencies of the 33-vertex core S∪I, up to permutations of repeated I types. There are exactly two possible unlabeled B. A self-contained generator ([companion file](./2026-12-20-density-eleven-cores.py)) works as follows. Fix a root; its four neighbors induce zero, one, or two matching edges. The other six vertices each see at most two of the four. Enumerate their six unordered contact subsets of the four, respecting the four remaining degree budgets and the already shared root in each common-neighbor budget, quotienting by the permutations of the four preserving the matching. Enumerate all 2^15 choices on the remaining six, retaining the required degrees and all local pair budgets. This gives 16 marked, partially normalized adjacency lists, collapsing under isomorphism to two graphs, of square row masks in vertex order starting with bit zero:
- Three triangles: 46,1185,1345,209,1320,531,1548,778,660,480,86.
- Four triangles: 86,269,643,226,609,408,1049,1068,1570,1300,960.
In the former all 22 I labels are distinct. In the latter exactly one label repeats twice.

Independent catalogue test: the House of Graphs connected quartic 11-vertex file https://houseofgraphs.org/data/quartics/11_4_3.g6.gz (Markus Meringer, genreg, described at https://houseofgraphs.org/meta-directory/quartic ) has compressed SHA256 05ee6bb0c2b40d63d5c44efc8e89ed1c0a381a170d81a3d052749c8edf6b14fd. Of 265 records, only one-based records 250 and 263 satisfy all internal pair caps, respectively the four- and three-triangle types above. A disconnected 4-regular 11-point graph must have component orders 5 and 6 (each component has at least 5 vertices), hence includes K5 and fails the adjacent-pair cap. The primary enumeration does not assume connectedness.

Scope: the two 33-vertex prefixes are necessary at equality, not 99-vertex examples and not exclusions. In either case each of 66 missing vertices must attach to one member of S and four members of I, with the full complementary 2-design and adjacency constraints still to be satisfied.

Replay with `python3 2026-12-20-density-eleven-cores.py` (standard library).
