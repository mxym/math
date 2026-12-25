# Two nonoverlapping inventories of actual long sums in all four rank-38 entries

Zhang, Yongxian

Use n for the number of genuine *unoriented* 018 lines, T for the number of genuine unoriented 026 lines (not the raw 026 coefficient), B for the true charge-three 337 count, and M=T+B. We count the union of the following two sets of **distinct unoriented physical outputs**, not all raw shell coefficients:

1. Selected neutral squares 36–56, realized as sums or differences of two distinct 018 lines.
2. Centered squares 70–90, realized as the longer sum of a short pair of distinct projective centers from the genuine 026/337 pool. Here “short” means projective half-distance at most 17. This need not be a same-positive-root pair. Centered, not printed, squares apply to charged outputs.

The intervals of squares are disjoint, so their populations may be added, even though the two sets are not separately maximized. New necessary bounds:

| Rank-38 entry | Distinct represented long axes, at least | Accounting |
|---|---:|---|
| 018 and 026 present | **331,971** | Combined two shelves; this lower bound actually holds on the entire rank. |
| 018 present, true 026 absent | **537,316** | Combined; raw nonunit 026 permitted. |
| 018 absent, true 026 present | **593,770** | All from 70–90; true 337 may be present or absent. |
| Both 018 and true 026 absent | **1,323,879** | All from 70–90; all projective source centers are true 337 here. |

If the third entry additionally has no 337, at least **994,091** different 70–90 axes are forced, using the published M≥69,080 for that smaller sector. The older 994,882 there counts **pairs**, whereas 331,628 was its immediate lower bound on distinct long sums. The present claim is about sums: it does not improve the former by comparing the two different units. In the fourth entry with no true 121 at least 2,163,642 actual 70–90 axes are forced; on the specified terminal seven-color face the total is at least 2,659,572, not an assertion about all other ways to have seven colors.

We do not have a conflicting **upper** bound on these represented outputs. None of the four entries, nor the whole rank or graph, is excluded. These counts are not the older rooted-slot excess R−B, nor the same-positive-pair short graph size N.

## Physical inverse and spectral price

