# Which physical exchanges pay at twenty-one sources?

Zhang, Yongxian

Fix a nonadjacent pair of positive points P in a hypothetical rank-38 Conway graph, with no excluded marking families. Suppose its *whole* local short-exchange graph is a matching of four edges and thirteen isolates: twenty-one actual 337s. The same structural statements hold for a chosen induced subfamily of that shape. All twenty-one sources are good. At least one edge has radius ten, twelve, or fourteen with original-native difference at fourteen; if no edge has radius twelve, at least two such edges occur. None has radius seven, and every radius fourteen has original-native difference. Here a short exchange has radius at most eighteen.

There is also an inverse price for the number K21 of distinct positive root pairs with this entire shape. Write U226,U230,U232 for the actual signed-unit charge-two fields of the stated square (positive charge orientation only), and E10 for the rooted genuine short source pairs of radius ten. Then
~~~
        K21 ≤ U226 + 6U230 + 10U232 + floor(E10/4).
~~~
No raw 234 mass, no charge-two square-28 inventory, and no multiply counted denominator of all 4,158 possible roots is needed. The last term is a distinct four-radius-ten case, not four new independent axes.

## Finite and physical ledgers

Use the native charts and the joint full-family costs L,V of the [six-switch theorem](https://github.com/mxym/math/commit/53126edc656ea0b1e871390e23c10d8d6c923ea0): L is the sum of physical radii less nineteen over **all** unordered pairs (including the four within-group edges); V is four times the mean transversal excess plus the four internal radii. For clarity, L sums (r−19), not r. The picked minimum transversal has W≤43 since 4W+28≤V≤203. The [zero-graph argument](https://github.com/mxym/math/commit/2f45e29b6aa9c12fb32212bdd7be29d9f55ff6b7) gives the K4-free floor 49 at seventeen, so there are four orthogonal square-four anchors; the original exhaustive generators give 0,21,106 charts at four/five/six maximum anchors. Enumerate labels of the four switches and their actual radii 7..18 as in that previous theorem, now with L≤26 and all transversal corners ≤47. The full 99-station integer count gives L≤20 if even one of the twenty-one source fields is bad (independently recomputed in verify.py). The surviving 4342 residue representatives have L≥22, so all are good. The one-/two-edge price and the nativity statements in the opening paragraph already hold on this superset; they do not rely on the next refinements.

Let T be the sum of all twenty-one source fields, S the sum with weight two on isolates and one on moving endpoints. Denote the thirteen singleton sum by T_F=S−T. With D_i=(3I−A)e_i, H the two common neighbors of P, and 1 the all-ones vector, form the two *actual* integer fields
~~~
 x=−T+9D_P+D_H−5·1,       y=−S+15D_P+D_H−8·1.
~~~
Both have charge two (coordinate sum −22). On P,H their entries are respectively (−1,+1) and (+1,−1). Write W_F=sum(r−19) on singleton pairs alone. The norm and product identities are
~~~
 x²=78−2L,    y²=432−2V,    (x−y)²=142−2W_F,
 x·b_i = sum_(j≠i)(r_ij−19).
~~~
Indeed x−y=T_F−6D_P+3·1. For source b, use b·D_P=26, b·D_H=−2, b·1=−33; for distinct sources b_i·b_j=37−r_ij. The remaining constants follow using D_P²=D_H²=50, D_P·D_H=−20, D_P·1=D_H·1=−22. No graph spectral approximation is being made.

Integer vectors of charge q have square at least 11|q|. Thus each of the actual x+b_i has square ≥55 and x+y has square ≥44. These **two tests alone**, applied first to the 21 choices of i and then to x+y, give the following necessary table. Multiplicities are representatives of the explicit chart search, not counts of graphs.

|L|unfiltered|fails at some x+b_i|then fails x+y|left|
|--:|--:|--:|--:|--:|
|22|5|3|1|1|
|23|19|2|0|17|
|24|238|169|0|69|
|25|644|642|2|0|
|26|3436|500|540|2396|

The sole L=22 representative has (V,r_1,r_2,r_3,r_4)=(188,10,10,10,10); existence is not asserted. Thus for L=23,24,26 the true square of x is 32,30,26 respectively. A positive entry ≥2 could be shifted by −D_i to a charge-one field of square ≤32+23−2(14+4)=19, below 21. A negative entry ≤−2 could be shifted by +D_i to charge three with square ≤32+23+2(−14+4)=35. For entry ≤−3 this is already below 33. In the remaining −2 case the new entry at i is +1, and at least one +1 at H survives, because only a vertex of P can see both hats, and such a vertex has x=−1. A charge-three integer field with two positive entries needs square ≥37. Hence x really is signed-unit on all three layers. It has precisely (x²−22)/2 positive points, including the two hats. Each unordered choice of two such points can pay at most one root P: if they are the actual hats they are nonadjacent and have exactly the two roots as common neighbors. This proves costs 1,6,10. At the last, L=22 layer four different short source pairs pay and their positive pair is unique. Select one realization per root before any counting; the same x can be reused only on different hat pairs. No proof for unmarked raw234 is required.

## Consequences for the entire graph

Let B count all genuine 337 fields; N count true short source pairs at equal positive roots; X count those of radius 10,12 or original-native 14; H26 count the actual bad sources, each precisely at its roots. At a local matching with t components and k edges use the unrestricted caps 12,9,6,4,1 at t=14,15,16,17,18 (and k≤t). Then 2k−3(t+k)+55 is nonnegative; it vanishes only at (18,1) and (17,4). Both are all-good and each pays at least one X: use the [nineteen-source theorem](https://github.com/mxym/math/commit/17065801f7af60d593c0694ba3fec2c9e51c7214) and the new twenty-one theorem. Consequently all roots, even outside the matching case, satisfy
~~~
          2N+X ≥ 3B−224532.
~~~
Indeed deleting a vertex of short degree ≥2 and restoring it increases 2N−3m by at least one. At the surviving matching at most z of its t groups can contain any bad: select one bad in each and apply the real all-color independent-set inequalities t+z≤19, t+2z≤22, t+4z≤32, z≤2 at 16..18 and z≤1 at 18. See the [whole-root budget](https://github.com/mxym/math/commit/9b4ca104df1882930b1df362ccd0730d7e6147c3) and [long bad-source bound](https://github.com/mxym/math/commit/4d5548d86879125c336c6c4e3d4cf07bf07bc21f). At most z+min(k,z) sources may therefore be bad, and zero at the two equality types. For each remaining t,k this bound is at most 8[2k−3(t+k)+55]. Restoring a deleted vertex increases the latter side by at least eight, while the bad count grows by at most one. Summing over 4158 unordered possible positive root pairs yields the independent full-color bill
~~~
          16N ≥ 24B+H26−1829520.
~~~
These are necessary actual-inventory conditions. They do not close the fourth entry or any other whole rank-38 entry.

Replay: `python3 -I -B verify.py` (C++17 compiler, no third-party packages). Pass the same optional five original generator paths as in the six-switch verifier to rebuild every pinned mother independently.
