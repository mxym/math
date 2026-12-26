# Unrestricted rank 38: a three-price tradeoff for genuine 018 and the three short inventories

Zhang, Yongxian

Let D,n be the **unoriented** genuine neutral 016 and 018 populations, and put S=L020+L022+L024, also in unoriented lines. In every rank-38 Conway candidate, with no restriction on 026, 337, Fano, 016 or any other population,
```
n+S ≥ 886,      2n+S ≥ 1181,      D+n+S ≥ 1239.
```
The exact supporting values are respectively 21486242/24255, 1909216/1617 and 41938930/33873. For example *either* large branch with no genuine 018 must contain at least **1181** of the three short directions. The third inequality is a further joint tariff; its right-hand side does not assert that each family occurs. This does not replace the [unconditional S≥21](https://github.com/mxym/math/commit/2fa7411c8c4b38870c9217e6dabccb5771d73c10) when n is large.

**Strictly conditional second table.** These are separate receipts for the same rank. None of the three preceding prices assumes their extra absences.

| Extra absences | Actual quantity | Lower bound |
| --- | --- | ---: |
| 018 and 020 | L022+L024 | 3310 |
| 018, 020 and 024 | L022 | 4725 |
| 018, 020 and 024 | genuine unoriented 026, G026/2−4G121 | 13426 |
| 018, 020 and 024 | genuine positive-charge 337 | 6148 |
| 018, 020 and 024 | positive-charge 230 | 23396 |

In particular the 4725 does **not** apply to the whole no020/no024 face when 018 is present. Cost-30 charge-two fields are signed-unit by the [all-rank 022/230 exchange](../2026-12-25-rank42-022-centers-edge-exchange/README.md). No candidate graph has been constructed or completely excluded by these bounds.

**Proof on the original inventories.** Start from the 221 original coefficients of the [three-stock whole-rank checker](../2026-12-26-rank38-three-stock-whole-rank/README.md), not a conditional no-018 or no-026 optimum. The [rank-38 short-incidence chart](../2026-12-26-rank38-three-shorts/README.md) constructs the nine positive finite kernels on the norm-four residual sphere (including signed class coincidences) and their Schur products with real spherical harmonics. Here only the within-016 nonnegative sums are used. In the notation of that checker these are rows DReal/j/k; no 018 or mixed block is imported as a conditional equation. The within-016 angle counts b_i satisfy D²=D+2Σ b_i on a single graph, giving the exact integrality row (D−t)(D−t−1)≥0. Use the [global D≤432 bound](https://github.com/mxym/math/commit/f43afaf33147c2745303c7c0146a3d0286e42f72) and [angle-six exclusion](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0).

If F=G014/2 counts unoriented Fanos, then C(F,2)≤L020+2L024, as proved in the [three-short price and endpoint proof](../2026-12-26-rank38-three-short-stock/README.md): orthogonal Fanos are excluded, absolute 1/2 use the established 024 receipts, and an angle-four pair sums to a distinct actual 020. Thus L020+2L024−jF+j(j+1)/2≥0 for every integer j. We use F≤1 **only** if both 020 and 024 are absent. On no-018 rows all real 018×018, 016×018, and their 018 rectangle subcounts vanish, including corresponding signed-class coincidences. Each forbidden neutral shell also erases any source pair whose sum/difference has its cost; costs ≤24 are genuine signed-unit by station inversion. The [real 016 angle-three theorem](https://github.com/mxym/math/commit/2d4a466954342d7a6515f76dd6a75c8745aa1794) charges distinct genuine 026s, hence T−b3≥0 even when nonunit raw 026s are present.

**Scope of contrast rows.** No `clr/` or `nativeDoublePayment` inequalities are admitted in the three unconditional cases, or the two-absence case that permits 024. Only on the last four (with 024 absent) can [the no-angle-four lifting argument](../2026-12-26-rank38-three-shorts/README.md) be applied: all 016 products between distinct lines lie in [−3,3], so comparisons are uniquely recovered from their residues modulo seven. Bucket contrast orthogonality and its trace estimate then hold, even if genuine 026 is present. No absence-of-026 equality, conditional contrast dimension or fourth-entry restriction is imported. The script validates positive weights of all inequalities, checks the signed equalities, and demands that every one of the 221 coefficients of the objective agrees exactly. Rational prices are rounded up only at the end.

**Reproduction.** Run with standard-library Python, using the published pinned native atlas source.zip and base.py (the [original atlas package](../2026-12-24-rank38-global-small-shelf-prices/README.md)), and keeping the full three predecessor directories in the paths below:
```
python3 -IB verify.py source.zip base.py \
  ../2026-12-26-native-016-contrast/check.py \
  ../2026-12-26-rank38-three-shorts/verify.py \
  ../2026-12-26-rank38-three-stock-whole-rank/check.py
```
No optimizer, float or auxiliary search file is needed. The single prices.b64 decodes to gzip-compressed JSON, verified by SHA-256 e98a153b84b40915feae8fe4b9bbcd7a7d57beda0020cea76e53c9f6ed6f4e0d after decompression. Each target and its allowed conditions are predeclared in the checker, not chosen by the JSON.
