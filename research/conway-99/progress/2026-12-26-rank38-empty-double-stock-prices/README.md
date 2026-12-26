# Two absent or low physical inventories after removing the empty 026 bins

Zhang, Yongxian

Let B count positive-charge 337 fields, T count true unoriented signed-unit 026 lines, L24 count unoriented neutral cost-24 lines, and D16 count unoriented 016s. On the **entire rank-38 face D16=0**, allowing unrestricted 018, 121, Hoffman and 337 populations,

    B + T ≥ 684,       B + 4T ≥ 2586,       B + 10T ≥ 2781.

Thus in the absence of both 016 and 337, T≥684 (previously 71); when 016 and genuine 026 are absent, B≥2781 (previously 778). On the **entire T=0 face**, including arbitrary D16 and B,

    B + L24 ≥ 174.

This raises the lower bound on L24 without true 026 or 337 from 125 to 174, without banning 016. Neither the genuine-026 absence face nor the 337 absence face as a whole is excluded. The present LP puts no sufficiently small upper on T.

## Actual incidence and the original coordinates

We use the [physical empty-two-double theorem](https://github.com/mxym/math/commit/63f34dc82c3e136d7de84d5a64dd6732f8a08ec6) together with the [complete one-double pair classification](https://github.com/mxym/math/commit/dafa2fca13c562132de8ba6d3eff8aa2d7109626). A cost-26 box population with n genuine 018 decompositions contributes n to E=a5 and n(n−1) to its ordered moment K. Every 26-position in a real box contributes one unordered pair; thus K=2R+4V+2Y for boxes (16,26,30),(20,26,26),(22,24,26), respectively, each box counted once. There are 3g one-double, g empty two-double, and T true signed-unit bins, g=G121. The fact that two-double bins are empty does not impose g=0.

When D16=0 no red pair exists. Give each one-double its actual bin size i=0,1,2 and each unit its actual size j=0,…,22, using the [rank-38 red-free unit bound](../2026-12-25-rank38-026-axis-capacity/README.md). This appends 26 nonnegative physical population counts to the original 221 coordinates, including the empty bins. Their two totals are 3g and T, their total moments are E and K. Write Ps,Pu for their *unordered* second moments. Every pair on a one-double owns a V-box with its other 26 position signed-unit. Every Y-box has a signed-unit 026. Therefore V≥Ps, Pu≥Y+V and Ps+Pu=2V+Y. In particular this is a simultaneous census of the original box positions and not a new pair budget. Neither B=0 nor T=0 is imposed in any of the three 247-column receipts.

With T=0, retain the original 221 coordinates, permit 016 and 337, and impose only the published V=Y=0, E≤9g, K≤2E and integer tangents K≥2l E−3l(l+1)g, l=1,2, since every one-double bin now has size at most three. The fourth receipt is valid under just T=0. The older bound 64L24 on the native part of (20,24,28) is imposed only on this face.

The remaining input rows come from the [original all-221 ledger](https://github.com/mxym/math/commit/8ef9ea4456ec64ec85026cc6dc58307775ab4a85) as in the [previous true-026 restoration](https://github.com/mxym/math/commit/dfac5959b8aee727bebd57fde385a30ae529c402), without inheriting its D16=0 in the fourth receipt. In particular no restricted 123price, fprice, oneDouble55, T88 or T22pairs is used. The unconditional 016/016 angle-five/eight prohibitions remain, and zero 016/016 or 016/018 inventory is imposed only if D16=0. **All four receipts are positive rational combinations of physical inequalities plus signed combinations of physical equalities.**

Cold replay with Python standard library and the SHA-pinned original source.zip and base.py:

    python3 -I check.py source.zip base.py cert-D-B1-T1.json
    python3 -I check.py source.zip base.py cert-D-B1-T4.json
    python3 -I check.py source.zip base.py cert-D-B1-T10.json
    python3 -I check.py source.zip base.py cert-T-H1-B1.json

The strict rational lower bounds before integer rounding are 683.511220…, 2585.314949…, 2780.317414… and 173.385521…. No numerical feasibility or floating tolerance is used by this checker.

Independent cold replay: all four certificates PASS, each exact on all 247/221 coordinates. The 129/140/141/129 weighted rows contain 101/103/102/86 positive inequalities respectively, with zero residual and exit status 0.
