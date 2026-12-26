# The common-station family has size at most 63, with original 221-coordinate consequences

Zhang, Yongxian

On the rank-38 face J=4, U=δ=0 of [the common-station theorem](https://github.com/mxym/math/commit/1db54c83b764e3c5278ef40e4742beb651abe327), the genuine original-native 123 population satisfies **S≤63**. Ordinarily signed true 123 fields all take +1 at the physical center p and have at most one positive neighbor there. No ordinary mark absences are required for this cap.

In the additional no016/no024 face the original 221-column certificate consequently gives M≥12,907 on this specific J=4,U=δ=0 subcase, well above the preceding whole-no016/no024 price 11,683. Splitting off the other four integer alternatives and using their own original certificates now gives **M≥11,685 on all of no016/no024**, allowing genuine 026, 121 and 337. This is not a contradiction for all M or all primary branches.

## Positive-neighbor groups

Write C for the m fields having no positive neighbor of p, and A_q for the r(q) fields positive at the specific q adjacent to p. The A_q are pairwise disjoint; S=m+Σr(q), on the fourteen q. Whenever A·B=9, choose a positive double coordinate u of one oriented difference, possible since the native unit 028 stock U=0. In that orientation A−B=d_u+Z, Z is genuine 123, and u∼p by evaluating at p. Thus a product 9 needs one endpoint positive at a neighbor of p and the other negative at the same neighbor. Within C it cannot occur. It cannot occur within A_q either because the positive neighbor of both is the same q where they agree. There is also no product −5 within A_q: A+B−d_p would be a 339 with value +3 at q, which is impossible (a 339 with a positive triple after our sign change would shift to a charged field below its cost floor, or directly use the proved 339 shape). The product −12 is excluded throughout the common-station face. Hence all distinct fields in A_q have product exactly 2; distinct fields in C have product at most 2.

For clarity, use ordinary coordinate inner products. The squared norm of the orthogonal component on the space spanned by the constant and point evaluation at p, for any mean of these fields, is exactly 3. Adding the evaluation at q gives squared norm
~~~
3+(7s+1)^2/20
~~~
when that mean has value s at q. In fact the −4 eigenprojection is P=(3I−A+J_all/9)/7; the two-by-two minor has diagonal 4/9 and off-diagonal −8/63. The charge-mean constant is 1/9 at each coordinate, the p-only projection is (1+2d_p)/7 (hence q value −1/7), and the added squared evaluation length after projecting away p is 20/49. Polarization for two means with q-values s,t gives 3+(7s+1)(7t+1)/20. Consequently m≤21 (its mean squared norm is at most 2+21/m), and r≤5 since 2+21/r≥31/5.

At r=5 the five-field sum is exactly F_q=1+2(d_p+d_q), not just an inequality: this vector lies in the projection span and has the required p,q values, and equality leaves no perpendicular component. For any genuine B outside A_q,
~~~
# {A in A_q: A·B=9} − # {A in A_q: A·B=−5} = 1+2B(q).
~~~
Indeed F_q·B=17+14B(q), while the five baseline products 2 sum to ten. In particular every B in C must be negative at q, or else a product 9 is forced with such a B, impossible if B(q)=0. If there is any five-group then m≤7 by the same two-point lower bound 24/5 on the squared norm of the C mean at s=−1.

There cannot be two five-groups at nonadjacent q,t in N(p). At t the sum F_q is −1; as all its summands are nonpositive at t, there is exactly one A* in A_q negative there. Symmetrically four of the five members B of A_t are zero at q. Every such B has positive excess one with A_q, so must achieve a product 9. Its only possible opposite pivot is t, hence the neighbor must be A*. But A*(t)=−1, so against A_t its excess is −1: four products 9 among five cannot be compensated. Thus any two five-groups must form a matched pair in the link of p and there can be at most two. If there are two, all C fields are negative at both their adjacent pivots and hence belong to mate pairs on that single edge. Fields on different such pairs have product 9 by the [physical-edge mate theorem](https://github.com/mxym/math/commit/d2de89bb966d4c2e788d87da508e5239c569de46), which is impossible within C. Therefore m≤2 in this case.

## A local cap and physical accounting across the link

Fix q. Let l be the number of members of C with value zero at q. Their products with members of A_q are ≤2 (for 9 the sole possible positive pivot would be q). Let F and G denote the two group sums. The perpendicular squared lengths after projecting away the constant, p and q are 21r(5−r)/5 and at most 21l(20−l)/20; the nonpositive cross product of the perpendicular residuals is at most −7rl/5. Cauchy gives, when rl>0,
~~~
4rl ≤ 9(5−r)(20−l).
~~~
The separate bound l≤20 follows from s=0 for the C subfamily at q, including when r=0. Thus the caps at r=0,1,2,3,4,5 are 20,18,15,12,7,0. The 7 at r=4 improves to 6: if l≥7 take seven of them and all four A_q. The ordinary-sum − or + sign here matters. For Z=2F+G, the coefficient sum is 15. All the contributing off-diagonal products are at most 2; hence Z²≤2·15²+21(4·4+7)=933, Z(p)=15, Z(q)=8, Z·d_p=75, Z·d_q=26. Then V=Z−5d_p−3d_q−2·1 has sum +55 and V²≤43 by d_p²=d_q²=23, d_p·d_q=−5 and d_p·1=d_q·1=−11. It is integer, so V²≥|ΣV|=55, contradiction.

Each B∈C has exactly two negative neighbors of p by its affine row and is zero at the other 12. Hence Σ l(q)=12m. With c=(20,18,15,12,6,0), every physical distribution therefore satisfies
~~~
Σ_q min(m,c[r(q)]) ≥ 12m .
~~~
The 14 entries r(q) range from 0 to 5, and the number of 5s is at most two (at most one if m>2, zero if m>7). A tiny over-relaxing integer DP retains only (# fives, total zero capacity) and maximizes the sum of r. Over m=0,...,21 the largest permitted S values are
~~~
58,59,60,60,61,62,63,63,58,57,57,57,58,57,56,53,50,47,44,41,38,35.
~~~
Thus S≤63; no formal tuple is asserted realizable.

## Original global pricing

D=G016/2, L24=G024/2, M=G026/2+G337 in ordinary axes. Assuming D=L24=0, the following exhaustive covering uses only truthful integer branches (overlap is harmless). For J≥5 or J≤3 use their integer rows; when J=4, either U≥1, δ≥1, or U=δ=0. The latter implies G014=0 by the published [native four-spread Fano obstruction](../2026-12-21-native339-empty-Hoffman-four-six/README.md) and permits 63−S. Verified integer costs:
~~~
J≤3                    M ≥ 11700    (101 exact rows)
J≥5                    M ≥ 11686    (106)
J=4,U≥1                M ≥ 11685    (113)
J=4,δ≥1                M ≥ 11686    (113)
J=4,U=δ=0              M ≥ 12907    (96)
~~~
The checker starts from the exact hash-pinned original 221-column chart used in the [first spread price](https://github.com/mxym/math/commit/9576853f8925f7dbff7505f3ec96993de83ea7c1), not a conditional projection or floating feasibility status. The integer tangent (2k+1)J−k(k+1)≤J² is applied globally at k=4 or 5 where marked. Run python verify.py source.zip base.py receipt.json.gz. A floating angular solver is not used in verification.


The compressed receipt is provided as `receipt.json.gz.b64`; decode with `base64 -d receipt.json.gz.b64 > receipt.json.gz` before replay. Use the pinned published ZIP and base Python from the [spread price reproduction instructions](../2026-12-26-rank38-spread-price-11683/README.md). Independent cold replay passed all five price systems and all 22 local population capacities.
