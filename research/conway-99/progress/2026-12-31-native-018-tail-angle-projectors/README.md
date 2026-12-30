# A high-angle refund for singleton native-contact projections

Zhang, Yongxian

This is a rank-38 theorem with no palette restriction. Use the notation of the [common-projection theorem](https://github.com/mxym/math/commit/a41f4e2f37b4b740f65543a91fc1787f697e27b5): s independent centered original-native Hoffman labels span W, T is the sum of the normalized rank-one projectors of unoriented genuine 018 axes, τ=tr(P_W T), G counts genuine 226s, Q counts actual contact rectangles. Write a_j for the number of unordered pairs of distinct unoriented genuine 018 axes of absolute ordinary inner product j. Choose any integer 0≤r≤u≤18 for which every such product is at most u, and any integer k≥1. Put β=r/18, B=Σ_{j>r}(j−r)a_j and Δ=u−r. Then
```
τ ≤ βG+(1−β)s−(2β−7/9)Q + sΔ(k−1)/36 + B/(18k).
```
The Q term may be positive if r<7 and must not then be dropped. Choosing r=u recovers the uniform theorem; no lower bound on the angles is required.

**Proof.** The actual graph consists of singleton contacts and disjoint rectangles. The total number p of singleton axes satisfies p+2Q≤G; the rectangle contribution to τ is at most 7Q/9. For a selected label C its n≥1 singleton axes have the same unit-normalized projection w, after choosing their signs to give pairing +7 with C. Let H_C be the sum of (b_i·b_j−r)_+ over unordered pairs *within this oriented group*. Project the sum of the n normalized axes:
```
n ||w||² ≤ βn+(1−β)+H_C/(9n).
```
Unselected singleton groups are perpendicular to W. Every unordered pair used in a group belongs to just that group; orientation can decrease its positive excess but never increase it above the absolute-angle excess. Hence Σ H_C≤B and 0≤H_C≤Δ n(n−1)/2.

For any such H=H_C,
```
H/n ≤ Δ(k−1)/4 + H/(2k).
```
When n≥2k this is immediate. For n≤2k maximize the left side minus H/(2k) at H=Δ n(n−1)/2. The required inequality reduces to (n−k)(n−k−1)≥0, true because n and k are integers. The bound is attained by full cliques of sizes k and k+1. Summing over at most s nonempty groups, then using p≤G−2Q, proves the claim. No division by the size of an empty group is used.

**Useful specialization.** Take r=7, u=10. Absolute product 9 is impossible by the [norm-18 A₂ theorem](../2026-12-24-018-A2-twelve-edge-excluded/README.md); hence B=a8+3a10. If genuine 020 is absent, a8=0: the difference of two suitably oriented 018s at product 8 is a unit neutral field of norm 20 (a double shifts to charge-one cost at most 15). Thus
```
τ ≤ (7G+11s)/18 + s(k−1)/12 + a10/(6k).
```
This allows ordinary 016 and the true 127 that can accompany it. From the original all-palette bounds a10≤12D and D≤141 one may use a10≤1692. At s=k=15 the additive price of allowing those ordinary 016s is at most 363/10, not proportional to G. The independent incidence bound m_selected≤2G remains unchanged.

Run `python3 -IB verify.py` for sharp adjacent-size endpoints, upper-envelope arithmetic and the exact specializations. The inequalities above prove the unbounded integer claim.
