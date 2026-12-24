# A reversible uniform midpoint for distinct-second-positive common-slot 337s

Zhang, Yongxian

No rank or absent-type hypothesis. Suppose true 337s b,c share a good slot (p,Q) and have different second positives u,v. Assume their difference δ=b−c is signed-unit. This assumption is automatic when r=||δ||²/2≤12: a neutral double, after changing the sign if necessary and subtracting its station, yields charge −1 cost at most 2r+23−28≤19, below the charge-one floor of 21. At r≥13 (in particular r=13) we are **not** claiming that every difference is unit.

Use S,T for the positive and negative shores of δ. Their sizes are r; each has e internal edges because the signed row at a signed vertex has opposite degree four plus its own-shore degree. Unit differences require u∈S,v∈T and forbid a cross positive/negative disagreement. Root p is blind: on its entire closed star the two 337s agree. Put
```
h=A1_T−3·1_S−1,       g=b−h−d_p.
charge(g)=r−7,         g²=2r²−25r+103−14e,         g·δ=0.
```
Indeed (A+4I)h=2(r−9)·1 by A²=12I−A+2J and Aδ=−4δ. The cost of h is 2r²−25r+99−14e by expansion, using e(T)=e(S)=e and the 4r+2e crossed edges. Interchanging b,c changes h by δ and leaves g unchanged. One has b·h=26−2r from the sum of Ab over T (one original zero v, r−1 negatives) and sum_S b=1; b·d_p=13 and h·d_p=11−2r. These give the displayed cost and charge. On S∪T one has
```
g(i) = [i=u or i=v] − degree of i in its own δ shore.
```
The signed shore sums match, giving g·δ=0. Away from the signed support g is −1 at p, equals 2−j on Q and 1−j on N(p) minus Q, and is b+1−j elsewhere (j denotes the equal height into either shore). On the blind set Z, therefore, p is the sole negative. Given g and the unoriented δ, recover p and then b=g+h+d_p,c=b−δ; the two possible orientations swap b,c. There is no secondary-root or slot multiplier. Reducing modulo seven, its neutral projection g+(r−7)·1/9 has squared length (9g²−11(r−7)²)/9 ≡ (3−r)/9, independent of e.

**Shore-edge exclusions.** For r≥7 the cost is at least 11(r−7) by the absolute sum, or
```
7e ≤ (r−9)²+9.
```
In particular an actual such r=11 pair cannot have two edges in each 022 shore; r=12 cannot have three in each 024 shore; r=13 with unit 026 difference cannot have four in each shore. These are unconditional scoped exclusions, not exclusions of those whole neutral types. The previous radius-eight (68720c6a) and radius-nine (04821b9f) results are the first two cases of this same construction.

**r=10, e=1: raw 339, including both possible nonunit sources exactly.** The midpoint has charge three and cost 39. A positive double x can only occur in Q∩Z. Indeed on U the largest value is one, in positive height the upper bound in a nonroot common slot is one, and outside N[p] no original positive lies in the exterior. Subtract its station from g to get charge two cost 22; larger positive entries would contradict the same floor. Any charge-two norm-22 vector is −1_C for an actual independent 22-set C (its norm and negative sum agree exactly, and at a negative point the field equation forces independence). The pivot x is in C. Therefore g=d_x−1_C has no negative double or positive single. Every blind vertex of C other than x would have negative g, while p is a neighbor of x and not in the independent C. Thus C∩Z consists of x alone. Every blind neighbor of x has negative g, so N_Z(x) consists exactly of p. Also both second positives must be incident with their respective single shore edges (an isolated one gives a positive single g), and the other two endpoints of those two edges are exactly C∩(S∪T). This is a physical inverse given C and δ alone; do not multiply by 22 choices of x.

At a negative double y, W=g+d_y has charge four and cost 46, with y positive. Larger negatives would drop below the charge-four floor 44. At cost 46 the entire budget ΣW(i)(W(i)+1)=2 is consumed by y=+1. Hence W is a true 446 with unique positive y and its other nonzero entries all −1. W itself determines y and g, with no pivot choice. No other negative double can survive this shift, and the positive-double case above is disjoint. All other g are genuine unit 339 fields (three positives and 36 negatives). Consequently, writing L20,1 for the number of actual unsigned ordinary 020 lines of shore-edge count one, E10,1 ≤ L20,1 (U339 + U222 + U446) where the U terms count the indicated genuine fields with positive charge (U222 really counts the independent 22-sets). The U222 term may be reduced to the actual (C,δ) pairs with exactly one blind member x of C that is a leaf of the blind graph, and with the stated two precise endpoint contacts. No claim that this product is tight or numerically closes all r10 seats is being made.

**r=11, e=1 and r=12/13 at the largest remaining edge counts.** For r=11,e=1, g is charge four of cost 56. At a positive double x∈Q∩Z, g−d_x has charge three norm 35 and is unit: a nonunit with a negative double would give charge four norm at most 42 on adding its station, while a positive double is impossible already from the excess 35−33=2. Hence this is a genuine one-positive 335. Its unique negative in Z is x, since adding the neighbor correction changes p to zero and every other blind is nonnegative. This gives at most one originating pair per actual (directed 335,unsigned 022 edge-one line) for all of this subcase, without marking any negative of that 335. A second positive double would survive (all possible positive doubles lie in independent Q), contradicting the unit output. At r=12,e=2 and r=13,e=3 (the latter still assumes a signed-unit difference) the midpoint has respectively charge five cost 63 and charge six cost 74; a putative positive double would subtract to charge four cost ≤38 or charge five cost ≤45, below their floors 44 or 55. Thus Q misses all blind sites in those two cases. Negative doubles are not excluded by these last assertions. A universal numeric upper on all r=10..13 sources or on the full non-seven surplus is not proved.

```python
for r,e,c,T in [(8,0,1,31),(9,0,2,40),(10,1,3,39),(11,1,4,56),(12,2,5,63),(13,3,6,74)]:
 assert c==r-7 and T==2*r*r-25*r+103-14*e
 assert (9*T-11*c*c-(3-r))%7==0
for r,e in [(11,2),(12,3),(13,4)]:
 assert 2*r*r-25*r+103-14*e < 11*(r-7)
print("PASS uniform non-Fano exchange and actual short charge transfers")
```