# Global physical hole-edge inventory: at most 1,386 exceptional triple-centre sources

Zhang, Yongxian

In either of the two rank-38 fourth supports with true 125 and without true 230, let T denote the number of exceptional true 125 fields in the previously classified 23-board family that have three distinct outside triple-positive zero centres. Then **T≤1,386**. This is not a bound on all ordinary 125 fields and it does not exclude either entire support.

The point is that a physical hole edge can be used at most twice, even though the three dormant mate edges and their signs had not been fixed. In an SRG(99,14,1,2), an edge H has a unique common neighbour p. At this p suppose two physical sources receive *different* unordered dormant triples. After fixing the first 33-core diagram the second must appear as one of the extra unoriented rays in the exact Cauchy cache. Test both orientations and all induced second-source poses by the [core-union procedure](README.md), always on these same physical vertex labels. The 155 physically excluded diagrams and the 547 other starting diagrams are exhaustive. Of the 24,725 extra rays across all 702 diagrams, 21,234 occur in the 547 diagrams requiring this final test. Each surviving candidate after the two pose tests has had every bijection fixed; unresolved row domains are exhaustively split. No possible simultaneous source remains.

    cross, 547 first diagrams
    6994682 1539449 1539449 522866 353972 245845 55816 52311 0 0 53467

The stages have the same meaning as in the opposite-orientation table. In particular, 245845+55816+52311=353972. The two zeroes are surviving compatible unions and incomplete searches. Counts are *candidate poses*, not counts of hypothetical graphs. The results are recorded row-by-row in cross.tsv (columns: first diagram, extra ray count, the eleven stage counts). Replay:

    OPENBLAS_NUM_THREADS=1 python root_prices.py
    OPENBLAS_NUM_THREADS=1 python rays.py
    OPENBLAS_NUM_THREADS=1 python join.py 0 702 --mode cross
    OPENBLAS_NUM_THREADS=1 python join.py 0 702 --mode opposite

Any disjoint ranges covering [0,702) may be added instead. Once different dormant triples are impossible, the [single-ray theorem](https://github.com/mxym/math/commit/473be7a086dc5f1247c9d890a877c96f8aad2946) allows at most one unoriented ray at H. The [opposite-orientation exclusion](https://github.com/mxym/math/commit/77466c55001ab3b5f332803b2d318a424cf666fa) puts every source on the same orientation, and [the fixed-V inverse theorem](https://github.com/mxym/math/commit/73a1c74d4889bc83d2439f8a8bfddd39971fad79) bounds distinct sources there by two. There are exactly 99·14/2=693 undirected H in the whole graph, yielding T≤1,386. Neither attaining this upper bound nor uniqueness for a fixed orientation is asserted.

### Consequence for the actual receiver bank

Let A be the unweighted population of all 23 exceptional types, A1 the population of T1#11 and T3#0 (at most one outside three-centre), and A3 the population of T3#5,#8,#10, the only types still permitting three. Write ℓ(Y) for the number of outside triple-positive zero centres. Then Σℓ≤2A−A1+min(A3,1386). By the [actual 12-receipt identities](https://github.com/mxym/math/commit/5a018752418b103e348f845bb005409017565ef7), this implies

    Σ(b0+b1+b2) ≥6A+3A1−3 min(A3,1386),
    2N ≥10A+A1−min(A3,1386)+b0+b2+S1.

Here N counts the distinct reached 341/238/448 endpoint inventories with their separately proved inverse bounds; it is not a raw shell size. The displayed reduction does not yet yield a whole-support contradiction.
