# No three matched cubes: genuine 016 inner product eight is impossible

Zhang, Yongxian.

**Theorem.** In an SRG(99,14,1,2) there cannot be three disjoint induced 3-cubes pairwise joined by exactly a sign-preserving perfect matching between their two-color classes. Equivalently, if f,g are integral −4-eigenvectors of squared norm 16, then **|f·g| ≠ 8**. The equivalence, including recovery of the three real cubes from a pair, is [the dot-eight cube theorem](../2026-12-20-dot-eight-cube/README.md); one may reverse the sign of one field. Thus the physical angular inventory b8 vanishes in every rank and palette. This is not an exclusion of a whole rank or of the graph itself.

The finite proof is below. It uses the previously established [no simultaneous exterior high point](../2026-12-25-all-rank-three-matched-cubes-no-common-high/README.md), at all ranks and without missing colors. That step is important: an exterior vertex meeting both signs in all three cubes is **not** discarded just from the definition of the 24-core.

## 1. Exact exterior inventory and the three perfect-matching enumerations

Use the explicit 36 bare normalized cores from [the original joint-high proof](../2026-12-25-all-rank-three-matched-cubes-common-high/README.md). Their generator is copied verbatim. It quotients all named 24-point candidates by explicitly tested reorderings of the three cubes, common exchange of positive and negative, and the four labels on a shore. The normalized missing matching on the second cube is a 4-cycle, by the rank-free 016 two-shore classification as in that proof.

Fix one such labeled core and denote its 24-point adjacency matrix by A0. Write R(x,y)=2−A0(x,y)−(A0²)(x,y) for distinct old sites, the exact common-neighbor demand outside the core. From the preceding theorem on zero common high, the **75** exterior vertices consist of:

* 7 missing the entire core,
* 4 meeting only cube i, for each i, with one neighbor of each sign in that cube (twelve sites),
* 8 meeting only the pair of cubes i,j, for each pair, with one neighbor of each sign in each (twenty-four sites),
* 16 meeting one positive in each cube and 16 meeting one negative in each (thirty-two sites).

In each cube every old site meets exactly one singleton-cube site, so the four singleton-cube footprints make a perfect matching between its shores. Every positive old site sees four positive-only sites and every negative old site sees four negative-only sites.

For an ordered cube pair (i,j), consider mixed-sign pairs of old sites i+,j−. Exactly eight have R=1 and all other R are zero; the same holds for i−,j+. The checker insists on these counts in each of the 36 frames. Only a site of the eight-member double class can meet any of these pairs. Each double site uses exactly one i+,j− pair and exactly one i−,j+ pair. Therefore its class is exactly a bijection between the two physical eight-element lists, with all 8! possibilities covered. Retain a bijection only if each proposed word passes old-to-new and old-pair common-neighbor capacity, its eight words do not collectively overspend any old pair, and two of its vertices do not already have three common old neighbors. No true double class can fail these tests.

## 2. Exact 24 by 75 incidence charts, not just local footprints

For any two of the bag lists meeting cube i, count the old-pair usage on i+ by i− in two four-by-four tables. These plus the singleton perfect matching must equal R on these sixteen old pairs. Try **every** singleton permutation. Joining the three choices cyclically, without taking an orbit quotient of bag triples, leaves 3,030,559 configurations over the 36 core representatives. The four singleton words in each cube are now determined.

A cross-cube, same-sign old pair has remaining count R minus the payment by its double-site bag. All of this remainder must come from one-sign exterior triples; no singleton or other double bag uses that pair. For each sign independently, label a possible one-sign site (i,j,k) by the three sites on the three same-sign shores. Its multiplicity is either zero or one since three old common neighbors are impossible. The 4×4×4 binary table must have the three derived pairwise margins, and each individual first index i must occur in four triples. For that i the checker enumerates **all** four-element subsets of the sixteen (j,k), rejects explicitly impossible words and wrong two row marginals, then subtracts from the third marginal and checks it is not exceeded. Sixteen sites fill the entire third marginal, so no unlabeled link remains unspecified in the outer-to-inner incidence. Tables for the two signs are taken in their full Cartesian product, never assumed to agree.

Of the previous configurations, 162,333 admit both signs. Their 545,167 resulting full outer-to-inner incidence charts cover every graph with a matched three-cube packet. Each chart contains 68 nonzero masks and seven copies of the zero mask. Counts here are over the named core representatives, **not** graph isomorphism classes or constructed graphs.

## 3. A real neighbor row must exist for every exterior vertex

Fix a chart and an exterior site y with old neighborhood u. Exactly 14−|u| of the other exterior sites are adjacent to y. For each old point p the unknown row must spend exactly

    2 − [p in u] − |N_old(p) intersect u|

units there, by the true common-neighbor equation on (p,y). Thus choosing a neighbor with old mask w pays one at every p in w. Any nonzero old mask belongs to a named, individual real site. The empty mask has at most seven representatives (six when y itself is blind). Sites sharing two old neighbors with y cannot be its neighbors, because an adjacent pair has only one common neighbor. A candidate pair of neighbors of y sharing two old neighbors is also impossible, since y itself would be their third common neighbor. The eight high sites of a given cube pair are independent by the true 016 source theorem; y in that class cannot choose another member of the same class.

Additional valid equalities are inexpensive. Every exterior vertex sees equally many positive-only and negative-only sites by the signed adjacency identity AX=4C from the preceding proof. For each cube pair m the high sites are precisely its eight double sites, and the blind sites consist precisely of the seven all-empty sites and the four singleton sites of the complementary cube. All lie outside the core. For a vertex y of height h relative to this pair, the already proved station equation says

    (chosen blind sites for m) − (chosen high sites for m) = 3h−2.

Here h=1 for the single-sign triples; for balanced sites h is the number of cubes of m that y meets.

The row enumeration picks a still-unpaid coordinate with demand one or two, tries all unordered subsets of that exact size of the still-available words incident to it, then removes them and all other words on that coordinate for the next step. Insufficient neighbors, paying on a zero coordinate, or incompatible pairs are the only combinatorial cuts. When the old-coordinate residual vanishes, the number of empty-mask neighbors is forced by the degree. The equality and capacity checks above are then exact necessary conditions. A search-effort guard is deliberately **one-sided**: a guarded row returns inconclusive and can never exclude a chart. A chart survives unless a fully exhausted row actually proves it impossible, or a direct codegree bound already contradicts it. Testing each candidate chart to exhaustion as required leaves **zero** unresolved: guessing exterior-exterior adjacency, choosing an arbitrary matching, or invoking floating-point infeasibility is not needed.

**Replay:** `python3 -IB verify.py` (Python 3.10+ standard library, C++17 compiler `c++` supporting unsigned 128-bit integers). It regenerates the 36 bare cores, rebuilds the C++ checker in a temporary directory, replays all bijections, all same-sign margin completions, and the necessary rows, and checks the exact totals. No solver, graph database, network, certificates from optimization software, or precomputed bag list is used.
