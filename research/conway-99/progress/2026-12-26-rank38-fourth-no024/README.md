# The entire no-024 face of the fourth rank-38 entry is impossible

Zhang, Yongxian

In any rank-38 candidate with **no genuine 018 and no genuine 026**, a genuine 024 must occur. This excludes every support with all three of 018, 026 and 024 absent, without any restriction on the number of colours and without assuming that 121 or its nonunit raw-026 translations vanish. This is a whole subface, not the whole fourth entry or the whole rank. In combination with the [independent no-121 exclusion](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0), both 121 and 024 must be present.

**Geometry entering the certificate.** Let D=G016/2 count actual unoriented 016 lines, b_j count their unordered pairs of absolute product j, and g=G121. As in the [whole fourth-entry analysis](../2026-12-26-rank38-fourth-angle-five), no genuine 018 sets the 018-pair and mixed 016/018-pair coordinates to zero. No genuine 026 sets T=G026/2−4g to zero, **not G026 itself**. The [rank-free angle-three theorem](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md) forces genuine 026, so b3=0. Angle four gives an actual neutral square-24 field by subtraction and is absent with 024 (all raw norm-24 fields are signed unit). The established angular exclusions leave no product five, six or eight, and the original atlas has no other product above two. In particular the [new all-rank angle-six proof](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0) is used; the fourth entry allows 121. The [physical shared 121-axis bound](../2026-12-25-rank38-no8-fourth-actual) is g≤1386+G024/2, hence g≤1386 on this face. This is not the restricted no-121 table.

Form M=Σ_f ffᵀ over one representative per unoriented actual 016 line. These fields lie in the 44-dimensional real −4 eigenspace. Cauchy therefore gives
```
44(256D+2b1+8b2) = 44 tr(M²) ≥ (tr M)² = 256D² ≥ 256(282D−141²).
```
The last inequality is exactly 256(D−141)²≥0, valid also when D=0. This is the named `new/welch141` row. No solver estimate, guessed D, or rounded combinatorial intermediary is used in the proof.

**Explicit original-coordinate Farkas certificate.** The 29 strictly positive rational multipliers, 69 unrestricted coloured chart identities, and the three zero scalar forms n18,T,G024/2 are in `certificate.json`. The 29 inequalities are basic nonnegative physical atoms and coloured rows, three halfspace rows from the 513 full-field histograms in the [whole-domain convex construction](../2026-12-21-rank38-six-type-convex), the unrestricted harmonic row pair2/−8, the [rank-38 Fano cap of 56 unoriented lines (G014≤112)](../2026-12-24-rank38-eight-and-fiftysix/README.md) and [unrestricted Hoffman–Fano matching (G222≥G014)](../2026-12-24-unrestricted-hoffman-fano-matching.md), the [physical 042 inventory](../2026-12-25-rank38-independent-042-whole-entry-bracket), nonnegative b0,b1, the displayed angular moment and the true 121 cap. None comes from a no-121 histogram or a small-support hypothesis: the 513-histogram inequalities used inside the earlier individual six-colour proofs are the colour-signature inequalities **before** imposing any six-support zero. The program checks their raw coefficients against the hash-pinned parent. The remaining signed multipliers are explicitly computed from genuine zero angular coordinates. The sum on all **221** coordinates is exactly the negative constant −1. Each original inequality is nonnegative, a contradiction. In particular an unreported numerical infeasibility flag is not the proof.

**Independent replay (Python standard library, no solver).** From `research/conway-99/progress/` concatenate the 13 numbered files `2026-12-23-rank38-four-family-overlap-2986/rank38-four-families.zip.b64.{00,…,12}` then base64 decode to `rank38-four-families.zip` (SHA-256 `3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c`). Supply the unmodified inputs:

```
python3 -IB verify.py rank38-four-families.zip \
  ../2026-12-24-rank38-global-small-shelf-prices/verify.py \
  ../2026-12-21-rank38-six-type-convex/replay.tar.gz
```

The two other inputs are pinned within the verifier (base Python git blob `2b5cb49495c2a15f477f313c1927becf56534f7c`, source tar SHA-256 `2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be`). The 69 signed unrestricted coloured rows come from the unrestricted original archive only. `FZ=BZ=False` throughout. No rank-42 or no-121 rows enter. The verifier replays the arithmetic against published parent geometry; it does not itself prove the upstream angular and histogram-classification theorems.

A separate cold replay downloaded the three complete original inputs from the repository, checked both SHA-256 pins and the base blob SHA, and obtained exit 0: PASS 221/221 exact coordinates, 29 positive rows, 69 universal identities, 3 declared absences, 25 explicit forced-zero angle coordinates, sum = -1.
