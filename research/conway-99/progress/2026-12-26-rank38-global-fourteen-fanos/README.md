# At most fourteen physical Fano lines at rank 38 if no true 026 exists

**Zhang, Yongxian.** This bound concerns *all* unoriented physical Fano lines, not just the ones seen by a chosen marked vector: if the Seidel rank over F7 is 38 and there is no signed-unit neutral 026, their number L is at most **14**. A raw nonunit 026 need not be absent. No assumption is made on 018, 016, 337, illumination, native 123s, automorphisms or candidate support. In particular this bound applies to the no-026 entrance branches, including N=0. It concerns a physically necessary inventory bound, not the nonexistence of the Conway graph.

### Every fifteen would contain five small-angle anchors
Take fifteen distinct lines. By [the physical Fano intersection classification](../2026-12-21-fano-endpoint-injections/no026-fano-small.md) and [the no-orthogonal-pair theorem](../2026-12-24-no-orthogonal-fano/README.md), their ordinary absolute products are only 2 and 4. Write m for the number of angle-four pairs. The normalized real negative-eigenspace projections of the unsigned supports have Gram with diagonal 35 after scaling, and entries −1 and −10 for the two products respectively. Summing the entries gives 15(36−15)−18m≥0, hence m≤17 (and holds for any fifteen-subset). If the graph of angle-two pairs were K5-free, Turán on 15 vertices permits at most 84 such edges, with four parts of sizes 4,4,4,3; there would be at least 105−84=21 angle-four pairs. Thus fix five mutually absolute-product-two lines.

### The seven switchings and their exact residual forms
Divide the signed Gram of the five by 2: the real diagonal is 7, its finite Gram diagonal is 0 and its off-diagonal entries are ±1. Reorient the four later vectors to have product +1 with the first. The remaining six signs have 64 possibilities. Normalize over all 120 permutations, reorienting relative to the new first anchor each time. This gives just the seven mask values 0,1,3,7,12,13,63 in the lower-triangular order encoded in verify.js. Their finite determinants are 4,6,2,1,5,0,3 mod7.

The literal neutral Fano fields map isometrically modulo 7 to a six-dimensional nonsingular constituent of square determinant, with their vectors isotropic; see the **Native space** section of [the rank-38 projection proof](../2026-12-21-rank38-fano-upper-support/README.md). Dividing the form by 2 preserves its determinant square class because the ambient dimension is even. For each nonsingular 5-anchor Gram C, remaining projections have specified products a with the anchors, and residual dimension 1 with quadratic type λ=1 or 3 according as det(C) is square or nonsquare. Use coordinates (a,z), with self product aᵀC⁻¹a+λz²=0. The first entry of a is 1 or 2, fixing the new line's orientation; the others run through ±1,±2. Distinct physical lines cannot coincide as finite labels, since a repeated label would give ordinary product 0 mod7.

In the singular case 13 there is a nonsingular four-anchor principal block C, chosen algorithmically. Its complement is a nondegenerate plane diag(1,3). For the fifth anchor the program computes its specified products a and projected norm from the actual signed matrix, which gives required residual norm zero. Both possibilities must be retained: the zero tail, or a nonzero isotropic tail. All nonzero isotropic vectors of this hyperbolic plane are equivalent under an isometry fixing the anchor subspace pointwise: in a hyperbolic basis use (s,t)↦(cs,t/c) and exchange the two coordinates. One representative of each suffices. Future vectors (a,z,w) use aᵀC⁻¹b+zt+3wu; filter their product with the pinned fifth to ±1 or ±2 as well. This is the only singular case; none was omitted by choosing an invertible 5×5 minor indiscriminately.

### Finite exact search
The following are the complete enlarged label counts, visited increasing-label recursion nodes and complete fifteen-tuples passing the heavy-edge budget before the signed real Gram test:

| Switching | Residual tail of fifth, if singular | Labels | Nodes | 15-tuples | Signed-PSD survivors |
|---|---|---:|---:|---:|---:|
| 0 | – | 489 | 2,148,646 | 3,000 | 0 |
| 1 | – | 493 | 1,443,107 | 2,406 | 0 |
| 3 | – | 484 | 571,194 | 492 | 0 |
| 7 | – | 493 | 1,379,246 | 2,406 | 0 |
| 12 | – | 484 | 601,331 | 492 | 0 |
| 13 | zero | 425 | 414,338 | 0 | 0 |
| 13 | nonzero isotropic | 482 | 314,446 | 340 | 0 |
| 63 | – | 489 | 2,117,533 | 3,000 | 0 |

Once the signs of the fixed anchors have been chosen, no further sign compatibility assumption is made. For finite pair products 1,2,5,6 the **only** possible real signed products divided by two are respectively 1,2,−2,−1. The search retains every mutually compatible set of ten extra labels that can meet m≤17. Each step charges heavy products newly formed with the previous points. It safely prunes when too few labels remain, or the sum of the cheapest remaining necessary costs exceeds the unused budget, without charging edges among the unchosen labels. In each completed candidate test the real signed half-Gram with diagonal 7 and these forced ordinary products. Its positive semidefiniteness is necessary for actual fields and is decided exactly by fraction-free integer symmetric elimination. A zero pivot demands a zero working row, otherwise a negative minor exists. The checker also implements the unsigned test but it is never needed: all 12,136 terminal signed matrices already fail.

Run `node verify.js`. All residues are represented by small literal integers; the PSD test uses BigInt and exact-division checks. The script explicitly checks its complete table. For an explicit sharpness check of this relaxation, verify.js gives the nine additional finite labels (five anchor products followed by a one-dimensional tail) on switching 0 giving a fourteen-label system: it checks every finite self/pair product and both real Gram matrices exactly. Thus fourteen itself has formal arrangements passing these necessary tests; they are not graph constructions, and a bound below fourteen does not follow from this computation.
Independent complete cold replay: all eight signed anchor cases, 8,989,841 nodes, 12,136 completed tuples and no signed-PSD survivors. The formal 14-label system passed both necessary real Gram checks and remains only a relaxation witness.
