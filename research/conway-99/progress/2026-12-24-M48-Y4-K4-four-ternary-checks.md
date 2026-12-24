# A 35-high host forces a physical ternary equation

Zhang, Yongxian

**Theorem.** On the selected rank-42 no-Fano face with no neutral shells 018, 020 or 024, every 22-coclique C with at least 35 high (intersection-eight) partners has a nonzero physical ternary word on C. On the M48/Y4 old four-high face with *no edges between complementary old double seats*, this holds for each of the four old hosts simultaneously. In particular at least 17 all-large outsiders, as well as the other actual hosts, obey all four equations. This does not yet exclude this case.

Write V=ker(Bᵀ mod 3), where B is the cut incidence from C to its 77 outside vertices. Each nonzero word has weight 12 or 15. From the [station lattice](2026-12-24-M48-Y4-K4-station-lattice.md) and [rank-20 theorem](2026-12-24-M48-Y4-K4-rank20-trueplanes.md), if V=0 the positive integral high-root lattice H has rank r≤19, and the station lattice U has rank 22 and determinant 147. Put H'=sat_U H, j=[H':H], d=22−r. The **full** neutral physical integral lattice L perpendicular to all high roots and vanishing on C is √21 times the dual of the projection of U to H-perp. Schur complementation gives

    det L = 21^d det H / (147 j²).

All nonzero fields in L have squared norm at least 22. In dimensions 3,4,5,6 the classical values of the Hermite constant to the power d are respectively 2,4,8,64/3 (e.g. Jacques Martinet, [Perfect Lattices in Euclidean Spaces](https://doi.org/10.1007/978-3-662-05167-2)). Consequently det L≥22^d/γ_d^d.

### Finite root type and packing bounds

When V=0 the high-root set is Sidon: two different unordered pairs cannot have the same vector sum, by the [physical pair-sum theorem](2026-12-24-M48-Y4-K4-equal-root-sums.md). Distinct roots have dot product 0 or 1. For components A_n, D_n, E6, E7 we reuse the safe slot bounds of the station-lattice and rank-20 theorems; their precise arithmetic is included in the verifier. For A_n count 4-cycles in a bipartite support graph. For D_n underlying simple support has no 4-cycle; doubled edges must have a leaf and have different nonleaf endpoints. Both estimates use the convex lower bound on the number of two-edge paths given the number of edges and vertices. The explicit bounds for D4, E6, E7 are 5, 11, 15.

For E8 we sharpen the Sidon bound to 17. Represent its 240 norm-two roots by double-coordinate vectors with two entries ±2 or by full (±1)^8 with even sign parity, dividing scalar products by 4. An 18-root candidate has a triangle of dot-one pairs: writing G for its Gram, tr G²≥(tr G)²/8 implies at least 45 edges; a triangle-free neighborhood consists of orthogonal roots, so has size at most four by Bessel, allowing at most 36 edges. Use a maximal dot-one clique of size ≥3 as seed. The first root can be fixed since the Weyl group is transitive. Recursing under reflections that fix previously selected roots pointwise gives a covering list of seven seed orbits. Remaining possible roots are common acute roots not extending the chosen dot-one clique. The verifier greedily colors the current compatibility graph for an upper bound on clique extensions and deletes pair compatibilities whenever a four-distinct-root Sidon violation would arise. This enumerates every possible extension; a proper graph coloring and all comparisons are integral. For the seven seeds it visits 611540, 193421, 48608, 12239, 6010, 9230, 4094 nodes respectively, with no 18-root extension.

Enumerate the unordered ADE sums of each rank r=1,…,19. Discard component-capacity sum below 35 and apply the necessary mod-3 / mod-7 quadratic-space signatures and actual A2/A6 radical tests of the rank-20 theorem. These tests are used only as necessary conditions. The **only** ranks remaining are 16,17,18,19 and the numbers of types are 1,5,18,61. In order their maximum possible det L (j=1) are 2333772, 444528, 42336, 8064. Hermite excludes ranks 16 through 18 outright. In rank 19 it leaves:

| H | det L at j=1 | minimum number of generators of its 2-primary discriminant |
|---|---:|---:|
| 5A1 + 2E7 | 8064 | 7 |
| 5A1 + D14 | 8064 | 7 |
| 3A1 + A2 + 2E7 | 6048 | 5 |
| 3A1 + A2 + D14 | 6048 | 5 |

Since det L≥22³/2=5324, none permits j≥2. Thus H is primitive. U is unimodular over the 2-adic integers. The 2-primary discriminants of primitive H and its orthogonal complement in U are isomorphic groups by unimodular gluing, so the minimum number of generators is at most d=3. All four alternatives violate that bound. Hence V≠0, as claimed.

### Four simultaneous physical conditions

Write C_i for the four old hosts. In the complementary-double-seat edge mask zero, all four have at least 35 high partners and there are at least 17 all-large outsiders by the previously established contact inventory. Choose v_i∈V_i nonzero and extend each by zero outside C_i. By the ternary contact relation, **every** true host D satisfies

    Σ_{x∈D∩C_i} v_i(x) = 0 in F3,   for i=0,1,2,3.

Thus every one-point contact is a true common zero at its point; each all-large D must solve the four congruences on its four simultaneous eight-site intersections. The words are pairwise nonproportional since the supports are size ≥12 and old-old intersections have size 8; no independence of the full four is assumed.

Replay the companion Python program with Python 3, standard library only. This is a condition on true common geometry, not a count of realizable assignments or an existence claim.