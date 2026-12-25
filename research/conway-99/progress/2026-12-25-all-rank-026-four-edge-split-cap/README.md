# True four-edge 026 fields: a shared cancellation leaf limits the 018 supply

Zhang, Yongxian.

Let t be a genuine neutral signed-unit 026 field in a hypothetical (99,14,1,2) graph. A split is an unordered pair of physical genuine 018 lines with signs chosen to sum to a chosen orientation of t. No 016, 018, 026, or 337 absence is assumed. Write e for the edge count on each shore of t, and J for the total number of two-edge paths inside its two shores. Always e≤4. We prove:

* The actual 026 produced by two 016 lines at absolute angle three has e≤3.
* If e=4 and there is an 018 split, J=0, and the heights at the 73 zeros of t are precisely 33 ones, 39 twos, and one three. Every split uses the very same height-three zero as a leaf of its cancellation subgraph.
* An e=4 line has at most **10** 018 splits, or **6** if there is no true 016. If there is no true 020 it has at most three; if neither 016 nor 020 occurs it has at most one. These are upper bounds; no realization is asserted.

The theorem is rank-free. It counts actual physical splittings of a true **unit** field, not splittings of a nonunit raw 026.

## Shared outer height budget

Use the unsigned shore sets S,T and the same-shore degree k_i at each t-site. The opposite-shore degree is 4+k_i because At=-4t. Counting cross edges shows the two same-shore edge counts are equal, e. A zero station sees h points on each shore. Summing incidences from S gives sum h=130−4e. For two sites in S their total common-neighbor count is two for a nonedge and one for an edge. The contribution to co-degrees from centers in S and T is respectively the sum of binomial(k_i,2) on S and of binomial(4+k_j,2) on T. Subtraction from 2 binomial(13,2)−e gives sum binomial(h,2)=78−9e−J, where J sums binomial(k_i,2) on both shores. Thus

    sum_zero (h−1)(h−2)/2 = 21−5e−J.

The summand is nonnegative at all nonnegative integers, contributes **one** at h=0 and h=3, and three at h=4. In particular e≤4.

Orient two sources as x,y with t=x−y unit. Their only shared sites C have the same sign in x and y, and |C|=x·y. At any p in C write d for its number of opposite-sign neighbors *within C*. Both x and y need at least four opposite-sign neighbors, so each requires at least 4−d private opposite-sign neighbors. The private sites with the opposite x sign and the private sites with the opposite y sign are on different t-shores. Hence h(p)≥4−d.

For two 016s at angle three the shorter difference is genuine unit 026 by the [all-rank angle-three theorem](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md). The opposite-sign graph on their three shared sites is bipartite. At least two sites have d≤1, so their heights cost at least two in the outer budget. This is impossible when e=4.

## The five-site leaf is common to *every* split

For two 018s giving t the scalar product is five, so |C|=5. At e=4 the budget is ≤1: d≥1 everywhere and at least four sites have d≥2. A bipartite graph on five points with that property has shores 2 and 3; the two vertices on the smaller shore may not have three common neighbors (the ambient maximum is two). Consequently the opposite-sign graph is precisely K(2,3) minus one edge. Its one leaf z lies on the three-point side, and h(z)=3. The remaining heights must be 1 or 2 and J=0; the first moment gives the stated histogram. In particular z is identifiable from t alone. No inference that every height-three vertex of a lower-e field has this property is used.

For each split choose its member a taking value +1 at z; put b=t−a. Thus a=x, b=−y with x(z)=y(z)=+1, after interchanging and negating x,y if necessary while holding t fixed. There are exactly six neighbors of z in the t-support: 3 on each shore. Since a and y each require at least four negative neighbors and share only one negative neighbor in C, the three t-negative neighbors all have a=-1 and the three t-positive neighbors all have a=0 (y=-1 there). There is no extra same-sign neighbor. Denote by S this fixed six-set. Therefore a(z)=1 and a·1_S=-3 for **every** split on this t.

## Ordinary angle bound with the seven fixed coordinates

Distinct splits give distinct a_i even as physical unoriented lines. For i≠j, a_i−b_j has +2 at z and cannot have squared norm ≤24: subtracting the station vector d_z=(3I−A)e_z of squared norm 23 would give charge one of cost ≤24+23−28=19, below the standard charge-one minimum 21. (The station has coordinate 3 rather than 4; the gain 28 is from the eigenvector inner product.) Thus its neutral squared norm is ≥26. The parallelogram identity

    ||a_i−a_j||²+||a_i−b_j||²=46

now forces the first squared norm ≤20. The [ordinary 018 angle theorem](../2026-12-24-joint-high38/README.md) gives absolute inner product ≤10 and excludes 9. Therefore a_i·a_j is precisely 8 or 10. In the former case the shorter difference is true 020, in the latter true 016 (small neutral cost forces unit by the same station argument). The graph of tens has no C4 by the [physical 018 theorem](https://github.com/mxym/math/commit/67c8c1a98fc222639ef01d9afb6f4de0818de38a), including for these specifically oriented lines.

Let P=(3I−A+J_all/9)/7 be orthogonal projection to the −4 eigenspace, J_all the all-ones matrix. The vector v_i=a_i−t/2 is perpendicular to t, and has squared norm 23/2. Its evaluations on e_z and 1_S are 1 and −3. Both corresponding projected vectors are perpendicular to t. Their scalar products are

    <Pe_z,e_z>=4/9,   <Pe_z,1_S>=−16/21,
    <P1_S,1_S>=22/7−2e(S)/7.

Orthogonalizing the second against the first leaves evaluation −9/7 and squared norm 90/49−2e(S)/7, positive (the neighborhood of z is a matching). The common projection of every v_i to these two directions therefore has squared norm at least 9/4+81/90=63/20. Let m count the splits and l the ten-edges. Projecting the sum of the m vectors off these two directions gives

    0 ≤ 10m − (33/20)m² + 4l.

For the C4-free graph, the sum of binomial(deg,2) is at most binomial(m,2), hence 4l≤m(1+sqrt(4m−3)). At m≥11 the two inequalities contradict each other, since 33m/20−11>sqrt(4m−3). Without true 016 we have l=0 and hence m≤6. Without true 020 the graph is a clique and therefore m≤3. 

## Common-stock application at rank 38

Let T count true unoriented 026 lines, E=2 sum_t e(t), b3 count unordered true 016 pairs at absolute angle three, g the charge-one 121 inventory, and a5 the number of unordered true 018 pairs at absolute angle five. The [global 016 Sidon injection](../2026-12-24-all-016-sidon/README.md) makes distinct b3 pairs use distinct true 026s. Thus E+2b3≤8T. Write T4 for the true e=4 portion: T4≥E/2−3T and T4≤T−b3. The [rank-38 split capacity](https://github.com/mxym/math/commit/1e16734750e0ffe5015878d1f013a527ba1341fe) is at most 48 on any true unit line, while all nonunit 026 splits together cost at most 216g. Consequently

    a5 ≤ 48T−38T4+216g ≤ 162T−19E+216g.

Without true 016 use instead the [24-per-unit bound](../2026-12-24-rank38-no016-026-walk-price/README.md) and the 152g nonunit bound to get a5≤24T−18T4+152g≤78T−9E+152g. Use both the baseline and improved row, not their sum. The stake is a real upper bound on the last e stratum, not an exclusion of the 026 branch or of rank 38.

Run `python -I verify.py`; this independent standard-library checker enumerates all 2/3-shore cancellation possibilities, evaluates the full-rank projection in exact rationals, and verifies the integer endpoint. No optimizer or imported proof is needed for the new inequalities.
