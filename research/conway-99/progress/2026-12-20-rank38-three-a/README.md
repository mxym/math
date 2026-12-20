# Rank 38 excludes three singular A components at a triangle, and two A's with a nonsquare unit component

Zhang, Yongxian · 2026-12-20

In a strongly regular graph with parameters (99,14,1,2) and rank 38 for I+2A−J over F7, no triangle has its 36-site wing split into three twelve-vertex components of types A,A,A. Also impossible are the five A,A,U triples whose unit component has nonsquare spanning-tree count. This is a finite, symmetry-free condition on a true induced neighborhood. It does **not** exclude the other 12+12+12 triples, the whole rank, or the graph. No hypothesis on Fano fields is used and rank 36 is not rerun.

## Rank before counting

Use the [twelve-component inventory](../../unpublished-neighbor-sieve/triangle-wing-twelve-currents.md) and the rank-independent [two-A independence theorem](../../unpublished-neighbor-sieve/triangle-wing-aa-direct.md). Each component has four sites in each physical wing, and each of the 60 far points contacts two sites in each component and two in each physical wing. If N denotes the 12-site component graph, the multiplicity of pair tag e={i,j} is exactly
    m(e)=2−[i~j]−|N(i)∩N(j)|−[same physical wing].
Between sites i,j in different components, their far common-neighbor multiplicity is 2−[same physical wing]. These are exact integer demands, not independent probabilities.

On the 36 old sites the mark Gram is G=L+J/9, L the cubic wing Laplacian. The three component orders 12 are units mod seven, so the old nonsingular part is a square constant direction and the three nondegenerate quotients of their centered Laplacians. Its local data for A are a rank-nine quotient of square determinant with a two-dimensional radical; for U these are rank eleven and determinant character χ(τ(U)). The [global rank-38 determinant](../2026-12-20-rank38-fano-stars/README.md#setup) is square. A's two centered currents have independent evaluations on the far vertices. Even across two different A components, their two-dimensional totally isotropic images have intersection zero, by the two-A theorem, which is valid independently of the third component.

For AAA the old rank is 28 with square determinant. The three current images are in its nondegenerate ten-dimensional complement. Their joint dimension is at least four. If it were five, this complementary ten-space would be a sum of five hyperbolic planes, with nonsquare determinant since −1 is nonsquare mod seven. It is actually square, a contradiction. The joint dimension is exactly four. Since each pair of the three current planes spans four dimensions, the third is the graph of an invertible map between the first two. In coordinates, choosing bases on the three planes gives two matrices F,H∈GL₂(F7) such that every true far word with pair tags e,f,g in the three components satisfies
    F v(e)+H v(f)+v(g)=0.
Here v(e) consists of the two centered harmonic-current sums on tag e, in the same coordinate order for every component. Allowing all matrices absorbs the choice of common sign and dual-coordinate convention. A solution in this 4-space need only obey these linear evaluations; the enumeration does not assume specified far-to-far edges or a symmetry of the whole graph.

## Data and full coverage

Write the four sites of a physical wing in order 0,1,2,3; the mate matchings M0,M1,M2 have image words respectively 1032,2301,3210. The first two interwing matchings are identity and the last return word runs from the third wing to the first. A has within-wing matchings M0,M1,M0 and return word 0213 (tree count 7350). One explicit pair of currents is
    (1,4,3,6 ; 6,4,3,1 ; 0,0,0,0),
    (1,4,3,6 ; 0,0,0,0 ; 6,3,4,1).
The replay verifies harmonicity. This gives 54 positive pair tags: 48 of multiplicity one, 6 of multiplicity two. The 12 automorphisms of this **small** template inducing arbitrary physical wing permutations are computed from the literal adjacency. The two inducing each prescribed permutation induce opposite coordinate maps on the current plane; in particular −I is available with fixed physical wings. Hence the physical ordering may be fixed in all three identical components. Matrices F,H may independently be taken modulo sign (1008×1008 pairs instead of 2016×2016). Simultaneously relabeling all three physical wings acts by the corresponding six conjugations; permuting the three components permutes the coefficient triple (F,H,I), after which left multiplication by the inverse third coefficient restores last coefficient I. The program explicitly partitions the 1,016,064 unsigned matrix pairs into 28,719 orbits and asserts coverage. These operations transport the word equation, pair demands, color counts and all pair-overlap tests.

For a matrix pair, generate every e,f,g satisfying the displayed current equation and the two-contacts-per-physical-wing rule. The presence of a triple is a binary variable: two distinct far vertices cannot share three old common neighbors, let alone all six. Impose all three pair-tag marginals and all three 12-by-12 cross-site marginals. Also forbid any two selected variables whose six-sets share three or more old sites. A full solution to the marginals necessarily selects sixty variables. There is no relaxation of an integer count to an arithmetic congruence in the final decision. First, insufficient row capacity can reject. Next, inconsistency mod two rejects; passing this is *not* accepted as an integer solution. Finally enumerate exact zero-one choices, propagating empty/full rows, selecting an unfilled row and trying all subsets of its remaining entries of the exact residual size. The included replay has no depth/time/node cutoff. No floating point, solver library, or downloaded data are necessary.

| unsigned representative indices | capacity reject | parity reject | exact integer reject | selections | integer DFS nodes | max nodes in one chart |
|---|---:|---:|---:|---:|---:|---:|
| 0–7199 |223|2866|4111|0|35,082|91|
| 7200–14399 |136|2902|4162|0|35,339|127|
| 14400–21599 |80|3069|4051|0|37,480|209|
| 21600–28718 |60|3554|3505|0|34,256|97|
| **Total** |**499**|**12,391**|**15,829**|**0**|**142,157**|**209**|

Run `node rank38-three-a.js 0 28719 2` (or the four half-open intervals above). With mode 1 the replay stops at the parity test and is not a certificate of the last stage.

## The independent A,A,U determinant exclusions

For A,A,U the old rank is 30; its orthogonal complement has dimension eight and contains the independent totally isotropic four-space of the two A images. Hence it is four hyperbolic planes and has square determinant. As the full space has square determinant and the A factors both have square determinant, χ(τ(U)) must be +1. Below the mate word M0 is fixed on physical wing zero; the two displayed mate indices are on wings one and two. The following audit separately enumerates the prior 13 retained twelve-types, computes a tree cofactor by integer Bareiss elimination, and checks that all thirteen component graphs have edge-connectivity three (so the rank-38 two-cut prohibition did not already dispose of any entry).

| Determinant status | (second-mate, third-mate, return word; τ, τ mod 7) |
|---|---|
| **Excluded with A,A** | (0,0,2310; 8112,6), (0,1,0321; 6240,3), (0,1,2310; 8580,5), (0,1,3210; 9000,5), (1,0,0231; 7797,6) |
| Six units not ruled out by this test | (0,0,2301; 8100,1), (0,1,2301; 8100,1), (1,0,1230; 8640,2), (1,0,1302; 8100,1), (1,2,0123; 6000,1), (1,2,1032; 8640,2) |
| Nonunits, outside the U test | A=(1,0,0213; 7350,0), B=(1,0,0321; 7140,0) |

Run `node rank38-wing-inventory.js`. A,A,B is not a unit-companion case and is not resolved here.