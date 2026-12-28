# Actual 018 frame variance: concentrated double-edge incidences

Zhang, Yongxian

In the rank-38 entry with actual 018 and no actual 026, let B count positive-charge 337s, L all unoriented actual 020s, N the unoriented actual 018s, and R the sum over these 018 axes of the number of their 36 physical crossing edges carrying two independent centered 121 directions. A through edge gets **one** incidence per 018 axis, not two. On the B=0 face the following distinct inequalities hold simultaneously subject to the respective additional caps:

| L bound | R at least | stronger relative demand | number of 018s with at least s double edges |
|---|---:|---:|---:|
| ≤115 | 143203 | R−34N ≥3340 | ≥1670 with s=35 |
| ≤125 | 118285 | R−26N ≥9444 | ≥945 with s=27 |
| ≤150 | 93375 | R−20N ≥8704 | ≥544 with s=21 |
| ≤200 | 50113 | R−10N ≥7175 | ≥276 with s=11 |

If k≤36, each axis with at most k occupied edges contributes nonpositively to R−kN, while any remaining axis contributes at most 36−k. This proves the last column. In the first row at least 16 of the 18 support stations on each of those 1670 axes have **all four** incident support edges doubly centered. The result is a necessary condition, not an exclusion of L=115; it makes no assumptions about the other short marks.

## A physical moment independent of the center classification

Let A be the 99-point graph adjacency matrix. The projection P onto its 44-dimensional real −4 eigenspace is (27I+J−9A)/63: this follows either from the three graph eigenvalues (14,3,−4) or by squaring with A²=12I−A+2J. Choose either orientation of each actual 018 signed vector f, and define S=Σ ffᵀ and X=S−(18N/44)P. Then X=PX=XP. Each genuine 018 has two independent shores of size nine, with four cross-neighbors at every support station. Hence for a physical edge e=pq its number t_e of through axes is −S_pq, Σ_e t_e=36N, and X_pq=−(t_e−4N/77). See the [previous signed-edge demand](https://github.com/mxym/math/commit/1497567048cea597f1408769f3aa9dc41844eb74) and the [independent-shore classification](../2026-12-25-all-rank-018-slot-and-support/README.md).

For every p, its 14-neighborhood induces 7K₂. The principal submatrix P_N is (27I+J−9A_{7K₂})/63, with eigenvalues 32/63 on constants, 18/63 on pair-constant zero-sum vectors and 36/63 on pair differences. For the pth row x of X, which lies in the eigenspace, restriction to N(p) thus gives Σ_{q~p} x_q² ≤ (36/63)||x||². Indeed the square norm of the restriction map on ran(P) is the top eigenvalue of its Gram P_N. Sum over rows, counting each graph edge twice:

    Σ_e (t_e−4N/77)² ≤ (2/7) tr(X²).

If a_j counts distinct unordered unoriented 018 pairs of absolute inner product j, then

    N²=N+2Σ_j a_j,
    tr(X²)=324N+2Σ_j j²a_j−(324/44)N²,
    Σ_e t_e² ≤ C := (1296/693)N² + (2/7)tr(X²).

All these identities use *all* actual 018s. No mutual orthogonality of those axes is assumed. The frame inequality itself holds before imposing B=0, the absence of 026, or any rank-38 information.

## Actual two-population tangents and exact prices

Let g be the positive-charge 121 field count; the number K of non-double graph edges is ≤1386−g/2 by the rank-38 two-direction bound. For integers i>j≥0 use t²≥(2i+1)t−i(i+1) on every non-double edge and the j tangent on the remaining edges. Their through incidences total 36N−R and R respectively. Thus

    0 ≤ C −36(2i+1)N +2(i−j)R
        +[i(i+1)−j(j+1)](1386−g/2)+693j(j+1).

The sign permitting substitution for K is positive. Each inequality in this new family is independent: combined prices need not pretend the distinct square budgets exist multiple times. The [previous orthogonal-box bound](https://github.com/mxym/math/commit/1497567048cea597f1408769f3aa9dc41844eb74), ordinary-016 rank-38 [star bounds](https://github.com/mxym/math/commit/2e8bc2cf316767a2278493cbd16e06a319577b24) and all-rank small-shelf/three-stock ledger have the same conventions as in the cited signed-edge demand. Q≤5cL/12 if L≤c. The eight JSONs are integer/rational certificates in the original 221 coordinates, plus the coefficient of the single physical incidence R. The verifier checks each positive inequality multiplier, signed equality, objective, integer ceiling and residual. Standard library: run `python3 -IB verify.py` from this folder, or pass the original 2986 atlas ZIP, small-shelf verify.py and three-stock check.py as three arguments.

Independent full cold replay by the maintainer exited 0. All eight original-221 prices passed exactly, with 104/107/141/102/139/107/139/136 terms and the stated integer ceilings 143203/3340/118285/9444/93375/8704/50113/7175; every physical R coefficient is one.
