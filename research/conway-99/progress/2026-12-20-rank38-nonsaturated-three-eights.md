# A rectangular rank test on non-saturated, three-eight-cycle triangle shells

Zhang, Yongxian.

In this note rank means Seidel-equivalent Gram rank over the field of seven elements. The hypothesis is rank 38 for a hypothetical SRG(99,14,1,2). This is a necessary test on specified local inputs; it neither proves that such an input occurs nor eliminates rank 38. The catalogue here does not overlap the class of triangle roots with twelve transversal triangles.

## A measured exclusion

Fix an ordered root triangle and name its three wings P,Q,R. Each has 12 sites, its own internal mate matching, and one transverse matching to each other wing. Index P to Q and P to R by identity; write R_i to Q_pi(i). On the P/Q indices suppose the two internal mate matchings have three alternating cycles of length four (the corresponding P/Q site graph has three disjoint cycles of length eight). On each of the consecutive blocks of four indices take P-mates (01)(23), Q-mates (03)(12). The final R-mate matching h is unconstrained except by the tests below. The number of transversal triangles is the number of fixed indices of pi.

The following are **marked counts**, not unrooted graph counts. The labelled model fixes the displayed P and Q matchings; the orbit count then divides by all relabellings fixing the **ordered root** (not by re-rooting or permuting its three colours).
   
| number d of independently invisible old directions | pi labelled / orbits | labelled shells after the physical and three-edge test | ruled out there | rooted orbits after those tests | rooted orbits ruled out |
|---|---:|---:|---:|---:|---:|
| 3 | 32 / 2 | 141,040 | 128,424 | 490 | 401 |
| 2 | 3,680 / 47 | 22,457,184 | 9,278,784 | 62,393 | 24,800 |

Every rank rejection in the second row has connected cubic wing W, old Gram rank 34 and nonsquare regular determinant. Before rejection 59,143 rooted orbits in that row have connected W. In the first row 412 of the 490 have connected W, 386 of those are ruled out (26 connected orbits remain, as well as 63 disconnected ones). These comparisons are against the stated preliminary tests, not against an exhaustive union of every unrelated necessary condition in the literature.

A sample in the second row has, in zero-based index order,
```
pi = [0,3,2,4,8,11,10,9,1,7,6,5]
 h = [2,4,0,5,1,3,8,9,6,7,11,10]
```
Its connected wing passes both preliminary tests. It has two independent invisible directions in the old 39, rank 34 and nonsquare regular determinant, so cannot extend in rank 38. No full graph automorphism, Fano diagram, or assumption on a global symmetry is used.

## Why the test is necessary

Write G=3I−A+4J modulo seven, and view its columns as marked vectors in its nondegenerate rank-38 space; its regular determinant is square, as in the rank-38 determinant-class test. For the 39 root-and-wing marks C let r be the rank of the principal Gram. Work on the 24 marks P,Q only. On each block the following complete family of root-neutral solutions is zero on the rest:
```
P : (u,v,−u,−v)
Q : (3u−v,−u+3v,−3u+v,u−3v).
```
Indeed the old P equations force Q=(3I−Pmate)P. On substitution in the Q equations the remaining conditions are exactly P_2=−P_0 and P_3=−P_1. The root equations hold by zero shore sums. On R_i the remaining row evaluates the negative of P_i+Q_pi(i). This is a 12-by-6 matrix D_pi; write k for its rank and d=6−k. Its kernel furnishes d old-invisible vectors supported on P,Q. The [two-wing independence theorem](2026-12-20-rank38-two-wings-independent.md) says their images in the full marked space are still independent. They lie in the radical of span(C), hence in a totally isotropic subspace orthogonal to any regular r-dimensional part of that span. Such a subspace requires at least 2d dimensions after removing the regular part. Thus
```
r+2d ≤ 38.
```
At equality the complement must be d hyperbolic planes, whose determinant is (−1)^d times a square. Therefore the old regular determinant must be **square for even d, nonsquare for odd d**. In particular a 34-dimensional regular old space of nonsquare determinant has a four-dimensional nonsplit complement, and cannot hide two independent isotropic vectors there.

## Finite coverage and reproducibility

The permutation generator appends one distinct Q index to pi at a time, updating the exact six-column echelon basis of D_pi; it prunes only after rank exceeds four, which can never decrease. Ranks below three never occur; ranks three and four produce respectively 32 and 3,680 permutations. The group preserving the two marked P/Q matchings is the simultaneous group of order 384: any of six block permutations and, on each block, any of four colour-preserving permutations. It acts on pi by conjugation; the two rank classes have respectively two and 47 orbits. For each representative all 10,395 perfect R matchings are generated recursively. A rooted isomorphism of two fully specified charts must have that same simultaneous permutation on all three wings because the two transverse matchings were set to identity; for fixed pi the final stabilizer is therefore exactly its centralizer in this group. The rooted count retains the least matching index in each resulting orbit. No symmetry of the completed graph is posited.

The preliminary tests apply the ordinary old adjacency/common-neighbour allowances and exclude any connected component of the 36-site cubic wing which is not three-edge-connected ([rank-38 thin-cut condition](2026-12-20-rank38-original-fano/README.md)). The three-edge test chooses a spanning forest, uses the fundamental cycles as coordinates, and checks that no edge has zero coordinate column and no two edges have equal columns. These are exactly the cuts of size one or two; distinct components' cycle coordinates are disjoint. All ranks, regular determinants and orbit predicates are exact. For speed the regular 19-by-19 part of the first 27 rows is eliminated; k residual interacting rows contribute k hyperbolic planes and the last R-mate block is restricted to ker D. The checker cross-checks the batched signatures against direct full 39-by-39 elimination for every 1,131st R matching of each pi.

Run (Node.js, Python 3 and NumPy; no external data):
```sh
node 2026-12-20-rank38-nonsaturated-three-eights-permutations.js | OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-nonsaturated-three-eights-charts.py > report.txt
```
The 49 `REPORT` objects match the [per-orbit receipt](2026-12-20-rank38-nonsaturated-three-eights-receipt.json). For labelled counts sum `pi_orbit * per_pi`; for rooted counts sum `rooted_orbits` without that multiplier. As a partial replay, arguments `38 39` after the Python filename process just the displayed sample's permutation orbit. Whenever a branch survives, no existence claim is made.
