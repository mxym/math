# The parallel triple cannot have joint binary hue rank two

Research progress, 2026-12-20. Zhang, Yongxian.

The result is conditional on three parallel six-grid triangles sharing a complete 3×3 grid H. For each exterior group of five prisms take the 15 stripe parities (one per physical two-vertex color pair) against the two other groups. The common binary rank of those 15-row matrices is q, and the full symmetric three-group binary stripe Gram has rank 2q. The [two-group rank-one obstruction](../2026-12-20-parallel-root-no-rank-one-edge.md) shows that every intergroup coupling has binary rank at least 2. We now prove q≠2. This is a branch reduction, not a proof of nonexistence for the 99-graph.

## Enumerating the effective binary data

If q=2 a group's 15 stripes can be represented as vectors of F₂². They span F₂². The three stripes per prism sum to zero; the five stripes of each fixed physical hue sum to zero. Encode each binary vector as the integer 0..3, so every prism word is exactly (x,y,x XOR y), giving 16 possibilities (with its three physical hue labels fixed). Enumerate the multisets of five words, check that the first two coordinate-wise XORs vanish (hence the third vanishes too), and that at least two distinct nonzero vectors occur. Quotient only by GL(2,2) acting on all five words together, by taking the lexicographically least sorted word list over its six elements. This gives 182 groups, keeping ALL alignments of the three physical grid-column colors.

An intergroup matrix between two such coordinate groups is encoded by a 4-bit parameter m with two two-bit rows f(1),f(2), and physical parity (x,y) ↦ popcount(f(x) AND y) mod 2. Since every intergroup coupling has rank at least two, retain all six invertible maps. For each of the 25 prism pairs we now know its 3×3 parity table. A nonzero table with margins even has four or six ones: if four, the only lift to a nonnegative integer table with all margins 2 adds a double entry where the zero row and zero column meet; if six, its lift is unique and unchanged. A zero parity table is twice one of the six color permutation matrices. Enumerate these last block choices without replacement restrictions between different physical matchings, requiring that upon addition all five blocks at every fixed prism give the color aggregate (2 if equal, 4 otherwise). The replay subtracts fixed tables, divides by two, and fills unknown cells by selecting the still-allowed six permutations in any order, enumerating every completion when required. Only 695 directed (source class, target class, oriented map) triples admit any filling. Swapping source and target is counted separately when they or their map transpose differ. The global q=2 model has a common two-vector basis for both incident maps at each group, not independently chosen for those two incidents.

## Purely integer spectral tests per group pair

Let N be the resulting 15×15 integer table block matrix. V=N/2 is the compression of that pair's matching adjacency to unit-normalized even two-site pair sums. It acts by J5 on prism constants and by V₀ on the ten-dimensional per-group prism contrast spaces. Let k_i be the upper bound on the directional leakage into the even space of i, obtained by summing the dimensions of the actual possible color differences separately in each receiving prism and subtracting the dimension of their combined linear span, as in [the exact leakage bound](../2026-12-20-parallel-root-no-rank-one-edge.md). No physical orientation choices enter these bounds.

For clarity all three conditions used on each integer completion are:
1. The largest singular value of V₀ is strictly less than 3.
2. At most k_i+k_j of its singular values exceed 1.
3. At most min(k_i,k_j) of its singular values are below 1.

The first two were proved using the far adjacency F and the positive semidefinite polynomial (F−I)(F−3I). For (3), F²−I is also positive semidefinite from the complete eigenvalue list. Its compression to one group's ten contrasts equals V₀V₀ᵀ−I plus the positive product of the leakage to odd coordinates in the other group; this correction has rank at most the corresponding directional leakage bound. On the opposite side use V₀ᵀV₀−I and the other bound. Thus each bound applies to the same count. An earlier necessary squared Frobenius bound 50−M1−3M2/2≤10+8(k_i+k_j) can reject branches first; its strict form is valid if k_i+k_j>0 because all ten singular values are strictly below 3. Here M1,M2 count local cells of parity rank one,two.

