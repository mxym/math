# Multiplicity of a common 29-site footprint for equitable 33-sets

Zhang, Yongxian

Fix a determinant-49 extension and a genuine eligible Fano field f = 1_P − 1_N. Consider the actual positive-charge 333 fields −1_T in that same extension. This includes rank 42 on the support contained in {026,228,230} when a Fano is eligible. Fix the complete footprint: the exact chosen vertices of T on the 7-point shores P and N and the independent 15-point set W missing both. Let e count real edges between the two selected sets of shore vertices. **Across all eight signed 333 sectors together**, the following bounds hold.

| e | 5 | 4 | 3 | 2 |
|---|---:|---:|---:|---:|
| distinct actual 33-sets T on the same footprint | 1 | 1 | 2 | 5 |

There is no claim of attainability or exclusion of the whole support. The bounds for e=4,5 use no comparison of the hosts' sector labels. The e=2,3 improvements use their common residual plane. At e=2 at most one sector can occur twice, and none can occur three times.

## 1. Projection and spacing

By [the 33-set endpoint and projection theorem](../2026-12-24-eligible-fano-333-geometry.md), the two selected shore sizes are both k=2 or both k=3, and w=|T∩W|=6k−9. The real vector s_T = 1_T − 1/3 (entrywise subtraction) is a minus-four eigenvector of squared norm 22. Its projection s₀ on the span of the 29 station vectors depends only on the footprint. The residual v_T=s_T−s₀ vanishes on those stations and has squared norm Q=12−2e. At each remaining site the predicted indicator is h=(12k−7m−9z−3d)/21, with v_T=1_T−h. Here m is the number of its three W-neighbors selected, z the number of its two Fano neighbors selected, and d the sum at those two Fano neighbors of their selected opposite-shore neighbor counts. There is a site with m=1 or 2, since Σm(3−m)=2w(15−w)>0. A family of t residuals with t not divisible by three cannot sum to zero: otherwise th would be integral everywhere, contradicted by the numerator modulo three.

For any neutral nonzero integral minus-four field a of squared norm at most 14, let the positive and negative masses be b each. Then 2b≤14; a coordinate of magnitude at least two would need at least eight opposite units by the eigenvector equation. Thus the entries are ternary with b sites per shore. Each site has at least four neighbors opposite. Each pair of sites has at most two common neighbors, so 6b≤2 binom(b,2), giving b≥7. Equality forces every such degree to be four, both shores independent, and each same-shore pair to have two common neighbors opposite. This is a genuine Fano field (the complementary incidence is a 2-(7,3,1) design). In particular no nonzero neutral integral field has squared norm below 14. For distinct actual T,U on these stations, their difference cannot be a Fano: it vanishes on the support of f, whereas [two real orthogonal Fanos are impossible](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394). Thus |T∩U|≤25, and
$$v_T\cdot v_U=Q-33+|T\cap U|\le Q-8.$$

At e=5 a pair of residuals would have negative squared sum. At e=4 two residuals must sum to zero, forbidden by station integrality. This proves both singleton bounds.

## 2. Three shore edges

The [signed 333 sector normalization](https://github.com/mxym/math/commit/4e9f2e1081a3a3d8e1e36f8f0980f466936a93fb) assigns c=(x,y) with c·c=5 mod 7. Polarization gives 6c·d = 9|T∩U|−99 mod 7. Thus the overlap is 3c·d+4 mod 7; overlap 25 requires perpendicular labels. Among any three labels in this anisotropic plane at least two are not perpendicular. At e=3, where Q=6, the sum of three residuals therefore has squared norm at most 18+2(−2−2−3)=4.

At every remote site g=7(v₁+v₂+v₃) is integral with residue −12k+9z+3d mod 7. The pair p∈P,n∈N has exactly 2−Bₚₙ common neighbors, all remote. Here Bₚₙ is the mod-two dot product of the nonzero binary three-vectors. For each pair of selected k-subsets inducing three edges and degree at most two (T induces a 2-regular graph), minimize the squared integer lift independently in each cell (p,n). The companion script exhausts 168 choices at k=2, each of minimum sum 266, and 28 at k=3, each 399. Both exceed 49·4=196, so three distinct T are impossible.

## 3. Two shore edges

Here Q=8. Write δ(c,d)=(25−4−3c·d) mod 7, taking the representative from 0 to 6. Then vᵢ·vⱼ≤−δ(c,d), and any strict inequality loses at least 7. For equal labels δ=6, and their residual product is exactly −6 by Cauchy. Three in one sector have negative squared sum. If two different sectors each occur twice, let u,v be the two pair sums. Then u²=v²=4, and u·v≤−4δ. For δ≥2 this violates Cauchy. For δ=1 the four residuals have zero sum, forbidden by station integrality. For δ=0 none of the four cross terms can be −7 or less (all are nonpositive and u·v≥−4). Hence u·v=0. But u−v is a nonzero neutral integral minus-four field of squared norm 8, since the common projection cancels, contradicting Section 1. This proves the sole doubled-sector restriction.

Finally enumerate all 1,716 nondecreasing six-label lists from the eight sectors. Exactly 308 have no triple and at most one double. For every one, a nonempty sublist S has 8|S|−2Σδ(cᵢ,cⱼ)<0 (sum over pairs of distinct positions), although this upper-bounds the squared sum of its actual residuals. The companion Python script checks all subsets with integers. Therefore no six.