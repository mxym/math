# The other ends of the same square pay for their outer uses

Zhang, Yongxian. On the fourth rank-38 supports with true 125 and without 230, the endpoint bill strengthens to **3792D≤572,913+176U**, so **D≤158** when 228 is admitted (previously 161). The no-228 result [D≤142](https://github.com/mxym/math/commit/b29075935da79a84f3aacc87da271a3d259842cd) is still stronger there. These are necessary conditions only.

Use the notation and two actual 228 bank bounds of [the preceding billed-link theorem](https://github.com/mxym/math/commit/c887f31f9af47fb7090a65af642524c1bfe93e7e). At p each ordinary field has four tips, two outer (the unique singleton tip pair) and two inner. Its five full pairs are the four inner/outer pairs and its inner/inner pair. This is true of each individual field even if another field can use its singleton pair as a full pair in the +228 case. At an active tip u write r,x,m for the count of through-fields, outer uses, and distinct full neighbors. Write u* for the mate of u in p's 7-edge link; inactive tips have r=0.

### Opposite-shore flow and empty slots

Index each nonneighbor q of p by its two nonmate tips u,v (the two physical common neighbors), and write o_uv for its number of opposite-shore fields through p. Write H_u for the number of through-fields in which u is an exterior station with two positive and two negative neighbors on that 016. Every field through p has **two** positive-singleton diagonals p,q, each giving a directed pair of tips: one is its unique on-core negative cap, the other is the uniquely determined external height-two station adjacent to p,q. Conversely, an external height-two neighbor of p sees exactly one more positive point; these two positives cannot have already shared two on-core caps. Therefore H_u is exactly the incoming count of such directed singleton records, even when records coincide in the +228 support.

A neutral neighbor u of p sees 1+[u has height two] positive and equally many negative stations of the field. Inside p's link the only possible negative neighbor of u is u*. If u itself is negative then none of its neighbors can be negative in that field. Consequently the exact physical conservation law is
```
sum_v o_uv = k−r_u−r_(u*)+H_u.
```
Each of the twelve possible slots has o_uv≤2 by the [opposite capacity](https://github.com/mxym/math/commit/45acf65a21103cce468b31d2e2a4758f2f6f47eb). In particular the total positive-singleton arrivals at inactive tips are ≤(14−h)(24−k)+sum_(u active, mate inactive) r_u. Full squares and positive-singleton records both lying in the active tips use at most binom(h,2)−j positions plus the real A_p repetition bill. Thus, writing m0=sum m/2,
```
m0+2k−sum_(eta=0)r − A_p ≤ binom(h,2)−j+(14−h)(24−k).
```
A separate empty-slot bound from the same real A_p is
```
m0+2k+sum(max(0,14−h−[eta=0]−x))−A_p ≤ 84−binom(14−h,2)+(7−h+j).
```
The subtracted number on the right counts inactive-inactive nonmate slots. For each active u, at most x of its inactive nonmate partners can be used by a positive-singleton recorded there, and none by a full square. Counting records in a used slot rather than distinct placements overcharges by at most the actual A_p line-pair bill. These are simultaneous inequalities on the **same** A_p.

### Mandatory outer assignments across square edges

Let a full physical square through p use tip pair uv and have actual occupancy s in 1…5. Let y_u and y_v count among those s fields the outer uses of u and v respectively. Both cannot be outer in the same field using this full square, hence y_u+y_v≤s. The 2s other tips of those s fields are all different, since no two may share a triple of same-sign tips. They avoid the active mates of u,v, so 2s≤h−2−eta_u−eta_v. For each such field an inner u sees both other tips as full partners, while an outer u sees at least one as full (the other is its singleton for this field). Therefore m_u−1≥2s−y_u. The identical inequality holds at v. In particular m_u+m_v≥3s+2. The verifier also limits the number of labels above a given size by the number of partner tips whose mate status permits that size.

At u let n_s count its full neighbors of color s. Because every outer occurrence uses exactly two full labels at u, the sum of y_u over all its labels is 2x. For any particular label of size s, its y lies between
```
l_s=max(0,2s+1−m,s−(r−x),2x−(3r−x−s)),
u_s=min(s,x).
```
The final lower term subtracts from 2x the total multiplicity of all other labels. Thus the total Y_s over the n_s labels is at least max(n_s l_s, 2x−sum_(t!=s) n_t u_t) and at most min(n_s u_s, 2x−sum_(t!=s) n_t l_t). If n_s=0 or u_s<a there are no y≥a. If l_s≥a all qualify. Otherwise a lower bound on their number is the positive part of ceil((Y_s(lower)−n_s(a−1))/(u_s−a+1)); call the resulting lower count L_s(a). For each s and each integer a>s/2 any endpoint with y≥a must be paired to an actual opposite endpoint with y≤s−a. The valid global-at-p rows are consequently
```
sum_u [2Y_s(lower)−s n_s] ≤ 0,
sum_u [L_s(a)+L_s(s−a+1)−n_s] ≤ 0.
```
This matching is across the two tips of the **same physical square**. It neither assumes identical occupancy profiles of unrelated tips nor spends an extra 228 per match.

### Integer price

For each (h,j) with 10≤h≤14 the standard-library verifier regenerates all local occupancy profiles and their preceding real tip/blind cost. It prices the preceding equalities and upper constraints, including sum r=4k≤168, both bounds for the same A_p, and all endpoint rows. The 9 rational price vectors are represented as integers at scale 10^6. Any adverse residual in an individual profile explicitly reduces the lower certificate by its worst value times the number of tips of that mate status. All nine are therefore verified using **integer arithmetic**, regardless of how the initial multipliers were found. For h≤9, 4k≤binom(9,3) already suffices. The integral local bound is
```
237k−80A_p−8C_p≤5787.
```
Here C_p is the same actual tip-plus-blind bill already proved to total at most 2U. The nine ceilings are 4808,4501,4087,5420,4837,5624,4555,5706,5787 on 98,002 tested tip types. Summing the 99 roots with sum k=16D, sum A_p≤2U and sum C_p≤2U gives the asserted inequality. Keeping the original [positive 259−D price](https://github.com/mxym/math/commit/d0025f380a48ca4588ce92fcee54ee2ab9e19374) gives D≤(572913+176(C0−259q0))/(3792−176q0)<159. The two bank terms may overlap: their global coefficient is 2(80+8)=176, not the maximum of the two.

Replay `python3 -IB square_ends.py`; optional first argument is the pinned original price.b64 for a hash and multiplier check.