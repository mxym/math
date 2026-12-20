# No ten-cycle-equivariant square shell at rank 38

Zhang, Yongxian · 2026-12-20

This is a local subgroup test at Seidel rank 38. It is not an assumption about an automorphism of the 99-graph, a four-group rotation, or an exclusion of arbitrary square shells. Use the square-shell construction and repair H* from the preceding universal four-cycle note. The hypothesis is just that **one permutation of the 40-site repaired weighted graph H* preserves each of the four specified ten-site groups and acts as a ten-cycle on every one of them.** Its tenth power fixes all 40 points. The action need not lift to the eight marked corner/hat vertices or the full graph. The transport along the four different adjacent-group matchings can have arbitrary holonomy.

In an actual shell H* has at most 2d≤4 double edges: within a repairing K₂,₂ only the two opposite-group edges could overlap edges already present or another repair, since the adjacent-group result has row/column sums one. Even without this sharper count there are at most 4d≤8 repeated units total. Every off-diagonal repeated edge between distinct groups would have all ten translates repeated, hence none exist in the cyclic tables. No repair introduces same-group edges. Identify each group with Z/10 along the stated ten-cycle. The unique same-group perfect matching must be shift five. Each adjacent-group matching is a shift; translating the four origins independently sets the first three to zero and the last to arbitrary t. The two ordered opposite pairs 0→2 and 1→3 are each the union of two distinct shifts {a,b},{c,d}, respectively. This enumerates 10×45²=20,250 labelled normalized tables; no claim of nonisomorphism is made.

To undo each missing hat pair, find every K₂,₂ with the two specified pairs of sides in its correct groups, cut its four edges, and restore the two hat-neighbour pairs. For hat 0 opposite 2 the sides are (X2,X3) vs (X0,X1); for hat 1 opposite 3 they are (X0,X3) vs (X1,X2). The direct program uses pairwise row-mask intersections to enumerate them. For exactly one designated missing pair its vertex in X0 may be chosen 0 by simultaneous translation. When both pairs are missing the other X0 position remains free. Distinct repairs may use the same local vertices, but cannot cut the same edge of the simple H* twice. All hats and corners are explicit. Rotating labels normalizes which opposite pair is present when k=1; this is relabeling, not a graph automorphism.

For every resulting simple 48-vertex marked graph first require that the common-neighbour count of each distinct pair be at most 2 minus adjacency; then perform direct elimination on 3I−A+4J over F7. No kernel lower-bound prefilter, discriminant shortcut, floating-point arithmetic, real eigenvalues, or relation to an old global involution result is used. Counts:

|k|H* tables with some repair chart|charts|simple charts|tables with a physical chart|physical charts|rank 40|rank 42|rank 43|rank 44|
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|0|2930|32400|29241|888|9152|0|136|1928|7088|
|1|7650|8100|8100|1968|2112|16|144|696|1256|

Thus every such rank-38 shell with k≤1 fails. This combines with the unconditional at-least-815 count only to require noncyclic repairs at those occurrences; the k=2 check is given separately below. This does not exclude the full graph.

Independent of the Fourier-first search, reproduce with `python3 2026-12-20-rank38-four-cycle-cyclic-direct.py 0` and then repeat with argument 1. NumPy is used for bounded-integer direct Gaussian elimination (all residues reduced modulo seven at each operation). The final list of ranks ≤38 is empty in both runs.

## The two-link case (k=2)

The repair is empty. Take all 20,250 tables in the same parameterization with *both* opposite hat edges, testing the physical pair bounds before any finite-field sieve. Exactly 4,800 pass. Of these the direct ranks 38/40/42/43/44 occur 32/66/592/816/3294 times; no smaller rank occurs. For a rank-38 principal submatrix in a graph with global rank 38, its nondegenerate quotient realizes the full ambient space, whose determinant is a square modulo 7. The 32 rank-equality tables have nonsquare determinants 5 (24 tables) and 3 (8 tables) on the bases selected by the checker. Hence k=2 also admits no such local cyclic repaired table at rank 38. Reproduce using `python3 2026-12-20-rank38-four-cycle-cyclic-full-grid.py` (NumPy, exact residues). The lower bound of 815 is still a bound specifically on k≤1 occurrences, not on k=2. The k=2 extension uses the established square-discriminant fact for the rank-38 ambient space, not rank alone.
