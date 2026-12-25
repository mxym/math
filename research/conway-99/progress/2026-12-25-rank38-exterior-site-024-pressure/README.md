# Orthogonal families consume exterior sites; rank 38 forces repeated 024 residues without native boxes

Zhang, Yongxian

## Rank-independent obstruction

Let q be a true signed-unit 024 in a hypothetical SRG(99,14,1,2). Suppose true 018 splittings q/2±t can be oriented and grouped so that within each group of size m the Gram is 14I−2J, and different groups are actually orthogonal over the reals. **Four groups of size four cannot coexist with a fifth of size two or larger.** No rank or absent-shell assumption is used in this literal configuration obstruction.

Write Q=supp(q), |Q|=24. Each t has entries ±1/2 on Q, six nonzero units outside. Integer neutral fields through square norm 24 are signed unit, by the usual charge-one station shift on a double. For t,u from distinct groups, t±u are both integral neutral fields of norm 24, hence their sets of nonzero exterior stations must be disjoint. Inside a group t+u is an integral neutral of norm 20. Therefore any used exterior site can occur in at most two group members, and two occurrences must have opposite signs. Put W_i=sum of the centers in group i and m_i its size. Then W_i²=m_i(14−2m_i). Its exterior square sum counts exactly the exterior positions used once. If d_i positions are used twice, this count is 6m_i−2d_i. The number of different exterior stations used by that group is consequently

    m_i(10−m_i) − (1/2) sum_{p in Q} W_i(p)^2 .

Summing this over groups is legitimate because their exterior sets are disjoint. There are only 75 exterior stations.

There is also a hard one-station upper bound. As in [the station projector](https://github.com/mxym/math/commit/d5a81be69621d8b5fa268dc6d63ddb91d7893add), subtract the orthogonal projector onto q and these n=sum m_i centers from P=(3I−A+J/9)/7. The result is PSD. The inverse of 14I−2J is I/14+J/[14(7−m)]. Since 504P_pp=224 and 504/24=21, for every p in Q,

    36 sum_i W_i(p)^2/(7−m_i) ≤ 203−9n.

For m=1 the squared sum on Q is 1/4; for 2 and 4 it is 0 or 1 (the group sum is a true 020 or 024); for 3 it is 1/4 or 9/4. Thus summing the single-site maxima over the 24 stations bounds the very same quantity required in the exterior inequality:

| sizes | lower bound on sum W_i(p)^2 from the exterior | upper bound from the 24 sites |
|---|---:|---:|
| 4,4,4,4,2 | 74 | 72 |
| 4,4,4,4,3 | 84 | 54 |
| 4,4,4,4,4 | 90 | 24 |

The argument for four plus two applies to larger fifth groups by selecting two centers; the other rows independently show their own margins. The proof gives no contradiction for four groups and just one more center.

## A five-line rather than nine-line intercept in the mixed-box price

Now assume **rank 38 with raw 016 and raw 026 absent**. Fix a true 024, orient its centered projective directions in the original finite unit five-sphere. For distinct directions the only real products are 0,±2: endpoint angle nine is [fully excluded](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d), and the absences rule out the other exceptional angles. Call a nonorthogonal pair tangent. By the [four-perpendicular theorem](https://github.com/mxym/math/commit/207fc10434e161700caa9be32b7b8012d887966b), each distinct direction has at most four perpendicular neighbors. Also, for any two perpendicular normalized unit vectors the common perpendicular in the standard five-space is the standard three-space. There, all compatible different unit rays are orthogonal: a tangent companion x+z would require a nonzero null z in the anisotropic two-space x-perp (−1 is nonsquare). Thus for a tangent pair, **any two other directions perpendicular to both are tangent to one another**.

First retain one occurrence of each distinct direction. On its tangent graph with N vertices and Z edges, delete vertices of degree ≥4, which cannot decrease N−Z/4. In the remaining graph the tangent degree is ≤3, and the other degree is ≤4, so N≤8. For N≤5 the bound N−Z/4≤5 is immediate. For N=8 the minimum tangent degree is three, giving Z≥12. For N=7 the minimum is two; if Z≤7 the graph must be a 7-cycle or a disjoint triangle and 4-cycle. For N=6 minimum degree is one; Z≤3 forces a perfect matching. Each of these last three graphs has a tangent edge and two other vertices pairwise perpendicular to one another and to both endpoints; see the four-vertex check. None is permitted. This gives N−Z/4≤5 in every case.

Restoring within-direction duplicates costs at most one native box per extra occurrence, since m−1≤binom(m,2); retained tangencies are a subset of the actual nonnative pairs. Summed over true axes,

    E6 ≤ 5 L024 + T0 + T1/4 .

L024 counts unoriented true axes; T0 and T1 are the actual native and nonnative mixed (020,024,028) boxes. This replaces precisely the old 9L024 intercept in the [quarter-price proof](../2026-12-24-box-quarter-real-lift.md), without treating two uses of the same box as independent. The positive coefficient on its E6 substitution is lambda=(182255500/2160231)·16·99/(17200·140)=39963/720077, as in [the original price derivation](../2026-12-24-rank38-024-nonnative-half-price/README.md). Thus with B the actual 337 stock, u=2239139/2160231, v=289429/8640924, w=11867800/213862869, b=843941271446/71287623,

    B+uT0+vT1−wE8 ≥ b+4 lambda L024 .

## Two global consequences; repeated residues are not repeated graph axes

The physical histogram of the [four-perpendicular theorem](https://github.com/mxym/math/commit/207fc10434e161700caa9be32b7b8012d887966b) left only five distinct directions when four full fibers are present, all other fibers perpendicular to the four full ones. The new rank-independent obstruction eliminates every such histogram whose fifth multiplicity is ≥2. The included arithmetic checker retains all original relaxed histograms except the proved impossibilities; its largest possible price per axis is now 24u. When B=0 the earlier [E8≥1772](https://github.com/mxym/math/commit/60325f9ac690710338b2c7cb2ed43960e610add3) and the new inequality force **L024≥485**.

If in addition T0=0, every physical 024 split is distinct in residue on its own axis. The [distinct-direction and degree census](../2026-12-24-rank38-022024-projectors-and-twelve/README.md) gives at most 12 directions and at most 8 tangent neighbors each, hence T1≤48 L024. The independent [020-anchor tangent bound](../2026-12-24-rank38-tangent-neighbor-price/README.md) gives T1≤24 E8 on this same subface. Substitution yields

    (v−w/24−4 lambda/48) T1 ≥ b ,
    T1 ≥ 445760,    L024 ≥ 9287.

The original rank-38 finite six-space has square determinant and is equivalent to six unit square coordinates. For the nonzero norm 24 mod 7 it has exactly 16856 normalized vectors or **8428 projective rays**. Consequently the 9287 true unoriented 024 axes require **at least 859 surplus occurrences** on repeated projective directions. More precisely the same pigeonhole applies to the splittable axes: in deriving the T1 lower bound one may first use T1≤48L024; then T1≥445760 and each *splittable* physical axis hosts at most 48, so at least 9287 splittable axes are required. This does **not** say the axes themselves coincide, that a repeated direction yields a native mixed box, or that the whole subface is excluded.

Reproduce with standard Python: `python -I verify.py`. No optimizer is required.

