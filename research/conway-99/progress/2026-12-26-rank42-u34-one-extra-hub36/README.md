# A 35-site support at 119 edges completes to a genuine equitable 36-set on the one-extra-station E212 face

Zhang, Yongxian. Consider the [selected no-Fano N412 station frame](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a), at physical E=radial C=212, u=34 and m=1. Set S=H∪{p}, the 34 nonzero residue sites and the single site at which Δ_p is the unique extra 123 field s, and O=V∖S. By the [rank-five exclusion](https://github.com/mxym/math/commit/1ef8ccced5891ba38203db542243e4541f40f8e9) and [35-site rank-six exclusion](https://github.com/mxym/math/commit/792c8fbc1e05d540db3325328d49383bec44e1ff), the actual rank of K on this 35-site weight is seven (the independent upper bound is seven). Suppose that S induces e=119 edges, **with any number of triangles**. There is a unique point y outside S such that B=S∪{y} satisfies
```
A 1_B = 3·1_B + 4·1.
```
Thus the 36 inside points each have seven neighbors in B, and the 63 others each have four. Moreover y is a fixed ordinary point of the frame involution and Δ_y=d_y. On S the degrees are six at precisely its seven neighbors of y and seven at the other 28. In O the numbers of neighbors in S are seven at y, three at the seven O-neighbors of y, and four at the other 56. The seven degree-three exterior points are an invariant odd class, hence at least one is also fixed. This result does not exclude e=119, the E212 layer, or any entire modular rank.

**Projection.** Write D=3I−A and j for the all-ones vector. For any n=9b−1 points S of a hypothetical SRG(99,14,1,2), not necessarily a frame support, define v=−D1_S−bj. The identities A²=12I−A+2J and A j=14j give
```
(A+4I)v=−2j,     jᵀv=−11,
||v||²=21n−14e+2n²−22bn+99b²
      =63b²+175b−19−14e.
```
In particular at n=35,e=119 it is an actual integral charge-one vector of squared length 23, not a merely mod-seven character. The integer-field [native saturation theorem](../2026-12-25-rank42-integral-field-saturation/) and [unique extra 123 theorem](../2026-12-25-rank42-unique123-high-footprints/) apply on this fixed face. Consequently v is one of the 99 original fields d_y=De_y, or s. The general projection formula alone does not classify such fields on other faces.

**Removing a false exceptional station.** The physical defect K=Δ²−D² is symmetric, supported on S×S, K j=0, AK=−4K, and commutes with Δ since D and Δ commute. In particular K1_S=0, KD=7K and Kv=0. If v=s, then Δe_p=s and ΔKe_p=KΔe_p=0. Thus
```
K²e_p=(Δ²−D²)Ke_p=−49Ke_p.
```
But K_pp=||s||²−23=0, so ||Ke_p||²=−49K_pp=0. Hence a seven-dimensional real −4 eigenspace im K would be supported on just 34 points, contrary to [the all-rank support theorem](https://github.com/mxym/math/commit/bd1df341a5f7c5cffc498367d474ea1e97b13651). If v=d_y, then 0=Kv=7Ke_y. The same minimum-support theorem forces y outside S. Rearranging v=d_y yields D(1_S+e_y)=−4j, which is the asserted exact equitable completion. Two different original fields d_y,d_z cannot coincide (coordinate y is 3 in d_y but 0 or −1 in d_z), so completion is unique.

Finally f is an automorphism of the induced graph on its ordinary O and preserves each degree into S=V∖O. Its unique seven-neighbor point is therefore fixed; its seven ordinary neighbors form the stated odd invariant class. The support incidences follow directly from equitable degree counts. In particular if T=T(S), the number a of edges among the seven low-degree points in S equals the number among the seven neighbors of y in O, with 0≤a≤3 (the fourteen neighbors at y induce seven disjoint edges); B has T+a triangles. No assumption about extension of f to the whole Conway graph was made.

`python3 -I -B verify.py` checks the polynomial identities and the complete endpoint incidence arithmetic; the vector and support exclusions above are pure proofs, not numerical spectral tests.
Independent review checked the exact projection identity, symmetric defect calculation and minimum-support implication; the accompanying integer arithmetic checker passed.
