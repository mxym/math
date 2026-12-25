# An exchange-25 triangle must pay a real 018 or a rooted 026 triangle

Zhang, Yongxian

**No rank hypothesis.** At a physical neutral unoriented signed 050 axis Δ supported on fifty sites, count distinct positive pairs for which both genuine co-positive exchange-25 endpoint 337s are retained. Call their count m. Initially retain only clean 337s: neither positive root of the field lies in a triangle whose two other vertices have field value zero. Other deletions are allowed. Among the m positive pairs, at least

    C(m,2) − floor(m²/4)

different edges pay actual unoriented unit 018 fields. On this fixed Δ those paying lines are all different. In particular **if 018 and 026 are absent, every unsigned occupied 50-support has at most two positive pairs**, without assuming that 024 or 230 is absent. This covers the entire fourth rank-38 entry branch, but is a local multiplicity limit, not exclusion of that branch.

If 026 is absent, no rooted cleanliness deletion is needed. If 026 is present, the cost of the deletion is bounded once across the whole graph: at most Σ_u e₀⁻(u)≤4N026 different 337 fields, where u runs through genuinely signed, oriented 026 fields and e₀⁻ counts its negative edges whose triangle cap is zero. This bounds fields rather than the number of exchanges lost. If 018 is absent, the at-most-two conclusion holds for each fixed signing Δ in the retained endpoints even when 026 exists elsewhere. An additional fixed global survivor set with no co-positive half-distance at most 18 obeys the stronger cross-axis price in the final section.

## Three exact off-diagonal alternatives

Orient Δ consistently at all its root-pairs. The two endpoints of a pair P have the forms b_P=1_P−1_(C_P)−1_(U_-) and b'_P=1_P−1_(C_P)−1_(U_+). Here U is the 50-support and C_P consists of ten stationary negative neighbors outside U, including the two common hats of P. These expressions and the statements below are the [rank-free actual exchange theorem, §§1–2](../2026-12-24-unrestricted-337-050-repeat-global-016018226.md); common hats are negative [without an absence hypothesis at exchange 25](https://github.com/mxym/math/commit/4b1f979ce36bea1038c8a752f8a3e2d20eead2fc). They continue to hold inside any retained subset.

