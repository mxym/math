# Joining the actual twelve odd sites to the entire 22-site double-negative set

Zhang, Yongxian

**Upstream convention.** Use the [Hoffman-safe verification](../2026-12-31-twelve-six-seven-222-safe/) for the twelve-odd six-positive source domain. It admits all charge-two norm-22 fields and gives the same 80 retained populations and pair masks.

**Scope.** Rank-38 L+226, a physical four-direction square carrying four genuine one-negative-cap 226s, with twelve odd sites and six positive. For original population 2953 and its square reversal 2957, **all remaining k=e(I) are excluded**: k=4 and 5 by this join, k=6 by the complementary negative-square theorem. Previously published reductions exclude the poles and the other edge counts. This eliminates these two original tables, not the whole six-positive layer or the whole L+226 branch.

The old K/O packet names a marked 14-set K and all twelve signed O sites. K consists of the four square corners, four edge-triangle partners and six further marked sites; of the six, exactly two are in I. The complementary I packet instead names the four corners and all 22 of I. The overlap is exactly ten physical vertices: four corners, four triangle partners and two marked far double negatives. Their ten original roles are singleton in the complementary chart. The union therefore has 42 vertices, not 52 or two independent 26-site diagrams.

The complementary exterior-price theorem leaves diagrams 22,23,25 at k=4 and 24,26,28,31 at k=5. For each k first regenerate *all* of the old marked K/O graphs exactly as in the previous two-parents packet, retaining every permissible odd graph, sign and repeated-role occurrence. An old and a complementary diagram agree on the ten overlap vertices unless the edge between the two marked far sites differs: the other overlap edges are fixed by their roles. The join tests every agreeing pair, with no assumption that either diagram extends.

### Incidence problem

There remain sixteen named vertices in I outside the old diagram. A variable is the full 26-bit old-diagram neighbor mask of one of these sixteen. Its source role, edges to the ten overlap vertices and its entire graph R on the sixteen are fixed by the corresponding complementary diagram. For a potential neighbor mask require:

1. Literal permissions of its original role on all old vertices, the finite transfer tests, both old station Gram tests and the short marked fields from the published K/O diagram. The upstream exterior enumerator is run only for roles having W=−2. Removing other roles does not delete any mask of a retained role; the three-site occupation and original role-count equations are not applied after this removal.
2. A row of I-degree d must have signed O-neighbor sum 2d (A sigma = 2d_I−8−4W). Conversely for each old vertex the prescribed number of incident new vertices is 4+2W+(A sigma)/2 minus its already-named I-neighbor count. Every row and column refers to the *same* sixteen vertices.
3. For distinct real sites x,y the edge and named common neighbors consume at most two tickets. This is imposed for old/old, new/new and old/new pairs. For example an old/new comparison counts old neighbors in the proposed mask and all assigned adjacent rows of R; whenever a newly assigned row can create an additional common neighbor for a previous comparison, that comparison is rechecked. Zero values of a common-neighbor budget are not permissions for additional hits.
4. The 57 unnamed vertices all have W=0. Those not in the pooled far class see one square corner and are negative in one mother, so they have a four-by-four table of known joint populations (with multiple roles allowed in a cell). The pooled class sees no corner and is zero in all mothers. For a named vertex the number of remaining neighbors in each wing is its remaining common-neighbor count with that corner (remaining degree instead for the corner itself). The number in each negative-mother column is 4+4b plus the already-known sum in b, since all positive sites are named. Exact residual numbers must agree in total, leave no more than the far pool outside the wings, and for every subset S of wings satisfy
    sum_{i in S} a_i <= sum_j min(b_j, sum_{i in S} capacity[i,j]).
   Capacities are allowed true source populations, not assumed individual adjacencies. Both new rows (where all neighbor roles in R are known) and completed old columns are checked; optional earlier nonnegative partial demands can only prune impossible extensions.

### Simultaneous real Gram check

Take the complete old block of 26 station columns and the four mothers, in the −4 real eigenspace after subtracting constants: ordinary Gram G and charges q give 9G−11qqᵀ, of rank at most 44. Its old station entries are 189 times the identity plus 7 minus 63 times adjacency; squares are 196. An old station paired with a mother gives 63b(x)+14. Select any independent positive principal basis and invert it over GMP rationals. For each proposed mask and role compute its remaining diagonal by the Schur complement. For a pair of masks the off-diagonal is 7−63A_ij less the same projection. Therefore the two-by-two determinant must be nonnegative for their **prescribed** edge in R. For three or more rows use exact fraction-free symmetric elimination on the whole residual Gram, with rank at most 44 minus the selected basis dimension. All divisors and numerators are integers. If only a smaller independent subset of old columns were used the projections would remain necessary; nothing is assumed about realizing vectors from a positive Gram.

The search considers all row values, propagates the old incident counts, and branches on the smallest remaining domain. The only indistinguishable rows it orders have the same full role, overlap bits, and identical R-neighbor masks, so exchanging them changes none of the known data. Hitting a node budget is a third outcome, never counted as a contradiction.

### Reproduction and audit

Use Python 3, NumPy, a C++17 compiler and GMP and the upstream original-source directories. For both completed layers:
```sh
OPENBLAS_NUM_THREADS=1 python3 -IB verify.py ../2026-12-31-twelve-six-two-parents ../2026-12-31-twelve-six-I-three ../2026-12-31-twelve-six-poles ../2026-12-31-ten-four-rootcharts-v1 ../2026-12-31-twelve-six-opposite-frozen ../2026-12-31-twelve-six-marked-core ../2026-12-31-twelve-six-seven-full ../2026-12-31-twelve-six-I-dual-spectrum
```
A final optional argument specifies the hash-checked 503-row pole output. The source regenerates 405 marked K records, 1,605 geometric signed candidates, 470 sign-filtered diagrams, and 681 agreeing diagram pairs. All 681 fail (724 search nodes, no extensions, no budget stops). Source material and generated charts are distinct: neither an old nor a complementary necessary diagram is a realization.

At k=5 the same 405 marked records generate 8,615 rooted 26-site geometries, 2,370 pass the sign checks and give 4,740 agreeing pairs. All fail in 9,657 search nodes, with zero extensions and zero budget stops. Set CONWAY12_EDGE=4 or 5 to run one layer. The program asserts both exact census tuples.
