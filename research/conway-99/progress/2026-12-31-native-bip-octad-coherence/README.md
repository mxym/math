# A common two-coloring and real span for every bipartite native octad

Zhang, Yongxian

At station 7-rank 38, let any number of distinct binary eight-words on original-native Hoffman 22-sets have complete bipartite singleton graph B. Color a word's two four-label parts arbitrarily to start; singleton means intersection one (all other distinct pairs intersect in eight). **The colors can be chosen simultaneously so that the entire union has singleton graph complete bipartite. No two such words meet in exactly one label.** Each selected family of at most 35 labels from this union is real-linearly independent after centering. In any native family of centered real span at most 17 there are at most two B words, regardless of other label types or inventories.

**Pairwise alignment.** A label outside a B word has singleton neighborhood one full hand ([exterior-label theorem](https://github.com/mxym/math/commit/bcb51b1aa5f34805de5bc8680d1385a9f81ca6ea)). Distinct eight-words overlap in at most two labels ([maximum-overlap theorem](https://github.com/mxym/math/commit/00b09ae334829f363810164f3f10131dd728749f)). If they overlap, align their colors at a common label. Every private label's hand in the other chart is now fixed by whether it meets that common label in one or eight. If disjoint, every row of the cross table is one hand and every column is one hand: two labels on the same side of one chart have identical rows, and the two sides have complementary rows. In either case one can align the two charts so that *all* equal-color distinct pairs meet in eight and all opposite pairs meet in one. This argument does not assume any graph symmetry.

Write U_i=Σ_{a∈i} χ_a/2 and W_i=(Σ_left χ_a−Σ_right χ_a)/2. Both have integral entries since the eight labels sum to zero modulo two. When two words share t labels and their two-colorings are aligned, there are 32 ordered equally colored comparisons and 32 opposite ones. Each repeated label contributes 22 instead of eight. Thus
~~~
4 U_i·U_j = 288+14t,       W_i·W_j = 56+7t/2 .
~~~
In particular t is even, and distinct words here share zero or two labels. W_i is zero-sum and has squared norm 84 by taking the identical chart in this calculation. Changing a chart's orientation changes the sign of W_i. For any three words a negative product of their three pair signs would allow switches making all three products negative. The sum of the switched vectors would have squared norm at most 252−6·56<0. Thus the signs balance on each triangle; making all products positive against any fixed chart makes every pair positive. By pairwise alignment the claimed coloring is well defined and gives all intersections, not just those within individual words.

**Actual rank.** On n labels in the bipartite union let s be the vector of their signs, and let J be the all-ones matrix. In scale 9/7 the centered Gram is
~~~
H = 18 I − J/2 + (9/2) ssᵀ.
~~~
For n<36 this is positive definite; in general it has rank at least n−1. If the full native span has dimension d≤17 the entire union has at most d labels, by selecting d+1 if necessary. Three distinct eight-words with pair intersections at most two have at least eighteen labels in their union, proving the two-word cap.

**Other native labels.** If two B words share two labels, even any native label X outside both must have the same color against both. Its product with each W_i is +14 or −14. The zero-sum difference W_i−W_j has squared norm 42. Opposite signs would give squared product 28² with χ_X−2·1/9, whose squared norm is 154/9. This exceeds 42·154/9. In particular the coloring of *all* native labels as seen from a B word is constant along every connected component of the two-intersection graph. This does not claim every pair of labels outside the B union has intersection determined by these colors.

**Exact arithmetic replay:** `python3 -IB verify.py` (standard library). The proof itself requires no numerical optimization or enumeration of station graphs.