* Distinct paid positive pairs cannot share a vertex. Between any two there are either all four edges (a square) or none.
* A square partner uses both common hats of the other pair, hence squares give a matching among the positive pairs.
* For anticomplete P,R the genuine signed-unit difference f=b_P−b_R is supported outside U and is either 016 or 018. For 016 the four sites F=C_P∩C_R each meet exactly one root of P and one root of R. In particular both common hats H_R belong to C_R minus C_P, so f is +1 on both hats. For 018 the source theorem proves that a fixed Δ and fixed unoriented 018 receipt allow only one unordered pair of positive pairs (fix the line's orientation to put P on its positive shore).

## Two different reasons a triangle without an 018 is impossible

**Three anticomplete pairs, all differences 016.** In that event the three physical fields have the boundary of the [three-matched-cube theorem](https://github.com/mxym/math/commit/6d5f825c1da5b9643689e065d5ebbf4705cdaca5). Its global absences were used to *force* anticompleteness and true-016 differences; in this case both already hold for the three actual pairs. Specifically, the three differences have pairwise product eight after appropriate orientations, so the rank-free matched-cube theorem and the 4+4 exclusion give their three signed eight-cubes and inter-cube perfect matchings. The six positive roots and two exterior common negatives then have the stated geometry by the 337 degrees, the negative common hats and anticompleteness. These deductions are local to the three pairs; extra 018/024/026/230 elsewhere do not invalidate them.

The entire 589-core integer [exclusion certificate](https://github.com/mxym/math/commit/c46c2f98e5a165fd5e0aabcdfefc5efb8068610c) therefore applies. To verify locality of the only coloring condition: at a core positive root i neighboring a site in one sign of U, its additional common neighbors in that sign are forbidden. Take the 337 endpoint in which that sign of U is zero; two such mutually adjacent neighbors of i would form a rooted positive/zero/zero triangle. Both endpoints of *each* retained pair are clean by hypothesis, so the rule applies in either sign and at all six roots. All other 26-core, neighbor, codegree, frequency, and exact-price rows are ordinary graph constraints on these three fields. Thus none of the 589 cores occurs under the local hypotheses used here.

**A square P,Q and a third pair R anticomplete to both.** Assume both f=b_P−b_R and g=b_Q−b_R are true unit 016. On P, f=+1, and on Q, f=−1, since Q is a square partner of P, lies in C_P, and no member is adjacent to R. On R, f=−1 and both hats H_R have f=+1 by the preceding 016 intersection property. They also have g=+1. The eight points P,Q,R,H_R are distinct; a member of P or Q cannot lie in H_R because each misses R. Inside the support of f there are two induced squares, P versus Q and H_R versus R. They are anticomplete to each other: R misses both P and Q; H_R misses P by independence of one f-shore, and misses Q by independence of one g-shore. Thus the physical 016 core would contain an induced disjoint union of two 4-cycles. This part uses **no** cleanliness or absence condition.

This is impossible even without rank assumptions. The [all-rank 016 deck exclusion](../2026-12-20-rank-free-44/) and the [050 repeat theorem, §5](../2026-12-24-unrestricted-337-050-repeat-global-016018226.md) give the single 8-by-8 bipartite core for 016, with representative row masks 53,77,83,106,154,166,169,212. For an actual square its two rows must have two common columns; these columns are fixed since the codegree is at most two. Of 28 row-pairs, twenty have two common columns. No two such pairs on four distinct rows have disjoint common columns and zero off-diagonal blocks. The standard-library checker tests them all; it needs no assumed realization of the host graph.

## Actual expenditures and branch scope

On the m surviving root-pairs color an edge red if it is an anticomplete pair producing genuine 018. A red-free triangle could include at most one square edge, since these form a matching. If it has no square, the first argument excludes it; if it has one, the second excludes it. Thus the graph with all red edges omitted is triangle-free. Its edge count is at most floor(m²/4) by Mantel's theorem. For completeness, in a triangle-free graph the endpoint degree sum of each edge is at most m. Summing over edges gives Σ deg²≤mE, while Σ deg²≥4E²/m by Cauchy, proving the integer bound.

The [unconditional 026–337 transport](../2026-12-20-unit-26-37-transport.md) bijects marked bad triangles with signed 026 fields plus a negative edge whose third triangle point is zero. Each such field has at most four negative edges. Delete the affected 337 fields globally once; there is no claim each deleted field had only one exchange partner. Without true 026 all fields are automatically clean. In that case all neutral signings and all positive pairs on the same unsigned U have a Cartesian product of actual realizations: the constructible two endpoints for any signing follow from the explicit formula above because C_P is determined by P and U. This last product does not require absent 024. Hence, with no true 018 either, the per-axis cap two is also per unsigned U. With genuine 018 allowed but no 026, every signing pays the stated many 018 receipts (do not sum blindly over signings).

If the retained fields have also been pruned until they contain no same-positive-pair half-distance ≤18, the [physical inverse price, §§4–5](../2026-12-24-unrestricted-337-050-repeat-global-016018226.md) bounds **across all Δ** the number of such 018 receipts by 9N018, where N018 counts both signs of the actual 018 fields. This owes to the at-most-18 possible positive pairs per physical unoriented 018 and at most one surviving receipt per choice, not to a per-(Δ,018) price multiplied by the number of possible Δ. Thus for these particular survivors

    Σ_Δ [ C(m_Δ,2) − floor(m_Δ²/4) ] ≤ 9N018,
    Σ_Δ max(m_Δ−2,0) ≤ 9N018.

The shorter-edge pruning assumption is essential for this cross-axis bound. A total graph-wide clean/short deletion count needs its own common selection; none of these inequalities establishes whole-graph nonexistence.

Run `python3 -B verify.py` for the complete physical 016 square test and the finite root-count arithmetic. The much larger 589-core exclusion is precisely the previously published certificate linked above, not a newly sampled calculation.
