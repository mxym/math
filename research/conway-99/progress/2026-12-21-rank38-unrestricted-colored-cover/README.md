# Unrestricted rank-38 station inventories: at least 4,523 cover markings

Zhang, Yongxian

Assume only an SRG(99,14,1,2) of native rank 38. **No shell absence is used.** All counts below are actual oriented genuine graph-wide populations. Rebuilding on the full inventory, rather than transporting a conditional solution, gives five separate exact necessary inequalities:
| Objective | Certified rational bound | Integer consequence |
|---|---:|---:|
| N018+N026+N337 | 22649653/5008 | ≥4,523 |
| N016+N018+N020+N026 | 3935098/20599 | ≥192 (all neutral counts even) |
| N018+N020+N026+N230 | 414108808/133389 | ≥3,105 |
| N018+N026+N121+N127 | 48817/7 | ≥6,974 |
| N018+N026+N127 | 1203/7 | ≥172 (recovers the preceding chart result) |

Neither 127 nor 337 alone is forced by this relaxation; these are necessary covers, not a graph nonexistence proof. The first bound improves the earlier 4,180 necessary cover. In the primary three-shell cover, 018 and 026 are oriented neutral pairs, while 337 has a charge orientation: ceil rather than an even rounding is the unconditional conclusion. No 513-profile result on graphs without 018 or 026 enters this package.

## Proof and replay
The physical model and profile census are as in the [neighboring colored-fan construction](../2026-12-21-rank38-colored-neighborhood-fan/README.md). For clarity: every integer field has 99 sites, sum −11a and square norm t; a site of value i has 14 neighbors of weighted sum −4i−2a. Enumerate its full colored neighbor vector u within the site's global histogram n. Translation by mD_x for m=±1,±2 shifts the root by 3m, its neighbors by −m, then folds by the constant h=floor((a+m+4)/9), changing charge to a+m−9h and squared cost to t+23m²+2m(7i+2a)−22(a+m)h+99h². Only discard when a required root has no neighbor vector whose images remain in all charted target shells. Every physically realized field survives by induction. The unrestricted orbit has 1,571 initial admissible profiles, then 750,625,539,526 and 526 after the final no-change pass.

The short-shell unit/nonunit table is the public `unitchart.py` classification, with **all** of its nonunit alternatives retained: raw125 with +2 from 016; raw127 with either +2 from 018 or −2 from 226; raw026 with up to one double of each sign, from 121. No native genuine input type is set to zero. On isotropic shells both W (extension average) and C (native) as well as nonnegative E=W−C may be counted, never identifying C with W on a nontrivial shell.

Take the long list U of near counts u_j and far counts n_j−u_j−[j=i]. For any root and the two other distinct marked sites, U_h(U_k−[h=k]) counts exactly their ordered occurrences in the selected categories. Its mean is a known weighted sum of two raw labelled triple atoms, according as the other two are adjacent: multiplicities d_e d_{e,bc}, where d_e =14 or 84 and d_{e,11}=2−e,d_{e,10}=d_{e,01}=12,d_{e,00}=71+e. Here e,b encode near/far from the root and c indicates whether the other two are adjacent. The ordinary station/neighbor one- and two-color bounds arise from the same integer lists. Rational null relations among the columns 1, U_j, and U_j(U_k−[j=k]) therefore give valid equalities on the original atom atlas, independent of the graph rank. Adding them to the 138-coordinate rank-38 model gives 72 independent unrestricted linear conditions, leaving 66 coordinates including the affine unit. No floating test is needed to verify any certificate.

Run `python geometry.py` (python-flint required) and `python verify.py`. Use `python verify.py OTHER_CANONICAL_138_CHART` for independent chart provenance, and `python verify-shell-meta.py ATLAS_DIR` to compare all 60 value sets and 4066 raw labels with the preceding public atlas. The verifier rejects signed multipliers on inequalities, rejects every zero-population assumption and every conditional-No026 source, and recomputes sums in physical chart labels. Used older six-word/020 inequalities and the rank38 G016/G121 absolute caps retain their original unconditional scope.

Full independent replay regenerated 89 selected physical rows, checked the five rational witnesses in both coordinate bases, and matched all 60 value inventories and raw atom labels. As in the preceding package, put the regenerated atlas source directory on `PYTHONPATH` when running `verify-shell-meta.py` to resolve its imports. Archive SHA-256: `cdc7dd1bdf2d2dc4d916eb0d7e5692d4a18da1f50b88a931dda23536b5b90a61`.
