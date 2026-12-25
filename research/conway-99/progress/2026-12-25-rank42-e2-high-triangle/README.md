# No triangle of top-incidence (p=14) 022 pairs at a blank center

Zhang, Yongxian

**Status clarification.** This note gives an alternative native-field calculation, not a new endpoint exclusion. The existing [anisotropic residual-plane bipartition](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) already excludes every triangle of absolute-product-nine 022 axes, even at different centers or with p<14. Consequently the P=41 configuration is also empty here; no new 458 restriction on an actually surviving family results. See the [34-site shadow note](https://github.com/mxym/math/commit/ab2358729ca123f4ec90912bcfce8361df387d4c) for the nonvacuous individual and two-axis conclusions.

Work on the same selected rank-42, determinant-49, no-Fano, G333=412, unique-extra-123 endpoint as the [34-point shadow theorem](https://github.com/mxym/math/commit/ab2358729ca123f4ec90912bcfce8361df387d4c). At any vertex x form a graph on **all** the genuine, unoriented two-edge 022 axes with blank center x. Join axes if their absolute product is 9 and their 4/5 directed positive-shore incidence is p=14 (the larger of the three possible p values). **This graph is triangle-free.** Thus even if other pairs have arbitrary angles, among n such axes there are at most floor(n²/4) top-incidence pairs. This is an obstruction on groups, not an exclusion of a single p=14 pair or of the whole 4/5 or 412 interface.

## Simultaneous signs and signed shadows

In any family of mutually absolute-angle-nine 022 axes the signs can be chosen to make every product +9. Indeed, three signs of pair products with negative product could be switched to all negative. Then the three-axis sum would be a true nonzero neutral field of square 3·22−6·9=12, below the genuine neutral floor 22. Orienting every member toward one base axis therefore works. The remaining freedom is a global negation.

Let d_v=3e_v−1_N(v), D_P its sum over P, Z_i the support of q_i, J_i its 34-point shadow, h_i=D_(P_i)−3q_i+1. All spoke-to-spoke 4/5 intersections have no opposite signs. For each pair write t_ij=+1 if there are five common positives, −1 if there are four. Thus t_ij=sum over Z_i of q_j=sum over Z_j of q_i. Under simultaneous negation of the axes every t changes sign but p is invariant: it is defined by orienting that individual pair with four common positives. This definition need not coincide with the simultaneous orientation.

Using (3I−A)q_i=7q_i and (A−2I)Z_i/2−1=J_i−e_x yields the actual charge-four field
```
G_i = 2h_i−q_i = D_Zi+2·1 = Z_i−2J_i+2e_x.
```
Consequently G_i·q_j=7t_ij, G_i·G_j=389−28p_ij for i≠j, by direct station products D_Zi·D_Zj=2·22²+21·9−7·4(p_ij+7). Each G_i has square 130, and its product with its own q_i is 0. Since h_i=(G_i+q_i)/2, the diagonal values are h_i²=38, h_i·q_i=11; the off-diagonal values are
```
h_i·q_j = (9+7t_ij)/2,
h_i·h_j = (398+14t_ij)/4−7p_ij.
```
The h_i in these formulas are genuine integral charge-two fields in the chosen orientations, not independently sign-switchable real half-fields.

## One station gives a forbidden 444

In a hypothetical triangle choose the global sign so that all t are −1 or just one is +1. In the all-negative case take any i; in the one-positive case take either endpoint i of the positive t edge. Let T=h_1+h_2+h_3 and B=q_i−T−1. For all p_ij=14 the two cases give respectively (T²,q_i·T)=(102,13) and (116,20). In both cases the charge-three field B has square
```
22+T²+99−2q_i·T+2(−66) = 65.
```
At the common center x, q_i(x)=0 and every h_j(x)=1, hence B_x=−4. With d_x²=23 and B·d_x=7·(−4)+2·3=−22, the true charge-four F=B+d_x has square 65+23−44=44. This is below the charge-four floor 46. This excludes the full triangle.

For the stated edge bound, a top-incidence edge uv has disjoint open neighbor sets at its endpoints, so d(u)+d(v)≤n. Summing over edges gives sum d²≤n e. Cauchy gives (2e)²≤n sum d²≤n² e, hence e≤floor(n²/4). No hypothesis is imposed on nonedges. If all pair angles are nine, this also yields sum p≤13 binom(n,2)+floor(n²/4), in parallel with the previous density certificate.

## One step below the triangle

For a three-axis family with pair p sum 41 (14,14,13), choose signs and i as above. All inner products involving q_i are unchanged by the p values, while T² increases by 14. Now F is a genuine charge-four square-58 field, and **F_v≤1 for every v**: a value 2 gives the absent charge-three square 37 after subtraction of d_v, and values at least 3 fall below the charge-three floor. In particular a far vertex in J_1∩J_2∩J_3 must belong to Z_1∪Z_2∪Z_3; otherwise h_i(v)=−1 for all three and F_v=2. More precisely on a far site write j,z for its numbers of shadows and supports; the sign s of all nonzero q entries there is common (put s=0 for z=0). Then
```
j−(1+s)z/2+s[v∈Z_i]−1 ≤ 1
```
for every i selected by the rule above. This does not claim that sum 41 is impossible.

Replay: `python3 -I -B verify.py` (standard Python only, no external inputs). The genuine shell facts are those of the cited endpoint and its predecessors.
