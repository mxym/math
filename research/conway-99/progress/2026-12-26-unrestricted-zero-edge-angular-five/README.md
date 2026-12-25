# A genuine 016 pair cannot have absolute inner product five

Zhang, Yongxian

**All ranks, arbitrary marker inventory.** There is no pair of distinct genuine norm-16 neutral lines of a hypothetical SRG(99,14,1,2) whose ordinary absolute inner product is five. The previously [closed positive-edge part](https://github.com/mxym/math/commit/1a6c8b3834be6a31b9b3aa1bf251a3938d3b3edb) leaves only a signed-unit 022 difference with two independent shores. This note tests exactly this case using the hypothetical graph’s degree, common-neighbor and spectral constraints. No assumption about rank 38, or about absence of a genuine 018, 026 or 337, is used. In particular the conclusion is not that the Conway graph does not exist.

## Complete mother domain

Use the [two-deck cap-grid proof](https://github.com/mxym/math/commit/1a6c8b3834be6a31b9b3aa1bf251a3938d3b3edb) for the justification of the 18 marked five-point overlaps, private-to-private edge bounds, and exact height sums. The verifier regenerates the 18 representatives and all **5,497** complete 27-point boards for zero edges per 022 shore; it does not read a list of good or bad boards. For each board it builds the allowed outer words from the two C8 inventories. Per deck it checks all eight-factorial edge matchings and keeps all 1,820 consistent ones; existence of each word in some matching compatible with the named private sites is necessary. The usual 72-point histogram is screened by integrality of scalar intervals, capacities and degree/codegree totals: **4,401** boards require extension. No blind-forest condition is needed here.

## Named-vertex extension test

At any current induced graph L with k named vertices let a future word be the subset of these k vertices adjacent to one further point. Rows impose the old-vertex residual degrees and pair codegrees; there must be 99−k vertices. For each of the two genuine 016s the three classes of exterior points have sizes (11,64,8), and a point of height h has d(blind)−d(high)=3h−2, with h=0 on the 016 support. These rows are rebuilt after each additional point is named. A word of weight at least three has multiplicity at most one; a weight-two word has multiplicity at most two, and a weight-one word at most 14. For two different words whose common old sites number at least three, a positive lower bound for one forces the other absent. Ordinary integer interval propagation is only used to prove necessary bounds, never sufficiency.

If one or more words have a positive lower bound, any fixed such word can be chosen for the next vertex: an actual extension has to contain it. Otherwise choose a still-positive demand, either for a named pair, a degree, an exterior height, or a signed height difference. For a positive signed difference a blind neighbor is required; for a negative one a high neighbor is required. Exhaust every **possible** supplier of the chosen demand. To avoid duplicates, a branch using supplier y excludes earlier suppliers of the *same* demand: in an actual completion choose its first supplier. Every genuine completion remains covered, including when one word can occur more than once.

After adding y, give every remaining old word both possible lifts (adjacent or nonadjacent to y) unless this contradicts the degrees, named codegrees, high-site independence or a spectral inequality. In particular two words agreeing on two named neighbors cannot represent adjacent points; if both are to occur, the shared pair had room for both. An old site with only one unsatisfied neighbor-slot cannot be a common neighbor of y and a distinct future point. The updated Gram inequality is the positive semidefiniteness of 3I−A+J/9: its eigenvalues on the all-ones, 3- and −4-eigenspaces are respectively 0,0,7. This is the rank-independent obstruction, not a bound on the mod-seven Seidel rank.

The signed-integer determinant update in gram.hpp uses the scaled Schur complement on a positive-definite principal block as in the earlier [rank-free verifier](../2026-12-20-rank-free-62/focus.hpp). Null pivots are not divided by. For two words with residual diagonals s and t, a prospective adjacency must have residual product c satisfying st−c²≥0. Each fixed-point mask and new residual are exact; the 128-bit product is divided by the parent scaled determinant with a range check and an exact signed-multiplication check. Arithmetic/capacity failure raises an exception. Reaching any search size/node limit is explicitly labeled **inconclusive** and causes verify.py to fail. Neither a timeout nor a truncated completion is accepted as a proof.

## Replay

Python 3.10+ and a C++17 compiler supporting signed 128-bit integers:

    python3 -IBu verify.py --jobs 2

The check outputs the number of exact induced extension nodes and largest order for each mother shape, plus the global totals. No numerical optimizer, SAT solver, solver output file, or stored search tree is needed.
