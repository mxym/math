# No blind exceptional point in a minimum-two-root matching e=4, X=27 true 026

Author: Zhang, Yongxian.

**Theorem.** In a possible Conway (99,14,1,2) graph, a signed-unit 026 with four disjoint edges on each shore (e=4), just two eligible roots and X=27 opposite-endpoint edges **must have an exceptional exterior vertex of height three**. There is no rank assumption. This proof eliminates the last blind exceptional branch: all configurations of zero or one positive-double endpoint; the two- and three-double layers were [already excluded](https://github.com/mxym/math/commit/d74a13f43d80022edfac679a6f7afc83f73cb988). The theorem does not eliminate the high branch or all of rank 38.

## Physical field and budget

The two shores have size 13 each, four disjoint edges and five singletons, and the 26 signed vertices induce eight disjoint capped triangles at the minimum two eligible roots (the remaining two singletons are free). Let E be the 16 matched endpoints and use g=(3I-A)1_E+2. At X=27, sum g=22 and sum g²=50; Ag=4-4g. On signed endpoints g=4-t, on singletons g=2-t with t the number of opposite matched endpoints among their neighbors. A matched-pair cell between opposite shores is a partial 2-by-2 matching at minimum roots, hence g>=0 at endpoints. Their g-value is at most two by the [rank-free exclusion of +3](https://github.com/mxym/math/commit/5aa8add68f3ff4d0dfcf4f7b49469b14a55db440): for >=4, the field g-d_i has squared norm < its absolute total sum and is impossible. [The physical height formulas](https://github.com/mxym/math/commit/8237b3a738ab4ffaad865b50aaa2fd0c44b5f790) show that a blind exceptional vertex H is nonadjacent to all signed sites, has g_H=2 and has two adjacent zeros of height one. Every singleton t>=2 and has -g_i height-one neighbors. Ordinary exterior points have height 1 or 2, seeing exactly that many vertices of each sign.

Write p for the positive-double endpoints (g=+2) and s for negative-double singletons (g=-2). For each of 72 ordinary exterior points define m_z=g_z+1[z adjacent H]. The [blind budget](https://github.com/mxym/math/commit/ee376854790f9ab16aa8a5f5bc5027df8d0d01f6) becomes

    sum_z binomial(m_z,2)=3-p-s = k.

Indeed for z not adjacent H its cost is 1[|g_z|=2]+negative(g_z), and for a neighbor 1[|g_z|=2]+positive(g_z), just the respective binomial costs as g_z lies between -2 and 2. The value at H uses one unit, E and the signed singletons use p+s; no negative endpoints occur here. Thus four positive doubles cannot occur.

## Eliminating expensive signed boards without guessing an external graph

Normalize the five missing matched-pair positions out of 32 by pair permutations, spanning-tree choices of endpoint labels, and global flip symmetries, as in the [published two/three-double study](https://github.com/mxym/math/commit/d74a13f43d80022edfac679a6f7afc83f73cb988). The exact code also tests physical common-neighbor counts. This time 167 normalized p=0 frames and 546 p=1 frames remain. For each endpoint choose its compulsory opposite cap and all extra opposite singleton neighbors. Pair the shores and exhaust exact singleton row/column degrees and common-neighbor caps. A blind singleton cannot have t>4 or t<2; each shore has sum t=13, so cannot have two t=4 singletons (the sum would be at least 14). This explains the same-shore multiplicity filter in geom.py.

In addition use the following cheap physical demand at each signed site i. With Ga_i the sum of g on its signed neighbors, m on the ordinary exterior neighbors of i sums to M_i=6-4g_i-Ga_i: exactly two such points are common neighbors of i and H. Write D_i for i's exterior degree (eight at an endpoint, ten at a singleton). If i is a singleton put l_i=-g_i, otherwise l_i=0. Each height-one neighbor of a singleton sees at most one endpoint and hence has m>=1, supplying l_i compulsory units. The exterior defect must pay

    e_i = max(0,l_i-M_i,M_i-D_i).

For the left shortfall only m<0 neighbors could lower the sum below those compulsory l_i units, costing at least -m each; for excess, each m>1 costs at least m-1. Consequently e_i<=k, and sum e_i on either signed shore is at most 2k: each physical ordinary zero meets at most two of that shore. The endpoint-only instances already apply to the one-shore footprints before completing the singleton graph.

The enumeration gives 41,283 labeled completions reaching the last signed-site filter, then 19,047 (p=0) and 21,080 (p=1) retained labeled supports. Quotient only by exhibited signed-site permutations and allowed transpose of a matching endpoint frame with cap labels transformed by the opposite pair map. This leaves 18,672 classes. Fraction-free PSD testing the principal matrix 27I-9A+J leaves 7,603 and 9,927 respectively: **17,530** boards. The code reconstructs them from first principles, including the rank-free PSD decision.

## Physical external cone and conditional exact separation

Pin H and all 26 signed sites. The other 72 zeros have heights h=1 or 2 and footprints K on the signed sites, choosing h sites of each shore. Their indicator of adjacency to H is n. Let w=|K intersect E| and z=2-w be their endpoint-field value. Only footprints respecting the physical pair bound are kept: a chosen pair must have some remaining common-neighbor capacity; for every signed i, |K intersect N(i)| + 1_{i in K} <=2. The actual physical cost of a column is
```
  1_{|z|=2} + (positive(z) if n=1, negative(z) if n=0).
```
The budget remaining after H and the 26 sites is k=3-p-s, here from 0 to 3. A physical integer column of larger cost cannot occur. The nonnegative multiplicities of the other columns must satisfy, in row order:

* 0: 72 sites; 1--26: residual degrees on the signed sites; 27--351: residual pair codegrees 2-Aij-(A²)ij, using the signed principal adjacency matrix here.
* 352--355: exactly 30 height-one sites, two height-one neighbors of H, 14 total neighbors of H, exactly k additional cost.
* 356--381: each signed site has exactly two common neighbors with H. 382--407: exactly 4-g_i height-one neighbors of each endpoint and -g_i of each singleton.
* 408--433: applied at each signed site, the field equation Ag=4-4g gives the exact residual sum of neighbor field values.

Of the complete boards **17,450** have a direct strict integer price. For the other **80**, disprove actual ordinary exterior site types in rounds, then strictly separate the residual cone. To pin such a vertex v, subtract its incidence column from the old target and impose thirty further equalities on other exterior sites. They give: its residual degree 14-2h-n; number of adjacent height-one sites 2+h+w-2n; their *all-neighbor* residual field sum 4-4z minus the known signed-neighbor contribution and 2n; and its remaining common-neighbor counts with each of the 26 signed sites and H. In particular the last residual with H is 2-n, and with signed i it is 2-1_{i in K}-|N(i) intersect K|. Each remaining exterior point is independently allowed either adjacency bit to v only when the known common-neighbor counts with v and the pinned signed sites allow it. A nonnegative row spent down to zero cannot support another positive incidence. The checker keeps duplicates of a footprint if not forbidden by these real capacities: it does not assume arbitrary outer columns are unique.

Every exclusion has its own strict integer separation: the integer price has negative scalar product on the target and nonnegative price on **every** retained physical column (including the possible adjacency to the pin). A group is removed only after every member has passed with the previously certified pool; then the final residual pool on each board has an ordinary strict integer price. Nothing depends on a floating-point sign, a MILP infeasibility message or an assumed completion of the 99 vertices.


## Reproduce

Run `python3 -B verify.py` in this directory using standard Python 3.10+ and C++17. The complete domain and all integer price inequalities are rebuilt. The base64 chunks hold only compressed integer price/branch data (varints, increasing sparse indices, signed zigzag coefficients). No numerical solver or external input is needed. A cone being fractionally feasible is never treated as an actual graph.
