# A common positive station forces a short pair among 130 true 230s

Zhang, Yongxian

In any SRG(99,14,1,2), at a physical vertex p, a family of genuine positive-charge norm-30 fields v, all positive at p, in which any two have half squared distance r≥21 has at most **129 members**. The point need not be isolated. This proof uses no modular-rank or missing-marker hypothesis.

In the [two no-127 supports of the first rank-38 entrance](https://github.com/mxym/math/commit/dcced22a75ddbec513a01529be9eb605284da6f0), the earlier populations of genuine 230s are respectively at least 15571/15577, without/with 228. Join two fields if they share a positive point and r≤20. Any maximal matching consists of at least **6190/6193 unordered pairs with no field reused**. Indeed the U unmatched fields form an independent family; each has exactly four positive vertices, so 4U≤99·129 and U≤3192. For a matching of size M, 2M=G230−U. This is a real short-pair requirement, not a contradiction. Nor does it assert a separate distance axis per pair.

If both fields must be isolated at their common positive site, the earlier [isolated occurrence bounds](https://github.com/mxym/math/commit/6275ce324feefd10e829184fadc9c7d0765a2717) instead give **7/9** disjoint pairs: at most 99·129 isolated occurrences remain after deleting the matched fields, and deleting a pair removes at most eight such occurrences. The local cap is not an unconditional upper bound on the number of fields at a site.

## Actual Euclidean and integral conditions

Each field v has sum −22; y=v+(2/9)1 is in the 44-dimensional real −4 eigenspace, y²=226/9. For d_p=(3I−A)e_p, the centered column s=d_p+(1/9)1 has s²=196/9 and y·s=77/9 if v(p)=1. After projecting off s the fixed norm squared is 87/4. The unit normalized directions u therefore have u_v·u_w=x(r)=1−4r/87 in dimension 43, where r is a nonnegative integer. The centered column and constant just subtract the same fixed projection from every field.

Charge q means an integral field of sum −11q, with norm at least 11|q|. For a pair v,w sharing p, v+w−d_p has charge 3, norm 99−2r, so r≤33. For any three such fields v,w,z the integral field d_p−1−v−w−z has charge 4 and norm 216−2(r_vw+r_wz+r_zv), hence the perimeter is ≤86. Also v+w−z has charge 2 and is positive at p; its norm is ≥26. Indeed cost 22 forces entries 0/−1 and cost 24 is impossible by the [universal 224 argument](../2026-12-29-four230-commonpositive/README.md). This last triangle-inequality refinement is redundant on 21..33. The 3×3 Gram determinant of three unit normalized directions must be nonnegative. The 353 allowed unordered triples include every possible actual triple, without any inference of realizability.

## Three-point certificate

Assume n=130 fields satisfy the distance restriction; a larger family contains one of this size. For r=21,…,33 let k_r be the number of ordered pairs at r divided by n. For r,s,t in this range define z_rst to be the number of ordered triples of **distinct** fields whose three pair distances, in the order (12,13,23), are r,s,t, divided by n. This is symmetric under permutations of r,s,t. Use one variable for each allowed unordered type, and set all other types to zero. These nonnegative variables obey
```
Σ k_r=n−1,          Σ_{s,t} z_rst=(n−2)k_r.
```
The sum on the right uses ordered s,t, not a division by a stabilizer.

Let H_h(b;A,B;d) be the homogeneous zonal harmonic kernel in dimension d on two vectors of squared lengths A,B and inner product b: H_0=1, H_1=b, and
```
(d+h−3)H_h=(2h+d−4)b H_{h−1}−(h−1)AB H_{h−2}.
```
These kernels are positive semidefinite by the spherical-harmonic addition theorem; on two equal unit vectors the value is one. The verifier first permits the scalar inequalities 1+Σ k_r H_h(x(r);1,1;43)≥0.

Anchoring one member u_i, project the other members orthogonally off it. A member at distance r now has squared length A_r=1−x(r)² in dimension 42. A pair at root distances r,s and mutual distance t has cross inner product x(t)−x(r)x(s). For h≥1 take any real coefficients c_r by distance; the mean over all anchors of the squared length of the corresponding weighted feature sum is nonnegative:
```
Σ_r c_r² A_r^h k_r + Σ_rst c_r c_s H_h(x(t)−x(r)x(s);A_r,A_s;42) z_rst ≥0.
```
The off-diagonal sum uses ordered r,s,t; the first term is the repeated (second=third) case. For h=0 allow an extra constant c_* in the scalar sum at each root; this gives the same inequality with A_r^0=H_0=1 and additional c_*²+2c_*Σ_r c_r k_r. Consequently all saved integer test vectors give certified linear inequalities, without using a numerical PSD assumption.

Run `python3 -IB verify.py` next to `proof.json` (standard library only). Each inequality is written as row·variables≤constant. It combines 29 nonnegative-weight kernel prices and the signed marginal equalities. Every one of the 366 resulting coefficients is strictly positive, while the certified constant is strictly negative. All computations, including the 353-type enumeration, are rational. No solver, external data, tolerance, or eigendecomposition is used by the verifier.
