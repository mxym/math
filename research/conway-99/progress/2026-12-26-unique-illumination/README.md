# At most one illuminated native field once D ≥ 375

Zhang, Yongxian

On either rank-38 fourth no-125 support, if D≥375 there is at most **one** illuminated native 123 field (nonorthogonal to some ordinary 016), with exactly one illuminated site. In particular on the complete N=4 layer at least three of the four native fields are orthogonal to every 016. The [whole-face affine row](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058) gives D≥ceil(168759716/446184)=379 here. This does not assert that the three fields' positive shores are independent or exclude N=4.

Use s_x=70−d_x and ell_xy=20−r_xy for site and edge deficits of the 016 four-block packing. Write S=sum s=6930−16D. A star has 4s_x missing transversal triples, exactly 3ell_xy through its tip y, and ell_xy≤s_x. A true 016 is unique per realized transversal triple. From the [illumination degree theorem](https://github.com/mxym/math/commit/27b9ecc9127b093e8b10e6c2860baf81aa4dd832), a lit field either has one positive site p of d_p=2, or two adjacent positives of d_p=d_q=r_pq=4. We exclude the second alternative and prove uniqueness of the first.

**Adjacent low sites.** In fact at any actual edge pq the 750-certificate implies the more general bound
```
 S ≥ 16s − (7/2)a − b − 30,
 s=(s_p+s_q)/2, a=ell_pq, b=(ell_pc+ell_qc)/2,
```
where c is the unique triangle cap. To verify the coefficient calculation with no locking assumption, retain the same 14 averaged coordinates and nine nonnegative rows of [the whole triangle deficit proof](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058). Only the right hand sides of the first two equalities and the two bounds on t,s change: the spoke sums now give 12w=4s−a−b, 12z=4t−2b. Thus 4w−s=(s−a−b)/3, 3z−t=−b/2. At c the two triangle tips are paired, implying t≥3b/2 by the old paired-tip inequality (average the two possible orders); use s≥s as a tautological bound. Other rows, matching structure and the far four-tip bound never required locking or d_p=d_q. With original signed and nonnegative multipliers the resulting constant is
```
 (21/2)(s−a−b)/3 − b/2 + 2(3b/2) + (25/2)s − (15/2)4
 = 16s − (7/2)a − b − 30.
```
Both a,b≤20. For two d=2 endpoints this gives S≥968. For the locked edge of a two-site illumination take s=66, a=16 and b=20 (the cap cannot occur in any true through the locked edge); this gives S≥950.

**Two nonadjacent d=2 sites cost at least 944.** Let p,q be the stations, c,d their two distinct common neighbors. The set H=N[p]∪N[q] consists of p,q,c,d and 24 private wings, 12 per endpoint. Denote by g_x the deficit of the edge joining a private wing x to its center p or q. Then G=sum_wings g_x≥2·4·68−4·20=464 and sum_wings s_x≥G. In H each such x has its center, its partner x' in that center's 14-tip link, and *at most two* other neighbors, in the opposite private wing set. Indeed x does not see the opposite center, hence sees exactly two of its neighbors; any common corner c,d it sees must be its own link partner. Write the at most two other tips as B. In the link of x exactly 3g_x missing triples use its center; they do not use x' and contribute at most 20 total incidences to B (any two specified tips lie in at most ten transversal triples, zero if partners). Among the remaining 4s_x−3g_x missing triples at most one uses all of {x'}∪B, so their total incidence with H is at most 2(4s_x−3g_x)+1. Counting three incidences per unit of edge deficit,
```
 3 sum_{v∼x, v∈H} ell_xv ≤ 3g_x+20+2(4s_x−3g_x)+1.
 3 sum_{v∼x, v∉H} ell_xv ≥ 4s_x+3g_x−21.
```
Each of the 71 outside vertices has at most four wing neighbors: it sees exactly two neighbors of p and two of q. Among its missing triples at most four can be contained wholly in those four tips, so the corresponding wing deficit is at most (8s_v+4)/3. Counting the single set of wing-to-outside edges from both ends gives
```
 8 sum_outside s_v ≥ 4 sum_wings s_x + 3G − 21·24 − 4·71
                       ≥ 7·464 −504−284 = 2460.
```
Each of c,d has s≥18, since each has an incident edge to p whose support count is ≤d_p=2. Hence S≥136+36+464+2460/8=943.5, integer ceiling 944.

**Conclusion.** If D≥375 then S≤930: no two-site illumination (950), no two distinct d=2 vertices (944 or 968). At a one-site illumination the preceding illumination theorem proves P_W Y=delta_p/2 and P_W d_p=−delta_p/2 for delta_p=Y−d_p, with W the real span of all 016s. Hence delta_p=−2P_Wd_p and the whole Y is uniquely determined by p; a second different Y cannot share that one site. No assumption on an extension being the original lattice, or on which actual Y could be exceptional, is needed beyond those in the cited illumination theorem.


Independent mathematical review checked the prior projection identity, arbitrary-edge averaging, private-wing count and all three exact thresholds. The conclusion is limited to the stated no-125 supports.
