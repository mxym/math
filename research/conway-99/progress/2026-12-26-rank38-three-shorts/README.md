# Missing 020, 022 and 024 forces both 018 and 026, with a short-shell transport certificate

Zhang, Yongxian

Suppose a Conway graph has rank 38 and has no true 020, 022, or 024. Then its unoriented genuine inventories satisfy
```
79 <= L016 <= 373,      736 <= L018 <= 1371,      true L026 >= 23456.
```
There is no assumption on 337, Fano, or nonunit 026. In particular only the big entry containing both 018 and 026 could realize these three absences; we have NOT excluded that entry or this entire subface. All the prices are for a single hypothetical graph, not averaged over candidate graphs.

## Physical splits turn red triangles into shorter fields (all ranks)

Fix a real signed neutral integral axis q of cost s=26,28,30; q need not be unit. A split of q into two genuine 018s is an unordered pair of vectors q/2±u, giving q·u=0 and u²=18−s/4. Two distinct splits have a red edge when a partner axis of their physical box has cost 16: equivalently |u·v|=(40−s)/4. For a red triangle choose a sign for each displacement. If the three mutual products have positive sign product, orient them all positive. The three endpoints q/2+u would have pairwise product 10, impossible by the all-rank [physical ten-graph theorem](https://github.com/mxym/math/commit/ce43134bea20dd02adcf3c0bbceb62cfd31c4f7b). If the product of signs is negative, orient them all negative. Then
```
W = q/2 + u1 + u2 + u3 = sum_i(q/2+ui) − q,
W' = q − W,                 W² = W'² = s−6.
```
These are actual neutral integer fields. They are distinct even projectively: their sum is q, and the squared norm of their displacement from q/2 is (3s−24)/4>0. Every field of cost 20,22,24 in this neutral integral lattice is genuinely signed-unit. A double at a site would allow subtraction of a signed station giving absolute charge 1 and cost at most (s−6)+23−28<=19, forbidden by the [rank-free small-shell lemma](https://github.com/mxym/math/commit/ba69a283963d8aea7207c3e5cfe822d77ca3f33e). Thus in the absence of cost s−6 a fixed such q has a triangle-free red split graph, regardless of the other families.

If all three small costs are absent, in the [complete physical box table](../2026-12-24-rank38-thirteen-physical-boxes/README.md) only (16,26,30) and (16,28,28) remain. Consequently for each q of cost 26,28,30 every edge between its splits is red: there are **at most two splits** per axis. For s=26 this includes *every* nonunit axis and does not discard the 4G121 nonunit stock. Write E_s for its total split count, M_s for the total physical boxes counted with the multiplicity of cost s. At each axis m=0,1,2; so E_s>=2M_s, E_s<=2L_s and E_s<=L_s+M_s, also valid if L_s is only an upper bound on the stock (as in the high shells). The same inequalities hold separately on native / nonnative cost-28 axes, using the number of native occurrences per box. No occupied cost-26 split bin can have size >=3. Each missing short direction also forbids the matching actual pair differences among the 016/018 sources. This is an implication for actual supports, not an equality projected from a relaxation.

## Contrast and mixed Gram constraints

Without 024, any inner product 4 in absolute value between two true 016s would generate the forbidden cost 24. Products above 4 were [excluded at all ranks](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0) ([five case](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513)). Thus ordinary scalar products from **different** original residue buckets are in [-3,3], uniquely determined by their residue mod 7 even though true 026 may be present. Orient within a bucket to common residue; products there are 2. The eigenspace of bucket contrasts has real eigenvalue 14 and is orthogonal between buckets. All difference axes used are therefore orthogonal or have product ±14. This proves the hypothesis actually needed for the [native contrast proof](../2026-12-26-native-016-contrast/README.md): the same stock/overlap and trace inequalities apply. We copy only SS, UU, Etr, N0428, nativeDoublePayment and clr rows, **not** the no-026 equality or its other cone restrictions.

Both finite source families map to the norm-four sphere in the six-dimensional residual space over F7: use x for an 018 residue, 3x for an 016 residue. Their dot multipliers are 1 on 018, 2 on 016 and 3 between families. The two signed equal-residue relations are distinguished from ordinary field products 4 and 3. The three remaining mixed coincidence counters are assigned their actual meanings (the original constraints on them are just the trivial bounds by mixed totals). For each finite radial kernel phi the verifier convolves over all 16,856 signed points in each of the nine two-point orbits, counting signs and coincidences separately. This is a full domain by Witt extension, including degenerate two-point spans: distinct nonopposite pairs of prescribed product always give an isometry of their two-dimensional spans. Exact convolution phi²=lambda phi for lambda>0 proves positivity. For the last conjugate kernels first use Q(sqrt(2)) in this calculation, then replace ±sqrt(2) by ±140/99; these are convex combinations of the conjugate positive kernels.

On the real 44-space take degree d zonal spherical harmonics, multiplying the usual unit-sphere kernel by (sqrt(s*t)/17)^d for source costs s,t. This radial scaling factors by the source; positivity is preserved. Its standard recurrence gives G0=1, G1=j/17 and Gd=((2d+40)j/(17(d+41)))G(d−1)−((d−1)st/(289(d+41)))G(d−2). The Schur product with phi remains positive and is independent of the choice of source signs when parities agree. Summing its within-016, within-018 and cross blocks as f,h,k gives r²f+t²h+2rtk>=0 for every indicated rational r,t. The checker restores the signed coincidence terms, and computes these physical rows rather than trusting their stored coefficients.

Other rows are from the unrestricted [original 221-coordinate atlas and its physical 026 bins](../2026-12-26-native-016-contrast/README.md); also b4+G121<=L024+1386 by [disjoint mixed 024 charging](https://github.com/mxym/math/commit/fdfe30a85882f4523e520a0872d57d1c3a3dd17e). Elementary totals use D<=432, a10<=3N (ten-degree<=6), and N<=21560 (at most seven 018s per one of 55,440 slots, 18 slots per unoriented 018). The certificates contain no floating-point weights. Reproduce with the public source.zip/base.py listed in the [original atlas](../2026-12-24-rank38-global-small-shelf-prices/README.md) and the adjacent published contrast checker and atlas.py:
```
python3 -IB verify.py source.zip base.py ../2026-12-26-native-016-contrast/check.py
```
No solver or third-party package is required. Each of the five duals is verified on every original and auxiliary coordinate.
