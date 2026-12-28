# Absolute product five is a universal upper bound at a 121/ordinary-016 through edge

Zhang, Yongxian

Let u be a genuine positive-charge 121 of a (99,14,1,2) candidate, with positive edge pq, centered direction z=u−(d_p+d_q)/2 (norm 12), and ordinary 016 field f through this edge, oriented positive at p and negative at q. **Then |z·f|≤5, and |z·f|≠4.** No exclusion of genuine 018 or 026, no mod-7 rank, and no second 121 direction are assumed. This strengthens the palette-free part of the [earlier through-angle theorem](../2026-12-28-121-through-016-angle-cap); it does not yet rule out product five.

Reflect the 121 along its edge if needed so j=z·f≥0. As in the earlier theorem, y=u−d_q−f is integral and neutral, y(p)=1, y(q)=−1, with y²=28−2j. In particular y is not zero and the neutral minimum 14 implies j≤7. For j≥2, y²≤24 ensures y is signed-unit: shifting a double in a neutral field of cost ≤24 would give a signed charge-one field of cost ≤19, below the universal minimum 21. Thus a positive/negative f-value on a dark site of the wrong sign for z is impossible; on a dark site y=z−f. This assertion does not use absence of 018 or 026. The two palette-dependent angle transfers from the earlier paper are **not** invoked. Its published 30 finite prices at j=4 already rule that angle out independent of palette (the original no-018/no-026 assumption was needed to handle other angles, not to form those 30 prices).

For clarity the exact finite system is the existing one used for j=4: enumerate the canonical signed 16-site ordinary nucleus, its 32 possible through edges reduced by 16 explicitly checked automorphisms to four, both signed tip wings and the permitted locations of the remaining eight old core vertices among the dark and unmarked roles. Retain all consistent old vertex-neighbor roles, endpoint incidences, and integral signed product j, and eliminate only wrong dark signs as above. For every resulting labeled board, the complete ordinary 016 zero footprints (113 native masks before role restrictions) give every possible outside column. The counts to be met are remaining total points by role, remaining old physical pair codegrees, and old vertex role balances. For roles other than unmarked the fixed neighbor counts are unconditional in the genuine 121; for unmarked sites the inequalities/eigenbalance in the source remain necessary. No rank test or additional field-palette inventory is used at any stage.

| j | Raw labeled boards, four root orbits | Reduced boards | Allowed exterior columns (sum) | Minimum strict price gap |
|---|---|---:|---:|---:|
| 6 | 24, 24, 8, 8 | 32 | 4,277 | 9 |
| 7 | 9, 9, 1, 1 | 14 | 1,645 | 20 |

For every board the saved integral row price has nonnegative value on **all** of its columns and strictly negative value on the required count vector. Summing over actual outside vertices contradicts that requirement. Only these verified integer inequalities certify the exclusions.

Run `python3 -IBu verify.py` with the earlier 121-through-016-angle-cap package in its normal sibling directory, or give its location as argv[1]. The standard-library verifier checks the preceding unconditional j=4 finite block, regenerates the four complete root orbits and all 46 new labeled boards/5,922 columns, and evaluates all prices with arbitrary-precision integers; it does not need an optimizer. This result alone does not exclude the Conway graph.
