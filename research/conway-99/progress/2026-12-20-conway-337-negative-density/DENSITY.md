# Contact moments for the negative shore of a 337

Zhang, Yongxian

Let b be a signed-unit 337 on a hypothetical SRG(99,14,1,2). Its two positive vertices p,q are nonadjacent and each sees ten of its 35 negatives N. The other 62 vertices Z are zeros. A negative vertex i sees exactly 2+η_i negatives, where η_i=[i~p]+[i~q]. All statements below hold with no triangle-count or rank assumption.

**Theorem.** Twelve negative vertices span at most sixteen edges. Eleven negatives span at most fifteen, and attaining fifteen forces a union of components of the negative graph and exactly four neighbors of each positive. Five negatives span at most five edges.

## One integer moment inequality

Write S⊆N, r=|S|, e=e(S), x=|N(p)∩S|, y=|N(q)∩S| and z=x+y. For a vertex i put h_i=|N(i)∩S|. The sums of h over the four groups {p,q}, S, N\S and Z are respectively z,2e,2r+z−2e and 12r−2z. Also A²=12I−A+2J gives ∑h_i²=12r+2r²−2e. If B(n,t) denotes the minimum square sum of n nonnegative integers of sum t, and t=an+b with 0≤b<n, then B(n,t)=na²+(2a+1)b. Negative sums are impossible. Thus
```
x²+y²+B(r,2e)+B(35−r,2r+x+y−2e)+B(62,12r−2x−2y) ≤ 12r+2r²−2e.
```
For r=12, e≥17 the only allowed triples (e,x,y) up to exchanging the positives are (17,4,6),(17,5,5). For r=11, e≥15 the only possibilities are listed by the elementary loop in profile.py. In particular z is 8 or 9. This finite arithmetic involves at most 66 choices of (x,y) per (r,e); no graph generation is used.

## Ruling out seventeen edges on twelve negatives

Let D=3I−A, d_u=D1_{u}. The field w=b+D1_S+d_p+d_q+2·1 has charge r−13 (i.e. Aw=−4w−2(r−13)·1) and
```
||w||²=315−17r+2r²−14(e+x+y).
```
This follows by expanding with D²=7D+2J, Db=7b+6·1 and D1=−11·1. At a possible (12,17) tuple, z=10, so 2r+z−2e=0: there is no edge from S to the other negatives. Thus for i∈S, h_i=2+η_i and w_i=4−h_i−η_i=2−2η_i. At least one i has η_i=0, since ∑η_i=10<12. But w is of charge −1 and squared norm 21, so it is signed unit by the [cost-21 classification](../../unpublished-neighbor-sieve/shared-norm-18/cost21-hoffman-edge.md), in contradiction to w_i=2.

## Eleven at fifteen

For r=11,e=15 put v=b+D1_S+2·1. It has charge −4 and squared norm 58. On a positive p, v_p=3−x. Hence ||v+d_p||²=107−14x and this field has charge −3. If x≥6 the norm falls below its absolute coordinate sum, 33. If x=5 the cost is 37; a ±337 is signed unit by [cost-37 classification](../2026-12-20-unit-26-37-transport.md). There is a site i∈S seeing neither positive because z≤9<11. Its internal S-degree is at most two. Consequently (v+d_p)_i=4−h_i≥2, again a contradiction. Both x and y are at most four. The moment inequality then forces x=y=4; the negative cut 2r+z−2e is again zero.

For this last possibility, let c denote the number of S sites seeing both positives. On S the counts at degrees 2,3,4 are 3+c,8−2c,c, respectively. The zeros have total S-contact 116. Substitution into the same square-moment identity gives ∑_{i∈Z}(h_i−1)(h_i−2)/2=2−c; thus all zero contacts are at most three and exactly 2−c of the zeros have zero or three contacts. This is a necessary boundary profile, not existence of a fifteen-edge example.

## Five negative vertices

If triangle-free, six edges could only be the extremal K₂,₃ by Mantel, contradicting the graph's common-neighbor bound. If a negative triangle is present, each exterior vertex has at most one neighbor on it by λ=1. When both remaining negatives touch it they are the two positive vertices of the [reflected 337](../2026-12-20-337-negative-triangles.md), so are nonadjacent. In all cases there are at most five edges.
