# Joint 234 inventory for 337 squares and pentagons

Zhang, Yongxian.

Work with absence of genuine 026 and 121, graph-wide or within a common maximal extension. No Seidel-rank or negative-triangle hypothesis is needed. For a genuine 234 field u, let Q count its induced cycles of length four on negative sites, T its negative triangles, and M the pairs (C,p) where C is a negative induced pentagon in u and p one of the six positive sites missing C. Then
```
                       4Q + 5M + 3T ≤ 24 .
```
In particular at most four missed-root 337 pentagon flags can be supplied per unit234, not the previous twelve; six square flags leave no pentagon flag. The bound includes physical classes 135 and 234, with no absence assumption about them.

## The joint receipts

Write D=3I−A, d_p=D e_p, D_S=D 1_S, and R_S(u)=−u−1−D_S. The [square transfer](2026-12-21-234-337-negative-squares.md) identifies Q with the flags on true337 negative squares meeting both of the 337's roots. The [blind pentagon transfer](2026-12-21-337-missed-pentagon-135/README.md) identifies M with the flags on true337 negative pentagons missing a root in the following pooled sense. In its inverse at a positive p of u, v=u−d_p is the charge-one cost-35 field with one negative double. Its negative singles are exactly the old u-negatives missing p (the other coordinates cannot become negative singles). For every negative-single C5 among them, b=R_C(v) has charge three, norm 37, and is true337 with p a positive blind to C. Conversely, starting from each missing-root (b,C,p), v=R_C(b) has one negative double at p, and v+d_p must be unit 234: the other 234 cell's flags are physically excluded by the four-zero saturation in the cited theorem. All identities preserve eligibility.

A useful unique-label fact is that R_C(u) itself has charge two and norm 34 for every negative induced C5 of u: its squared norm is 89+85−140=34. Any positive of u blind to C gives a negative double of R_C(u). There cannot be two such sites in any raw234: adding its station at one negative double gives norm 34+23+2(−14+4)=37 and charge three, automatically all single, whereas a second double would remain −2 or decrease. Thus an eligible marked C has a unique p.

## Disjointness of edges

The positive shore of u is independent on this face by the [234 positive-path switch](2026-12-21-234-positive-path-switch.md) and the [raw135 cell inventory](2026-12-21-337-missed-pentagon-135/README.md). Its negative row is d_N(z)=d_P(z) at each negative site. Consequently its 28-vertex negative shore has 24 edges: the six independent positives see eight negatives each, and the sum of these 48 incidences is twice the negative edge count. Negative squares on u are vertex-disjoint by the [induced-cycle inverse theorem](2026-12-21-337-negative-hexagon-exits.md). The [triangle switch](2026-12-21-triangle-switch-moments-sharpened.md) says each negative triangle is an isolated component, so none of its edges is used by any of the cycles below.

A negative square S cannot share an edge with any negative induced pentagon C of u, whether marked or not. Indeed R_S(u) is true337, and each exterior old negative z has value d_S(z), so hits at most one corner of S. If C overlaps S, every consecutive block of vertices of C outside S has length at least two (a singleton would see both ends of the block on S). Each block contributes two exterior positive ends of R_S(u), so there is only one block. A block of length two gives adjacent positives, impossible. A block of length three gives two positive ends and a zero middle (it cannot be a third positive), making a common zero of the two positives and thus a true026 by [the unit transfer](2026-12-20-unit-26-37-transport.md). Hence at least four of C's vertices are outside S; the intersection has at most one site.

Nor do two different marked pentagons share an edge. If they have the same p they are vertex-disjoint by the [full induced-cycle inverse theorem](2026-12-21-337-negative-hexagon-exits.md), applied to the negative singles of u−d_p. Otherwise let their unique blind positives be p and r. If xy were a common edge, then both of x,y miss p,r, and at most one positive can be a common neighbor of the adjacent pair x,y. Hence
```
                  d_N(x)+d_N(y)=d_P(x)+d_P(y)≤4+1.
```
A shared endpoint therefore has negative degree exactly two. Its second neighbor is forced into both pentagons, giving at least three common vertices. If exactly three vertices are shared, the two cycles have at most two common edges (three vertices of an induced pentagon span at most two), so their seven-site union W has at least eight edges. But u+1+D_W has charge zero and squared norm 138−14e(W): for e=8 this is 26, for e=9 it is 12, and larger gives negative. A neutral norm-12 field is impossible; raw026 would either be unit or pivot to unit121, both excluded. If four vertices are shared, they form the same induced four-path in both pentagons, and the two remaining vertices see both its ends. These two vertices plus the two nonadjacent path ends form an induced negative square (the two extra vertices cannot be adjacent, having the two ends as common neighbors). This square shares edges with the original pentagons, just excluded. Five shared vertices give the same induced cycle and, by unique labeling, the same mark. This exhausts all intersections.

It follows that the 4Q, 5M, and 3T edges counted on u are all distinct. This proves the bound.

## Pooled 337 demand

Let C4_both denote actual negative 337 square flags meeting both positive roots, C5_miss the actual negative pentagon flags missing a positive root, and C5 the count of all actual negative induced 337 pentagon flags. The unit234 inequality yields
```
        4 C4_both + 5 C5_miss + 3 Σ_{unit234} T ≤ 24 U234 .
```
Combining with the [unit135 joint budget](2026-12-22-135-negative-triangle-pentagon-budget.md), 5(C5−C5_miss)+3 Σ_{unit135} T≤15U135, and the [physical triangle identity](2026-12-21-triangle-switch-moments-sharpened.md) 11J=Σ_{unit135} T+Σ_{unit234} T, gives
```
               4 C4_both + 5 C5 + 33J ≤ 24 U234 + 15 U135 .
```
In the further absence of unit024 the 15 becomes 14. Here J counts charge-four cost-44 fields. With the [independent at-most-five blind-square lemma](2026-12-22-337-five-blind-square-budget.md) one can replace 4 C4_both at left by 4 C4 and add 20B at right, where B counts true337s. None of these prices, by itself, excludes the full rank-38 case.