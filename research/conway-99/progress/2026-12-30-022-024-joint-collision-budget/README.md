# The same marked 028 pays for either a 022 collision or a 024 collision

Zhang, Yongxian

In the rank-38 four-family support kl (genuine 018,020,024,026 and none of the eight other markers), let N and T be the true unoriented 018 and 026 populations. The necessary window tightens to **2,095 ≤ N ≤ 4,766 and 32,928 ≤ T ≤ 72,568**. There must be at least seven native Hoffman 22-cocliques. This does not rule out kl. It uses one common marked physical budget, not independently assignable 022 and 024 reserves.

**Private sites on 024.** Write each unordered splitting at Q as Q/2 ± u_i. At a genuine 024 the daughters are opposite precisely on a set of six private sites among the 75 zeros, since both have norm 18 and Q is unit. If t such pools contain x, orient every u_i positively there. Every sum u_i+u_j has a double. Among the [physical boxes](../2026-12-24-rank38-thirteen-physical-boxes/README.md), (16,24,32) is absent; (22,24,26) and (24,24,24) have all companions unit. In particular a nonunit neutral field of cost 26 would require a genuine 121, absent here, by the classified [nonunit 026 ledger](https://github.com/mxym/math/commit/0513bea4851cc2166a6c53cabdeeef9cde60c591). The only possible payer is the marked long line in (20,24,28). For the 022 owner the only possible payer is instead the marked long line in (22,22,28), by the [022 physical proof](https://github.com/mxym/math/commit/4afdf8688054fe42519435874710172ea1685bc6). Neither argument treats a mere unmarked long field as a resource.

The 024 midpoints through x have real squared norm 12 and mutual product 2. In the rank-38 residue space they are perpendicular to the nonisotropic 024 in a five-space. The Gram of six would be 3I+2J modulo seven, nonsingular (3 and 3+12 are nonzero). Consequently t≤5 and 6a6≤375 L24. If t≥3, no marked sum u_i+u_j can be native: its product with a third is 4 modulo seven. The 022 version has seven private sites among 77 zeros, and its marked sum with a third has product 3 modulo seven. On either owner, three or more residents therefore spend only nonnative marks.

**Simultaneous accounting.** At a fixed long line h of cost 28, fix an actual double x and orient h positively there. Among its real splittings let O be the orthogonal pairs of centered directions, B the other pairs (centered absolute product 1); 016 is absent. Each O-pair gives exactly two distinct short 022 owners, each seeing a private collision at x. Each B-pair gives exactly one 024 owner seeing such a collision (the other owner is 020). Conversely the four underlying signed 018s of a collision and their actual site x recover this same pair of splittings at h by changing owner. The double is counted once per site, not once per orientation. Thus for nonnegative weights u,v the **entire joint charge per marked site** is 2uO+vB, not the sum of two unrelated maximal charges.

For a nonnative h with j splits, the [complete four-dimensional residue calculation](https://github.com/mxym/math/commit/4afdf8688054fe42519435874710172ea1685bc6) gives  
B=binom(j,2)−O and the following O-intervals at j=0 through 8:
~~~
0, 0, 0..1, 0..3, 0..4, 0..6, 3..7, 6, 8.
~~~
Let q_n be the maximum of 2uO+vB over the displayed endpoints. A marked native line has at most thirteen splittings, so q_0=78 max(2u,v) suffices there. The numbers of actual native and nonnative marks are at most 6S0 and 6Snn+42F, respectively, with S0=C123−99, Snn=344(W123−C123)−14F. The previous 022 proof establishes these raw/genuine corrections and counts both signs of an underlying nonunit when it presents two different marked sites.

Let X22, X24 be the sums of binom(t,2) over their respective (owner,exterior-site) incidences. The exact joint inequality is
~~~
u X22 + v X24 ≤ 6 q_0 S0 + q_n (6 Snn + 42F).
~~~
For integers j,k≥0 insert X22 ≥7j a7−77 binom(j+1,2)L22 and X24 ≥6k a6−75 binom(k+1,2)L24. Restricting to t≥3 instead and using binom(t,2)1[t≥3]≥3(t−2) gives the additional joint inequality
~~~
u(21 a7−462 L22)+v(18 a6−450 L24) ≤ q_n (6 Snn+42F).
~~~

**Native anchor interpretation.** The following is not an extra assumption of the three prices. Fix any original-native Hoffman coclique C. Because 226 is absent, every splitting daughter 018 pairs to zero with χ_C, hence any splittable long owner is balanced at this same C. Orient the double x positively, and let Y=d_x−h. The [native-anchor contact identity](https://github.com/mxym/math/commit/7d9c276c7057122e68d6d97e5e03cd807f0feb68) applies also at nonnative Y: Y·χ_C=−4+7·1_C(x). Thus no mark uses a root in the wrong membership class. For a genuine Y paying at x in C, let P be its number of positive sites in C. Its negatives in C number P−3. If P≥5, each such negative needs at least two positive neighbors, all outside this independent C, whereas only 6−P≤1 positive sites remain there. Therefore P≤4, and a payable genuine Y at height −Σ_C Y=−3 has at most four possible marked roots, not six. A nonunit Fano-source 123 has only three possible simple positive roots at all heights. This does not assert that a height-4 source actually pays.

**The three exact prices.** Start with the proved J≥5 native 22-cocliques on kl. Their centered indicator Gram gives d≥ceil(484J/(484+25(J−1))) independent null directions for the 018 frame. With d=5 the first price improves J to at least seven. This makes d=6 valid; the next two prices then give the displayed N and T. They are identities on the original 221 coordinates (180+182+87 nonzero coefficients); no numerical infeasibility is used. Run `python3 -IB verify.py` in the full progress checkout or use the same six source paths as the 022 marked-overlap proof. Neither a lower bound on true 123s nor a fractionally infeasible support is claimed.
