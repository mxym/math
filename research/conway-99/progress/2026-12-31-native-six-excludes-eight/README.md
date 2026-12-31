# A binary six-word and an eight-word cannot coexist among native Hoffman sets

Zhang, Yongxian

**Theorem.** In a putative Conway graph at station 7-rank 38, the binary incidence kernel of the full family of original-native Hoffman 22-sets cannot contain both a word of weight six and one of weight eight. This strengthens disjointness to noncoexistence. We impose no condition on the other marker families.

## The two possible diagrams on the octad

A six-word consists of two singleton triangles with equal sums of their three indicator vectors. An edge of the singleton graph means intersection one; any other pair of distinct labels intersects in eight. These facts and the disjointness of a six-word from every eight-word are recalled with references in the [short-kernel classification](https://github.com/mxym/math/commit/891d09e650f89a8ab8f8292154f71414b60a6f28) and [six-word theorem](https://github.com/mxym/math/commit/a9bef79b6af29fde9f1e747242ff96fe33937a9a). Thus if both words exist they use fourteen different labels. We need not assume these are all the labels.

By the [four shapes](../2026-12-30-hoffman-binary-eight/), [empty exclusion](../2026-12-31-no-empty-native-octad/) and [two-square exclusion](../2026-12-31-no-two-square-native-octad/), the octad must have singleton diagram B (complete bipartite) or K (two cliques with matching). In the last case the concurrent population admits no exterior label by the [exterior-signature theorem](https://github.com/mxym/math/commit/bcb51b1aa5f34805de5bc8680d1385a9f81ca6ea), so only the nonconcurrent K₁ population needs testing. Label the octad 0,…,7 in hands of four and then the two triangles 8,…,10 and 11,…,13.

On B the singleton neighborhood of each further label is a full hand. On K₁ it is an unmatched cross pair, or two indices of the first hand and the complementary two indices of the second. Take three signatures per triangle, permitting repetitions. Their sums as eight-dimensional integer vectors must agree across the two triangles: dot their equal indicator sums with each original label and use the intersection sizes 1 and 8. The checker groups nondecreasing triples by this vector. It quotients only by permuting each triangle and exchanging them, simultaneously permuting the four indices in the two octad hands, and exchanging the hands. This does not assume an automorphism of the graph.

Let U be the intersection matrix and H=(9U−44J)/7 the Gram matrix of the centered labels scaled by 3/√7. Here J is the all-ones matrix. H is positive semidefinite and has rank at least twelve, since already [any thirteen labels span at least twelve](https://github.com/mxym/math/commit/eefb562950a688bd37224c041e77a0679755c84f). Eliminate by integer Schur complements, keeping all zero pivots that have a zero residual row. A zero diagonal with a nonzero off-diagonal or a negative diagonal certifies failure.

| Type | Triangle pairs before hand symmetry | Orbits | Not PSD | Rank 11 | To price | Columns per case |
|---|---:|---:|---:|---:|---:|---:|
| B | 4 | 2 | 0 | 0 | 2 | 620 |
| K₁ | 1,654 | 73 | 8 | 3 | 62 | 460 |

## Integer contradictions on the full mask domains

The B population is 17 empty, three on each full hand, five per within-hand pair and one per cross pair. The [K₁ population](https://github.com/mxym/math/commit/a52a4d376cb882a0fdf7a003b85a2a0a2bb4103d) is 17 empty, one per matched pair, six per unmatched cross pair, and one for each two-index choice in one hand paired with the complementary indices in the other. For each of these 31 or 23 octad masks, append **all twenty** six-bit masks selecting equally many labels of the two triangles. No projection, upper bound on cell counts or prescribed six-word population is needed here.

Use the following rows on nonnegative station counts.

* The octad marginal is exactly the indicated population. Every new label has 22 stations. Every pair involving a new label has the prescribed intersection. Equations enter with both signs.
* Three labels meeting pairwise in eight have [three or four common stations](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md). Only triples involving a new label are used.
* On one remaining diagram we also use whole-anchor inequalities. For anchor k let h,u be the k-th columns of H,U. For each stored integer direction d with dₖ=0 the inequality is
~~~
 81 Σ_b x_b bₖ (bᵀd)² ≤ dᵀ [27H + h hᵀ + 18(u1ᵀ+1uᵀ) − 88J] d .
~~~
  Here x_b counts stations of mask b. This is the Schur complement on the twenty-two independent anchor stations, whose scaled Gram is 27I+J; see the [derivation](../2026-12-31-matched-octads-joint-population/).

For each diagram, the JSON supplies directions and a list of row-index/positive-integer pairs. The weighted coefficients of **every** possible station are nonnegative and the weighted right side is strictly negative. Thus even a real population with these constraints is impossible. Over 64 cases the replay checks 29,760 columns and 980 nonzero weights, with minimum strict deficit one. This proves noncoexistence.

## Two consequences

**Hereditary conditional rank.** Choose n labels including a six-word. Let r be the binary indicator rank. There is [at most one six-word](https://github.com/mxym/math/commit/a9bef79b6af29fde9f1e747242ff96fe33937a9a), now no eight-word, and every other nonzero word has weight at least twelve by the short-weight exclusions. Project the kernel off those six positions. The projection kernel has dimension one, so the image has dimension n−r−1 and length n−6. A nonzero projected word of weight w lifts to two words of respective weights w+i and w+6−i, each at least twelve. Hence w≥9. A binary linear code of dimension k and minimum distance at least nine has length at least Σ_{j=0}^{k−1} ceil(9/2^j): project off a minimum-weight word, use the same two-lift argument with minimum distance in place of twelve and iterate. This gives, without assuming the selection is maximal:

| n | 14 | 18 | 19 | 21 | 22 | 24 |
|---|---:|---:|---:|---:|---:|---:|
| binary rank at least | 13 | 16 | 17 | 18 | 19 | 20 |

These are also lower bounds on centered real rank, since the integer centered columns 9χ−2 reduce to the binary indicators.

**The rank-twelve endpoint at fourteen labels.** If fourteen selected labels have centered real rank twelve, their binary kernel contains a plane. Split its nonzero column types into three classes of sizes a≤b≤c. Its three nonzero weights are a+b,a+c,b+c. They are 6,8 or ≥12; two sixes, or a six and an eight, are excluded. Two eights meet in at most two positions by [the overlap theorem](https://github.com/mxym/math/commit/00b09ae334829f363810164f3f10131dd728749f) and no-empty. Trying a+b+c≤14 leaves only (2,6,6). Thus two octads share a pair. The exterior-signature theorem leaves B/B or K₁/K₁. In B/B, any one shared label fixes the relative hands: a private label of one word sees exactly the full opposite hand of the other, as determined by its adjacency to the shared label. Consequently the whole singleton graph is complete bipartite; H=18I−J/2+9ssᵀ/2 for the ±1 hand signs s, positive definite on fourteen labels. So the only remaining possibility is the [unique necessary K₁/K₁ joint population](../2026-12-31-matched-octads-joint-population/). This does not assert that the remaining case occurs.

**Replay:** `python3 -IB verify.py` beside b6.json and k6flat.json. Python 3.10+ standard library only. All prices, ranks and counting statements above are verified with integers, with no LP software or saved search run required.
