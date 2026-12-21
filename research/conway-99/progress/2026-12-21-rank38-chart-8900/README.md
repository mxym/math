# Rank-38 global population consequences of excluding both cost-21 angles

Zhang, Yongxian · December 2026

Use the unconditional same-positive-edge angle-three and angle-four exclusions (the 41-orbit and 152-system exact replays), together with the physical prism cap, the cost-21/norm-20 active-edge budget, and the unit-234 transition. In rank 38 this gives the following **actual whole-graph** selected field totals. No rank-42 inference, automorphism assumption, four-type containment, or negative-triangle condition is used.

* Every graph: N018+N026+N337 ≥ **3605**.
* If neither 018 nor 026 occurs: N337 ≥ **39691**. Every 337 has two nonadjacent positive vertices, so at least **ten distinct 337 fields share a positive pair**, since 9·4158=37422.
* In that branch with 016 also absent: N337≥64281, hence some positive pair occurs at least 16 times. With 020 also absent: N337≥52696, giving at least 13. With 121 also absent: N337≥58795, giving at least 15. These are three independent subcases, not simultaneous assumptions.
* If neither 018 nor 337 occurs: the oriented neutral N026≥**86236**.
* If neither 020 nor 127 occurs: N018+N026≥**4996** by evenness.
* If neither 026 nor 337 occurs: N018+N020≥**3930** by evenness.

The population bound **39691** is 73824551/1860 before rounding. The 3605 bound is 255158086376173/70783440738. All quantitative rank-38 bounds here are lower bounds; no existence or full exclusion follows.

## Dependencies and field normalizations

With both angles excluded, the only possible absolute inner products for different same-edge cost-21 reflection directions are 0 and 2. Consequently the refined nine-word and tied-component proof gives N121≤8900 without further marking absences. Every same-parity pair of such directions has angle 2 and contributes a norm-20 line as in the 31-edge theorem. Hence j N121≤1386j(j+1)+31N020 for every positive integer j, now **unconditionally**. These two independent restrictions are used where needed; the latter is also valid in each H for eligible populations. The 8,900 rank-38 cap uses the additional rank/wing nine-word exclusion and four-tied-mate pigeonhole. The global no026 unit-234 transition N234≥6N121 is used only on the specified branch; the ordinary folded raw234 row is raw W234−22U121−2U337≥0 because the nonunits have mass 16U121+2U337. Multiplicity-weighted raw reconstruction from directed two-site cells is included. The graph-wide objective is always 344 times the folded selected populations.

Run `python3 verify.py` alongside `exact.json.gz`. The solver-free check uses exact rational arithmetic for all eight lower bounds and checks all new row normalizations, absences, parity roundings and pigeonhole thresholds. The original graph geometry and separate angle-exclusion replays are prerequisites, not recreated by this algebra checker.


SHA-256 of the verified replay archive: `20502720a7336ebd88a084e592693e2d1e643db4ae23cf96490e25c21fcc1203`.
