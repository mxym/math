# Entire six-cycle receipt bank removed; at least eighteen physical double grids

**Zhang, Yongxian.** At the rank-38 L+226 endpoint F=0,N=749, write g₁+g₃=30 for the high native 339 counts, Dg for the number of unoriented native 028 axes with the actual matching double-grid pattern, and c₈∈{0,1} for presence of a heavy eight-cycle. Then
~~~
4 Dg ≥ 82 + 2g₁ − 12c₈.
~~~
Thus Dg≥18, or ≥21 without a heavy eight-cycle; if g₃=0 the stronger bound is **36**. No claim of a realization or a full endpoint exclusion. All bounds below concern actual axes, not raw shell counts.

### Only one paired-path shape remains

Use [at most one path in each shore](../2027-01-02-native028-one-path-per-shore/) and [two paths pay at most two flags](../2027-01-02-native028-two-paths-two-flags/). Suppose the oriented native 028 has a three-point path on both shores. If the actual path is x,b,y (x its central high positive, not the path center), every opposite shore contains three *vertex-disjoint* edges of mask pairs (1,1),(4,4),(0,1) on x,b,y. See the [forced double grid and its upstream references](../2027-01-02-native028-forced-double-grid/). The first two edges have caps x,y. At most one of those two can lie in the single opposite path. Thus at least one is an isolated, opposite-capped, paid edge on each shore. The upper bound two is attained: **exactly one paid edge per shore**, and it is the unique isolated member of (1,1),(4,4). The (0,1) edge is necessarily isolated (a path cannot host two disjoint edges) and unpaid.

The host needs three disjoint core edges, so e≥4; e≤5 is known. Let d be the common number of one-hole edges per shore, and c the number of isolated, unpaid, two-hole edges over both shores. Now 2=h=2e−2−2d−c. Since e=5,d=1 is impossible regardless of c, all possibilities are (4,1),(4,2),(5,2),(5,3). The checker reconstructs all opposing path strips with the 2027-01-02-native028-forced-double-grid generator (identical SHA-256). Its predicates do not depend on the choice of payments: they require exact physical path neighbor masks and hole counts, old-root codegree bounds, the squared norm of the weighted shore difference, and both centers' two-step budgets. In particular its expressions for total occupied-cell size and norm are functions of e,d and the strip, not restricted to the two parameter values previously checked.

For each ordered pair of compatible strips select in every way d−1 isolated one-hole edges per side; the path already contributes its unique one-hole edge. Enumerate all binary matrices with the required occupied block margins and each 2-by-2 cell as size 0, 1 or 2 with all endpoint orders. An isolated edge's hole count is *not* equated to its payment: the unique paid isolated edge on either shore is fixed separately by the mask test above and must have two holes. All remaining isolated edges must miss an opposite cap, regardless of their hole count. All continuations of the two-path checker depend only on the known graph, the four priced norm/codegree tests and the cap status. On each trial board complete the opposite residual bits against the entire first core, requiring all degree deficits and mask populations exactly; then test the reverse direction independently. These are necessary one-sided choices only; independent successes are not treated as a completion.

| Edges e | One-holes d | Compatible records | Named cores | First residual side | Both sides separately |
|---|---|---:|---:|---:|---:|
|4|1|9|8|0|0|
|4|2|33|264|24|12|
|5|2|94|0|0|0|
|5|3|275|584|0|0|

On each of the twelve surviving records **neither orientation has an edge of masks (1,2) or (2,4)** on the opposite shore. These masks only concern the actual opposite nonisolated points, so adding 028 isolates cannot create such an edge. This is a full exclusion of these marks, not of the last twelve records.

### The two disjoint payment pools

By the [C6 receipt inverse](../2027-01-02-native028-single-path-no-six-cycle/), a paid edge in a matching six-cycle gives a physical path on another native 028. On its opposite shore that path requires (1,2) or (2,4); the same theorem rules out a one-path image. A two-path image has just been ruled out above, and no third path is available. Therefore **no such paid C6 edge exists**. This uses actual masks, not a presumed common capacity across unrelated shells.

Next, charge peripheral g₁ one-hole flags. On a one-path axis there are 2d−1 isolated one-hole edges, an odd number. Those supplied by g₃ occur in same-axis pairs, so at least one is a peripheral g₁ flag. On a two-path axis only e=4,d=2 remains; here c=0. Its isolated unpaid (0,1) edge on each shore therefore has **one** hole. Its hole neighbor is the opposite (b,y) edge of the path, which has *two* holes. It cannot be from g₃: each g₃ one-hole flag mates to a one-hole flag on the opposite shore by the [one-hole involution](../2027-01-02-native028-one-hole-spokes/). Hence both (0,1) flags are genuinely peripheral g₁, and an axis with p=1 or 2 paths uses at least p such flags. The sum of p is exactly 2g₁ across the graph, already the entire supply of such flags. Consequently *no* heavy matching P4+C4, P8 or remaining five-edge axis with zero/one isolated K₂ can occur: each would spend an additional two distinct peripheral flags. The six-cycle cases (including five-edge axes with two isolated K₂s) have already lost their positive surplus.

The nonmatching axes themselves, meanwhile, pay h≤4−p and lose at least 2g₁ below the four-per-axis baseline. These are differences between actual edge counts, not another debit against the already exhausted peripheral flag supply. By the published [complete matching surplus classification](../2027-01-02-native028-forced-double-grid/), the remaining heavy classes are the double grids (+4 each) and at most three heavy C8 (+4 each, any one requiring g₃≥8). Since 430 actual 236s require 1,290 distinct flags on 302 axes, 1,290−4·302=82 gives the result.

**Replay:** `python3 -IB verify.py` in a directory with these four files; Python ≥3.10 and a GNU-compatible C++17 compiler. No solver, time cutoff or precomputed graph input. The census checks every record, the two orientations of every survivor, and the numerical lower bounds. The geometric receipt inverse and one-path exclusion are the independent linked theorem; no paired-path restriction assumes that theorem.