Use the integral 15×10 basis U=I5 tensor [(1,0),(0,1),(−1,−1)] of the prism contrasts. Test (1) by positive definiteness of 36UᵀU−(NᵀU)ᵀ(NᵀU). For (2),(3) use the exact integer inertia of (NᵀU)ᵀ(NᵀU)−4UᵀU. These are congruences of the corresponding real operators on this subspace in a nonorthogonal basis. The positive-definite test uses fraction-free elimination; the inertia test uses symmetric congruences, replacing a basis vector by the sum of two when a nonzero symmetric remainder has zero diagonal, and removes positive integer common factors. Zero eigenvalues are kept as zero, not perturbed. The nonzero directional rank bound is only an upper bound, deliberately relaxing these tests.

Among the 695 possible directed pair inputs, exactly five survive some complete integer filling: (0,51,6), (0,51,13), (51,0,6), (51,0,11), (51,51,6). Group names 0,51 are lexicographic zero-based indices of the canonical types:
* type 0: (000),(000),(000),(123),(123);
* type 51: (000),(123),(123),(231),(231).
The last digit in a pair triple is its oriented binary map m (decimal). This classification of rank-two edges applies even if q is greater than two: for a single rank-two edge take the two-dimensional effective row and column coordinate spaces for that edge alone. However, if q>2, the effective coordinates for the two incident edges of a group need not agree, and the following joint argument is NOT transferable without extra work.

## Closing the last same-basis triples

Enumerate all triples of surviving couplings with common coordinate groups. For couplings M_AB,M_AC,M_BC require that the symmetric 6×6 binary Gram with those off-diagonal blocks and zero diagonal blocks has rank 4=2q. A group has full binary stripe span by construction, so using the effective Gram gives the same rank as the original 45×45 matrix. Seven labeled triples survive. Up to permuting the three groups (transpose every reversed link) these have just three spellings, retaining the two orientations on type 0:
* (0,51,51) with (6,6,6);
* (0,51,51) with (13,13,6);
* (51,51,51) with (6,6,6).
For each of the first two the three edges have respectively 12,12,1 physical unsigned completions passing both moment tests; the third has 1,1,1. Thus 289 combinations require the final check. No assumption of a graph automorphism enters this relabeling.

Assemble the 45×45 symmetric matrix Q with diagonal group blocks zero and off-diagonal blocks equal to their complete integer N (transposing reverse couplings). On the eight-dimensional space in each group consisting of color contrasts at each prism and prism contrasts at each color, the local even prism adjacency J3 vanishes. The resulting 24-dimensional space of pair sums is perpendicular to the constant vector of the 99-graph. On this space Q represents twice the cross term of the full adjacency in unit pair-sum coordinates. Although it need not be invariant, its Rayleigh quotient for the full graph is at most 3. Hence Hᵀ(6I−Q)H must be positive semidefinite for any columns H in this space. Use the first 17 columns of H₃=I3 tensor ([I4;−1 −1 −1 −1] tensor [I2;−1 −1]) in natural prism-major, hue-minor coordinate order, setting the sites of the grid itself to zero. For every one of the 289 possible fillings, the determinant is strictly negative.

Exact counts by representative and determinant:
* First: −1,237,761,971,896,320,000 occurs 48 times; −666,487,215,636,480,000 occurs 96 times.
* Second: −1,237,761,971,896,320,000 occurs 48 times; −856,912,134,389,760,000 occurs 48 times; −476,062,296,883,200,000 occurs 48 times.
* Third: −10,282,945,612,677,120,000 occurs once.

Thus q=2 is impossible. Run `python3 rank-two-replay.py` with Python 3 and NumPy to replay the complete proof. NumPy is used only for bounded exact integer additions, small products and finite indexing. The proof's determinants and inertia operations use native arbitrary-size Python integers, not floating eigenvalues. (The determinant for the third representative exceeds signed 64-bit range.) The real graph conditions used here do not exclude q=3 or q=4 with a degenerate group.

