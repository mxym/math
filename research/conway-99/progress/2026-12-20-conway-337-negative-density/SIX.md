# Six tight negative sites: a unit 026 or a marked 121

Zhang, Yongxian

Let b be any charge-three cost-37 marking of a hypothetical Conway graph, with two positive sites and 35 negative sites. Write D=3I−A. Any six negative sites S span at most seven edges, by the cost formula and the short neutral bound in the [seven-site result](README.md). Suppose there are exactly seven. Put
```
u=b+D1_S+1.
```
This is neutral of squared norm 26. Exactly one of the following holds:

1. u is signed unit (an actual 026).
2. u has just one doubled coordinate: −2 at a site z that was **zero in b**, with exactly three neighbors in S. The field u+d_z, d_z=De_z, is an actual 121 with z an isolated positive. In this case S is triangle-free, necessarily a theta graph consisting of three paths of lengths 1,3,3 or 2,2,3 between the same ends.

Thus, without unit 026, each seven-edge six-set in the negative shore has a unique three-contact zero of the original marking and produces a 121. Without both unit 026 and 121, **every six negative sites span at most six edges**. No rank or automorphism hypothesis is used. No seven-edge six-set is asserted to exist.

## If S contains a negative triangle

Write S=T⊔X, where T is that triangle. Its two exterior negative neighbors are nonadjacent, as proved by the [negative-triangle reflection](../2026-12-20-337-negative-triangles.md); each touches T just once. Counting the seven edges forces exactly two possibilities. Either X is a triangle and a single edge joins it to T, or X is a three-site path whose two ends, but not its middle, touch T. In the first case the single edge follows also from the fact that two adjacent exterior negatives cannot both meet T.

Reflect to b'=−b−D1_T−1. In the first case X is a triangle with b' values 1,0,0; in the second X consists of the two positives of b' and their common zero. The [two exact unit transfers](../2026-12-20-unit-26-37-transport.md) give b'−D1_X=−u as a signed unit. This includes all triangle cases, regardless of conditions elsewhere in the graph.

## If S has no triangle

Every triangle-free five-set in the graph spans at most five edges: six would attain Mantel's bound by K₂,₃, violating the two-common-neighbor bound. Thus S has minimum internal degree two. It cannot have an internal degree-four vertex: its four neighbors would be independent, and the remaining site can join at most two of those four. A degree-five vertex in a triangle-free six-set leaves only a star. Therefore exactly two sites have degree three and four have degree two. The graph is connected. Suppressing degree-two chains gives three internally disjoint paths between the degree-three sites: the only alternative would have two disjoint cycles linked by a path, impossible with only six sites and girth at least four. The three positive lengths sum to seven, and the two shortest sum to at least four, so the triples are (1,3,3) or (2,2,3). In either case, at least two of the degree-two sites are adjacent.

On S, u=3−deg_S; outside S, u_y=b_y+1−d_S(y). Every exterior negative sees at most one site in S by the [seven-negative density theorem](README.md); none gives a doubled entry. The only possible positive double is at an original positive p missing S. If this happened d_p−u would have charge one and cost 23+26−28=21. Its independent negative shore would contain all four degree-two sites of S, including an adjacent pair. This excludes positive doubles everywhere.

If any u_z≤−2, the field u+d_z has charge one and cost 49+14u_z. Since all charge-one fields have cost at least 21, u_z=−2; this gives the signed-unit 121 field v=u+d_z. There cannot be a second negative double since adding d_z does not increase any other coordinate. Also z is an isolated positive of v: a positive neighbor in v would have value 2 in u, already ruled out.

It remains to prove that z cannot be an original positive. Such a positive p would have exactly four neighbors U in S. The four U induce at most two edges (the neighborhood of p is seven separate pairs); its two-site complement V within S has at most one edge. Each vertex of V has at most two common neighbors with p, so there are at most four U–V edges. All three bounds are attained to give seven edges. Thus U induces two edges and its four internal-S degrees sum to eight, so all four are degree two in S. In the 121 field v they are four zeros adjacent to p. But an isolated positive of a 121 sees six negatives and eight zeros. Its six negatives are independent, consuming six different pairs in its neighborhood; among its eight zeros there is exactly one edge, not the two on U. Hence z was never positive in b, and is necessarily a zero with exactly three S-neighbors.

All field changes in the statement are ordinary site translations, constant folds, or negations, so they preserve eligibility in a fixed maximal extension whenever the initial field is eligible.
