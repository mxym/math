# Rank 38: absence of genuine 018 and 026 forces at least twelve genuine 016

Zhang, Yongxian

For any hypothetical Conway graph of Seidel rank 38 over F7, one of 016, 018 or 026 must occur. More precisely, **if both 018 and 026 are absent graph-wide then N016>=12**, where N016 counts both orientations of physical signed-unit neutral fields. This is a whole-support implication: no restriction on the remaining selected families, an individual extension, automorphisms, Hoffman counts, or negative triangles is made. It excludes the entire rank-38 no016/no018/no026 branch, including the earlier provisional nine-family-only palette. It does not exclude rank 38 as a whole.

The exact 138-coordinate lower bound is

    N016 >= 130525586536179936416165893782 / 11456053593398053830277946047 > 11.39.

Central symmetry gives even N016, hence N016>=12. The chart objective is 344 times U016 (equivalently G016), not the number in a single extension. Combined with the earlier [unrestricted force-127 result](../2026-12-21-rank38-force127-and-six-supports/README.md) and [strict positive G337 bound](../2026-12-21-rank38-337-collision9/README.md), every rank-38 graph on the double-absence branch thus has all three physical types 016, 127 and 337.

## Two Fano inputs, both proven for this entire branch

Let n=N014/2 count unoriented Fano lines. Distinct lines have absolute product k=0,1,2,4. For k=1 the support intersection is exactly one; choosing signs to agree gives a *unit* neutral norm-26 difference. Thus graph-wide absence of unit 026 really excludes k=1; no assumption that every raw026 is a unit is needed. The all-rank Fano-to-026 inequality [proved via angle-one Fano pairs](../2026-12-21-fano-angle-one-026-price/README.md) gives N014<=276 in this case (n<=138). Its pure graph transfer and the seven rational kernel coefficient tests are independent of any individual marked extension.

Let c4 count unordered Fano line pairs along absolute dot 4. The [physical palette transfers](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md) give c4<=3N230, using the actual charge-two, norm-30 population, which is unit. In the graph with these n lines as vertices and the c4 pairs as edges, an independent set can have only absolute products 0 or 2 since k=1 was excluded. Hence its size is at most 16 *unoriented* lines by the [rank-38 one-angle theorem](../2026-12-21-rank38-single-angle-fano32/README.md); 32 is the corresponding oriented maximum. For any graph of independence number at most 16, ordering the vertices at random and retaining local minima gives 16>=sum 1/(1+deg v). For each integer k>=1 the right hand side is at least (2kn−2c4)/(k(k+1)), since (d−k)(d−k+1)>=0 for integer d. Therefore 6N230>=k N014−16k(k+1). Only k=8 is used by this witness:

    6N230 - 8N014 + 1152 >= 0.

Both charge-two and true 016 unit coordinates here are normalized by 344 in the rank-38 global chart. The witness uses these two Fano rows, the previously established [rank-free ceiling N121≤2772](../2026-12-21-all-rank-two-direction-cap/README.md), and G222>=G014 from the [Fano-coclique endpoint matching](../../marked-coset-shells/README.md). Its remaining nonnegative rows are unconditional original-site atoms or the published GLOBAL and no018/no026 fullcone physical inequalities. Of the 60 signed equalities, only published equalities on this exact branch are used. There is no equality setting 016 (or any family other than 018 and 026) to zero.

## Replay

Use Python 3.10+:

    python verify.py reduced-public-rank38-atlas.json.gz unrestricted-colored-cover/replay.tar.gz six-type-convex/replay.tar.gz

The original source archive names are 2026-12-21-rank38-unrestricted-colored-cover and 2026-12-21-rank38-six-type-convex. The verifier checks the public source hashes (it also accepts their unmodified certificates.json.gz), then the sign and exact 138-coordinate affine identity for all 86 nonnegative and 60 equality coefficients. The witness was generated afresh and includes no third-party proof bundle or optimizer dependency.
