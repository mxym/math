# The two single-opposition 125 payment stations of disjoint 230 roots are independent

Zhang, Yongxian

Let a genuine 230 have two disjoint physical positive-pair roots. Suppose the [remaining cross table](README.md) is {-2,-1}, and each of its two product -1 cross pairs has exactly one common same-signed station. Then those two stations are distinct and physically **nonadjacent**. Equivalently the two K1 payments in [the 125 inverse](price.md) cannot use adjacent positive 125 roots. In particular this conclusion holds for every disjoint double in the no-018/no-026/no-228 branch: in absence of genuine 228 three agreements in an acute-one pair would give two of like sign and the same-shore 228 invoice. The exclusion proved here does not say that nonadjacent payments cannot exist, does not delete mixed K1/K2 doubles when 228 is present, and is not an exclusion of an entire support. The computation itself uses the stated cross table/K1 hypotheses, not the absence of 228 elsewhere.

Use the bridge orientation and call the four parents f,g,h,k. The 230 roots are ab and cd. On the independent P=(a,b,c,d) the rows are (++-0),(++0-),(-0++),(0-++). Their internal products are both 2, and the cross table diagonals f·h,g·k are -1. Thus off P the f,h pair has exactly one common point p and the g,k pair exactly one q: those two remaining agreements each have the same sign in their original pair, while in each pair the only opposite contacts are the two already named stations in P. At p the field Y=d_p-sign(f(p))(f+h) is its genuine 125 with isolated positive root; similarly at q. Universally a true 125 has maximum positive degree one and maximum negative degree two (see the [negative-component theorem](../2026-12-27-common-positive-anchor-prices/anchor-refinement.md) and its inputs).

For any x outside P enumerate (N_P(x), f(x),g(x),h(x),k(x)). Same-sign neighbors in a single 016 are impossible; both 230 inverse equations give the same value w(x) in {-1,0}. The two neutral unit fields W20,Q22 of the bridge have off-P entries [cx]-[ax]-f(x)+h(x), [cx]-[bx]-f(x)+k(x), each in {-1,0,1}. These necessary tests yield 55 types. Four can represent p, four q, and none can represent both. In the following display a lone letter in the neighborhood column means that its site is the sole neighbor in P:

| p label | neighbors in P | (f,g,h,k) | q label | neighbors in P | (f,g,h,k) |
|---|---|---|---|---|---|
|0|none|(+0+0)|0|none|(0+0+)|
|1|d|(-+-0)|1|c|(+ - 0 -)|
|2|b|(-0-+)|2|a|(0 - + -)|
|3|b,d|(-0-0)|3|a,c|(0 - 0 -)|

Assume p~q and treat **all 16** ordered pairs of labels; reversal symmetry is not needed to drop cases. The six named anchors have fixed adjacencies and fixed values in all four fields. On any seventh distinct site, enumerate the adjacency mask to them, the four source signs, and w. Sites outside the six cannot lie in both f,h or in both g,k. Keep only the stated field equations, absence of same-sign source neighbors, codegree upper 2-A, the two genuine 125 local degree caps just described, and the at-most-two-per-shore exterior height of a true 016.

**Exact integer debits.** The small signed coefficient rows in the shipped checker are test vectors, not an exhaustive angle search. A row is a signed sum of up to seven true station vectors and the three actual fields (f,g,h). With station coefficients a_i, source coefficients b_j, q=sum a_i, its integer coordinates v at the named test sites, and squared norm C, a necessary condition for q!=0 is

    C >= 11 abs(q) + sum_named v(v+sign(q)).

Indeed the field sums to -11q and t(t+sign(q))>=0 for integer t, so the unused coordinates may be discarded. For q=0 and C<=24, every coordinate is unit by the standard charge-one floor applied at a double. The Gram values used are d_i²=23; d_i·d_j=2-7Aij for distinct i,j; d_i·u=7u_i for neutral u. Nine anchor pairs fail by a same-sign edge or a single exact mass debit. For the others, the stored rows (including ones involving the seventh station) remove impossible single-site signatures. They are never used to infer feasibility. Runtime uses no optimizer or floating point.

**Individual physical source decks.** Every 016 has the rank-free [C8 deck and exterior geometry](../2026-12-21-mixed-fano016-injects-018/README.md). Embed the nonzero anchors injectively in its eight-plus/eight-minus deck, preserving the exact induced adjacencies. For each zero anchor use every possible exterior footprint: equal number 0,1 or 2 per shore; adding this site respects the codegree ceilings with deck sites and between points in its footprint. These necessary restrictions give 113 words. Two height-two exteriors of the same 016 cannot be adjacent, and two exterior words overlap in at most 2-A. The known six-bit masks at every remaining internal station must occur among the eligible seven-site signatures. To remove only genuine deck redundancy, retain lexicographically canonical nonzero-anchor embeddings under its eight explicitly regenerated shore-preserving automorphisms. This does not assume any ambient automorphisms.

**Joint gluing and terminal.** First unify f,h on their known three shared stations, with no other overlap; likewise g,k. The six anchors occur in both resulting boards (some are outside the constituent support). Glue all remaining shared sites between the two boards via partial bijections: a merge must agree on its six-bit mask, and every merged or unmerged point must realize an allowed complete source-sign signature. This step exhausts the possibilities because a nonanchor has at most one source from f,h and one from g,k. Demand the four exact cross-part scalar products after adding back the anchor contributions. Reject disagreement on any known induced deck edge or nonedge, excessive degree or named codegree. Finally for each named site outside a particular deck, its already fixed neighbors/nonneighbors on that deck must extend to at least one of the 113 exterior words. The reject condition is only failure of this necessary local extension.

| (p,q) | Outcome for p~q |
|---|---|
|00,01,02,10,13,20,23,31,32|same-sign edge or exact six-site mass contradiction|
|11,22,33|at least one of the four individual deck sets is empty|
|03 and 30|79,632 ordered half-board pairs each; no compatible complete-signature partial bijection|
|12 and 21|12,100 half-board pairs each; 25,600 signed gluings each satisfy all four product totals; 2,560 with consistent induced edges; 640 survive the degree/codegree ceilings; zero pass exterior footprints|

Reproduce: `python3 -IB payment_nonedge_check.py`. All 16 cases are executed, not reduced to representative labels, and the checker raises if any final board survives. This finite certificate concerns only the two singular payment roots and is not a full 99-vertex search.
