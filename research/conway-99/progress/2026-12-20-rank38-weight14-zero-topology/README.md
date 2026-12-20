# Weight-14 islands: a graph-independent restriction on the 17 zero vertices when the doubles contain three edges

Zhang, Yongxian.

Assume a genuine signed +3 eigenvector u with the seven-point positive and negative islands from the weight-14 boundary result. Denote by D the seven doubles (two support neighbors of each sign), by S the 61 singles (one of each sign), and by Z the 17 zero sites (no support contacts). Suppose e(D)=3. Every one of the 216 necessary marked 21-point inputs of the original exhaustive boundary packet has these three edges pairwise disjoint. This is an elementary exact inventory assertion, not an extra symmetry condition: regenerate the 2,732-line table of 79aaa21348dbb58b38f708a1f0d014240f513e29, filter the rows whose seven adjacency word bit counts sum to six, and verify their maximum bit count is one.

For each single let b be its number of D-neighbors and for each zero site let c be its number of D-neighbors. The earlier local equations give c=deg_Z(z), sum_Z c=28+2e=34, and the sum of binomial(b,2) over S plus the sum of (c−1)(c−2)/2 over Z is 11−3e−sum_D binomial(deg_D(d),2)=2. Because sum(c−2)=0 this last sum is exactly one half of sum(c−2)². Thus Z has t leaves and t vertices of degree three, the other 17−2t vertices having degree two, for t=0,1 or 2. A degree zero or four would already consume the entire squared budget without cancelling the degree deviation. Exactly 2−t singles see two doubles; the other singles see at most one. In particular, fixing the triples of double labels of t zero sites and the double labels of the 2−t exceptional singles determines all two-label zero footprints by the D-pair residual common-neighbor counts, and then the one-label zero counts by D degrees.

## A Schur test before selecting any double alignment

Let Q=27I−9A+J, a real positive semidefinite matrix. Consider its principal matrix on the 14 island vertices together with Z. Write A_Z for the true induced adjacency and H for Q on the 14. All cross entries are 1. One can verify directly H times the 14-entry vector a, repeated on the two shores with entries (7/2,2,2,2,2,3/2,3/2), equals 20·1 and the coordinates of a sum to 29. Eliminate the cross terms using a/20 (no inverse of the singular block H is assumed). The remaining block, divided by 9, is **3I−A_Z−J/20**, hence positive semidefinite. B=3I−A_Z itself is positive definite: the quadratic form is a sum of squared edge differences plus sum_v(3−deg v) x_v², and each connected component has a vertex of degree below three (there are at most two degree-three vertices, too few to form a simple cubic component). Consequently the single determinant of the bordered integer matrix [B,1;1ᵀ,20] is negative precisely when this necessary Schur test fails.

The complete isomorphism enumeration in `double14_zcycle.py` suppresses degree-two paths. Label the at most four remaining vertices by degrees 3,…,3,1,…,1; pair their incident stubs, allowing abstract loops and parallel pairs. Subdivide the edges to total order at most 17; every loop has at least three links, and among parallel edges at most one may have length one. Include arbitrary disjoint cycles of size at least three on the rest of the vertices. Sort equal-endpoint path lengths and quotient by swaps of the indistinguishable high and low vertices. This also covers the empty core (only cycles) and disconnected cores with leaf-to-leaf paths. Direct exact Bareiss evaluation gives:

|t|unlabelled simple Z graphs|positive|zero|negative|
|---:|---:|---:|---:|---:|
|0|25|25|0|0|
|1|178|178|0|0|
|2|2175|2094|15|66|

The 66 negatives are impossible with **any** of the 216 double configurations.

## Seven additional equality graphs are impossible

In equality let x=B⁻¹1, so sum x=20. The vector w with entries −a on both islands, x on Z and zero elsewhere is a real null vector of the displayed principal Q. Extending w by zeros gives wᵀQw=0 globally, hence Qw=0 by positive semidefiniteness. As sum w=−9, **Aw=3w−1** on every vertex. The standard-library rational solve in `double14_zeq.py` finds three types of denominators:
- In five cases, 6x contains ten 6s, three 10s, two 12s and two 3s. Modulo three, 6w is the indicator of exactly the three 10-sites because 6a is divisible by three. The equation A(6w)=3(6w)−6 implies every vertex sees either none or all three. The three sites themselves see none (no loops), and all their 14 neighbors must be identical. This contradicts the pair bound 2.
- In two cases 14x contains seven 14s; two each of 29,8,20,17; and one each of 24,10. Modulo seven, 14w has support ten with four entries 1, two entries 6 and four entries 3. It satisfies Af=3f. A site of value 3 has no possible opposite color 4, so any neighbor outside its support must see at least three support vertices. More explicitly, if m is the support size and d(y) the number of its neighbors in it, then for an active site i one has 2m−16 = sum_(y in N(i)∩support)(d(y)−1)+sum_(y in N(i) outside)(d(y)−2), by summing the true common-neighbor counts. The first summands are nonnegative and those for outside neighbors of i are at least one. With m=10 this gives 4≥14−d(i), impossible since d(i)≤9. No modular-image assumption is used.
- The eight remaining equality cases have denominator two, with 2x consisting of nine 2s, four 3s, two 4s, and two 1s. The 12 nonzero sites of 2w mod 2 form an induced 6K₂ (three edges in the islands; the output checks the three edges in Z from the templates). All external points see the 12-set evenly since A(2w)=3(2w)−2. This is a necessary condition only.

Thus the t=2 layer has at most 2,102 remaining induced topologies, not claimed to extend. This says nothing about the existence of a rank-38 graph with no weight-14 field, or the other two t values. Run `python3 double14_zcycle.py && python3 double14_zeq.py`; no optimizer, computer algebra package or special inputs are needed.

The [strict-region follow-up](../2026-12-20-rank38-weight14-z-strict-cuts/README.md) excludes 85 more of the 2,094 positive determinant topologies, distinct from the equality cases.

**Update:** [The remaining eight equality topologies are all excluded at rank 38](../2026-12-20-rank38-weight14-z-equality-join/RESULT.md). All 15 cases of zero determinant are now closed under the stated three-double-edge and two-leaf hypotheses. The separate strict-region bound still leaves 2,009 possible topologies.
