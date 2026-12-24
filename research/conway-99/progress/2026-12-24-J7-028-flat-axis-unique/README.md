# A genuine 028 axis supports at most one all-flat J7 triple

Zhang, Yongxian

This is rank-free. It strengthens the [isolated-P3 matching](https://github.com/mxym/math/commit/3492946b4a7b302372d2410a9a1ba5e9b5672201): if `b_e` counts actual **unoriented signed-unit** 028 axes with e induced edges per shore, then
```
C_flat <= b_2+b_3+b_4+b_5.
```
In particular the former coefficients 2 on the last two inventories become 1. This does **not** exclude one all-flat triple, nor the existence of a Conway graph. The same unoriented W is never paid once for each sign.

### The configuration on one axis

Use the [three-petal 028 construction](https://github.com/mxym/math/commit/85edc96311fc9ba9c6c6a4c285e3c4ab76823bf8) and [all-flat 446 and isolated-P3 geometry](https://github.com/mxym/math/commit/ea78ef91e4c2624a966637b18efd16e6f047e8ef). Orient W arbitrarily, reversing the simultaneous orientation of the three 016s if necessary. Denote the positive and negative J points of the three original fields by p0,p1,p2 and n0,n1,n2, with p0,n0 full and missing edges p1n1,p2n2. In the W-positive shore the isolated path is T=(p1,n0,p2); in the W-negative shore it is R=(n1,p0,n2). Between these paths there is a perfect matching pairing centers, and pairing each leaf with its opposite matched leaf. The zero station z is adjacent to exactly the four leaves on the two signed shores (and to neither center). The additional common neighbor of two leaves of the same path, beyond that path's center, is z. Distinct classes on the same unoriented W have distinct disjoint paths on each shore by the previous reconstruction from just one path, and have distinct z.

For either path its center and leaves have opposite-shore degrees 6,5,5, since the neutral field obeys AW=-4W. The leaf neighborhoods in the opposite shore are disjoint (their two common neighbors are already their center and z). The center shares at most one opposite neighbor with each leaf. These three neighborhoods therefore cover at least 6+5+5-2=14 points, all of the other shore. Equality is mandatory: four opposite points see only the center, four see only the first leaf, four see only the second leaf, and each center-leaf pair has one opposite cap. Write D(T) for these latter two double contacts; likewise for R.

### Three private full-parent sites cannot meet another path

Each original 016 has a unique negative private site y adjacent to its full positive p0. Since the petal is flat this is its only J contact. The three such y are distinct and W-positive: on any private site of original sign s, W=s(t_B-1), where t_B is its number of bivalent J contacts. Thus the four opposite sites seeing R only at its center are exactly n0 and these three y.

For either bivalent n_j, y and n_j have **two already assigned common neighbors**: p0, and a positive private vertex x of the same petal adjacent to n_j. In particular W(x)=0 by flatness. This one small local fact is checked on the actual unique 016 bipartite support, not an arbitrary 4-regular bipartite graph: the eight all-flat labelled J on the C8 matrix all satisfy it on both shores (verifier below). The y,n_j are nonadjacent, so these two witnesses exhaust their allowance. No W-positive neighbor of y is adjacent to n1 or n2. By opposite-path domination, such a neighbor is therefore one of the four points just listed; it is not n0 since T is isolated. The three y form a union of W-positive connected components, and their induced graph has maximum degree one because all lie in the matching N(p0). In particular **none belongs to any positive three-vertex path**. Interchanging signs gives the opposite-shore statement.

### Two paths of each sign would saturate all nine common-neighbor pairs

Suppose two distinct triples give T1,R1,z1 and T2,R2,z2 on the same W. Each of the nine T1 by T2 pairs is nonadjacent. The number of two-step walks between them via the 14 W-negative vertices alone is
```
sum_w d_T1(w)d_T2(w) = 14+2+2+|D(T1) intersect D(T2)| >= 18.
```
There are at most 18 through any vertices. Thus the double sets are disjoint, and every cross pair has exactly two common neighbors, both W-negative. For a given v in T2, counting its six walks to T1 gives
```
|N(v) intersect D(T1)| = 6 - |N(v) intersect Wnegative|.
```
This is zero at the center and one at either leaf. The two caps of T1 therefore meet two different T2 leaves singly and neither meets the T2 center. The statement is symmetric in the paths and signs. Equivalently the intersection table of the five column types on the two paths is determined by independently assigning the two first double columns bijectively to the other single leaves and vice versa (four possible tables); all nine single/single entries follow from the common-neighbor counts 2.

Consider the crossed block T1 by R2. Every row and column has degree one or two, and any double hits the center and a leaf. The center of R2 has block degree one: if double into T1 it would be in D(T1), despite having its own T2 center as a neighbor. Similarly the T1 center has degree one. There is therefore at most one double row, since every double row uses the R2 center. If the block had just three edges it would be a matching, with one T1 point seeing only the R2 center. This point is not the T2 center, hence must be one of the three full-parent private sites of class 2, which cannot lie in T1. Thus this block, and identically T2 by R1, has exactly four edges. Each doubled row or column is a leaf.

### Only three completely untouched stations, but one root already needs four

Of the 99 vertices remove the 28 signed W vertices and both zero roots. Each of the remaining 69 stations sees at most one of the six T vertices: within either path the center-leaf caps are opposite-signed and the leaves already have their center and own z; across paths the nine pairs are saturated on the signed shore. Likewise it sees at most one of the six R vertices. On each side the number of the 69 touching the six vertices is **40**: a center has 14-2-6=6 zero neighbors, neither root, and a leaf contributes 14-1-5-1=7 after removing its own z.

There are exactly 14 who touch both sets. Sum the common-neighbor counts over all 36 positive/negative core pairs: the two matched blocks and two four-edge blocks give 14 adjacent pairs and the sum is 72-14=58. The signed internal intermediates contribute 36: each of the four centers contributes 2·2, and the eight leaves contribute in total 8·2+4, since the four extra degree incidences are all at leaves. Other signed vertices cannot connect to their own shore's isolated paths. The roots contribute 2·4 walks. That leaves 58-36-8=14. Hence the number of stations touching neither six-set is
```
69-40-40+14=3.
```

Put d=1 if z1 and z2 are adjacent and 0 otherwise. Among the 69 there are 10-d neighbors of z1, none adjacent to T1 or R1: the unique common neighbor of z1 with each of its four adjacent leaves is its opposite matched leaf, and each nonadjacent center already has its two common leaf neighbors with z1. The three T2 points together have six two-step walks from z1. Exactly three go through the two R1 leaves (their four-edge crossed block has only one edge at the R1 center); no T1 leaf is adjacent to T2. Another 2d go through z2. Consequently these ordinary neighbors have in all just 3-2d contacts with T2 and, symmetrically, 3-2d with R2. At least
```
(10-d)-2(3-2d) = 4+3d
```
of them touch neither side. This exceeds three, a contradiction.

