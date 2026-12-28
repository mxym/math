# Joint station and original-coordinate limits for the fourth branch

Zhang, Yongxian

Assume rank 38 and the fourth branch with genuine 125 and 230 and without genuine 018 or 026. Both possibilities for genuine 228 are included. Write D for the number of ordinary 016 axes, V for the number of actual positive-charge 230 fields, A for the number of actual positive-charge 125 fields. The following are simultaneous necessary conditions:

| Assumptions | D | V | A | A+V | A−V |
|---|---:|---:|---:|---:|---:|
| Both remaining supports | 98…222 | ≤8364 | ≥9928 | ≥16482 | ≥1846 |
| If Q0=0 | 98…148 | 331…4179 | ≥15038 | ≥18387 | ≥10859 |

Here Q0 denotes the zero-opposition, common-shore, acute-angle-two ordinary-016 contact only. The second row does not assume that the 228 shell is absent. No part of this package proves Q0=0, nonexistence of these two supports, or nonexistence of the graph.

**Proof.** The [per-vertex graph occupancy proof](https://github.com/mxym/math/commit/38275007ad768301ff422f44346d9854158ac8ce) gives D≤222 on both supports and D≤148 when Q0=0. Add this single original affine inequality to the [previous original-coordinate inventory](https://github.com/mxym/math/commit/68bdd6c3aa1fc89e39b70afc38b27757e75daf93), preserving all normalizations. The conditional row can in addition use the already certified projected necessary inequalities of the [pure-red-free package](https://github.com/mxym/math/commit/204ec1ed762439789ebb36b8178c484c07a1767c). No such row is used for any unconditional price; this is explicitly asserted. The optional inequality 16D+V−4U≥2689 is the fourth-branch #312 inventory, independent of the presence of 228. Each file is a rational nonnegative linear combination of original inequalities plus a signed combination of original identities. All 220 variable coefficients cancel; the remaining constant is strictly between the integers recorded in the verifier. Integer counting then gives the displayed bounds. Earlier global D≤249 pays any tiny residuals on b_j via their exact upper caps.

**Reproduction.** Run `python -IB verify.py` from this directory in the repository checkout; it locates the earlier physical price table using its pinned SHA. Alternatively set CONWAY_PRIOR to the directory of the pure-red-free package and pass the same five input paths as its verifier. The certificate uses Python's standard library, not a solver or a floating-point tolerance. The unconditional D≥98 applies to the conditional row as well.
