# Contact moments for the negative shore of a 337

Zhang, Yongxian

Let b be a signed-unit 337 on a hypothetical SRG(99,14,1,2). Its two positive vertices p,q are nonadjacent and each sees ten of its 35 negatives N. The other 62 vertices Z are zeros. A negative vertex i sees exactly 2+η_i negatives, where η_i=[i~p]+[i~q]. All statements below hold with no triangle-count or rank assumption.

**Theorem.** Twelve negative vertices span at most sixteen edges. Eleven negatives span at most fourteen edges. More generally the negative-edge upper bounds at sizes 17, 18, 23 and 29 are 22, 24, 30 and 38 respectively. Five negatives span at most five edges.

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

## The multiple-mark transform, including eleven at fifteen

For every integer t, f=t(b+1)+D1_S has charge r−6t. Since ||b+1||²=70 and D(b+1)=7b−5·1 takes the value −12 on S, we have the framework
```
||f||²=70t²−24tr+21r+2r²−14e.
```
This also gives a shorter independent exclusion at (12,17). The following table gives the first forbidden number of edges; higher densities decrease the displayed squared norm by fourteen per edge.

|r|e|t|charge|squared norm|
|---:|---:|---:|---:|---:|
|11|15|2|−1|15|
|12|17|2|0|6|
|17|23|3|−1|19|
|18|25|3|0|10|
|23|31|4|−1|19|
|29|39|5|−1|15|

Nonzero neutral integral fields have norm squared at least 14 ([short shells](../../unpublished-neighbor-sieve/short-shell-moments.md)); neither 6 nor 10 can reach zero by subtracting 14. For completeness, a charge −1 field g of cost at most 19 cannot exist. Its sum is 11, and ∑g_i(g_i−1)/2≤4. Any site with g_i≥2 would require neighbor sum 2−4g_i≤−6, even though the total available negative mass is at most 4. Thus there are no positive doubles. If all negatives are units, let k≤4 count them. Each of the 11+k positive sites needs two distinct negative neighbors, but all pairs of negatives permit at most k(k−1) common neighbors, less than 11+k. If a −2 occurs, at most one other negative site, a −1, is available; there are 13 or 14 positives and each must see that −2. The neighbor sum at the −2 would then be at least 12, not the required 10. More negative entries cost more than four. This proves all six bounds.

There is also an exact transfer, **not an exclusion**: if (r,e)=(15,20) or (21,28), take t=3 or 4 respectively; the charge is −3 and the cost is 35. The output is unit, with 34 positives and one negative. Its sum is 33 and ∑f_i(f_i−1)/2=1, so the only alternative would be one positive double and no negatives, incompatible with neighbor sum −2 at that double. In particular, in the absence of 335 those two edge counts are excluded (the preliminary integer moment bound excludes any greater count). No 335 absence is assumed in the unconditional bounds.

## Five negative vertices

If triangle-free, six edges could only be the extremal K₂,₃ by Mantel, contradicting the graph's common-neighbor bound. If a negative triangle is present, each exterior vertex has at most one neighbor on it by λ=1. When both remaining negatives touch it they are the two positive vertices of the [reflected 337](../2026-12-20-337-negative-triangles.md), so are nonadjacent. In all cases there are at most five edges.
