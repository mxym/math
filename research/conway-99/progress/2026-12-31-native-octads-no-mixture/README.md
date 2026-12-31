# No mixture of bipartite and matched native octads

Zhang, Yongxian

**Theorem.** In a putative station-rank-38 Conway graph the binary weight-eight words on the entire original-native Hoffman family all have the same singleton diagram, if any exist. They are all complete bipartite, or all matched cliques. There is no additional hypothesis on the monitored families.

The [matched-component theorem](../2026-12-31-native-matched-octads-matching/) already restricts the diagrams to these two, excludes a concurrent matched word in the presence of other labels and shows that two words of different types would have to be disjoint. It remains to exclude sixteen distinct labels forming a nonconcurrent matched word K₁ and a bipartite word B.

Number K₁ by two hands 0,…,3 and 4,…,7, with paired positions at distance four. Each hand is a clique of singleton intersections, together with a matching across the hands. B has hands 8,…,11 and 12,…,15, all cross pairs and no internal pairs being singleton intersections. Other pairs of distinct labels intersect in eight stations.

**Just one cross diagram.** The [one-label exterior theorem](https://github.com/mxym/math/commit/bcb51b1aa5f34805de5bc8680d1385a9f81ca6ea) says each matched label has singleton intersections with exactly one full hand of B. Hence on K₁ each member of the first B hand sees the same subset, and each member of the second B hand sees its complement. Both subsets are singleton signatures on K₁. Their possible sizes are two and four, so they both have size four, and they must each select two matched indices in one hand and the complementary two in the other. By renaming the four indices simultaneously the first signature can be taken to be {0,1,6,7}, bit mask 195. No graph symmetry is required.

**An integer contradiction.** Impose the [K₁ station marginal](https://github.com/mxym/math/commit/a52a4d376cb882a0fdf7a003b85a2a0a2bb4103d) and the [B station marginal](../2026-12-30-hoffman-binary-eight/). The first has 17 empty, one per matched pair, six per unmatched cross pair and one for every complementary two-two index choice. The second has 17 empty, three per full hand, five per within-hand pair and one per cross pair. Keep all 23·31=713 joint masks: there is no per-mask spectral pruning. An unknown nonnegative count x_b is assigned to every such mask b.

The checker constructs 118 equalities: the two marginals and the 64 cross intersections. It uses both signs of each, then the two [triple bounds](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md) for each mixed triple meeting pairwise in eight: the three sets have three or four common stations. Finally let U be the intersection matrix with diagonal 22, H=(9U−44J)/7 the scaled centered Gram and u,h their k-th columns. For any direction d with dₖ=0 the [whole-anchor inequality](../2026-12-31-matched-octads-joint-population/) gives
~~~
  81 Σ_b x_b bₖ (bᵀd)² ≤ dᵀ[27H + h hᵀ + 18(u1ᵀ+1uᵀ) − 88J]d .
~~~
These are real positive-semidefinite inequalities evaluated entirely with integers. The certificate contains 55 such directions and a positive-integer combination of 82 rows of the full system. The combined coefficient on **every** joint mask is nonnegative, and the combined right side is −78,962. This proves the theorem.

Run `python3 -IB verify.py` beside kb.json; the Python standard library suffices. Neither individual diagram type is excluded by this contradiction.
