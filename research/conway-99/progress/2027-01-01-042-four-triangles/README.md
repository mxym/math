# Four monochromatic triangles on one shore of a genuine 042 leave at most one leaf

Zhang, Yongxian.

In any SRG(99,14,1,2), let W be an integral signed-unit, neutral real −4 field of squared norm 42. Each shore has 21 sites. If one shore contains t triangles, of which l have a same-shore leaf, then
```
t ≤ 4,     l ≤ 3,     2t+l ≤ 9. 
If t=4, the union of those triangles has at most one edge to the rest of its shore.
```
No rank, original residue, palette or existence assumption on these fields is needed. Counting both shores of a **single oriented field** gives at most eight monochromatic triangle flags, six leaf flags, and 18 weighted flags when a triangle counts twice and its leaf counts once more.

**Five triangles give six positives in a charge-three field of norm 39.** Reverse W if necessary. The [rank-free monochromatic triangle lemma](../2026-12-21-native042-angles-and-337-no-triangle.md) says these triangles are vertex-disjoint and mutually anticomplete, each triangle constituting a whole component or carrying just one leaf. Write S for the union of k distinct positive triangles; it has s=3k vertices and s internal edges. With A the physical graph adjacency, D_S=(3I−A)1_S. Its coordinates are 1 at each vertex of S and −d_S(v) outside, where d_S(v) counts neighbors in S. The SRG equation A²=12I−A+2J gives
```
sum(D_S)=−11s,        ||D_S||²=21s−14s+2s²=7s+2s²,        W·D_S=7s.
```
A charge-a integral field satisfies AX=−4X−2a·1 and has sum −11a. Constant 1 has charge −9; D_S has charge s. If k=5 then Z=3W−D_S−2·1 has charge 3, sum −33 and squared norm 39. Consequently Σ Z(v)(Z(v)+1)=6, which permits at most three strictly positive coordinates. But the six positive W-sites outside S have Z(v)=1+d_S(v)≥1. Taking any five also excludes all t>5.

**Four triangles allow only a single exterior contact on this shore.** For k=4 put H=1+D_S−2W. Again H is integral of charge 3, sum −33 and squared norm 39. At each positive W-site outside S it equals −1−d_S(v). No value ≤−3 can occur: adding d_x=3e_x−Ae_x there produces charge 4 of cost at most 39+23+2(7·(−3)+6)=32, below its absolute mass 44. If H has two negative doubles at x,y, let e be their adjacency. Adding d_x+d_y gives charge 5, squared norm 57−14e and sum −55. For e=1 this is below 55. For e=0 both pivot coordinates become +1, whereas total squared norm minus absolute mass is only two: the two positives force Σ V(v)(V(v)+1)≥4. Thus at most one outside positive site touches S and its contact is unique. For t≤3 use l≤t; this proves all the per-shore inequalities.

**Stock consequence.** In the setting of the [old native 339 leaf-flag invoice](../2026-12-21-native339-double-leaf-042.md), the previously separated oriented flags include L=11380 isolated flags of literal sources and at least V=24Q₀+36Q_adj additional leaf flags. The same source inverse, disjointness and orientation convention apply. Any number C of distinct oriented 042s supporting these flags satisfies
```
8C ≥ L+V,        6C ≥ V,        18C ≥ 2L+3V .
```
When using them for the sign-symmetric unavailable stock, round up to the next even C and retain all earlier independent lower bounds (in particular 1898 in the cited face). The 8 is total marked triangles per **field**; it is not a bound on the total number of fields.

Run `python3 -IB verify.py` to recompute the charges, all norm terms, double-pivot budgets and the sharp envelope of the elementary count. The inequalities are physical incidence bounds, not a proof of nonexistence of W or of the graph.
