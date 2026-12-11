# PG(6,3) upper bound 126: excluding a 127-cap

Author: Zhang, Yongxian. See [reproduction instructions](REPRODUCE.md) and the [audit appendix](2026-12-11-pg63-N127-upper126-audit-details.md). This excludes a 127-cap (and therefore any larger cap), but does not construct a cap of size126. It uses unchanged local results from the [earlier fixed upper-127 proof](https://github.com/mxym/math/blob/3cd9bceee63a6d282a041fb71189bb10d596bd0a/research/theory-2026-12-11/pg63-cap-upper-127/README.md), not the upper bound itself.

## Prerequisites and absence of 9-solids

A putative cap S has exactly127 points and spans the ambient projective space. Use the local geometric inputs already strictly scoped in the upper127 proof. The sum of the four H through a K with x points is 127+3x; the K through a fixed J partition the points outside it.

A 20-cut with a 9/10-solid cannot have a section of size≥49 (which is Hill). Its H sizes total187. By unordered enumeration the only types are 43/48/48/48, 44/47/48/48, 45/46/48/48, 45/47/47/48, 46/46/47/48, 46/47/47/47. For the first three selected double48 holes total51, each≥23. In the next two select 48+47, leaving respectively (25,27)/(27,25) or (26,26); for the last choose two47 leaving (26,27)/(27,26). Use the same real H48/H47 catalogues through the seven known bad K20s and the strengthened exact physical hole tests. These have all completed. Thus no bad20. To exclude a J10 needs a separate step: 117=13·9, so each of the thirteen K through J10 must be K19, and every H through J10 must be H46 (four K19 through J give 76−30=46). The exact J10-pair test over that literal K19 uses true 9/9/9/9 H46 tails and other affine sizes27/27; it has completed all ten pointed chart types and zero positive pairs, so no10. With no10, any H through any J9 is at most47 by the same complete-K19/J* proof as at N128. There is a genuine K19 through such a J9 because 118/13>9. Importantly H48 through J9 cannot have *any* K20, not just K20s containing J.

The true K19 pencil totals184 and every mate≤47. Shapes: 43/47/47/47, 44/46/47/47, 45/45/47/47 (double H47, remaining sum52 with each≤28, exact already closed), 45/46/46/47 (choose H46/H47; remaining true affine counts26/27), 46/46/46/46 (choose H46/H46; remaining affine27/27). This requires only two actual tails in a fixed pointed K19/J9, not quotient three-line configurations. In a local H46 over the true flagged K19, A has width10 and B,C,D sum27; each ≤10 since a K20 through this J9 would be bad. Their sorted widths are exactly 10/10/7, 10/9/8, 9/9/9. For all 34 exact pointed K19 classes, regenerate B by actual translation orbits and check C,D with the usual physical tetrahedral equations; this is a complete conservative catalogue even without filtering all local 10-solids. The linearly transformed and translated left tail can be normalized by the physical fixed-K stabilizer, while the second side traverses every actual right tail. Require the remaining positive and negative holes both reach the corresponding true affine sizes. All 34 real chart enumerations and 41 nonempty paired test cases have completed with zero survivors, so no9.

## Maximum at most48

Max≤45 yields a ternary [127,7,d≥82] code inconsistent with Griesmer. For max46 no K20. The local H46 theorem gives a K19 (it has no J9). All four H through the K19 have width exactly46 (total184). Both strictly scoped H46 local classifications imply all four affine banks lie in matching signed/translated Hill36 charts. Actual total loss36 is less than the previously certified true 37 disjoint triples.

Max47 over any actual K20 forces H46/47/47/47. All four same-chart by the no9 good20 H46/47 theorems, with actual loss37<new true disjoint38 (both Δ/G all signed shifts). Max48 over any K20:
- (43,48,48,48): top3 loss24 vs25.
- (44,47,48,48): top3 loss25 vs at least26.
- (45,46,48,48), (45,47,47,48): top3 loss26 vs new true/weighted27.
- (46,46,47,48),(46,47,47,47): all four same-chart, loss37 vs38.
Hence no20 in max47 or48.

Choose a true K19 in a maximal H47/H48. For H47 top3 all ≥45 and sum≥139. Same-chart for H45 (both fixed Δ/G19 now exact) and H46/47. For H48 the top3 are likewise ≥45 and sum≥139 except the 44/44/48/48 pencil, because the three other sizes sum136; if their median≤44 only equality (44,44,48) remains. The actual K19 in H48 must be Δ19 by fixed no9/no20 catalogue, and the 12 genuine tails at double48 give zero both (25,25) true hole capacities. In all other cases three signed true Hill36 banks would lose≤26, against the exact lower bound27 on deletions in both charts (the selected Δ exception uses fractional witness with denominator4).

## Maximum at least49

Choose a true intact Δ20 in the highest H. Other sizes a≤b≤c sum187−h. If a≥44 all four same-chart and loss37 vs new38. If a≤43<b top3 sum≥144 and loss≤24 vs25. Otherwise b≤43 and h+c≥101. As h≤56, this gives c≥45; both high sections really are same-chart Hill36 subsets by the intact Δ20 H45 and higher local theorems. Put r=56−h≤s=56−c, then r+s≤11 and r≤5. After normalizing these two banks, required total other capacity is 35+r+s. Old 40 negative holes contribute at most20 (twenty physical forbidden-direction pairs), and the diagonal positive part is at most |R∪S|, so raw score ≥15 is necessary. Padding S outside R to s*=11−r can only increase the hole sets and raw score (R∩S is unchanged). The true required total still uses the unpadded s. Lower bounds on actual s, or an exact test at that actual size, justify the required thresholds below.

- r=5: s=5 or6, affines respectively 22/23 or 23/23; already-verified pure negative thresholds22 and23 exclude.
- r=0: s≤8 exact impossible for raw score15; s9/10 true cap sums insufficient at actual required44/45; s11 greedy capacity total≤45 vs46.
- r=1 and2: raw score15 impossible for s≤4, hence true required total at least41/42. Exact padded 1/10 and 2/9 respectively have zero independent physical capacities at these thresholds.
- r=3: raw score15 impossible s≤4, so required≥43. Padded (3,8) completed 66 left orbits and 44,351 score ties; the exact clique-cover bound on summed hole capacities is at most41.
- r=4: s4 does have seven raw ties but their true upper bounds sum≤37<43, so actual s≥5 and required≥44. Padded (4,7) has 444 exact left orbits, 26,595,426 eligible enumerated leaves and 66,101 exact raw-score ties. The maximum sum of the two forbidden-clique-cover upper bounds is 42, strictly below44.

All maximum-section cases are impossible. Thus no cap of size127 exists, so the maximum is at most126.
