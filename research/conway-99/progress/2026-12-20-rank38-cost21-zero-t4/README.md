# Two orthogonal cost-21 directions on an edge: the entire t=4 layer

Zhang, Yongxian.

Let a hypothetical SRG(99,14,1,2) have Seidel rank at most 38 over F7. Select a physical edge with two centered cost-21 directions of inner product zero, whose two dark six-cycles are disjoint and have no cross edge. Each of the twelve exclusive wing vertices at each endpoint names one neighbour on each six-cycle. These ordered pairs form two sets of twelve labels. If t is their intersection size, **t ≤ 3**. This applies in particular to the double edges forced on the selected rank-38 support contained in {018,024,121}. It does not exclude all such double edges, that support, rank 38, or the graph.

The [preceding complete layer](https://github.com/mxym/math/commit/54644cd5e9166b0f4e8687d9a639902b0b4bc066) proved t ≤ 4. The complete t=4 layer contains **1,392** of the 9,931 initial label geometries, **646,516** legitimate matching arrangements before symmetry, and **509,702** canonical labelled diagrams on 39 sites. There are no time-limited returns classified as contradictions. The table is a partition of the canonical diagrams, not a count of graphs:

| Terminal obstruction | Count |
|---|---:|
| Negative integer quadratic in a true real projection | 489,594 |
| Impossible neighbourhood of an exterior site | 15,178 |
| Incompatibility of possible neighbourhoods | 4,403 |
| F7 rank and exact physical contact branching | 526 |
| Integer separation of joint exterior common-neighbour budgets | 1 |

Two working directories contributed staged calculations. Only one copy per geometry entered the frozen manifest. For every duplicated staged calculation the raw/canonical/negative counts and all remaining labelled diagram IDs were identical. The full replay below regenerates the geometry IDs selected by the definition of t; inside each it enumerates the physical arrangements up to the true stabilizer and tests every canonical diagram. It does not read either working directory. The `rank` label directs the verifier to rebuild raw contact words and check the rank tree, not to accept a stored boolean. The two original semidefinite projection matrices are 27I−9A+J and 44I+11A−2J. Floating point may propose a witness, but it is never used to decide its sign. Every returned negative quadratic is checked in integers, with fraction-free fallback.

## The single joint-budget terminal

Geometry 6284, diagram 1560 has old F7 rank 32; it cannot be discarded merely because generic old diagrams have larger rank. From its 39 actual adjacency rows we regenerate 4,784 raw allowed outside-neighbourhood bitmasks. Exact fraction-free, positively regularized one-site Schur tests and zero remaining pair budgets leave 1,350 words. For each positive deficit pair i≤j write b_ij=14−degree_old(i) on the diagonal and 2−A_ij−(A²)_ij off diagonal. Each exterior word contributes 1 exactly to the deficits for its own pairs, including incident diagonal positions. Add a constant coordinate with target 60 and coefficient 1 per word. The supplied integer vector on these **612** coordinates has minimum word value **0**, but its product with the target is **−189**. Thus even a nonnegative real combination of all surviving words is impossible. No square-class or rank argument is needed for this terminal. `lp-6284-1560.json` and `terminal.py` suffice for the scalar check, and `run4.py` also reconstructs its input. 

## Replay

Use a C++17 compiler, system LAPACK, Python 3.10+ and NumPy. Extract the [self-contained replay archive](rank38-cost21-zero-t4-replay.tar.gz) (SHA-256 `0e0980673228bfbfc761783b72fea51156f0331b8691cc58154368fc6267367c`) into a fresh directory and enter `zero-t4/`:

    sha256sum -c SHA256SUMS
    sh build.sh
    OPENBLAS_NUM_THREADS=1 python run4.py --only terminal --id 6284
    OPENBLAS_NUM_THREADS=1 python run4.py

The short check prints `terminal 6284 1560 lp 4784 1350 612 612 -189 0`. The full check may be divided into `--only terminal` and `--only ordinary`; optional `--shards N --offset j` with every j=0,...,N−1 gives disjoint, exhaustive subsets by sorted geometry IDs. The full input generator and its relation to the physical paired labelings are documented in `previous-methods.md`. SHA256SUMS covers the frozen manifest, all proof sources and the individual terminal certificate. No optimization or SAT package is needed by the verifier. A nonzero exit, failed assertion or truncated run is not a successful replay.

The full second replay from the frozen package has now completed: both ordinary shards of 696 geometries and the 526 rank plus one integer-separation terminal reproduced all counts. The [archive with full logs](rank38-cost21-zero-t4-replay-complete.tar.gz) includes the two ordinary and two terminal logs, and the single-terminal log. Its SHA-256 is `afda3e08756933769cd05d12ff89aa37bb6ccab3c198639711f15ba489b4ee8c`. The result remains t≤3; this is not a new exclusion of the t=3 layer.
