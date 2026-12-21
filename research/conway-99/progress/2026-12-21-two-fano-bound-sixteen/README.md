# The two-Fano bound is sixteen even with two zero components

Zhang, Yongxian

The [short-path theorem](../2026-12-21-222-short-paths-two-fano.md) gives B≤16 unless the graph between the two private-zero sets has exactly two components and B=17. We exclude this last possibility, with an elementary finite census of bipartite graphs on twenty vertices.

If d=2 then the private-zero graph consists of a 5+5-site component S and a 10+10-site component T, both connected and cubic bipartite. S is K5,5 minus C10. Under B=17 the zero-site Gram of rank29, two Fanos, and thirteen residual cocliques span all 44 dimensions over Q. The Gram of the Fanos is 2I, and the residual Gram is a disjoint sum of A1,A2,A3 Cartans and therefore has determinant involving only 2,3. Write τ(G) for the number of spanning trees. The squareclass of the physical zero-site Gram 3I−A+J/9 is τ(S)τ(T). Indeed, split each component into its coefficient-sum-zero space and the constant direction. For a connected component with m vertices, the basis e_i−e_m gives determinant m²τ on its sum-zero space: a principal reduced Laplacian has determinant τ, the rational change from the quotient-by-constants basis to these differences has determinant m. The J/9 term supplies the single additional orthogonal direction with square norm (total coefficient sum divided by three)². The matrix–tree theorem gives τ(S)=1815=3·5·11² (or divide the nine-dimensional difference-space determinant 181500 by 100). Because the ambient determinant is square (49), v5(τ(T)) must be odd and v7(τ(T)) even. The previous mod-seven rank bound independently forces the 19-dimensional reduced Laplacian of T to have nullity at least two modulo seven.

Here is the complete census used. Decompose any cubic bipartite graph into three disjoint perfect matchings (Hall's theorem applied successively). Relabel the sides to make the first matching the identity and the second a standard derangement P with sorted cycle lengths, leaving the twelve partitions of ten into parts ≥2. For the third matching Q take all permutations with Q(i) distinct from i,P(i); one may skip simultaneous conjugates by a permutation commuting with P. Set M equal to the 0–1 biadjacency matrix of the three matchings. Reject duplicate rows or columns: those vertices would have three common neighbors, against μ=2. The graph Laplacian [3I,−M; −M^t,3I] has over F7 the same nullity as L=9I−MM^t. The critical-group requirement is rank(L mod7)≤7. Its spanning-tree count is 3·det of a 9-by-9 principal minor of L: the eigenvalues determined by the singular values σ_i of M are 3±σ_i and those of L are 9−σ_i². Use σ_1=3, the remaining factor 6 in the graph Laplacian and the 20- vs 10-vertex matrix–tree formulas. A zero determinant rejects disconnected graphs. There is no reliance on isomorphism-free generation; isomorphic cases across rows are harmless.

| cycle lengths | valid Q before conjugacy | canonical Q | after rejecting duplicate rows/cols | connected with rank≤7 |
|---|---:|---:|---:|---:|
| 10 | 439792 | 44128 | 34474 | 298 |
| 8,2 | 439872 | 27576 | 22548 | 212 |
| 7,3 | 439794 | 21002 | 16936 | 116 |
| 6,4 | 439792 | 18412 | 14400 | 108 |
| 6,2,2 | 439952 | 9280 | 7952 | 60 |
| 5,5 | 439794 | 8949 | 7010 | 44 |
| 5,3,2 | 439876 | 14706 | 12440 | 56 |
| 4,4,2 | 439872 | 6996 | 5742 | 48 |
| 4,3,3 | 439796 | 6214 | 5198 | 28 |
| 4,2,2,2 | 440032 | 2368 | 2136 | 0 |
| 3,3,2,2 | 439960 | 3172 | 2924 | 18 |
| 2,2,2,2,2 | 440192 | 156 | 156 | 0 |

The exact distinct positive tree counts in the last column are
2841216, 4103946, 4538184, 4546122, 4808076, 4826304, 5149116, 5204094, 5268480, 5334336.
Exactly one is divisible by five: 5268480=2^10·3·5·7^3, with odd seven-valuation. Hence none satisfies the necessary parity pair, and B=17 is impossible.

The GNU C++17 verifier takes the cycle lengths as arguments, e.g. compile with g++ -O2 -std=c++17 and run all twelve rows above. Determinants use exact fraction-free elimination with 128-bit intermediate products; since L is positive semidefinite, all leading principal pivots used before a zero pivot are positive and Hadamard bounds keep its principal minors ≤6^9. No timed cutoff or random search is involved. This upper bound concerns eligible 222s in a fixed extension with two Fanos only, not the total across the graph.

The full twelve-row enumeration was replayed separately. With all centralizer pruning disabled, the union of exact spanning-tree counts was unchanged.
