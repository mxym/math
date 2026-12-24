# Full-angle basis graph: global triangle receipts, a radius budget, and actual 444/557 tolls

Zhang, Yongxian

Continue the one fixed real cross-root basis and notation of the [low-corner proof](2026-12-24-two-ended-reflection-receipt.md). Only surplus fields with actual 337 baselines at both eligible ends are considered (use the all-337 basis to cover every leftover doubly eligible field; do not combine central sets from different choices). For each central b with assigned baselines a_i,a_j record W=a_i+a_j-b. This is an arbitrary integral charge-three field, not necessarily signed-unit. Set t=(W²−37)/2≥−2, v_i=a_i-W, r_i=v_i²/2 and similarly for j. Each b determines one W, one edge ij of the simple graph for W, and the unordered pair i,j with W recovers b. The corresponding physical roots p_i,p_j differ. For every edge, v_i=b-a_j is blind on the entire assigned star of p_j and conversely, v_i·v_j=t, and 2W·v_i+v_i²=−2t.

## Simultaneous scope and exact budget

Let m_W be its edge count and n_W its number of participating baselines (each used within the same fixed actual basis). Over **all** W,
```
M = sum_W m_W,              2M = sum_(W,i) deg_W(i).
```
Here M counts the selected actual central fields. Group the neighbors j of i by their actual assigned root q=p_j. The entire opposite-root argument of the preceding proof works for EVERY W. It uses only v_i=b-a_j, equal 337 norms and the two real root slots. In particular r_i=23,...,28 implies deg(i)≤8,7,7,6,6,5 (use the sharper table when the number of double sites is known). For r_i=20,21,22 the excess beyond the number of attained opposite roots is paid by distinct real C-C comparisons of radius 9..12,9..11,9..10 respectively. These remain globally disjoint over ALL W, not just the shells 333/335/337. Only the automatic no-triangle statement in the preceding paper requires W²≤37.

An edge ij obeys r_i+r_j=r(a_i,a_j)+t≤41+t. In fact a_i+a_j has charge six and thus cost at least 66; the norm identity gives this inequality directly. Consequently each low-corner edge has at least one end with r≤19 (t=-2) or r≤20 (t=-1,0). For fixed i with r_i≥23 on those shells the other radius is ≤16,17,18 respectively. These are joint actual restrictions, not two stocks to add.

## Three actual roots, one triangle receipt

For a triangle ijk of the graph for W put Z=W+v_i+v_j+v_k. It has charge three and cost W² because the three single terms and three cross terms cancel. At each of the three distinct assigned roots, the other two v's vanish on the entire closed star. Z therefore agrees there with the corresponding actual 337 baseline. In particular Z has three entries +1 with the genuine actual four-zero-neighbor signatures, with exactly ten negative neighbors at each root. For t≤0 this is already impossible. At t=1 the cost is 39 and the sum is −33, so the three positives force Z to be unit with exactly three positives and 36 negatives. Thus it is a true fully eligible 339, not a formal shell count.

The map triangle→(Z,chosen unordered triple of actual roots) is injective globally, including as W varies. From these roots and Z read their four zero neighbors, hence all three assigned slots and their unique global baselines a_i,a_j,a_k. Then 2W=a_i+a_j+a_k−Z recovers W and the triangle. At t=1 Z itself suffices. For general t use only those triples of sites taking +1 with an eligible 337 closed-star signature (and pairwise nonadjacent, by the source edges). Their number for Z is at most binom(t+2,3) since its positive mass is at most (Z²+sum Z)/2=t+2; actual registration is preferable. In formulas, if T_W counts triangles and U339,3 counts truly fully eligible unit fields,
```
sum_(W:t=1) T_W ≤ U339,3;
sum_(W:t=t0) T_W ≤ sum_(actual Z of cost 37+2t0) #eligible root triples of Z.
```
For each W, 3T_W≥sum_i deg(i)²−n_W m_W≥4m_W²/n_W−n_W m_W, by summing deg(i)+deg(j)−n_W over edges. Use max with zero before pooling; the genuine triangle budget is shared across W and is not supplied anew to every W.

There is also a triangle-free part without ANY shell-stock cost at every t. Let Y=W+Z=2W+v_i+v_j+v_k. Direct expansion yields
```
||Y||²=148+2t−2(r_i+r_j+r_k)≥66,     r_i+r_j+r_k≤41+t.
```
Thus the subgraph on r_i>(41+t)/3 is triangle-free. For example at t=1,2,3 all vertices with r_i≥15 induce a triangle-free graph. Moreover no triangle at all can meet an edge with r(a_i,a_j)≥35: the third radius must fit r_k≤41−r(a_i,a_j) but is ≥7. This threshold becomes ≥34 for groups in which the third comparison is known not to have r=7 (e.g. genuine unanchored comparisons). The high-radius subgraph's edges and the triangle-free distant edges are subfamilies, not additive edge stocks.

