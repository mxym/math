# Every eleven vertices identify at most four 026s, even with 018 present

Zhang, Yongxian

The [eleven-pin theorem](https://github.com/mxym/math/commit/0a3471175f49747a46943fdaf467eabe4cae6115) gave at most three for no 018, and at most one on any eleven-set inducing three edges, even with 018. Here **any rank, any palette**, eleven sites allow at most **four** oriented true 026s positive at all of them. If the eleven span an edge there are at most **two**. Every fourfold set is an independent eleven-set disjoint from an actual maximum independent 22-set determined by the four fields. Only four half-squared distance arrays remain necessary; none is asserted realizable.

Use the notation Q,e,w,t(x),v and m of the linked theorem. The positive shores meet exactly in Q, since any twelve pins already identify one field. Write r_ij=26−y_i·y_j, the positive half-squared distance. There are always two distinct private positive sites for each source; no private positive site is positive in another. We have 8≤r_ij≤13, and two incident r=8 edges force the remaining distance to be at least 12 by the ordinary product cap four. Three pairwise r=9 distances are also impossible: two incident oriented differences would be **distinct** true 018s of product 9; this is excluded by the [ordinary 018 angle theorem](../2026-12-24-joint-high38/). Equal differences identify two sources; opposite incident differences put one source strictly between two other equal-norm sources. A cost-18 neutral difference is unit by the charge-one minimum. These conditions give sum of three distances at least 26: at most one is eight unless the third is at least twelve, and three nines cost 27. For m=3 we therefore have ||v||²≤182 whereas the eleven-pin norm inequality gives ≥186 for e≥1. Hence for m≥3 the pin set is independent.

Suppose m=5. At every exterior vertex h=v(x) lies in [−5,1]. If h=1 only one source is positive, and its own positive degree is at most two, so t≤2. If h<0 some source is negative, and it has at most six positives as neighbors, so t≤6. There are at most ten h=1 sites. For these integer domains the following inequality is checked directly (no graph search or numerical optimizer):
```
3h² ≥ −10+10t−10 binom(t,2)+13h−8th−2[h=1].
```
Sum the four moment identities of the eleven-pin theorem (e=w=0) to get ||v||²≥470. The exact expression ||v||²=26m²−2Σr then gives Σr≤90. Enumerate all assignments to the ten unordered pairs with r in 8..13, this sum cap, the two triangle restrictions above, and quotient by actual permutations of the five sources. Exactly two arrays survive, in lexicographic pair order:
```
8 8 9 9 12 9 9 9 9 8
8 9 9 9  9 9 9 8 10 10
```
Both have all r≤12. Thus no two sources have opposite signs at a site (otherwise the cost-at-most-24 neutral difference has a double and the usual station shift gives absolute-charge-one norm ≤19). Each private positive site is zero in all other sources. The line of y_i−y_j consequently identifies its unordered pair {i,j} among these actual sources by its nonzero private positive coordinates. In particular all the distance-nine differences give **distinct actual unoriented 018 lines**. For edges ij,kl the product of the oriented differences is r_il+r_jk−r_ik−r_jl, using r_ii=0. In each displayed array the graph of absolute-product-ten contacts among the distance-nine lines contains a four-cycle (checked explicitly by comparing common neighbors). This is impossible by the [all-rank physical C4-free theorem](https://github.com/mxym/math/commit/67c8c1a98fc222639ef01d9afb6f4de0818de38a). This proves the absolute cap four.

**The physical certificate forced by four survivors.** For m=4 the earlier moment gives ||v||²≥308, thus Σr≤54. The same literal triangle tests leave six four-source arrays. They all have r≤12, so the same private-site injectivity applies. The sole array of sum 52 has a forbidden four-cycle. For any other array put
```
u = 1 + (3I−A)1_Q − v .
```
This is an integral charge-two field, since a constant-one vector is charge −9 and 11 station columns have total charge eleven. It vanishes on Q: Q is independent and v=4 there. Outside Q it equals 1−t−v. Consequently
```
||u||² = Σout (v+t−1)(v+t−2) + Σout(v+t−1)
       = (||v||²−308) + 22 = 130−2Σr .
```
The sole sum-53 array gives a [universally impossible raw charge-two cost 24](https://github.com/mxym/math/commit/5893c4f7703fa7e6eb86c67030288ab11304e0e9). All four surviving arrays have sum 54. Now u has cost 22 and coordinate sum −22, hence is exactly minus the indicator of 22 vertices. Its charged eigen-equation says these vertices have no edges among them and each other site sees four. This real 22-set is disjoint from Q. This deduction does not assume that each such 22-set pays only one fourfold Q.

For all palettes the 11-set multiplicity caps by internal edges 0..4 are now respectively 4,2,2,1,1 (the last two by the earlier full-palette proof). The 78-deletion sum on each oriented 13-shore with e edges and w path components is at least 39/2+37e/4−9w/4, by the eight shore types in the linked proof. Thus at least 39T+37E/2−9W/4 distinct actual eleven-sets are used, where T counts true unoriented 026 axes, E sums their one-shore edge totals and W sums wedges over both signs. For no 018 use the earlier stronger price.

Run `python3 -IBu verify.py`; the checker uses only the standard library.
