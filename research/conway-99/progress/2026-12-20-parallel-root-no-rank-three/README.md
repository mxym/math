# No parallel-root triple with joint binary rank three

Research progress, 2026-12-20. Zhang, Yongxian. In the setting of three parallel six-grid roots in one rook grid, let q be the common binary rank of a group's fifteen twin-pair rows against the two other groups. The [binary projection proof](../2026-12-20-parallel-root-binary-pair-sieve/README.md) gives q≤4. The previous [rank-two edge proof](../2026-12-20-parallel-root-no-rank-two-edge.md) and the lower-rank edge exclusions show every individual intergroup coupling has rank at least three. We prove q≠3. This leaves q=4 with at least one degenerate group, and does not decide the whole graph.

## A census of every effective rank-three edge

For a single edge of binary rank three, take three-dimensional binary coordinates on each side. Each of the five prisms has a three-hue row word of the form (x,y,x+y); the sum in each hue over the five prisms is zero. A full-rank pattern is therefore a rank-three map from an eight-dimensional binary space: choose the first two hues in four prisms and recover the fifth prism by summation. A change of three-coordinate basis preserves the row span of this map. Generate the 97,155 reduced row echelon bases of three-dimensional subspaces in that eight-space. The permutations of the five prisms act by explicitly permuting the reconstructed five words and dropping the fifth one again. Quotient by all 120 permutations with the three physical hue labels fixed. There are 1,126 group types. This covers effective rank-three links even when the combined q exceeds three.

For each directed pair of types enumerate all 168 invertible three-bit binary bilinear forms, encoded by the three images f(1), f(2), f(4) as binary integers 0..7. The physical parity for hue labels x,y is the dot product of f(x) with y. Necessary same-hue parity weights at most two on both sides leave 869,868 directed inputs. The nonzero parity cells of the five-by-five prism array determine their integer 3×3 counts uniquely, as in the earlier exact rank-two proof. Subtract them from the two/four aggregate hue quotas; 97,324 inputs have no negative or odd deficit. The inexpensive Frobenius bound in the [rank-one-edge note](../2026-12-20-parallel-root-no-rank-one-edge.md) makes no additional exclusion at this stage. Zero cells each require twice a color permutation. Exact finite fill with all six choices, testing the quotas in both directions, admits 21,995 inputs.

For every completion N, use the [exact two-group spectral inequalities](../2026-12-20-parallel-root-no-rank-two/README.md). Besides prism constants, remove the two global centered hue modes, on which N/2 has singular value one. On the remaining eight dimensions per side use basis columns
    e_(a,c)−e_(a,2)−e_(4,c)+e_(4,2),  0≤a<4, 0≤c<2.
If G is the Gram of these columns and L the Gram of their images under N^T, test positive definiteness of 36G−L and the inertia of L−4G. At most k_left+k_right positive eigenvalues and min(k_left,k_right) negative eigenvalues are allowed, with the exact upper bounds k from the possible within-prism hue differences minus their aggregate span. The code uses fraction-free integer elimination and integer symmetric congruences, with no floating tolerance. Six directed input types pass:

| Source = target row-space code | Images of 1, 2, 4 | Number of complete unsigned hue matrices |
|---:|:---:|---:|
| 72244 | 3, 5, 2 | 1 |
| 598580 | 6, 7, 3 | 1 |
| 602732 | 1, 2, 4 | 1 |
| 596708 | 2, 3, 4 | 1 |
| 617156 | 2, 3, 4 | 1 |
| 596540 | 2, 5, 6 | 1 |

The code is the concatenation of the three canonical 8-bit row words, most significant word first. Every map in the table is symmetric. The last column is checked by a separate traversal of every quota completion for that input, not just counting the first one that passes.

## Three rank-three groups simultaneously

If q=3, each pair uses the full local stripe coordinates already chosen at its two groups, rather than partially independent effective coordinates. Every pair in the table connects a type only to itself, and uses the unique matching hue matrix for that type. Thus the three groups use the same type, and their real even compression on the 24 basis columns above has the same N in all three off-diagonal blocks, with zero group diagonals. This conclusion follows from enumerating all maps in fixed normalized coordinates, not from assuming a graph automorphism.

The full graph adjacency has Rayleigh quotient at most 3 on this constant-orthogonal subspace. If Q denotes the 24×24 symmetric projected even crossing in doubled units, and G_3 the diagonal sum of the three basis Grams, the necessary matrix 6G_3−Q must be positive semidefinite. For each of the six remaining types the exact integer inertia has two negative directions, contradiction. Hence q=3 is impossible. Since earlier arguments also rule out q≤2 and the all-nondegenerate case, any remaining three-parallel-root configuration has q=4 and at least one group with a zero or repeated stripe row. In q=4 a pair's effective rank-three coordinates need not agree with the effective coordinates of the other incident pair; the simultaneous step is not asserted there.

**Reproduction.** Run `node rank-three-replay.js` in this directory with a Node runtime supporting BigInt and Array.at. The script enumerates the full finite domain from its definitions and checks every count above. Only bounded-size integer counts and indices use ordinary Number; all determinant, definiteness and inertia arithmetic uses BigInt. There are no solver tolerances, randomization, externally supplied candidate data, or fixed search cutoffs.
