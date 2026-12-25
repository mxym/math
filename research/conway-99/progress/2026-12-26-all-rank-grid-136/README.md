# Complete exclusion of the two-full K₂,₃ minimum-deficit pencil; universal grid bound 136

Zhang, Yongxian

In every hypothetical SRG(99,14,1,2), **each of its 99 vertices has ordinary grid deficit at least four**. The last previously open case, a two-full K₂,₃ pencil at local deficit two, is completely excluded. In particular the graph can have at most **136** nine-point rook grids (still at most 132 if there are no full lines). There is no marked-family, rank, automorphism, or probabilistic assumption. These statements are not a proof that the graph itself does not exist.

## Exhaustive initial domain

Use the [rooted seven-direction fields](https://github.com/mxym/math/commit/0608f1f82c71f79a09fbc94185e4e52c56e083f8), the [minimum deficit classification](https://github.com/mxym/math/commit/a2bbc060992778462708548e3738c1a46f34bcd6), and [the previous exclusions](https://github.com/mxym/math/commit/7a9dc59ec237cf6134cdeff11cf51e45901d09ff). Exactly the possible shape with hubs 0,1, legs 2,3,4 and full directions 5,6 remained. The 84 sites not adjacent or equal to the root split into 21 physical tiles B_ab of four; each site is identified within its tile by its bit on each of the two near direction pairs. Write q_a,i for its Gram field on a missing tile. At degree-two leg i the two fields on 0i and 1i are negatives. Around the hubs the three sum to zero. Hence the fields on the three positive spokes are H,h,−H−h, and the other spokes their negatives. They span dimension two over the reals. All vanish on the root and its fourteen neighbours.

Write G for the positive definite 2-by-2 Gram of H,h divided by 7. Its diagonal is 2u,2v and offdiagonal w−u−v, where u,v,w are in 1..4 by the tile norm 14(4−e). By permuting the three legs take u≤v≤w. There are 19 positive definite such triples. For each tile t write w_t for the field coefficient vector (0 if covered), z=(H,h) for a site's entries. The four z in t sum to Gw_t, by the projector identity. Second moments over all 84 are 7G. At a site in tile t, its degree to tile p is
```
p=t:   2−w_t·z;            p≠t:   [t,p disjoint]−w_p·z .
```
For own-edge range w_t·z≥0 use its sum-to-zero at a shared endpoint with the other nonpositive fields. On any covered source tile and shared-label target, w_p·z=0 because the covered prism is a full component of the near neighbourhood. Every possible entry of each basis coordinate is in [−4,4] by the above degree formulas. The program restores all four-site multiset orderings, checking every simple internal graph on a missing tile against true row/column near anchors and the common-neighbour budget. For any combination G-norm 2 identified in the displayed finite scan, its actual field is neutral of square 14 and has seven +1 and seven −1 sites, with each near endpoint incident to exactly one of each; see the small-field proof in the previous exclusion. Not finding some combination would only weaken this test.

At each near endpoint, its two eigenfield neighbour sums are zero. For the three separate legs i gather possibilities on (0i,1i,i5,i6), respecting these sums at i and any square-14 shore totals. Keep the four open endpoint signatures on directions 0,1,5,6, all four multisets, and the three second-moment coordinates. Join the three legs and tile 56 on the exact remaining endpoint totals and second moments. Every other tile is checked to have only the zero multiset if its domain is nonempty. The integer packing acceleration in the join is additive: it retains every tuple having the correct coordinatewise total (any packing collision could only add spurious candidates). Retaining all these boards is safe.

There are 5,348 tile-multiset boards. Permuting equal-norm legs with their covariant field coordinates, swapping the two hubs together with negation of both fields, and interchanging the two full labels are all legitimate symmetries. Canonical comparisons are on the complete list of 21 sorted multisets; no quotient of physical graph constraints by root-row representatives occurs. There are 497 orbits.

## Nonnegative physical-site and edge ledger

For 489 orbits use exact integer contradictions. A physical feature is either one of the nonzero (H,h) colours or membership in an explicitly listed subset of the four-site tiles; no proposed subset is claimed to be a third eigenfield. The four slots of a multiset select individual sites; ties can be named in any order, since any actual graph can be labelled this way. The additional feature may be chosen with complete freedom for deriving a necessary condition.

The 29 groups are 21 four-site tiles, seven two-point near pairs and the single root. Each source site has its known degree in each target group (the displayed formula for the outer tiles; otherwise the explicit root/near incidence). For each source group and feature vector, form every possible histogram h of the features on its neighbours: choose its required number of distinct target sites in each target group, exclude itself and impossible reverse degrees, then add their feature vectors. The contractions of the two field colours must be −4H,−4h; impose the square-14 signed counts as above where applicable. The four-bit digit packing of a histogram is exact: no site has more than fourteen neighbours. If a required type has no histogram, already no candidate exists.

Let a refined type record group, source colour/features, and the part of its neighbour histogram giving counts of neighbours in the named subsets. Introduce nonnegative columns for source histograms and for unordered edges between refined types, including an edge within one type when its parent can supply at least two actual sites. Rows require the named parent population, actual degree totals to every group, and each type's neighbour feature sums. For a named set S the second-neighbour ledger is the pointwise identity
```
(A² 1_S)(x)=2|S|+12·[x∈S]−(A1_S)(x).
```
An unoriented edge contributes both directions, twice within a single type. These constraints hold on all 99 vertices with all types restored; no relaxation assumes that provisional one-site combinations are jointly realized. An actual graph would give a nonnegative integer solution Mx=b. The checker builds the whole sparse system and tests either an empty mandatory site domain or a supplied integer y with every entry of Mᵀy nonnegative and bᵀy strictly negative. The compressed price file contains explicit named subsets and prices, **not trusted feasibility verdicts**; no numerical solver runs in the verifier.

## Physical exclusion for the remaining eight

Restore every placement of the two labeled fields in each missing four-site tile and all possible internal graphs. A site in B_hi is adjacent to one of the two near endpoints of its hub and one of the two near endpoints of its leg. Fix either incident label j. Among the other remote sites on j, it has exactly one neighbour with the same j-bit (the unique cap with its adjacent near endpoint) and one with the opposite bit (the second common neighbour with the other near endpoint, besides its adjacent partner). To see these two witnesses are remote: they cannot be the root, which is nonadjacent to the given site, or another point of the near pencil, in which the only adjacencies are the seven partner pairs. The covered cells incident to j have degree zero from this missing cell, so these two neighbours occur in the same nontrivial leg or hub block.

For each leg i enumerate the binary incidence between its two missing tiles, with exact degree margins. Restore the internal adjacencies and the two actual hub pairs and the leg pair. Enforce the same/opposite leg-bit rule and reject only if a pair of sites already has more than 2−adjacency common neighbours. Quotient by swapping the two endpoints of each individual leg, and by the two global hub-bit flips on the first leg only. Record all representatives. The two hub-positive endpoint field sums must be zero, since all other hub tiles carry zero fields; using just one bit in each hub suffices as a necessary test. Four orbits fail already at this stage.

For every surviving triple of leg blocks build all six-by-six **cell-pair** incidences: every required four-by-four matrix is tried with its physical degree margins, i.e. all four cell pairs between each two eight-site legs. Enforce named cap budgets and the two hub-bit witnesses. No arbitrary target-cell orientation is fixed. The 233 orbit with 164 joined triples has no compatible three-leg graph. The last three orbits have respectively 1,464, 1,464 and 12,835 labelled 24-site cores. Multiplicities here are allowed and do not assert distinct graph isomorphism types.

There remain 15 covered four-site tiles outside the core. For each tile t, each core site in a disjoint tile has exactly one neighbour there, and every other core site has zero. Thus the four outside sites partition an explicit eligible subset of the core. For each outside site enumerate all its core-neighbour sets with the required six missing-tile margins from its field. Two members of such a set must have unspent true common-neighbour capacity after subtracting the named near endpoints and the core. Each core/outside pair must respect the common-neighbour budget already on the core. Trying exact four-set partitions in every tile leaves only 20, 88 and 792 cores.

Next put each such partition on the true four-cycle of the covered tile, trying every placement (even placements that ignore earlier field ordering are allowed). For outside-site/core and outside-site/near-endpoint pairs, subtract the exact contributions from the core, true square and known near anchors before testing the cap. Forgetting which orientation succeeded can only weaken the remaining test. This eliminates every 222 core and all but three 333 cores. For each of those three, all 276 unordered core pairs require exactly
```
2−[adjacent]−(common core sites)−(common near endpoints)
```
remaining neighbours. Every actual graph would select one of the surviving physical partitions in each of the 15 outer cells and spend all these numbers exactly. Enumerate all choices by minimum-remaining-domain search, pruning only exhausted pair capacities and the sum of per-tile forced/possible occurrences. At completion all common-neighbour slots must be exhausted (each partition has fixed total incidence by its degree margins; the verifier checks the remainder explicitly). No choice succeeds.

|Normalized Gram (u,v,w); board ID(s)|Small-leg and hub endpoint joins|24-site cores|Outer partition filter|All square/endpoint caps|Exact common-neighbour ledger|
|---|---:|---:|---:|---:|---:|
|222:1093,1096,1317,1383|0|0|0|0|0|
|222:1021|32|1464|20|0|0|
|222:3504|32|1464|88|0|0|
|233:154|164|0|0|0|0|
|333:3|23320|12835|792|3|0|

## Consequences and replay

There is now no admissible minimum-deficit direction graph at any vertex. Local deficit is even, hence D_v≥4. In the [rooted deficit/far incidence count](https://github.com/mxym/math/commit/f75707a951d2bd81295f49a704276187bb6a20b6), the exceptional term at double-full sites is therefore unnecessary. With notation there,
```
D≥132+2N_0+N_1,        3D≥264+10n+3N_1+N_2,
6G≤min(792+2n, 836−4n/3).
```
The integer global bound is 136. The result excludes the whole *minimum-deficit* K₂,₃ pencil, not every possible occurrence of a K₂,₃ subgraph inside a larger missing graph.

Run `python3 -I -B verify.py` in this directory with Python 3.10+ and a C++17 compiler (`CXX` may override `c++`). The entire mother domain and all integer columns and physical covers are regenerated in a fresh temporary directory. No external Python packages, network, sample files, or LP solver are needed.
