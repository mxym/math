# Six product-four lines at a vertex leave at most four other lines

Zhang, Yongxian

In rank 38, if six actual Fano lines through a real vertex x have pairwise (oriented positive at x) product 4, there are **at most ten** Fano lines through x altogether. This restriction applies without imposing any further incidence, any sign-palette absence, or a shared second site. If the six all contain the same neighbor of x, the ceiling is nine. In particular the product-four graph at any vertex with eleven or twelve Fanos is K6-free. This is a conditional ceiling, not full exclusion of the twelve-Fano endpoint.

Let S_i be the four negative neighbors at x of line i. As in the [thirteen-line exclusion](https://github.com/mxym/math/commit/a5a88fd74b014a3246cc5473607a02341ce9ad35), true pair products are 2 raised to the power |S_i∩S_j|, with the intersection at most two. A pair of named neighbor seats may be used by at most three true lines: such two seats and x determine an actual square, and [any square has at most three Fano lines](../2026-12-20-norm14-universal-at-most-207/README.md).

The six chosen signatures pairwise meet in two. Encode each occupied neighbor column by a nonzero bitmask of six row indices; columns are taken with multiplicity. Name neither the columns nor the six rows. An exhaustive tiny recursion gives respectively 1, 1, 3, 4, 3, 3 shapes after adjoining the first through sixth rows. To extend a current multiset, for each identical mask choose how many of its occurrences acquire the new high bit; add fresh columns as needed to bring the new row to four. Require intersection two with each earlier row, at most fourteen occupied columns, and intersection at most three between each pair of columns. Canonicalization sorts the masks after row relabeling and takes the lexicographically first list. These operations neither remove any possible extension nor assume that an allowed shape is a graph. The three final multisets are shown below in decimal, with the low six bits as just specified.

The chosen six residues form a basis of the rank-38 discriminant space, since their mod-seven Gram is 4(J−I) and the space has dimension six. For any further Fano row, try all subsets Z of at most four occupied columns. If c_i is its intersection with old row i on these columns, require c_i≤2 and write m_i=2^{c_i}. Use no two old columns already at capacity three. The new residue is uniquely determined by its six actual products m. Write
$$B(m,n)=((\sum_i m_i)(\sum_i n_i)-5\sum_i m_i n_i)/20\quad\text{in }\mathbb F_7,$$
using the inverse of 4(J−I). Keep only isotropic columns B(m,m)=0. Two extra lines cannot have the same chosen Z: that would give the very same residue and hence mutual product zero modulo 7. For two distinct candidates remove their edge unless B(m,n) is one of 1,2,4 and, as actual slot counts,
$$|Z\cap Z'|\le\log_2 B(m,n)\le |Z\cap Z'|+\min(4-|Z|,4-|Z'|).$$
This relaxes the unused columns completely and does not identify any residues modulo sign. The actual extra lines must form a clique in this small compatibility graph.

| six-line mask multiset | retained choices Z | compatible pairs | largest clique |
|---|---:|---:|---:|
| 1,6,24,31,42,45,51,52 | 12 | 37 | 4 |
| 3,12,21,26,38,41,48,63 | 12 | 12 | 3 |
| 7,25,30,42,45,51,52 | 12 | 42 | 4 |

Thus at most four other lines may occur. The middle row is the unique type with a shared neighbor (column 63); here at most three others may occur. The small checker, including exhaustive clique recursion, uses only the Python standard library: `python -I verify.py`.