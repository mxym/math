# If 020 and 024 are both missing, at least 650 genuine 230s are necessary

Zhang, Yongxian

**Theorem.** For every rank-38 palette missing genuine 020 and 024, the number V of genuine charge-two cost-30 fields is at least **650**. No positivity or absence of 016, 018, 026 or 337 is assumed. This strengthens the [qualitative three-marker disjunction](https://github.com/mxym/math/commit/0f51995f247d2de8cd52ac4ddd31f0d05945888b) in this case. In particular the earlier 5,293 bound for the subcase *also missing 016* is unchanged and is stronger there.

Here are the individual verified lower bounds, where D counts unoriented ordinary 016 axes. J counts original-native Hoffman 22-sets.

|D range|upper bound on J used|V lower bound|
|---|---:|---:|
|0–20|none|1015|
|21–39|none|729|
|40–49|none|650|
|50–52|23|687|
|53–63|17|2174|
|64–81|12|3643|
|82–98|8|5055|
|99–120|5|6125|
|121–129|1|8074|
|130–138|0|8625|

**Why these are all the D values, with the stated J caps.** By the real 016 angle and native-orthogonality arguments in the [preceding paper](https://github.com/mxym/math/commit/0f51995f247d2de8cd52ac4ddd31f0d05945888b), the ordinary axes have off-diagonal inner products of absolute value at most two (no 024), and all are orthogonal to native 22-sets. Trace Cauchy requires at least ceil(256D/(252+4D)) real dimensions; this expression exceeds 44 at D=139 and increases thereafter. The native centered span is contained in the complementary dimensions. In the last seven rows its dimension is respectively at most 15,14,11,7,4,1,0. The first two give J≤23 and J≤17 by the [24-set rank-16](https://github.com/mxym/math/commit/ac45d91d4adca9a3b9e23a92fc7943f719d893e0) and [18-set rank-15](https://github.com/mxym/math/commit/4ac82c54e9e8db3ca4e82f2ed6b2f9878a8f6d2f) theorems. The next three use [rank≥n−1 for every selection of n≤13](https://github.com/mxym/math/commit/eefb562950a688bd37224c041e77a0679755c84f). Finally two distinct 22-sets do not have collinear centered indicators, and every such centered indicator is nonzero. All these deductions concern the original-native family, not all 22-sets.

**Certificates.** The case bounds apply to the original rank-38 price cone before imposing any entrance. On each interval impose only lo≤D≤hi and its secant D²≤(lo+hi)D−lo·hi; since D²=D+2Σb_j this is a linear original-coordinate row. Where stated one may impose cap−J≥0. The remaining two-shell and three-marked-station rules come from the [unrestricted price construction](https://github.com/mxym/math/commit/0f51995f247d2de8cd52ac4ddd31f0d05945888b). In particular the [two physical native 137/028 rows](https://github.com/mxym/math/commit/60404b334f8ce5bf249eb75c9935ec612eafdcad) used here are the general signed-double inequalities, not the scope-restricted exclusion proved later in that reference. The verifier reconstructs these two rows from the integer station atlas. The objective is the genuine positive-charge population G230, counted once. A coarse independent price V≥626 on D=0..52 is included as a check, not added to the table.

Run `python3 -IBu verify.py` in the full checkout, or use the six original file paths of the [previous full-palette verification](https://github.com/mxym/math/commit/d309ab58b4c3ad9879979a19516f58100c93a060). This is a standard-library all-221-coordinate verification with exact fractions, not a floating-point minimization. It proves the stated integer bounds, not that any endpoint is attained.
