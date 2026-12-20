# Orthogonal cost-21 markings on a rank-38 edge: at most five paired far labels can repeat across the two wings

Zhang, Yongxian.

**Update:** A [complete replay of the t=5 layer](../2026-12-20-rank38-cost21-zero-t5/README.md) strengthens the same rank-at-most-38 conclusion to t≤4.

Let A be the adjacency of SRG(99,14,1,2), and suppose two orthogonal centered charge-one cost-21 reflection directions occur at one actual edge pq. Their two signed six-cycles are disjoint and have no crossing edge, by the preceding [eight-crossing exclusion](https://github.com/mxym/math/commit/3f9fb5c568f1eecee7c1a43963d548c80ac9562c) and the [four-crossing exclusion](../2026-12-20-rank38-cost21-four-crossings/README.md). Write X,Y for the 12 neighbors exclusive to each endpoint. Each vertex in X and Y has a label (i,j) naming its one neighbor in each six-cycle. A label appears at most once in a given wing: two wing sites of the same label would share their endpoint and both far sites. Let t be the number of labels appearing in both wings.

**Result.** If the Seidel matrix has rank **at most 38** over F7, then **t ≤ 5**. Without any rank restriction t ≤ 9 and t ≠ 8. Neither the zero-crossing configuration, the entire selected support, nor the whole rank is eliminated by this calculation.

## Complete incidence inputs

Signs split a wing into four triples bearing pairs of far signs. Each of its two 6-by-6 label incidences is simple and 2-regular on each shore. As there are no crossings, signed balance forces two total contacts per row or column in each quadrant in the sum of the two wings. This leaves 180 possible assignments of two triples in one 3-by-3 quadrant. Matching their whole-wing degree margins gives 5,162,616 labelled quadruples. Modulo the 576 permutations (reordering the three matched indices in each six-cycle, reversing each sign, exchanging the cycles and exchanging the wings), these are 9,931 quadruples. Generation, the entire orbit list, and inverse-weights check are included. The two wings' 2-regular incidences cannot overlap in exactly 11 edges: the two leftover one-edge graphs would have identical bipartite degree sequence and hence be equal.

1,032 of these 9,931 quadruples have t ≥ 6, of which 85 have t ≥ 9. For each, the true wing mate matching at X and Y and the matching X–Y are enumerated by four triple permutations per opposite-quadrant pair, as in the four-crossing proof. Each permitted combination is then canonically reduced only by the stabilizer of these actual far/wing labels; summing exact orbit sizes must return the original matching count. No graph automorphism is assumed. Counts, over the fixed representatives:

|t| label quadruples | physical arrangements before last stabilizer | canonical diagrams |
|--|--:|--:|--:|
|6|524|119,996|85,175|
|7|227|61,920|57,088|
|8|196|55,296|34,148|
|9|33|19,584|11,528|
|10|34|0|0|
|11|0|0|0|
|12|18|23,328|4,230|
|**total**|**1,032**|**280,124**|**192,169**|

## Local proofs

For each canonical diagram the old induced graph B has 39 sites. An actual extension must have both projections 27I−9B+J and 44I+11B−2J positive semidefinite. Every spectral rejection is certified by an integer vector whose quadratic form is verified strictly negative; replay does not need to trust an eigensolver. For each remaining diagram enumerate every contact word of any exterior vertex on the 39 sites (using the no-crossing geometry, both centered-field equations, and exact remaining neighbor/pair counts). No exterior vertex can repeat a footprint because each word has at least three old neighbors. The projected one-point test, requirement that a possible external neighbor meet all remaining local pair quotas, and exact neighborhood-star consistency are as described in the preceding four-crossing certificate. The checker uses exact integer inequalities even when a floating-point inverse proposes coefficients for a one-point witness. Exact-rational fallback is included.

Across t ≥ 6: **189,393** diagrams are rejected by negative squares, **2,485** by empty stars, **236** by inconsistent stars, and **55** by the rank condition. At t=8 and t=12 no rank step is used. On t ≥ 9, 15,535 diagrams have a negative square, 207 a single empty star, and 12 inconsistent actual exterior stars. Four diagrams in the exact orbit 6481 remain (indices 0,18,432,450). For these the checker takes **all** raw exterior words, regenerates membership by exact fraction-free one-site projection, and does **not** need arc prefiltering, a determinant-type theorem, or any absence of a short-field shell.

For the last step use M=3I−A+4J in F7, twice which is the Seidel matrix. Choose a maximal nonsingular principal I of the original 39-by-39 M. In each chart take the smallest (by candidate count) old pair with a positive number of missing common neighbors, also allowing the diagonal degree requirement. At least one remaining exterior word must occupy it. Branch over all candidate words occupying it; it is safe to exclude exact same-cell alternatives previously taken by earlier branches. The selected word is adjoined as a **physical** site. Every other word v has both possibilities for adjacency to this new site; keep every choice respecting old degree/common-neighbor capacities. Two different sites cannot use the same original word. Degree≤14 and old pair counts ≤1 (adjacent) or ≤2 (nonadjacent) are enforced, so e.g. two newly chosen sites with two previously shared neighbors cannot be adjacent. An underfilled old cell with fewer possible words than its remaining demand excludes a branch, as does rank >38. Reaching a depth or work cap returns UNKNOWN, never exclusion.

For clarity, write J0 for leftover original coordinates, V=M[I,I]^{-1}, and b_w=4−w the original candidate-contact column. The Schur form on J0 and added sites has old block zero, old–new entries (b_w−M[:,I]V b_w[I])[J0], and new–new entries (4−edge)−b_w[I]^T V b_v[I] (zero diagonal before subtraction). Its rank plus |I| is exactly the full augmented rank. All 55 rank-only leaves were rerun from the raw footprint words with exact one-point elimination, without a rank-38 determinant type. The complete individual counts and finite branch receipts for the six t=7 and 45 t=6 terminals are in their respective compact supplemental manifests. These four t=9 inputs have |I|=35; the trees close after 206,220,254,256 nodes respectively (maximal added depths 3,3,4,4). All four negatives already follow from the weaker rank inequality; the type of any rank-38 nonsingular minor need not be fixed.

## Reproduction

Extract the [self-contained replay archive](rank38-cost21-zero-t-ge6-replay.tar.gz) and enter `rank38-cost21-zero-high-overlap/`. The archive SHA-256 is `fbec515cb3f5364849e1451af4664d49e7bc1fab5a6ba23f22ae1e6ce8a5efe7`.

Use C++17, LAPACK for build compatibility, Python 3.10+, NumPy. From the extracted directory run:

    sh build.sh
    OPENBLAS_NUM_THREADS=1 python replay-zero.py       # original t ≥ 9 block with stored vectors
    OPENBLAS_NUM_THREADS=1 python replay-extra.py 7 8 # incremental t=7,8, regenerated integer negatives
    OPENBLAS_NUM_THREADS=1 python replay-extra.py 6 6 # incremental t=6

For the compact incremental blocks the checker regenerates the integer witness rather than storing every vector twice, with a fraction-free exact non-PSD fallback if the numerical phase proposes none. The full replay uses only locally included data; the negative squares are checked as integers, and no solver, network or LAPACK decision is used in acceptance. The sums of stabilizer-orbit lengths are checked in the actual diagram enumerator. To inspect only the last four charts' parent run, use `python replay-zero.py 6481` (also checks the other canonical diagrams over that parent). To regenerate the complete shell input list independently of the bundled data:

    python zeroorbits.py
    python zerohalves.py 0 9931 zeroall.real.in
    gzip -cd zeroall.in.gz | cmp - zeroall.real.in

The complete manifests are finite research computations for the specified graph; no numerical feasibility output is used as evidence of a graph.
