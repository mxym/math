# Fourteen native Hoffman cocliques span at least twelve dimensions

Zhang, Yongxian

**Theorem.** In a Conway (99,14,1,2) graph of station 7-rank 38, if there are at least fourteen original-native Hoffman 22-cocliques, the real span of **all** their centered indicators has dimension at least twelve. No marker-palette restriction. This does not rule out fourteen cocliques, or an entire rank-38 branch.

Under the contrary assumption the [complete binary front](../2026-12-30-j14-binary-front/README.md) selected eleven independent cocliques and three others, yielding 4,807 literal diagrams. The [population prices](../2026-12-30-j14-population-prices/README.md) exclude 4,797; here we exclude all ten remaining zero-based diagram IDs. Everything below is a necessary condition on one and the same graph, not a claim that solutions of a relaxation give graphs.

### Projected stations and one named station

Use the published station Gram with diagonal 28, off diagonal −8 on an edge and +1 otherwise. The fourteen native vectors have Gram H (22 on diagonal, −5 or 4 for intersections 1 or 8). Their pairings with station v are the entries of y=9b−2 for its binary membership mask b. Given the masks of two stations, write e_i and s_ij for the squared lengths and inner products of their projections onto the native span, computed by inverting any independent principal eleven. If an actual station of mark k is fixed, enumerate each other station by its mark i and adjacency a to the fixed station. Shared membership forbids adjacency. With d=28−e_k, δ=1−9a−s_ki, the exact squared projection onto the enlarged span is e'=e_i+δ²/d. When d=0, require δ=0 and take e'=e_i. Necessarily e'≤28. If n vertices share that extended mark, their station-vector sum has squared norm at most 28n+n(n−1) and at least n²e', whence n≤floor(27/(e'−1)) for e'>1. Subtract the named station from the relevant mask budget.

There are exactly 98 other stations. Their mark totals must restore the 99 full counts, the fourteen counts 22, all pair counts and the established triple intervals. The root has fourteen neighbors overall, exactly zero within a containing coclique and four in every other named coclique. For 202,2050,2157,2729,4002,4104 select a pair with singleton intersection and check a negative integer price for every possible mark of its physical singleton. For 1870 and 2077, remove a tested mark only after proving the rooted system impossible under all previously justified removals. Removal of a required mark, exhaustion of the 99-site supply or of a singleton intersection is an actual contradiction. These eight diagrams use 984 strict prices and 342,919 checked columns (minimum gap 795).

### Full-coclique covariance: diagram 2245

An independent group of 22 stations C has Gram D=27I+J, inverse (I−J/49)/27. The sum of their y-rows equals 7H_C, by the exact pair intersections. The Schur complement on the fourteen native vectors gives
```
27H + H_C H_Cᵀ − Σ_{v∈C} y_v y_vᵀ  ⪰  0.
```
After 391 rigorous single-station removals, 49 possible mask classes remain. Applying the displayed inequality to eight supplied integral directions and combining with the physical count rows gives a strictly negative total.

### The last diagram, 1871: thirteen singleton pins of one C

After 204 such removals, 90 possible masks remain. Label 13 is a coclique C intersecting each other named set once. Its non-pure masks (those meeting any other labels) must partition the thirteen labels, each marked point occurring once; its other points have exactly the mask {13}. Recursing on the least uncovered label gives 39 possibilities, allowing all physical pin multiplicities. The complete, explicitly tested 48 label permutations preserving H give seven orbits of sizes 3,3,6,3,12,6,6. Relabeling the fourteen selected sets maps a hypothetical realization to one with the representative partition. No automorphism of the 99-point graph is assumed.

Fix a representative with n exceptional C-points; its m=22−n other points are called pure. Each of the 77 exterior vertices meets C in a **four-point neighborhood**. Store its full membership mask and the subset of exceptional C-neighbors; the remaining neighbors are pure. Exclude contacts violating independence. Any two C-points have exactly two common exterior neighbors, each C-point has fourteen exterior neighbors, and a given C-triple is in at most one four-neighborhood (two exterior vertices would otherwise have at least three common neighbors). Thus a block class with t exceptional neighbors occurs at most binom(m,4−t), further capped respectively by 14,2,1,1 for t=1,2,3,4. Apply the station, native set, pair and triple counts, all single and pair C-tip quotas, triple cap, and each exceptional tip's exact 0/4 neighbor counts into the fourteen named cocliques.

Use the exact residual native Gram G=27H+H_C H_Cᵀ−Σ_C yyᵀ above. If a block of mask b has C-neighbor set T, its scaled native pairings after projection off C are
```
r = 27 y_b − 9 H_C + 9 Σ_{s∈T} y_s .
```
Indeed the 22 station products are 1−9·1_T, summing to −14, so its projection onto C has squared norm 10 and the residual squared norm is 18. On independent principal columns I of G require that G_{:,I} G_II⁻¹ r_I=r and r_Iᵀ G_II⁻¹ r_I≤486. This also handles singular G. For four representatives the full integer block price is already negative.

For each of the other three representatives (1,2,5), fix one hypothetical exterior root block p. Each other exterior site q is indexed by its block class, its adjacency to p and the number z of shared pure tips. Let o=|T_p∩T_q| include exceptional tips as well. Necessarily o≤2 (≤1 on an edge); sharing any named coclique forbids adjacency. The scaled station product after projection off C is 27(3−9a−3o), since the projection removed has product 3o−2. Subtract the two r projections onto G and require the resulting 2×2 residual to be positive semidefinite. There are at most binom(h,z)binom(m−h,4−|T_q∩exceptional|−z) choices of the pure tips for q when p uses h of them; each exact four-set occurs at most once.

Apply all previous rows after subtracting p. It has ten exterior neighbors; its exterior neighbors in a named coclique equal its original 0/4 quota less the C-neighbors belonging to that coclique. For every exceptional tip s, precisely 2−1_{s∈T_p} exterior neighbors of p meet s. Summing this over the h chosen and the m−h other pure tips yields h and 2(m−h). Across all other exterior blocks Σz=13h, Σ binom(z,2)=binom(h,2), since p itself previously contributed one incidence to each chosen tip/pair. For each exceptional tip s, Σ z·1_{s∈T_q}=h(2−1_{s∈T_p}). All are necessary ambient adjacency/common-neighbor identities. An integer price excludes a rooted class before it is removed; the final original block rows with the updated class caps have negative integer prices. The seven representatives have respectively 94,353,200,110,176,184,100 possible coarse exterior block types before these final tests.

The last two diagrams require 1,101 further integer certificates, with 327,438 checked columns and minimum gap 211. Thus the ten-diagram remainder is empty. All certificates use finite lists, exact rational projection or integer arithmetic and nonnegative prices on ordinary inequalities; equalities may have either sign. For every priced system the verifier explicitly checks all resulting column coefficients are nonnegative while the resulting RHS is strictly negative; it never uses a search optimizer.

**Replay.** In the repository, run `python3 -IBu verify.py` (Python standard library and C++17 for the two previous stages). It rebuilds the two fronts before checking these ten. Alternatively pass absolute paths to the binary-front and population-price directories; a third argument can designate an existing directory with their two hash-checked files `survivors.tsv` and `surv-marks.txt` to replay only the ten tails. All submitted compressed witnesses are decoded and hash-verified; no unverified partial chart is discarded.
