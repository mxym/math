# Cap sums bound the full distance budget of eight sources at all ranks

Zhang, Yongxian

Take eight distinct genuine 125 fields on one physical signed square, with the same two positive roots p,x and negative gates m,n. Write d_ij=||Y_i−Y_j||², L=Σ_{i<j} d_ij, S=ΣY_i, and s_c=S(c) at each of the four distinct triangle caps of its edges. No rank, palette, tightness, common-clean-gate, or minimum-distance hypothesis is used in the budget inequalities. A cap is called paid below only when its **net** count is negative.

* For each single cap c, **L+s_c(s_c+11)≤1120**.
* For the two caps c,d of either one negative gate, **L+s_c(s_c+11)+s_d(s_d+11)≤1114**.
* Let e be the number of physical edges between caps, and k_c the degree of cap c within their four vertices. Then
  ```
  L + 14(Σ_c s_c+e) + Σ_c (s_c−1+k_c)(s_c−2+k_c) ≤1120.
  ```
  There can only be the two opposite-cap edges, so k_c is zero or one and 0≤e≤2.

In particular, if all eight have the same clean negative gate, both of its cap sums are zero and L≤1114. A unique short pair (distance ≤38) must then have distance at most **34**. If no distance is below 38, at least **three** equal 38. This is stronger than merely requiring the presence of some short pair; it holds even if the other gate is dirty for different sources. If both negative gates are clean for all eight, **L≤1112−10e**. In fact these two conclusions only require the indicated *net* cap sums to be zero, not individual cleanliness.

**Far octets without a rank assumption.** If every distance is at least 40, at least **three distinct caps are paid**. As soon as any distance is greater than 40, **all four** are paid. If there is an unpaid cap, all 28 distances are exactly 40, its own net sum is zero, and the 448 field described below has a specific positive double and negative singleton. This rank-free conclusion extends, rather than supersedes, the [earlier rank-38 four-cap result](https://github.com/mxym/math/commit/8a8824b1820272763313c596d77970264c7cdb62): there the all-40 case was already excluded by a residue-rank obstruction.

**Proof.** Write d_v=(3I−A)e_v; it is 3 at v, −1 at its neighbors and zero elsewhere. It has charge one and squared norm 23, d_u·d_v=2−7 A_uv for distinct sites, and d_v·Z=7Z(v)+2q for charge q. Let
```
T = S−2d_p−2d_x+d_m+d_n+1 .
```
It has charge −3, ordinary coordinate sum 33, T²=1161−L, T(p)=T(x)=1, T(m)=T(n)=0 and T(c)=s_c+2 at each ordinary edge cap c. The cap of an edge touches no other vertex of the signed square, by the two-common-neighbor property for its opposite vertices. Two caps belonging to edges with a common endpoint are nonadjacent: the 14-neighbor graph at that endpoint is a matching, and each cap is already paired with its own other square vertex. This proves the claimed four-cap edge restrictions.

The elementary exact defect of an integer field Z is ||Z||²−ΣZ=Σ Z(v)(Z(v)−1); every term is nonnegative.

For a single cap c on the edge pm, take V=T−d_c. Then V has coordinate sum 44, V²=1168−L−14s_c, V(p)=2 and V(c)=s_c−1. Retaining those two defect coordinates gives V²≥44+2+(s_c−1)(s_c−2). This is the first inequality. In a far octet L≥1120 and −8≤s_c≤8. An unpaid cap has s_c≥0, hence s_c=0 and equality throughout. Necessarily V has one +2 at p, one −1 at c, **43** additional +1 entries and only zeros elsewhere. (This is charge −4, norm 48; it is *not* a genuine signed-unit 448.) Since T=V+d_c, every cap other than c has T≤1. Thus exactly one cap at most is unpaid; and equality L=1120 forces every distance to equal 40.

For the two caps c,d at gate m, put Z=T−d_c−d_d. They are nonadjacent. The coordinate sum is 55 and Z²=1179−L−14(s_c+s_d). Its entries at p,x,m are all +2, and Z(c)=s_c−1, Z(d)=s_d−1. Their defects prove the second inequality. For all four caps put W=T−Σ_c d_c. The sum is 77, W²=1213−L−14(Σs_c+e), W(p)=W(x)=3, W(m)=W(n)=2, and W(c)=s_c−1+k_c. These eight distinct coordinates give ||W||²≥77+16+Σ(s_c−1+k_c)(s_c−2+k_c), proving the third. None of these estimates assumes the other 91 entries are independent or that a formal equality case is realizable.

**All n≥8 at a key.** The budgets apply to every eight-subset, not just a selected octet. Put S_c=Σ_{i=1}^n Y_i(c), A_c=Σ_i Y_i(c)² and
```
F_c=S_c²+ (n−8)A_c/7 + 11(n−1)S_c/7.
```
Summing the eight-subset inequalities yields Σ_{i<j}(40−d_ij)≥F_c for each cap and ≥3n(n−1)/28+F_c+F_d for the two caps of a gate. For example if the same endpoint is clean for all n, the necessary total distance deficit is at least 3n(n−1)/28. This is a signed deficit: a distance above 40 counts negatively and may not be quietly discarded in this statement. The identities follow from the inclusion frequencies 8/n and 56/[n(n−1)] for one and two named sources. These necessary prices are not yet an upper bound of seven or an exclusion of the full Conway graph.

Verification: `python3 -IB verify_cap_budgets.py` checks all four possible cap-edge layouts, the ordinary coordinate and norm computations, the integer budgets, the equality population and the eight-subset averaging identities.