# Low-337 tradeoffs across rank 38, a rare 335 shelf, and actual long-axis inventories

Zhang, Yongxian

Throughout, n and T are **unoriented genuine** neutral 018 and 026 lines, B counts positive-charge actual 337 fields, G335 denotes the ordinary positive-charge 335 count, and M=B+T. The signed/unsigned conventions matter. All four 018/026 entries still remain; the results below are necessary physical inventories, not a contradiction.

## Supporting lines, not just cutoffs

Write f_i for each exact rational intercept and q_i for the corresponding positive B tariff printed by verify.py. Dropping the artificial cutoff from the original 221-coordinate identity gives the following valid rows:

| Scope | Quantity bounded below | approximate tariff on B | Lower consequence |
|---|---|---:|---|
| Unrestricted rank 38 | n+T+q₁B | 0.06282 | B=0 forces n+T≥2,851 |
| Unrestricted rank 38 | n+T+q₂B | 0.05285 | B≤10,000 forces n+T≥2,242 |
| No genuine 018 | T+q₃B | 1.52853 | B=0 forces T≥70,576 |
| No genuine 018 | T+q₄B | 1.49547 | B≤10,000 forces T≥55,422 |

Here q₃=150303387/98331007 and f₃=6939739876782/98331007; q₄=31534242/21087977 and f₄=1484064247836/21087977. The first and third certificates were obtained by putting B=0 in a preliminary LP. Their fans, counts and remaining rows were constructed **without** that absence. Releasing the negative equality multiplier therefore gives a valid B tariff over the full stated scope. In the other two certificates the positive multiplier of 10000−B is moved into the objective, not silently retained as an assumption. All four exact intercepts and tariffs are verified coefficient by coefficient.

A fifth unrestricted-in-B identity on the **no-018** branch is

    84,278 M − 48,439 G335 ≥ 5,018,937,748.

This is not a fitted interpolation. Releasing the cutoff M≤59,553 from its exact 71-term original-coordinate identity gives the displayed integral coefficients. Hence M=59,553, 59,554 or 59,555 permits at most 1, 3 or 4 ordinary 335s respectively. Even at M≤60,000 it permits at most 779. These are *ordinary* physical fields, not native-shell minima and not 125s. Every charge-three square-35 field is unit: its sum is −33, so the only nonunit would have one −2 and no positives; adding the station vector there gives charge four and square 42, less than its absolute signed sum 44.

## No 337: disjoint inventories in three live entries

We use the already established [whole-rank two-shelf physical inverse and harmonic prices](https://github.com/mxym/math/commit/a2ddc704313398b1b5db66648265bab4df85c310). The first shelf supplies at least binom(n,2) different actual unoriented neutral outputs, squares 36–56. The other supplies distinct represented centered squares 70–90 from true 026/337; when B=0 these are genuine-neutral two-026 sums. Their supports need not be disjoint; it is their squared-norm ranges that do not overlap.

* With **no 337 alone**, the combined output count is at least **495,453** (in particular when 018 and 026 are both present). The fresh physical supporting row binom(n,2)+22T ≥ 1,358,550 is combined with the monotone quadratic long-axis price, respecting the triangular number binom(n,2). The exact integer lower envelope occurs at T=52,076, n=653; no graph achieving these numbers is asserted.
* If additionally there is **no 026**, then n≥2,851 gives **4,062,675** distinct outputs entirely on the first shelf.
* If instead there is **no 018**, the new T≥70,576 gives **1,065,603** distinct outputs entirely on the second shelf, improving 994,091. Moreover T≤118,866. The lower value applies to unoriented genuine 026, not the larger raw shell. These improvements refer to the relevant B=0 subfaces, not to the whole four entries.

When 018 and 337 are absent, every 026 has matching shores, and each same-shore edge is capped by an opposite-sign vertex. Write E for the sum of both shores' edge counts over all T lines. If E=0 then T≥70,894; if T≤70,600 then E≥30,748. The latter requires at least 3,844 different axes with an edge (each contributes at most eight); it does **not** establish that any axis has the maximum of four edges per shore. Numerical minimizers of T may have different E.

The second inequality also forces at least **10,250 distinct actual charge-two 234 fields** with a marked edge, not merely raw 234-shell coefficients. More generally, at *every rank*, use E,C,H as in the [two-physical-mark theorem](https://github.com/mxym/math/commit/6a3aa35e55f6df69661ceb57281d1118de417fff). There are E−C−2H signed 026 same-shore edges that constitute a two-vertex component and have an opposite-sign triangle cap. Orient u with that edge A positive. Then g=D_A−u is a signed-unit charge-two field of square 36+26−28=34. On A its values are both +1, on the unique cap −1, and outside the cap no vertex sees both endpoints. No other positive of u sees A. Thus no entry doubles; the two g-positive endpoints form an isolated edge of the six-point g-positive shore, and their cap is g-negative. Conversely, for a unit such g and any isolated g-positive edge with a negative cap, u=D_A−g is unit neutral of square 26, and A is an isolated positive edge of u with a negative cap. Hence this correspondence is bijective with the specified **marked** 234s. Each genuine 234 has at most three two-vertex components on its positive six sites. This yields 3 times the number of eligible actual 234s ≥ E−C−2H. When B=0 both C,H are zero. No one-use assertion across the three possible marks is needed.

## Physical domains and replay

Use the original rank-38 arithmetic chart and the [six-type scalar fan data](../2026-12-21-rank38-six-type-convex/replay.tar.gz). The archive is pinned to SHA256 2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be. We **regenerate**, rather than import fourth-entry station equalities, in four actual domains: the unrestricted palette (526 surviving field histograms), no 018 (514), no 337 (508), and neither 018 nor 337 (496). In the two no-337 domains include the all-rank matching theorem at the actual signed-unit 026 alone: a signed site can have at most one neighbor of its own sign. Never apply that cut to a nonunit 026 or assume an absence of raw 026. Genuine 337 is always unit whereas nonunit neutral square 26 may exist.

The supplemental rows are the previously published [unrestricted 123/neutral price](../2026-12-24-neutral-slots-long-axes-joint-budget.md), [026 single-double red-deletion bound](https://github.com/mxym/math/commit/2c975824da638a135d7771a00c023a5ddd717edb), [whole 028/042 inventory](https://github.com/mxym/math/commit/75ed8b68f709dc646eb08c70d1d2dd6f2522b74c), 121 edge/024 bound, and [two true 026/337 mark tariffs](https://github.com/mxym/math/commit/6a3aa35e55f6df69661ceb57281d1118de417fff). The [frozen two-shelf theorem](https://github.com/mxym/math/commit/a2ddc704313398b1b5db66648265bab4df85c310) is reused, not rerun as a new proof; verify.py repeats its documented rational lower-envelope calculation for the present quantities. No fourth-entry positive-020 lower bound or face-specific 014 cutoff is used here.

Run with Python and python-flint (the last argument may be an offline import directory):

    python -I verify.py ATLAS_DIRECTORY BASE_PY SCALAR_REPLAY_TAR_GZ PYTHON_FLINT_DIRECTORY

The atlas.json.gz and unres.json.gz inputs are those pinned by the original base.py, git blob 2b5cb49495c2a15f477f313c1927becf56534f7c. No solver or network is used by the verifier. It reconstructs all required fan rows in each domain, verifies every original rational coefficient and multiplier, releases the stated artificial cutoffs, and rounds the physical integers separately.
