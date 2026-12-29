# Centered triples of isolated negatives: a global collision requirement for true 226s

Zhang, Yongxian

For each genuine 226 field b let F be its isolated negative set, size 8+c, where c=0,1,2 is its number of negative common caps. A key is **(physical center v, unordered triple I of its neighbors in F)**; write J(b) for the number of keys used by b and K(b) for the analogous four-neighbor count. At all ranks and on every palette:
~~~
c             J(b)       K(b)
0             8..22      2..5
1            14..25      1..6
2            24..30      4..7
~~~
These are necessary bounds, not claims that every endpoint occurs. Any two distinct fields share **at most 22 triple keys**. In particular in the six-marker first-entrance L+226 case, N018<=500 requires at least **117432 pair-with-key incidences and 5338 distinct unordered pairs of fields** using a common key. For N018<=550 the two numbers are at least **105504 and 4796**. The pairs need not be disjoint as pairs of mothers and no short distance is asserted.

### Single-field marked moments

Let d(v)=|N(v) intersect F|. Use the [universal degree bound](https://github.com/mxym/math/commit/f8ca103f7baeda52cf9330b6ec627239b9d64b67): d<=4 at every site. The two exact moments of an independent s-set are sum d=14s and sum binom(d,2)=2 binom(s,2). Thus the contribution of the degree histogram (h0,...,h4) in any bin to J and K is (h3+4h4,h4).

Here are all bins with potentially positive degree. Each entry denotes (number of sites, total contacts; permitted individual degree range); repeated bins are disjoint. All signed sites have degree zero. We use square positives p,q, caps h,z, their ten-tip zones V_v, and the 51 square-blind sites W. For c=1 write z for the zero cap, Z=F intersect V_z of size four and T=F intersect W of size five. The incidence totals were proved in the [global isolate reconstruction](https://github.com/mxym/math/commit/5e7ce6b013a34afa049492451c0bacf7582ca069) and [two-cap geometry](https://github.com/mxym/math/commit/58f268b89581e256f2eae2c6da5a4bce1783b650). For clarity:
* c=0: two separate zero caps (1,4;4), both positive-zone zero-tip bins (4,8;2), both opposite-zone non-F bins (6,12;0..3), then W (51,64;0..4). The two groups of four F sites each hit every positive-zone zero tip once via its second common-neighbor label with the positive root. An opposite tip sees at most its mate in its own four-set and two in the other. 
* c=1: z (1,4;4), both positive-zone zero-tip bins (5,14;2..4), V_h (10,18;0..4), six unselected V_z tips (6,14;0..4), W outside F (46,62;0..4). A positive-zone zero tip needs five negative neighbors, at most its mate in its own positive neighborhood and two in that of the other positive, hence at least two in F. A Z site sends one each to z and each positive zone, two to V_h, one to its V_z mate, and the eight remaining incidences to W. A T site sends two to each of the four zones, the remaining six to W.
* c=2: both positive-zone zero-tip bins (6,20;2..4), both opposite zones (10,20;0..4), W outside F (41,60;0..4). Each F site sends two to each zone and six to W; the positive-tip lower bound is as for c=1.

In each bin enumerate nonnegative integer histograms with the stated size, first moment and degree range. Sum the bin triples (second binomial moment,J,K), retaining only the prescribed overall second moment. The displayed bounds are the minima and maxima of this finite relaxation. The standard-library verifier regenerates all possibilities using integer arithmetic.

### Deleting to eight and bounding reuse

The [nine-shadow injection](https://github.com/mxym/math/commit/5e7ce6b013a34afa049492451c0bacf7582ca069) implies distinct sources have at most eight common isolated negatives. Extend their intersection to any eight-element subset of the first source's F (if smaller). Its triple-key count can only increase on this extension and is at most 22: for c=0 this is the preceding table. For c=1 delete one Z site or one T site; for c=2 delete any two T sites. In each case use the same disjoint bins as in the full source; deleted sites cannot contribute as targets since F is independent. In bin order from above, the resulting first moments are:
~~~
c1, remove Z:     3,13,13,16,13,54
c1, remove T:     4,12,12,16,12,56
c2, remove two:     16,16,16,16,48
~~~
The positive-root individual lower bounds for c1 drop to one, for c2 to zero, since each deleted site could have hit the tip. Keep degree at most four and use global second binomial moment 56. The same finite addition gives J<=22 in all three cases.

### Global stock

A center neighborhood consists of seven disjoint mate edges. A centered independent triple is determined by three such edges and one endpoint apiece, giving exactly H=99 binom(7,3) 2^3=27720 physical keys. A triple cannot be covered by two centers, since their codegree is at most two; in any case our accounting explicitly retains the center. With s_j users of key j, the total pair-with-key count is sum binom(s_j,2). If total demand is at least t=qH+r, 0<=r<H, convexity gives at least H binom(q,2)+qr.

For n_i true source counts, G=n0+n1+n2, demand is at least 8n0+14n1+24n2 >=14G-6n0. Apply the [clean226 cap](https://github.com/mxym/math/commit/42274052bbb80da291431cab142e1a459056cbeb) n0<=2772 and the [quantitative original-221 supply](https://github.com/mxym/math/commit/3759e857e44884a5008ba2ae9b4c0e1e598d7b31) G>=7944/7660 for N018<=500/550 on L+226. Demand is at least 94584/90608. Divide the resulting pair-with-key lower bound by 22, rounding up, *only* when converting it to distinct unordered field pairs. The result is not an exclusion of L+226.
