# Missing angle-four squares pay a genuine 026 rectangle injectively

Zhang, Yongxian

In rank 38, let D count ordinary unoriented 016 fields, T the unoriented genuine 026 fields, g the positive-charge genuine 121s. Fix the sign of every 026 line y and let e(y) count edges on either one of its shores. Set E=Σe(y), R=Σe(y)², a=b₃ (ordinary 016 pairs of absolute product three). Without any marker exclusion,
~~~
P+2M ≤ R,                    a ≤ T,
24D ≤ 4158+a+2R,              256D+72g ≤ 199584+a+2R+16E.
~~~
P,M respectively count angle-four ordinary pairs whose agreement diagram is a three-edge path or a two-edge matching. R≤4E. This charges actual angle-four defects, not 121-through incidences; the two classes of receipts are not presumed disjoint.

## Physical labels and uniqueness

Orient f,h acutely, with product four. They agree on two positives p,u and two negatives q,t with no oppositions. For a missing edge pq with pt,uq present, y=d_p−d_q−f−h is signed-unit of norm 26 by the [four-site coordinate calculation](../2026-12-27-opposite-cap-three/README.md): its only possible doubles would require uq or pt missing. The positives of y include p,t and its negatives include q,u. Thus its two indicated internal edges form a rectangle label. A path gives one such missing edge and a matching two. Simultaneous sign reversal and exchange of the roles of the two shores negate y, so the fixed sign on y orients its parent sum uniquely.

Fix y and the two internal edges {p,t} and {q,u}. The sum Z=d_p−d_q−y determines f,h up to exchange: f·Z=20 while two distinct other ordinary lines can only give a sum ≤8. A path has exactly one cross between these y-edges, necessarily tu; the ends p,q are then forced. A matching has none, giving four possible choices. No two can occur:

* Changing one label only changes Z by the difference of two adjacent station columns, of norm 56. Since both sums have norm 40, their product is 12. Each mother from one sum agrees with each mother from the other on both sites of the unchanged edge, and opposes at both sites of the changed edge. They cannot coincide even up to sign. Each mixed product is at most 2: there are at most four agreements (two per sign by the [three-site lemma](https://github.com/mxym/math/commit/3dad48e52bb529b00a8dea38cf780d18592a1de2)), and at least two oppositions. The total is ≤8, not 12.
* Changing both labels changes the sum by d_p−d_t−d_q+d_u, of norm 112 because the edges are anticomplete. Now Z·Z'=−16 and (Z+Z')²=48. All four shared coordinates reverse. If a mother were the negative of one in the other pair, the two remaining mothers would have sum of norm 48, impossible (distinct ordinary lines give at most 40; coincident lines give 0 or 64). All four lines are therefore distinct. Each of the four mixed products is ≥−4; their sum −16 forces all to be −4. Negating the second pair gives four fields all positively agreeing at the same two points, negatively at the other two, and whose pairwise intersections are precisely those four points. The two positive points have no common negative among those four since the diagram is a matching. Each actual 016 supplies at least one negative common neighbor of the two positives, and the four such witnesses must be different. Already three violate μ=2.

Thus a fixed unoriented line and pair of internal edges pays at most one incidence, so P+2M≤R. Separately the acute near difference at angle three is a [genuine 026](../2026-12-27-allrank-016-angle-three-unit); a fixed such difference determines the parent pair since the summand products 13 exceed 4+4. This gives a≤T without asserting different images from the rectangular receipts.

## Counting slots and edge overruns

Use the physical arguments in the [018-allowed star proof](https://github.com/mxym/math/commit/2e8bc2cf316767a2278493cbd16e06a319577b24). For two sources sharing a same-sign pair on a nonedge, its arguments at signed products at most two do not assume absence of genuine 026: the norm-28/30 two-root shifts are necessarily unit, the no-copositive theorem is unconditional and the rank-38 pure Q0 closure never imposes marker absences. They exclude all non-square contacts of those products. At product three, in contrast, we explicitly retain the exception. At product four, the empty agreement diagram is impossible in any palette by the double-coordinate argument in the four-site reference above. For a two-star, one mother must be single-cap for its two same-shore leaves. Its shared isolated station is its unique opposite-shore blind point; cap and blind have two private common same-shore neighbors in this mother and need another in the other ([two-star proof, first section](../2026-12-27-016-no-star-edge/README.md)). For the single edge, the two unit 121 fields are forced by explicit norms, and the [28/32-station completion proof](../2026-12-27-angle4-square-only/README.md) and its [3,600-board input domain](../2026-12-27-016-no-star-edge/BLIND.md) only impose actual 016 masks and 121 fields and graph codegrees. None of their separate palette-specific counting conclusions is used.

At each nonedge let k,s count deficient and full same-shore sources. The full capacity s≤5 follows by the two caps and their mates, as in the star proof above. The inequality k+s/5≤1+binom(k,2)+ks holds for all k≥0 and s≤5 (at k≥1 use k−1≤binom(k,2), s/5≤ks). Every pair on the right has a deficient source, not a whole square. An angular-three pair has only three agreements and thus pays at most one such same-shore slot; a nongrid angular-four pair pays at most two. Each actual 016 gives 16 deficient and 40 full incidences, whence 24D≤4158+a+2(P+M)≤4158+a+2R.

On a physical edge e used by r sources, choose either endpoint p positive and the other t negative. The r sources give 4r negative sites blind to p and t, among 72 possibilities. A repeated site q gives agreements p,t,q with q nonadjacent to p,t. The angular-zero/one/two cases just established cannot give this since on a whole square p meets both negatives. At angular three there is at most one marked-edge incidence across BOTH orientations: the vertex on the smaller sign side must be adjacent to precisely one of the two opposite agreements. At angular four each degree-one agreement vertex yields one incidence, so a path gives two, the matching four, and a square zero. Hence
~~~
8 Σ_edges (r−18)_+ ≤ a+2P+4M ≤ a+2R.
~~~
There are at most 1386−g/2 non-doubly-centered edges. On these the sum of through-source counts is ≤18 times their number plus the global excess. The through-incidences on doubly centered edges total at most 2E by the [distinct true026 through invoices](https://github.com/mxym/math/commit/3dad48e52bb529b00a8dea38cf780d18592a1de2). Summing and multiplying by eight gives the asserted 256D inequality. There is no claim that either 026-present branch is closed.

Run python3 -IB verify.py for the finite diagrams and scalar arithmetic; the mathematical incidence proof is above.

Independent arithmetic replay passed all 16 agreement diagrams, 2 matching/4 path patterns, 1 or 4 rectangle labels, six scalar tests and flag budgets (exit 0).
