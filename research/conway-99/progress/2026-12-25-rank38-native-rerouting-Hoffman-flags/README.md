# Free short rerouting of real 034/048 sums, and at most four Hoffman–020 flags per unit 228

Zhang, Yongxian

## Setting

On the four-absence rank-38 face (no neutral 016 or 024, no positive-charge 121 or 337), use actual unoriented true 026 lines in one original norm-5 residue bin, oriented to the same residue. The earlier [physical forest inventory](https://github.com/mxym/math/commit/e8a53e5888f42293b99db1af55f0da4c8eb3bce5) contracts half squared radii 14 and 21, allows one r42 edge per genuine 020, then charges remaining single-splitting ordinary cost-34 and cost-48 sums. Process the 34 layer **before** the 48 layer. This note removes whole classes of those receipts and pays others using **true unit 228** with positive charge counted once, not all high norm-42/70/84 shells.

## 1. Physical rerouting, not just a nearby sum

Let h=x+y be a real pair sum. Suppose an integral original-native neutral d of square 28 or 42 reduces h to an ordinary neutral sum q=h−d of square 20 or 34. No assumption about which station produced d is necessary. Each x·d is a multiple of seven with |x·d|≤d²/2, since both x±d are integral neutral lifts of the same original residue as x and hence have square ≥26. Likewise for y. If x·d=d²/2 then x'=x−d has square 26; no G121 makes it a genuine signed-unit 026. The actual edges are x to x' (r14 or 21) and x' to y, whose sum is q. The latter edge is r42 for q²=20 and r35 for q²=34. Its vertices are distinct since equality x'=y would give q²=104. The sign of d here is fixed by h−d; exchanging x,y is harmless.

Below the two endpoint products with d are in units of 7; unordered lists are complete.
| h²→q² | d² | endpoint products | effect in the forest |
|---|---:|---|---|
| 34→20 | 28 | (1,2) | free via r14 then r42 |
| 48→20 | 28 | (2,2) | free via r14 then r42 |
| 48→34 | 28 | (1,2) | free via r14 then r35 |
| 48→20 | 42 | (2,3) | free via r21 then r42 |
| 34→20 or 48→34 | 42 | (1,3) or (2,2) | free in the first case; **not declared free** in the balanced second case |

Indeed 2h·d=h²+d²−q². In each free case the indicated endpoint attains its individual maximum, so the original pair is already connected by edges from earlier layers. If q²=20 the old one-representative theorem applies even if the particular r42 edge was not selected. A free 034/048 axis contributes no extra charge regardless of how many such sums are near one q.

## 2. Three actual ternary station systems

For native u let t_u(z)=z·u/7 for neutral z. It is integral: original-native charged fields are represented by the indicated charge's station sum plus a neutral native difference, and z·d_i=7z_i. On genuine 026 endpoints all the following are in {−1,0,1}: **every** native charge-one cost-23 field, **every** original-native Hoffman cost-22 field, and **every** native charge-three cost-39 field (not just 99 literal vertices or 231 literal triangles). For cost 23, height two or more would produce absolute charge one with cost at most 21, impossible with G121=0; for cost 39 it would produce absolute charge three with cost at most 37. At cost 37 it is excluded by G337=0. At lower cost in the same contact congruence the next possibility is 23, less than the absolute charge-three floor 33. For cost 22 the field w_K=−1_K is a Hoffman 22-coclique; a true 026 has only 13 sites of either sign, so its integral height has absolute value ≤1. On any true 020 q all three systems are ternary even without the two absence assumptions: at height two the three reduced costs are 15,14,31, below their respective charge floors 21,22,33. Ordinary h=x+y therefore has heights at most two in absolute value.

For i∈K, w_K+d_i is a real native charge-three cost-39 field: u·d_i=7u(i)+2c(u) and d_i²=23. Hence for either a genuine 020 or a genuine 026 z, t_K(z)=+1 forces every z_i on K to be nonpositive, since t_{w_K+d_i}(z)=t_K(z)+z_i. Their sum is −7, so exactly **seven are −1 and none are +1**. Reverse the signs for t_K=−1. Two distinct native Hoffman blocks intersect in 1 or 8: their neutral native difference has square 44−2|K∩L|, a positive multiple of 14 at least 28.

For h34, if t_K(h)=+2 and t_L(h)=−2, intersection 8 is impossible (subtracting w_K−w_L of square 28 would give square 6); intersection 1 gives a genuine 020 instead. If t_K(h)−t_L(h)=3 and they intersect in 8, the resulting 020 connection is **free** by §1. For h48 the gap four at intersection 8 is free by the same argument. At intersection 1 (d²=42) gap four is the balanced case, so for h34 we need a real payment.

## 3. Global price of real Hoffman flags on 020

Let I be the number of pairs (an unoriented genuine 020 line q, a native Hoffman K) for which |w_K·q|=7. Then
```
I ≤ 4 G228_unit .
```
Proof: orient q uniquely by w_K·q=7. By §2 K contains seven negative sites of q, no positives. Hence f=w_K−q is a true oriented charge-two cost-28 **unit** field: it has three positive and twenty-five negative sites. K contains 15 of those 25 negative sites, seven of its zeros and no positives. Given f and K the source is uniquely q=w_K−f. Conversely every native K with this pattern gives a valid flag: w_K−f has square 22+28−2·15=20, w_K·(w_K−f)=7. We only need the upper bound.

Suppose one f had five distinct such inverse K's. Any two meet on at least 15+15−25=5 of its negative sites, hence intersect in exactly 8. On the 25 negatives let d_v count K membership. Then sum d_v=75 and sum binom(d_v,2)≤10·8=80. Thus sum(d_v−3)²≤10. At most five positions have d_v≤2: total deficit below 3 equals total excess above 3, and each unit of either costs at least one unit in the squared sum. These at most five sites cover every negative edge, because the two ends of an edge cannot lie in the same coclique, and two subsets of size ≥3 inside the five labels cannot be disjoint.

But a genuine 228's negative graph has no such five-vertex cover. For P the three positive sites, N the 25 negatives, Af=−4f−4·1 gives d_N(v)=d_P(v) on N and d_N(v)=8+d_P(v) on P. Thus e(N)=12+e(P)≥12. For any at most five sites V⊂N, sum_{v∈V}d_N(v)=sum d_P(v)≤5+sum_{v∈V}binom(d_P(v),2)≤5+2binom(3,2)=11, since two positives have at most two common neighbors. Contradiction. Five inverse K's are impossible, so the global inequality follows by summing over actual f.

## 4. Paying the balanced intersection-one receipts

Write J=C222 for the number of actual native Hoffmans, L for the number of unoriented real 020 axes and g=G228_unit. With q oriented to its bin's doubled residue sign, let a_q,b_q count its positive- and negative-height native Hoffmans, m_q=a_q+b_q≤J. For an h34 witnessed by two opposite extreme Hoffmans meeting in one point, q=h−(w_K−w_L) has square 20. Its heights on those two blocks are −1 and +1. Conversely a fixed oriented (q,K,L') in this relation determines h=q+w_K−w_L' uniquely. Thus the **number of distinct nonfree single-sum 034 receipts** which possess this kind of witness is at most
```
sum_q a_q b_q ≤ Phi(min(4g,JL),J) ≤ Jg,
Phi(i,j) = floor(i/j) floor(j²/4) + floor((i mod j)²/4)  (j>0);
Phi(0,0)=0.
```
Distinct witnesses need not give distinct axes; choose one witness per axis for this upper. The inequality follows by concentrating the total number of flags into bins of capacity J, since floor(m²/4) has nondecreasing increments. If g=0, these 034 receipts are absent altogether, independently of how many genuine 020s exist. The same zero-stock assertion is **not** made for all single-splitting 034s, all 048s or all r21 edges.

Consequently in the physical forest one may first discard all the free classes in §1, then give at most Phi tickets to balanced single 034s with the specified Hoffman witness. Single 034s without such a witness and single 048s not caught by §1, plus the previous unpaid native edge uses, still have to be controlled. This is a graph-wide price on actual source flags and eligible sums, **not a contradiction** of the four-absence face. It can be used at the [integer T≥11,375 threshold](https://github.com/mxym/math/commit/f0afba5411abf8a081163e16c6234d50d34a10b6), where low T forces J≥10. Increasing this stock is not by itself an exclusion.

**Replay:** `python3 -I verify.py` (standard library). The finite checker tests all two-endpoint saturation pairs, all charged reductions, the inverse occupancy inequality by complete multiplicity patterns, the five-cover budget and the capped sign-count bound. The arbitrary-graph proof above supplies the source and inverse maps.

