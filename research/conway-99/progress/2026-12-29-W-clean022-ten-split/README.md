# Real private-site packing on the actual 022 roots in W

Zhang, Yongxian

In the rank-38 five-family face W (018,125,127,230,337), let a7 count unordered 018 line pairs of absolute scalar product seven, let L22 count actual unoriented 022s, F the number of unoriented genuine Fano axes. Then
~~~
a7 <= 10 L22 + 126 F.
~~~
This is not an unconditional per-root cap of ten. More precisely the sum of (m_X−10)_+ over actual 022s X is at most 126F, where m_X is its number of unordered 018 splits. An 022 with two edges on each shore instead admits at most *eight* mutually compatible splits as defined below. The two-edge result does not require the absence of 230.

**Actual intersections.** Fix an orientation of X. Write each pair as X/2±u_i. On the 22 single sites of X exactly one parent takes the sign of X. At X-zero sites the two fields can be opposite; their common support there is R_i. Since both parents have eighteen support sites, R_i has (36−22)/2=7 vertices. Its induced graph is bipartite by sign, because both genuine 018 shores are independent. Its degrees are at most four. The physical co-degree bound is two for each pair on one shore.

In W every two splits of X give a (22,22,28) box by the [actual 022 split classification](../2026-12-29-022-sixteen-split-cap/README.md). Thus the two fields u_i±u_j have norms 22 and 28, up to order. The shorter must be unit, since translating a double would give charge one below norm 21. On X, both are 0 or ±1 as each u contributes a half. Off X, a double of either occurs exactly at common private sites, in one or the other transverse according to relative signs. All such doubles must therefore occur in the **long** 028 direction. Conversely every double of that direction comes from such a common private site. The long 028 admits two 018 splits (the four corners of the box), so [the nonunit correction](https://github.com/mxym/math/commit/e7c7294873afeecfe0ef9b4551818bf4becd6bd6) gives exactly two opposite doubles when it is nonunit, otherwise none. Thus each pair of splitting columns either has disjoint R_i or intersects in exactly the two physical doubles of the nonunit 028.

Call the latter unordered pair bad at X, and let b_X count bad pairs there. Every nonunit 028 with any 018 splitting has one of at most 21F possible unoriented marks; each 028 on W has at most three splits in total by [the nonunit three-split cap](https://github.com/mxym/math/commit/c48751154f1bc29a4eaa79fd42d55cc658ec4660). Its unordered pairs of distinct splits therefore give at most three boxes, with no orientation factor. Each box counted here has two distinct perpendicular 022 directions and is counted once at *each* of these. (Given its two splits at the 028, the other directions are the sum and difference of the two centered vectors; conversely they reconstruct the box up to signs.) Consequently Σ_X b_X<=2·3·21F=126F.

**At most ten disjoint R.** Write e for the number of internal edges on each X shore (equal by AX=−4X), k_v for the same-sign internal degree at v in supp X. An X-zero site z has equally many neighbors in either shore; write T_z for that common number. Counting incident edges out of the eleven positives, and common neighbors of their distinct unordered pairs, gives
~~~
Σ_z T_z=110−4e,     Σ_z C(T_z,2)=44−9e−Σ_{v in supp X} C(k_v,2).
~~~
For the latter, all 55 positive-site pairs have 110−e common-neighbor tickets, with an edge paying one less; positive sites consume Σ C(k_v,2), negative sites consume Σ C(4+k_v,2)=66+8e+Σ C(k_v,2) on the negative shore. Since C(T,2)>=T−1 also at zero, these identities in particular give e<=2.

At any z in R_i, the two parents are opposite; each needs four opposite-sign neighbors and a same-sign neighbor is forbidden. Consequently all neighbors of z on either X-shore must be assigned to the parent which can see that sign. Its number of neighbors in R_i is 4−T_z. Therefore
~~~
Σ_{z in R_i} T_z=28−2e(R_i) >=10 .
~~~
Here a bipartite seven-site graph with each sign independent, maximum degree four and pair codegree at most two has at most nine edges. At nine edges the two shore sizes are 3,4, each of the three rows has degree three, and the four column degrees are 3,2,2,2 (exact enumeration prescribed below). Hence T-values on such R_i are 1,1,1,1,2,2,2. More generally Σ_{R_i}C(T,2)>=3 by the preceding mass bound and seven sites.

If eleven R_i are disjoint, they cover all 77 X-zero stations. Their T total is at least 110, so e=0, and all eleven sets must be nine-edge equality cases. Their combined second moment is 11·3=33 rather than the required 44 when e=0. This rules out eleven; larger disjoint families do not fit in 77 sites. When e=2 the full second moment is <=26; nine disjoint R would cost at least 27, so the clean bound here is eight.

Finally delete one endpoint of each bad pair, discarding at most b_X distinct columns and leaving disjoint private sites. Thus m_X<=10+b_X (or 8+b_X in the two-edge stratum), and Σ_X (m_X−10)_+<=126F. As Σ_X m_X=a7 this proves the announced inequality. If K2 denotes the number of genuine 022 axes with exactly two edges on each shore then also a7+2K2<=10L22+126F. No estimate here treats a finite color or a fractional allocation as an actual field.

Run python3 -IB verify.py for the finite seven-vertex arithmetic.
