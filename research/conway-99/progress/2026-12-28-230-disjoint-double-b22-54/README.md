# A genuine 230 double cannot have two full red b22 roots with adjacent oppositions

Zhang, Yongxian

**Result.** On either remaining rank-38 fourth support (with/without 228), every genuine 230 with two distinct ordinary-016 same-shore roots has at least one pure-red root (Q0). This proof does not assume that Q0 is absent. Thus if pure red is independently excluded, no genuine 230 on either support has two such roots. It neither removes the genuine 230s with zero or one root nor settles the fourth support.

**Input to the finite reduction.** Shared-endpoint roots and the other disjoint cross-angle table were [excluded](https://github.com/mxym/math/commit/a2a1bc12abf267e9205eeed47b2d6f940a3dd27f) [previously](https://github.com/mxym/math/commit/feacce8405bc110cadc783dbfd79c8a3c643c7fa). For the remaining disjoint table, after the [ordinary blue 228 exclusions](https://github.com/mxym/math/commit/0a5e64b8f4714dba76a1c80d3e1e1fff1b52635b), both singular agreements pay genuine 125. The [00 reduction](https://github.com/mxym/math/commit/60ec0db045bb628b0376bf1925e8f48497e0ba01) makes both payments isolated negatives of the original 230 with no positive neighbor. Use exactly its four-parent generator, making the only change a write of each successful record. Name the four positive sites 0,1,2,3, the payment sites 4,5, and the four parents f,h,g,k in stored order; w=d0+d1−f−g=d2+d3−h−k. The two red pairs are (f,g) and (h,k).

The two half-board product has 8,544,512 rows before the established tests and 32,112 final complete parent-union identifications (induced edges between the two unions are only partially decided). Every red pair has respectively 0,1,2 common negatives, and in the last case the four agreements form K2,2 and the two oppositions have different sign at the first parent and are adjacent. Directly counted, the 00 mother pairs are:

|Pair of red root types|Labelled 00 mothers|
|---|---:|
|Q0/Q0|256|
|Q0/b21|2,432|
|Q0/b22|2,816|
|b21/b21|5,224|
|b21/b22|13,640|
|b22/b22|7,744|

The [one-opposition red case](https://github.com/mxym/math/commit/787c117fe4a8d8b24ad9db36c73544a5ed844ba0) is already excluded. To avoid relying on Q0, the rest of this proof attacks exclusively the bottom row. For each b22 root, both induced positive shores (the original 230 and its opposite-shore companion) are independent by the [two-shore theorem](https://github.com/mxym/math/commit/b97ef4265ca8ec4b4c920f4af622a46d3b8c880e). The corresponding physical two-parent union has 26 stations.

**Organizing the two 26-boards without picking an alignment.** Recompute all 211 weak cores from the [3,872 original edgeless ledgers](https://github.com/mxym/math/commit/39e1d47515d0e7c0e4ec2a9650847b6efdfe4bfd); subtract the 139 previously certified classes, in six groups listed explicitly in the checker. Their proofs are the original weak-core prices, [four complete nuclei](https://github.com/mxym/math/commit/2294b8fee33ed4d4fdf65ad8ab2b627f12fccda8), [ten cap prices and three reversals](https://github.com/mxym/math/commit/f764ab3efdc25b3c11c48a1e225bdd1564a1d054), [the 15 coupled nuclei](https://github.com/mxym/math/commit/fa68d2eaf4790742ae7ac2dfafed50f03cbc0cb7), and [the next 13](https://github.com/mxym/math/commit/1d707031f788002d59cd67aed9d470b92f166445). The 72 remaining cores cover 1,111 labelled ledgers. The checker runs the old complete26 and exterior-word procedures on all 72; there are 123 completed-board keys after allowing all minimizing alignments per core. Each original row's 32-bin population is transported separately to the same ordered four positive sites by every minimizing colored isomorphism of that row, not by using its representative's positive labels without transport. Both parents may be interchanged in a red pair. For the 00 mother, any site outside all four supports has w equal to minus its neighbor count in either of the two disjoint positive root pairs. Consequently its only possibilities are a zero missing all four or a negative seeing one of each pair. The physical commoner counts of the four cross pairs determine the numbers in every bin after adding the mother sites. Matching the complete native 26 neighborhoods, w values and transported population on both sides leaves **324/7,744** labelled mothers, supporting 13,456 simultaneous choices of completed 26-boards and alignments. These are possibilities, not realizations.

**Completing all four positive neighborhoods at once.** Fix such a choice. The union B of the four native supports has size 46. For each vertex outside one native 26-board use its published possible external words restricted to that board. Propagate the exact mutual adjacencies, vertex degree upper bound 14, and the SRG pair ceilings 2−Aij across the two copies. A satisfied mutual ceiling forbids any additional common neighbor. Arc checks remove a word when it has no compatible partner for another named site's possible word. This removes 8,144 of the 13,456 choices. In each remaining board the four named positives already have ten distinct neighbors each in B, and each cross nonedge among 02,03,12,13 has no common neighbor in B. Therefore precisely eight more physical sites are negative, two in each cell 02,03,12,13, completing all four 14-neighborhoods; the other 45 vertices of the 99-point graph are blind to all four and have w=0. Precisely 18 of the 26 w-negatives lie inside B. This is a simultaneous physical completion, not four independent common-neighbor budgets. Any two sites in the same cell are nonadjacent and have disjoint other neighbors since their two named positives already exhaust their codegree.

For the eight sites the checker joins *all* admissible exterior words of the two 26-boards, equal on their intersection. It checks known SRG ceilings and the actual source fields: the original w, its two opposite-shore 230s, the two marked 125s, and the two 123 opposition shifts for each red pair as in the prior 26-board derivation. Their positive stations are all known. A site of a field Y of charge q has d_N=d_P+2q+4Y(x), so named negative-neighbor counts may not exceed this total. The negative degree of the 123s (their full negative edge count is two) and 125s is at most two. None of these three field types has a negative triangle: adding the sum of three station vectors on such a triangle gives norm strictly smaller than 11 times its new charge. For an outside site all native source values vanish, so its signs in the translated fields are read from its candidate word. On a cross edge that was not determined in B, a preliminary negative set for a companion field includes only definite negatives; the test subtracts the additional candidate incidences to recover the actual candidate-site value. No unproved negative is debited.

For each cell, choose two distinct words whose only common coordinates are the two anchor positives. Their union outside the positives is a bitmask C_j on B minus P. For any known x outside P and any candidate 46-neighborhood H_x, the bit t_j indicating whether x sees an added station of cell j is 0/1 (the same-cell pair has no third common neighbor). Four exact equations hold: for each p in P,
   
    sum_{j contains p} t_j = 2 − A(x,p) − |H_x intersect N_B(p)|.

Additionally sum_j t_j=4+4w(x)+|H_x intersect P|−|H_x intersect N_w(B)|, because these eight are *all* exterior w-negative sites. The same equations apply to an added negative site with its 46-bit boundary word, forbidding its own cell. The checker branches over the four finite C_j lists; a chosen bit pattern must be attainable by at least one actual H_x for each named station. It then tries every split of each chosen union into its two words. Finally it enumerates every possible undirected graph among the eight sites using these same four common-neighbor equations and the negative-degree equation. For each such wiring the resulting partial 54-board is tested for mutual edge consistency, exact codegrees to the four completed neighborhoods, and ordinary degree/codegree caps. All its still-unknown named neighborhood words are retained, propagated, and arc-tested. A rejection is always a necessary physical equation, a missing row, or incompatible rows; no cap on search depth, solver tolerance, truncated domain, or rank estimate is involved.

|Join checkpoint|Total|
|---|---:|
|Four-cell coverage assignments visited after propagation|30,826|
|Split eight-word tuples passing pair-codegree ceilings|491,788|
|Actual symmetric eight-station wirings tested|29,752|
|Feasible residual 54-board in this necessary test|**0**|

Thus the double-b22 row is excluded. The separate Q0/b22 and Q0/Q0 rows are not excluded by this result; preserving the complete26 filter alone leaves 576 and 256 labelled necessary projections, respectively.

**Independent reproduction.** The raw ledger is the independently regenerable 8a0b456e… output from the instructions in the linked edgeless-core packet; it is not a handpicked input. With that ledger in hand, run:

    python3 -B verify.py PATH_TO/2026-12-28-230-disjoint-tricolour-bridge PATH_TO/2026-12-28-230-square-edgeless-39-four-cores PATH_TO/work_b22_ledgers.dat

The driver SHA-pins the original readers and input, recompiles the pinned isolated-payment program with an emitter inserted *only after* its final success check, and uses fresh scratch storage. Standard Python 3 and a C++17 compiler only; no numerical package is used.

## Unconditional counting consequence

Write T for the number of genuine 230 fields with two roots. A pure-red unordered axis pair in acute orientation has exactly two agreements, no oppositions, on the same shore. Simultaneous sign reversal chooses uniquely the orientation in which both agreements are positive. The unordered root {a,b} is then uniquely determined, as is its field w=d_a+d_b−f−g; exchanging parents leaves it unchanged. Thus distinct fields cannot charge the same pure-red pair. The theorem gives T≤Q0, including the case Q0=0. If a double has two Q0 roots, it pays two distinct pairs. This inequality is unconditional on the two surviving palettes; it is not a proof of general Q0 absence.
