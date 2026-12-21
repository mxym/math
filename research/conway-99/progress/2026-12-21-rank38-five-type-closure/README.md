# Rank 38, no genuine 018 or 026: the last five five-type supports

These five independent rational obstructions exclude exactly the five previously remaining 5-type supports at rank 38 under the stated two global absences. They do not use the prospective 2,772 cost-21 bound or a new dark-cycle theorem. Together with the prior 121 five-type exclusions, all 126 of 126 candidate supports of size five in this branch are now excluded. With the established smaller-support exclusions, ≥6 selected types are necessary. No claim about all rank38 graphs or all 6-type supports is made.

| Putative support | Additional cone rows used | Lower bound for total of missing graph populations |
|---|---:|---:|
| 016,020,024,127,337 | 5 | >2039 |
| 016,024,127,230,337 | 3 | >958 |
| 016,125,127,230,337 | 3 | >2540 |
| 020,125,127,226,337 | 1 | >428 |
| 020,024,121,127,337 | 4 | >437 |

Precise perspective: for each stated support S, applying its previously proved Fano cap and the universal physical inequalities to the sum ∑_{k∉S} N_k (the ten selected types after omitting 018 and 026) gives a strictly positive number, contradicting containment in S. The five supports therefore do not need to have been demonstrated to be feasible before this test.

## New inequality, and the physical source behind it

We use the 513 translation-consistent graph-wide histograms in the no018/no026 fan inventory, regenerated independently for this certificate. At a fixed root of value i in a field of charge a and cost t, set s=number of allowed site values, u_j=#neighbors of color j, and n_j=#all sites of color j. Use U=(u_j for the s colors, then n_j−u_j−[j=i] for the s colors). Form the features F(U)=(1;U_j;U_j(U_k−[j=k]) for ordered indices j≤k). This normalization counts two *distinct ordered* sites also when the categories agree.

Every new row explicitly specifies its shell, sector, root color, retained feature indices c_0,...,c_l (including the constant) and signed integer coefficients w_0,...,w_l. For *every* possible U generated after the exact neighbor/translation sweep, the verifier checks ∑w_j F_{c_j}(U)≥0 using integers. Averaging this inequality over actual marked fields and roots gives a valid homogeneous cone inequality in the raw two- and three-site atoms. No claim that the signature list is realizable or complete in the reverse direction is required; it contains every physical signature. Optimizer cuts and column choices only proposed coefficients; validity comes from the independent exhaustive integer polynomial test. The roots' marks can also be restricted to C or to the nonnegative complement W−C: the histogram assertion holds field by field.

Specifically the constant is the fixed-root field mass, represented by ∑_k P_1(i,k). A near/far linear term is d_e·P_e(i,k) with e=1/0 and d_1=14,d_0=84. For a quadratic near/far feature, the raw vector is ∑_{c∈{0,1}}d_e d_{e,bc} T_{ebc}(i,v_j,v_k); e,b are the two root-adjacency bits, and c the edge between the other two sites, with d_{e,11}=2−e, d_{e,10}=d_{e,01}=12, d_{e,00}=71+e. A negative polynomial coefficient does *not* mean a negative certificate multiplier: signed polynomials are permitted because their total on every integer signature is tested, while the coefficients of all such inequalities in the dual are strictly positive.

## Physical inventory and short-shell corrections

For each (a,t), solve ∑ n_j=99, ∑j n_j=−11a, ∑j² n_j=t, requiring no genuine018/no genuine026. The existing short-profile classification in unitchart.py is applied: raw014/016/018/020/024/121/226/228/230/337 are unit; raw125 may have one +2 from 016; raw127 may have one +2 from 018 or one −2 from 226; raw026 may have one each ±2 from 121. Absence of a genuine field therefore must not zero the whole raw026 sheet or all raw127. Enumerate ∑u_j=14, ∑ju_j=−4i−2a and 0≤u_j≤n_j−[j=i]. Translation by mD_x, m∈{−2,−1,1,2}, shifts root by 3m, other neighbors by −m, applies constant folding h=floor((a+m+4)/9) and sign reorientation if needed. Its translated histogram is fully determined. If a required root has no neighbor row whose translated states survive at all charted targets, discard its profile. Every actual field/mark remains by induction. The exhaustive counts are 1525→736→612→526→513→513. Older Fano conditions, true-native versus nonunit strata, sectors, and rank38 scaling are the same as in the preceding rational fan census.

## Reproduction

Run `python geometry.py` (python-flint), `python verify.py`. The first regenerates all older geometric rows and verifies every one of the 16 occurrences of the new polynomials on every admissible signature, then reconstructs their exact raw atom coordinates. The second checks the 138-coordinate rational identities and signs. As before, `python verify.py /path/to/regenerated/rank38-135040-transfer-reduced.json.gz` and `python verify-shell-meta.py ATLAS_DIR` avoid trusting the included physical input subset. The standalone archive includes only used old atom rows and the necessary raw-index metadata.

## Independent replay

Rechecked the 513-profile inventory, all 100 inherited geometric rows, all 16 used polynomial occurrences and all five exact rational identities. The rational check was also run against the separately regenerated prior chart, and all 60 value sets and the raw atom index matched the canonical atlas. Archive SHA-256: `755641d5ae483b5f01bed5bef9f55387afbd3864d84623c9c4c53f5cd6a66904`.

Prior exclusions: [121 of 126 and the geometric source](../2026-12-21-rank38-colored-neighborhood-fan/README.md).
