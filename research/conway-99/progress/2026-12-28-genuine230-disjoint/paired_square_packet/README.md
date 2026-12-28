# Two genuine 230 fields on the same square have only two remaining paired populations in the one-edge/edgeless case

Zhang, Yongxian

Consider a pair f,g of genuine signed 016s with exactly two positive agreements a,b, exactly two negative agreements r,s, and exactly two opposite sites, which are adjacent. Suppose the four agreements form the full same-sign square (a,b are each adjacent to r,s). Look at **both** actual fields
```
w=d_a+d_b−f−g,      W=d_r+d_s+f+g.
```
Assume that one of their positive four-sets has exactly one edge and the other's is edgeless. Without loss of generality exchange the signed parents for their negatives to call the one-edge side w. This is the mixed-edge situation of interest, not an assertion about every full square of every sort. In the numbering of the [single-field population table](https://github.com/mxym/math/commit/1b2bf664be89e4b9047cccfbb0303ac5eef51a0c), the **only** pairs surviving the necessary tests below are
```
(w, W)  ∈  {(1.10,0.41), (1.10,0.95)}.
```
In particular the one-edge population 1.34, previously allowed in isolation, is now impossible in this paired setting. This does not show that either remaining pair is realized, exclude all fivefold squares, or settle either whole rank-38 support. The actual two-parent test only uses rank-free graph/field facts.

**Generate the physical coupled boards.** Start with the exhaustive native two-deck construction, its verified exterior words and the [two isolated root endpoints](https://github.com/mxym/math/commit/59b7b6624bcd0440b896ef9bce01e437172277ef). Use *every* one-edge source board, not the first board passing a necessary test. Glue the common sites literally, require both common negatives adjacent to both common positives and the real opposition pair adjacent. The union of the two native 16-site supports has 26 sites: the two positive agreements, two negative agreements and two oppositions are the only overlaps. The four old positive sites all belong to it; the two positives other than a,b could not be positive off both parents because d_a+d_b is nonpositive off a,b.

The two fields sum to the station sum D on the square. D is +1 at the four square sites and outside them is the negative of the number of hits to the square. The only outside sites touching it twice are the four distinct edge caps. (Both diagonals already have two common neighbours on the square, every cap is unique, and a triple hit contains a diagonal.) These four vertices cannot lie on either native deck: the deck is an induced bipartite 016 board containing the square edges, so it contains no internal triangle. Consequently the only common negatives of w,W are four exterior sites, not in the union. Every union site belongs to a deck containing r,s; its adjacencies to both are known, so evaluate W there exactly. Outside both decks W=−|N(y)∩{r,s}| and cannot be positive. Mark the two additional positive W sites; when one does not belong to one of the decks, enumerate every allowed exterior word of that deck consistent with its known edges **and nonedges**. This makes all edges to the four W positives known. Both full positive-matchings, both 16-mask signed populations, both fields' negative-neighbour degrees and the graph codegree cap must fit. Allow both orders of the root pair and both orders of the other two positives in the second population.

For every potential exterior vertex, glue one of each deck's 113 possible exterior words, agreeing on the six shared sites, into a 26-bit mask H. Its values in w,W are minus the number of hits to the respective root pair (at most one each). Remove a mask that exceeds a used-up common-neighbour count, a degree/negative-degree constraint, or would create an all-negative triangle in either field. Repeated copies of a mask hitting at least three union sites are impossible by graph codegree two; a two-hit mask uses at most its two sites' remaining codegree; a one-hit mask uses at most 14 copies, and even the empty mask uses at most 99. Use these upper bounds for a necessary two-population maximum-flow check and a one-row range check for the interior rows whose entire *union* adjacency is fixed. No step assumes all cross-deck private edges are absent. The included C++ code performs these integer-only filters. Every underlying placement/word/target combination is visited: writing a passing ledger **continues** the innermost loop and is never an early success that stops gluing.

| One-edge row | Edgeless row | Fully generated ledgers | With a strict integer separator | Remaining |
|---:|---:|---:|---:|---:|
|10|41|24|16|8|
|10|95|48|28|20|
|34|40|16|16|0|
|34|94|32|32|0|
|34|126|16|16|0|

The 136 ledgers include relabellings and are not counts of distinct physical graphs. The counts pertain to this canonical search order; the set of exclusions, not its presentation-dependent board multiplicity, is the conclusion.

**Exact second-neighbour calculation.** Put one bounded nonnegative occupancy variable X_H on each allowed exterior mask. Its two signed mask types are known, so the sum in each nonempty residual population cell equals the exact demand after removing the 26 known sites. At any union site t whose cross-deck edges are not all fixed, t is private to one mother: introduce a selector for each allowed exterior word of the other mother, agreeing with all known incidences. Exactly one word must occur. Delete a choice if an actual edge and two vertices negative in either field would complete a negative triangle. Selectors of two private vertices must agree on their shared unknown edge.

Enforce the *exact* graph degree 14 and both fields' exact negative-neighbour counts 4+4w(t)+|P_w∩Γ(t)|, and similarly for W; these combine the known edges, the selected other-deck word and the exterior masks. For each of the 325 unordered pairs i,j impose
```
[number of common neighbours] + [i~j] = 2.
```
A common exterior site contributes [i,j∈H]X_H. A known union common neighbour contributes one. For a union centre t with just one of ti,tj unknown, charge the word selecting that edge when the other edge is present. If **both** are unknown, t is private to one mother and i,j lie in the opposite mother; charge the single actual word of t on that opposite native deck for selecting i **and** j, rather than multiplying independent fractional edge frequencies. The possible edge ij itself is likewise the relevant selector sum if unknown. These are necessary linear equalities with small nonnegative integer variables; no realizability is inferred from their continuous feasibility.

Let Mx=b denote the resulting rows, with 0≤x≤u the explicit upper bounds. For each of 108 ledgers the verification program regenerates each integer row, reads sparse signed row prices y and tests
```
y·b  <  Σ_k u_k min(0,(yM)_k).
```
This is impossible for any such x, even real, and uses no LP status or floating point in replay. All 64 ledgers for row 1.34 have such a strict separator. The 28 unpriced ledgers concern only 1.10 paired with 0.41 or 0.95.

**Reproduce, from the original pinned packages.** Put `rooted_join.cpp`, `rooted_join.json`, `rooted_join_input.py` from [native-deck gluing](https://github.com/mxym/math/commit/771cfd73b5593321e6171860b3c76fe6c1acee2f) and `rooted_population.py`, `rooted_population.json` from the [population package](https://github.com/mxym/math/commit/1b2bf664be89e4b9047cccfbb0303ac5eef51a0c) together in BASE. In a separate empty directory, let PACKAGE point to this directory's sources.
```
python3 -IB "$BASE/rooted_join_input.py" > root_input.clean
python3 -IB "$PACKAGE/generate.py" "$BASE" --out .
c++ -O3 -std=c++17 board.cpp -o board
./board <root_input.clean > slots.log
python3 -IB "$PACKAGE/verify.py" root_input.clean work_b22_ledgers.dat "$PACKAGE/prices.json"
```
The ledger hash is checked before prices are used. The ledger (about 1.6 MB), executable and build outputs need not be distributed. Standard Python and standard C++ only.
