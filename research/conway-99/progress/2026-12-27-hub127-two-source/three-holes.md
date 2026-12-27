# At most three physical hole edges per hub for exceptional triple-centre 125 sources

Zhang, Yongxian. This is a rank-38 statement on the two fourth-entry true-125 supports without 018, 026 and 230, allowing or forbidding 228. It concerns only the 23 exceptional T boards, and, within these, only the three-zero-centre cases (T3 boards 5, 8, 10). It is not an upper bound on all actual 125s, nor an exclusion of either support.

Fix the physical hub p. Its fourteen neighbours form seven disjoint mate edges. A triple-centre source has exactly one hole edge H, three active mate edges (one end a centre) and three dormant mate edges; this is the already certified 127 hub classification (73a1c74d). For each oriented 127 source signature V the two ends of H have value +1. Its mate-reflection d_H−V has the same property. All six non-hole groups are either zero at both ends or have opposite signs, so these two signatures can never be identical to either signature for another physical H at p. The two sources in a comparison are actual physical sources of the same graph, not independently chosen neighbour lists. The previous fixed-(p,H) bound is at most two actual sources per edge (02a7b416).

**Claim 1.** If a second physical hole occurs at p, it is not one of the first source's three active edges. **Claim 2.** If the second hole is dormant, the two sources cannot have the same unordered set of three active mate edges. Both claims include all source templates, orientations and relative labellings; in fact Claim 2 excludes this configuration even in the absence of a third or fourth hole.

**Conclusion.** Every other hole at p must be one of the first source's three dormant edges, hence there are initially at most four holes. If there were four, every source at every hole would have the other three as its entire dormant set. The remaining three link edges would then be the identical active set for all four sources. This contradicts Claim 2, so there are at most three holes at p. With at most two sources per (p,H) and 99 possible p, the number of exceptional triple-centre sources on the whole graph is **at most 594** (previously 1,386). Any further restrictions on the number of sources per hub are not claimed.

## Certificate

The common seed, finite frame list, integer projection, and exact completion/refutation tests are the previously published common.py, frames.py, rays.py and join.py (02a7b416). The 155 impossible templates in the 702-index first chart are exactly the previous base price table. The new checker moves the *physical hole* to an arbitrary one of the six mate edges different from the first, by transposing entire mate pairs and relabelling the full 99 points including all 84 remote stations.

For every first template and alternative hole, cross-cache.py constructs an outer list of 127 rays W2, trying all 1,600 normalized frames. The covariance condition is W2·(AP1+4P1)=0. Each of (d_H2±W2)/2 is compared with each first source signature (V1, its mate reflection, Y1 and Z1). Any difference must be a neutral word of squared norm at least 14, and if signed unit it cannot have norm 18 or 26 on these supports. For distinct holes the two 127s cannot coincide by their link restrictions above; comparison with 125 and 131 cannot coincide by their unequal norms. The exact integer Gram test is the existing tangent/Schur lower test for a hypothetical actual W2, run on the first support and every remaining remote station; every station must have at least one allowed column. No use is made of a floating-point infeasibility.

For every remaining W2, cross-alt.py tries both signs and all first/second orientations. It checks the charged scalar identities between both sources and W, the reciprocal condition that the first ray is retained by the second, degree covariance, known induced edges/nonedges on common stations and both sides' required positive-neighbour counts. The old join.py makes simultaneous completions/refutations on the residual finite domains. Each stat>=4 (including an exhausted budget) is OPEN. None of them occurs in this certificate. The finite first-chart layout contains all 547 not-already-eliminated indices, not just one per board. In standardized first coordinates, alternative active holes are indices 0,1,2; dormant holes are 3,4,5. For the second claim after the physical transposition, d=56 (mask bits 3,4,5) is precisely equality of the active-set condition. No hypothetical private names or symmetries of the whole graph are assumed. All tests are necessary, not sufficient.

In stage order [charged identities, reciprocal, covariance, common graph, overlay, refutation A, refutation B, refutation C, OPEN], totals over 1,641 rows per claim are:

- Active: 16,274,336; 4,060,295; 4,060,295; 1,520,707; 1,104,795; 813,577; 223,757; 67,461; 0.
- Equal active set at dormant alternative H: 417,679; 75,242; 75,242; 788; 0; 0; 0; 0; 0.

## Reproduction

Place cross-cache.py, cross-alt.py and active-0..2.tsv and four-0..2.tsv alongside the unchanged common.py, frames.py, rays.py and join.py from the fixed-H proof. Requires Python 3 and NumPy. First replay the 155 earlier base exclusions. Then run:

```sh
OPENBLAS_NUM_THREADS=1 python cross-cache.py 0 702 > all-cache.txt
OPENBLAS_NUM_THREADS=1 python cross-alt.py active 0 702 < all-cache.txt
OPENBLAS_NUM_THREADS=1 python cross-alt.py four 0 702 < all-cache.txt
```

Each cache line starting PACK is an independently compressed list of labelled integer candidate lists, not a theorem. No network is required. For parallel runs the cache can be generated over disjoint half-open ranges and concatenated, and the two replay commands can themselves take disjoint ranges; every chart must occur. To audit against the saved search the checker asserts each of the 3,282 TSV rows exactly, requires no open branch, and checks that its three refutation categories partition all final overlays. The six TSV files are split only to ease transport. Chart and threshold choices are part of a reproducible certificate, not a symmetry or completeness conjecture.
