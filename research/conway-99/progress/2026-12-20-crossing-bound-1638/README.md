# The 1635 crossing endpoint is impossible

Research progress, 2026-12-20. Zhang, Yongxian.

A putative SRG(99,14,1,2) has at least **1638** unordered disjoint triangle pairs joined by precisely two edges. Thus it has at most **840** triangular prisms and at least **210924** induced hexagons. No automorphism, Fano, or matrix rank assumption is used. The graph's existence is not decided.

## Local inputs

Use the [shared-root 24 certificates](../2026-12-20-crossing-bound-1635/README.md) with the strengthened exact threshold: every numerator is strictly larger than seven times its scale (minimum 29/4). Consequently an isolated clean-triangle root of motif cost 3 through 7 forces a pure line with U-side weight at least four; at cost two the [three pure lines of weight at least six](../2026-12-20-crossing-bound-1632/README.md) remain. The new [nonisolated-root proof](nonisolated-local-proof.md) gives a pure line of weight at least six at every nonisolated clean-triangle covered root of motif cost 7, 8 or 9, using three single-axis and twelve two-axis exact certificates. Pure lines in these statements are V-free and their U uses lie on one physical edge, opposite the covered root.

## A sharper payment at the heavy endpoints

Choose all three heavy pure lines at each isolated cost-two root, one deficient line at each isolated cost-three-to-seven root, and one heavy line at each nonisolated cost-seven-to-nine root. Each chosen line has only one covered point, because its other two points lie on the positive U side, so it is chosen at most once. For a vertex z let b be the number of chosen positive sides ending at z, and c the number among them of weight at least six. Then D_z=u_z−v_z≥4b+2c. Indeed, two such axes cannot share a U corner: their only allowed pair of signs would give at most one U in their common cell, but the cell has no V and its unmatched U multiplicity is even.

For z in the U support, the excess D_z/4+v_z/3−1 is at least (b−c)/3+c. If b≥2 this follows from b+c/2−1 and c≤b; if b=0 it is the [direct pointwise support bound](../2026-12-20-crossing-bound-1629/README.md). For b=1 and c=0, D_z≥4 suffices when v_z≥1. For b=1,c=1, D_z≥6 suffices when v_z≥2. In the two other cases, the only problematic equality is D_z=4 with v_z=0, or D_z=6 with v_z=0 or 1, respectively. Every unmatched U then uses the heavy axis and its one allowed sign. Each incident red cell can supply only two, one on each sign of its other axis. Thus there are two distinct partner axes in the weight-four case or three in the weight-six case. At least one partner axis is not blue-active, because in the former case v_z=0 and in the latter at most two axes are blue-active. On that partner axis at z the two physical sides then have q=U+V=1, a contradiction to the [two-unit-sides prohibition](https://github.com/mxym/math/commit/8d8ecc0c). Increasing D_z by at least two yields the claimed payment.

## Endpoint arithmetic

Let j count isolated cost-two roots, k count isolated cost-three-to-seven roots, and ell count nonisolated cost-seven-to-nine clean-triangle roots. The selected lines yield six heavy ends per j, at least two weight-four ends per k, and two heavy ends per ell. Sum the above payment and use ∑v_z=4V, ∑D_z=4δ. Then
    3y ≤ 3δ+4V−18j−2k−6ell,    18j≤4U.
In the established covered-root mark notation, with X=99−y, the motif floor is
    H_cov ≥ 14(X−T)+10(T−I−ell)+8(I−j−k)+2j+3k+7ell.
Here j+k≤I, ell≤T−I, I≤T≤X, 3T+I≤2g and 3I−2⌊I/2⌋≤g. The baseline 14 for triangle-free covered roots comes from the [exact low-cost chart table](https://github.com/mxym/math/commit/1318a0be70bda4209e19f3c93e184a3c3f7c7f90). Apply H_cov+12V+2U≤9(2n−2772−8g) and δ=U−V=n+9g−2079. For fixed j,k,ell we may use X=max(j+k+ell,99−upper_y) in a necessary test: deleting other covered points can only lower the floor and release grid marks. For a fixed T and X the largest feasible I minimizes the floor.

The full integer outer domain for n=1635 has no row. Since n is a multiple of three, the 1635 bound therefore improves to 1638. The identities are n+3P=4158 and hexagons=209286+n.

## Reproduction

```
gzip -dc cert_noniso.jsonl.gz > cert_noniso.jsonl
gzip -dc cert_noniso_pair.jsonl.gz > cert_noniso_pair.jsonl
python3 replay_noniso.py
python3 endpoint_arithmetic.py
```

Run in this directory, using standard Python 3. The expanded SHA-256 sums are in the local proof. The separate `replay_noniso_table.py` rechecks the three-code classification when placed with the pinned inputs and checker in the [earlier lower-cost chart result](https://github.com/mxym/math/commit/1318a0be70bda4209e19f3c93e184a3c3f7c7f90). The previous isolated replay now explicitly checks the stronger threshold; it uses its own directory and data.
