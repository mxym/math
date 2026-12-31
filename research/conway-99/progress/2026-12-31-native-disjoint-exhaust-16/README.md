# Two disjoint matched octads exhaust the labels; 23 labels need 19 real dimensions

Zhang, Yongxian

Throughout, suppose a Conway 99 graph has station rank 38. Labels are distinct original-native Hoffman 22-sets. We prove two palette-independent statements:

1. If there are two disjoint binary eight-words with matched-clique singleton diagram, then there are **exactly sixteen labels in the entire family**.
2. Every selection of 23 labels has centered **real** rank at least **19**. The selection need not be the whole family.

We do not assert the existence of a sixteen-label configuration.

## A seventeenth label is impossible

The [disjoint matched-pair theorem](../2026-12-31-native-disjoint-matched-cross/) gives only one possible cross array on the two octads, with row masks (195,165,90,60,60,90,165,195). Within each octad use its two four-cliques with parallel matching. A singleton edge means that the sets intersect in one station. Other distinct labels meet in eight. By the [one-label exterior theorem](https://github.com/mxym/math/commit/bcb51b1aa5f34805de5bc8680d1385a9f81ca6ea) a new label must select on each word one unmatched cross pair or a pair of left indices and the complementary two right indices as its singleton neighbors. There are 18²=324 possible signatures.

Use the same scaling as in the [joint-population theorem](../2026-12-31-matched-octads-joint-population/). If U is the intersection matrix of the seventeen labels then H=(9U−44J)/7 is their scaled centered Gram, with diagonal 22. Permute the four matching indices independently in each word, permit exchange of each word's hands, and keep those maps preserving the displayed cross array. Composing also with exchange of the two words gives 64 permissible renamings. The verifier partitions the signature domain by exact set differences. Failure of H to be positive semidefinite rejects 24 named signatures. The other 300 fall in 15 orbits.

For each orbit start with all 23²·2=1,058 marks obtained from the two [nonconcurrent matched marginals](https://github.com/mxym/math/commit/a52a4d376cb882a0fdf7a003b85a2a0a2bb4103d) and the new membership bit. For a mark b, a scaled station direction of squared norm 28 has mixed row y=9b−2·1. Solve Hc=y on a positive principal basis, putting c=0 off that basis. Require the entire equality Hc=y and yᵀc≤28. Both tests are exact, with denominators cleared.

Impose the following necessary constraints on the surviving nonnegative station counts:

* The two octad marginal tables, total size 22 of the seventeenth label and all 80 cross intersections. Write these 127 equalities in both signs.
* On each triple from more than one block, whenever the sets meet pairwise in eight, use [joint intersection three or four](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md).
* For a recorded integer direction d vanishing at anchor k, with h,u the k-th columns of H,U, use the [whole-anchor inequality](../2026-12-31-matched-octads-joint-population/)
~~~
 81 Σ_b x_b bₖ (bᵀd)² ≤ dᵀ[27H + h hᵀ + 18(u1ᵀ+1uᵀ) − 88J]d.
~~~

The 15 prices in prices.json add these rows with positive integer multipliers. They have nonnegative combined coefficient at every allowed station mark, yet negative right side. The replay checks 12,321 columns and 1,010 terms across the orbits, minimum strict deficit one. This proves the first assertion.

## A rigid binary plane within any putative rank-eighteen selection

Suppose 23 selected centered labels span at most 18 real dimensions. The integer columns 9χ−2 reduce modulo two to the indicators. Thus the binary kernel has dimension at least five. It has no six-word, since [22 selected labels containing a six-word already need 19 dimensions](../2026-12-31-native-six-excludes-eight/). Every nonzero weight is therefore eight or at least twelve.

There are at most two eight-words. Indeed [three would force the bipartite case](../2026-12-31-native-at-most-two-matched-octads/); their union would have at least eighteen labels and all of them would be independent by [coherence](../2026-12-31-native-bip-octad-coherence/). Thus the union would have exactly eighteen labels and span the full selection. These three words must be connected by their overlaps (a disconnected triple has at least 22 labels), so the remaining five labels would have only two possible product rows on this spanning set, by the exterior one-hand rule. Equal product rows here force identical labels. This is impossible.

Take a five-dimensional subspace of the binary kernel and use its generator rows. Write w(v) for the weight indexed by v in the five-dimensional binary space. The sum of all 31 nonzero weights is at most 16·23=368, whereas 31·12=372. There is at least one eight-word. For nonzero a the number n_a of occurrences of column a in this generator is
~~~
 16 n_a = − Σ_{v≠0} w(v) (−1)^(a·v).
~~~
Indeed each binary coordinate equals half of one minus its sign character; summation against a nontrivial character gives the formula.

If there were only one eight-word v, all other nonzero weights would be twelve. Taking a·v=1 gives 16n_a=12−4=8, impossible. Thus there are two such words v,w. For all other nonzero indices t put δ_t=w(t)−12, with total at most four. For any nonzero a orthogonal to v and w we have
~~~
 16 n_a = 20 − Σ_t δ_t (−1)^(a·t).
~~~
The right side is between 16 and 24. It must be 16, so the excesses above twelve sum to four and every t with δ_t>0 is orthogonal to every such a. Hence it is in the span of v,w. The only option is v+w, whose weight is therefore sixteen. The octads are disjoint.

## Excluding the disjoint bipartite case by a circle bound

The first assertion rules out two disjoint matched words here. There is [no mixture](../2026-12-31-native-octads-no-mixture/). Thus both are bipartite. On the sixteen labels fix coherent signs s balancing each octad. The scaled Gram matrix is
~~~
 H = 18I − J/2 + (9/2)ssᵀ .
~~~
It has eigenvalues ten on constants, ninety on s, and eighteen on the remaining directions. For each of the seven exterior labels the mixed column is −1/2·1+(9/2)t, where t coincides with s or its negative separately on each octad. There are four classes.

* If the signs are opposite on the two octads, t is perpendicular to s and to constants. The squared projection norm is 4/10+324/18=92/5. Two such labels in the same class would have residual inner product at most 4−92/5, impossible when their residual squared norms are only 22−92/5. Hence each of these two classes has at most one label.
* In either aligned class t=±s. The squared projection norm is 4/10+324/90=4. The residual vectors have squared norm 18, in at most two dimensions. In a single class their pair products are 0 or −9. On the circle the angles are 90 or 120 degrees. There are at most three: four would have to be spaced at 90 degrees and include an antipodal pair. With three, all cyclic gaps are 120 degrees (a gap of at least 180 would require equality at 180), so the residuals sum to zero.
* The projection product across the two aligned classes is 4/10−324/90=−16/5. Thus the residual products across them are −9/5 or 36/5. No three such values sum to zero. If one aligned class contains three, the other is empty. Otherwise each has at most two.

There are therefore at most 2+4=6 exterior labels instead of seven. This contradiction proves the hereditary rank assertion. The binary rank itself was not assumed equal to the real rank.

**Replay:** `python3 -IB checker.py` in a complete checkout, or pass the directory of the disjoint matched cross proof as the sole argument. The checker pins the imported permutation, rank and intersection helpers by SHA-256. The second assertion uses only the displayed exact arithmetic and character identities.