The [norm-36 parity pseudoforest theorem](https://github.com/mxym/math/commit/a18550458bc26e2bace64ba478434d446dd93ee4) gives at least binom(n,2) distinct axes on the first shelf, including genuinely different representatives even for all the orthogonal 018 pairs. Write H for the second-shelf population. For the second shelf an actual short projective pair x,y of centered norm 26 has a unique choice of relative sign giving positive inner product |x·y|=26−r. The long sum h and its partner d=x−y have the same 99-coordinate parity (3h modulo 2), with h²=104−2r and d²=2r. Given h,d, the unordered pair is recovered by halving, up to simultaneous sign and interchange. Fixing h fixes r; the proved [whole-lattice short-parity theorem](../2026-12-24-all-short-parity-three/README.md) allows at most one short line d for 2r≤28, two for 2r=30 or 32 and three for 2r=34. Thus sum the physical pairs with weight 1 for r≤14, 1/2 for 15 or 16, and 1/3 for 17. This sum bounds H **from below**, without assuming there are three splits on every axis.

Price this actual weighted statistic directly by the [published five-dimensional wedge and six-space Gram system](../2026-12-24-026337-joint-five-dimensional-wedges/README.md). Its full domain consists of 25 absolute-product/native-relation cells. The previous five-dimensional price set a particular Fano/Fano wedge aside, as well as the r=9 correction. Here the unrestricted certificate pays **all** such wedges in their respective endpoint columns and retains r=9; no global absence is presumed. When n=0 only, the r=9 comparison and the Fano/Fano dot−4 wedge are impossible, leaving 24 cells. Specifically the former would yield a true 018 (a folded charged center of square 18 is impossible); the latter gives a true 018 at the fourth corner by the previously proved physical wedge transport. Other costs/relations are not removed.

For explicit verification the checker regenerates the finite positive kernels and degree-five obstruction, uses seven nonnegative weights on the already-proved physical wedge inequalities, and reconstructs the precise positive price s and diagonal d from every cell, giving H ≥ (s M²−d M)/2. The complete rational multipliers and resulting bounds are in spectral.json. The universal certificate does not forbid dot−4 and has positive wedge weights only on the second degree-moment and real projection rows. The near-no018 and two high-no018 certificates use all permitted physical star rows.

## Common rank-38 coordinate certificates, and integer combination

Let A=binom(n,2) (the count of all unordered 018 pairs). In the actual 221-coordinate atlas A=sum(a_j) over all its pair angles, including j=0. The two full-palette certificates price A+20M and A+21M; their rational lower bounds are stored in prices.b64. For the no-true-026 case two different 221 prices use A+21M and A+24M, with T=0 and b_3=0 by the [genuine 026 angle-three theorem and uniqueness](../2026-12-25-rank38-unrestricted-small-marker-alternative/README.md). Raw 026 is not set to zero. The two families of prices do not impose 018 absence. Where used, the tangent 2A≥(2k−1)n−k² is just (n−k)²≥0. All original rows have the same palette scope as the preceding reference. The single no018 price, retaining arbitrary true T and B, proves

    M ≥ 2509468874 / 42139, hence M ≥ 59553.

No fourth-entry 020 floor is used. To handle the **whole fourth entry** use instead [B≥75649](https://github.com/mxym/math/commit/65a7e60992e8da1d7d4c689b0b386575aa04c637). The optional no-121 specialization uses B≥89493 in that same proof; the seven-color specialization [B≥96443](https://github.com/mxym/math/commit/81d67953f1e7d8b261581640c1217725acfe1b29). The third-entry no-337 lower M≥69080 is [independently documented](../2026-12-21-rank38-no018-no337-force026/README.md).

For each integer M, round the applicable upper-slope affine lower bounds on A up to the next actual triangular number, since A is the number of pairs. Independently round the physical H lower bound upward. The standard-library checker minimizes their sum for M=0..90,000 and proves the quadratic alone is already above one million and increasing beyond that point. For the entire rank the minimum of this lower envelope occurs at M=49,286, giving 331,971; for T=0 it occurs at M=50,547, giving 537,316. These are minima of the certificate envelope, **not asserted graph realizations** or separate lower bounds on M. With n=0 the entire first shelf vanishes; the indicated no018 quadratics are increasing over the claimed M intervals.

## A stronger all-rank rooted-triple budget, independently of the spectral certificate

The [physical prism and root-bin count](../2026-12-21-prism-016-and-seven-type-cut/README.md) writes its obligation as 52G016+12H₂+84G014, where H₂ counts oriented two-cube shadows of the 016 family. G014,G016,G020 are oriented populations here. The baseline is 74844+6P, with P the number of graph triangles paired in actual induced triangular prisms, counting each induced prism **once** (P≤839). The prior room for 016/Fano crossings can be removed at all ranks: such a literal rooted coincidence would require dot 6 by the [physical overlap computation](../2026-12-21-mixed-fano016-injects-018/README.md), now [excluded without any absence](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7). The remaining charged pairs are actual unordered *oriented* 016 pairs at dot 6 in the [unrestricted rooted charging argument](../2026-12-21-rank38-unconditional-016-collision/README.md). A given oriented pair pays only once: its three common negatives fix its root (two different roots cannot have three common neighbors). If b₆ counts unordered **unoriented** 016-line pairs at absolute product 6, at most its two simultaneous sign choices pay. By the [all-rank 016 Sidon theorem](../2026-12-24-all-016-sidon/README.md) b₆≤G020/2. Thus, with the physical book unchanged,

    52 G016 + 12H₂ + 84 G014 ≤ 74844 + 6P + 2b₆ ≤ 79878 + G020.

This does not require 018 absence or an assumption about a raw 026. This actual-root cut was allowed when exploring the 221 rows but is **not needed with positive weight** in the reported two-pool endpoints. Its improvement over 9G020 is a geometric result in its own right, not an attribution of the numerical gain to an inactive row.

## Cold replay

    python -I verify.py ATLAS_DIRECTORY /path/to/base.py /path/to/2026-12-24-026337-joint-five-dimensional-wedges/verify.py

The atlas data and base.py are the same hash-pinned inputs as in the preceding unrestricted-small-marker alternative. The last file is pinned to Git blob fe38b24a572aa689ba346d0677a35ec56dddd081. The five 221 identities, positive multipliers, four spectral prices, inverse capacity weights, and integer envelopes are recomputed without SciPy or an optimizer.