The true complementary field K=−1−Y has charge three and cost 33+2D, with D=41+t−r_i−r_j−r_k. At D=0,1,2 this is truly unit 333/335/337. At each of the three registered roots p_i, W=b_jk on N[p_i] by the two blindness conditions. In particular W(p_i) is 0 or −1 since b_jk has the other two positives; Z(p_i)=+1. If K is unit then K(p_i)=−2−W(p_i) forces W(p_i)=−1 there. More generally every k-clique of contributing baselines obeys sum_i r_i ≤ 41+(k²−5k+8)t/2, by expanding the squared norm of charge-six 2W+sum_i v_i. Only necessary conditions are claimed.

## Resolving the repeated root at radius 22

Fix W,i with r_i=22 and two neighbors j,k with the same actual root q. Write b_j=W+v_i+v_j=a_j+v_i and b_k=a_k+v_i, and S_j,S_k for their respective zero-neighbor four-sets at q. Both sets are independent. The preceding proof gives d=r(b_j,b_k)≥9 and
```
r(b_j,a_k)=22+d≤28+h,   h=4−|S_j∩S_k|,
```
with h≤3 when d=9. Thus either d=10 with disjoint four-sets, or d=9 with intersection of size one (h has to be at least three). In both cases the two crossed sums coincide. Define the actual charge-four field
```
V=−1−b_j−a_k+d_q=−1−b_k−a_j+d_q .
```
A general crossed pair of unit 337s b,a at their common positive q has (−1−b−a) of charge three, value −3 at q and cost 115−2r(b,a). Adding d_q changes the cost by 23+2(−21+6)=−7. Thus V_q=0 and V²=108−2(22+d). On N(q),
```
V_x=−1_(x∈S_j)−1_(x∈S_k).
```

* At d=10, V²=44 and sum V=−44 force V=−1_H, a genuine charge-four, norm-44 field (444). Its 44-site H has four neighbors inside at each of its sites and eight neighbors at each exterior site; q is exterior. The two q-slots partition the actual eight-set N(q)∩H into independent fours. If that eight-set contains e matching edges of N(q), there are 2^e binom(8−2e,4−e)/2 admissible unordered bipartitions. Since N(q) consists of seven matching edges, eight positions force at least one complete edge. For e=1,2,3,4 the bounds are 20,12,8,8. There are 55 possible q per H: at most **1100** signatures per actual 444 field.
* At d=9, V²=46, sum V=−44. There is a −2 at the unique common site z of the two q-slots; this exhausts (V²+sum V)/2=1, so every other entry is −1 or 0. Thus −1−V is a true unit 557 whose unique positive is z. There are at most 14 choices q adjacent to z. The six neighbors of q with V=−1 must be partitioned 3+3 and z added to each half, hence at most binom(6,3)/2=10 signatures per q. If one of the six is the mate of z, zero signatures; otherwise with e inner matching edges the bound is 2^e binom(6−2e,3−e)/2, namely 10,6,4,4. Total at most **140** per actual 557 field.

These bounds apply to ALL unordered such pairs in their actual groups, not just the edges of the tree used for the degree-excess bound. Indeed V (or its 557 transform), q, and the unordered bipartition give the two actual q-slots, hence the two globally distinct baselines a_j,a_k. Subtract each from d_q−1−V to recover the opposite central field. Each of the two recovered surplus fields has unique designated baselines and W. Their common non-q designated baseline is i, and the common q is the root already given; equivalently their two distinct edges in that W-graph share only vertex i. This excludes any repeated counting between different i,q,W. Thus with n_(W,i,q) the group sizes at r_i=22,
```
sum_(W,i,q:r_i=22) binom(n_(W,i,q),2)
 ≤ 1100 * U444 + 140 * U557 ,
```
where U means actual positive-charge fields, not a formally folded or sign-doubled total. One may use the true per-field available partitions or the earlier disjoint C-C stock as an alternative upper bound on the same pairs. This is not an extra allowance on top of it. Since m−1≤binom(m,2), it also pays all repeated-root excess at r_i=22. There is still no numerical global upper bound below the rank-38 target from these restrictions alone.
