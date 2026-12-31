# Two-neighbor signatures at a nonconcurrent matched native octad

Zhang, Yongxian

In a hypothetical Conway graph of station rank 38 fix any original-native binary eight-word of the nonconcurrent matched type K₁. Number the left labels 0 through 3 and the parallel right labels 4 through 7. A singleton signature consists of the octad labels intersecting an additional native Hoffman 22-set in exactly one station. All other intersections with distinct labels are eight. By the [exterior-signature theorem](https://github.com/mxym/math/commit/bcb51b1aa5f34805de5bc8680d1385a9f81ca6ea), every additional label is one of two kinds:

* P: its signature is an unmatched pair of opposite hands, twelve possibilities.
* Q: its signature uses two indices on the left and the complementary two on the right, six possibilities.

**Theorem.** Distinct P labels always meet in eight, even if they have the same signature. A P label and a Q label must meet in one unless the P signature is contained in the Q signature. We make no sufficiency assertion in the containment case, and impose no cardinality, rank-of-selected-labels or missing-marker assumption.

## Proof

Apply simultaneous permutations of the four matching indices and exchange the two hands. For a pair of P signatures also allow the two additional labels to be exchanged. The verifier checks by set equality that the cases to prohibit fall into exactly these seven orbits. Low bit first, the first signature is 18 throughout.

| Second signature | Intersection to exclude | Ordered cases | Station columns | Price leaves |
|---:|---:|---:|---:|---:|
|18|1|12|80|1|
|20|1|48|92|1|
|33|1|12|92|1|
|36|1|48|92|1|
|72|1|24|92|8|
|60|8|24|92|1|
|105|8|24|92|1|

Order the ten labels with the octad first. The [known population](https://github.com/mxym/math/commit/a52a4d376cb882a0fdf7a003b85a2a0a2bb4103d) has 17 empty stations, one per matched pair, six per unmatched cross pair, and one per complementary two-two mask. Append both new bits in every way. With U the intersection matrix and H=(9U−44J)/7, the centered real Gram in scale 9/7, retain a mark b only if its row 9b−2 lies in the range of H and its projected squared length is at most the station budget 28. The code checks both conditions using exact fractions on a nonsingular principal basis.

Use nonnegative **integer** station multiplicities. Impose the old marginal counts, the new label sizes and all their intersections, using both signs of each equality. For any triple including a new label and meeting pairwise in eight impose [common size three or four](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md). Use also the [whole-anchor inequality](../2026-12-31-matched-octads-joint-population/) for the supplied integer directions d with dₖ=0:
~~~
 81 Σ_b x_b bₖ (bᵀd)² ≤ dᵀ[27H + h hᵀ + 18(u1ᵀ+1uᵀ) − 88J]d
~~~
where h,u are the k-th columns of H,U. In the 18,72 case the price is a finite tree. Each branch on a cell count x_i uses the exhaustive alternatives x_i≤c and −x_i≤−c−1. A negative row index in a leaf refers to a branch inequality counted back from the most recent one. The other six cases use no branching.

The fourteen leaf prices give nonnegative coefficients on every remaining column and strictly negative right sides. Across the seven cases the checker regenerates 632 columns and checks 427 nonzero integer multipliers, minimum deficit one. This proves the theorem. Run `python3 -IB check.py` beside prices.json; only the standard library is needed.
