# A pointwise angular price for signed-unit fields at their doubled-site lifts

Zhang, Yongxian

Fix an actual signed-unit neutral norm-28 field d for which all the angular products in question are multiples of seven (in particular a genuine native-zero d). Write s(b)=b·d/7. The argument below is rank-free. Let f run over unoriented signed-unit neutral −4 lines of fixed norm 2r. For each choose the sign with f·d=7j≥0, breaking a zero tie arbitrarily. Thus a positive-j line is counted exactly once; a perpendicular line is also counted once, rather than twice.

For every negative site x of f use b=f+D_x; also use −f+D_x for each positive site of f. Each b has positive charge one and cost 2r+9. Indeed D_x has cost 23 and f·D_x=−7 at a negative site. The selected site becomes +2, and no other site can exceed +1 because off the pivot D_x is either zero or −1. Consequently this is a global injection of all oriented marked sources: read the unique +2 pivot and subtract D_x. It does not require either signed shore to be independent. Write L_r for exactly this raw doubled-site subinventory. No unit positive-charge labeling is in it; it is not the entire raw charge-one shell.

For j≥1 the signed levels of the outputs are j+d(x) on the negative shore and −j+d(x) on the positive shore. Both expressions have a known weak sign because d is unit. Summing their absolute values gives
```
 2r j + Σ_{f−} d(x) − Σ_{f+} d(x) = (2r−7)j .
```
At j=0 the same sum is c(f)=|supp(f)∩supp(d)|. Therefore, with A_j denoting the number of input lines at positive level j,
```
 Σ_{b∈L_r}|s(b)| = (2r−7) Σ_{j≥1} j A_j + Σ_{f⊥d, unoriented} c(f).
```
A companion identity, when needed, is Σ_{b∈L_r} s(b)² = (2r−14) Σ_{j≥1} j² A_j + Σ_{all f, unoriented} c(f), by expanding squares in the same two shores. The factors for an original 014,016,020,022 in the first formula are 7,9,13,15 respectively.

**Exact angular inventory for 016 → doubled-pivot raw 125.** Here A_1=X(8,1) and A_2=X(8,2) in the positive-signed convention: there are no higher levels, since ||d−f||²=44−14j and a nonzero neutral integral field has cost at least 14. Write B_l for the number of these positive-charge raw 125 lifts at absolute product 7l, counting the indicated subinventory only. If j=1 let u_f count the conflicting sites with f(x)d(x)=−1. Then d−f has squared norm 30 and value ±2 on precisely those u_f sites. There is at most one of either sign. This is the [short doubled-site argument](../2026-12-21-neutral-cost-at-most-30-connected-unit-core.md); directly, if g=d−f has two +2 sites x,y, g−D_x−D_y has charge −2 and cost 24−14[x~y]. The adjacent case is below the absolute-sum floor 22. In the nonadjacent case the two pivot entries are −1, forcing absolute sum at least 26, again impossible; negate g for two negative doubles. Thus 0≤u_f≤2. On a j=1 line there are 7+u_f agreeing, u_f conflicting and 9−2u_f zero sites of d in the support of f. The agreeing sites give lift angle zero, the conflicting ones give absolute angle two, and the remaining sites give absolute angle one.

At j=2 the shortened field d−f has norm 16 and is signed unit. Hence all 14 overlaps agree, producing 14 lifts at absolute angle one. The other two sites give two lifts at absolute angle two. At j=0 there are c(f) lifts of absolute angle one and none at two. These three cases exhaust L_8, giving
```
 B_2 = 2A_2 + Σ_{j(f)=1}u_f,
 B_1 = 14A_2 + 9A_1 − 2Σ_{j(f)=1}u_f + Σ_{f⊥d}c(f).
```
In particular B_1≥14A_2+5A_1 and 2A_2≤B_2≤2A_2+2A_1. Larger raw-shell counts inherit the lower bounds, not the upper bound B_2 for this subinventory. This is a physical necessary relation; it does not force any 337 or imply nonexistence.
