# Last six, rank 38: upper 105,049 for the actual 337 count

Zhang, Yongxian

On the exact six-type face \(\{016,020,125,127,226,337\}\) at rank 38, retain the physical stocks and notation of the preceding 105,188 bracket. These three certificates give the following upper bounds on the actual whole-graph true 337 count \(G_{337}\), once for each surviving native Hoffman count.

| \(H=C_{222}\) | Exact rational upper bound | Integer upper bound |
|---:|---:|---:|
| 0 | 917718696271088592663261574260543 / 8736018592091700462368791273 | 105,049 |
| 1 | 2467821777644304711817387922736 / 23927711994314430919049869 | 103,136 |
| 2 | 6957927563910650807185709204067972 / 68968201436002253393544574589 | 100,886 |

These are three separate \(H\)-conditioned bounds. The [143-coordinate certificate for excluding \(H=3\)](https://github.com/mxym/math/commit/691bf034f92498be7c03fdb169db28741d3137c5) makes these three cases exhaustive; these three certificates do not assume or reproduce that proof. No negative-triangle hypothesis on 337 is used.

## A stronger isolated-pivot budget

Use \(Y=C_{137}-14I-129T+27E-154H-D\) for the 137 stock outside the previous four disjoint reservations and \(S_g\) for the genuine native236 population. For a genuine native236 \(g\), write \(i(g)\) for its isolated positives and \(k(g)\) for its isolated positive edges with negative cap. All the \(i(g)\) singleton-negative-double images at the isolated positives inject into \(Y\), as before.

A true236 cannot have positive graph \(P_3+K_2\): reflecting at the \(P_3\) gives a true native123 \(b\), where the two leaves become positive and the other edge becomes negative. The other edge misses both leaves. But each of its negative endpoints in \(b\) has at least three positive neighbors, with at most one in common, leaving at most one of the six positives untouched by that edge. This is a contradiction. Thus a true236 with three positive edges must have \(3K_2\) and one isolate, using the already proved positive component shapes.

The default inequality \(i(g)+k(g)\ge4\) can fail only when (a) a three-edge matching has some zero-capped edge, costing one per such edge, or (b) a two-edge matching has both edges zero-capped, costing one for the two flags. For a marked isolated edge with zero cap, the established inverse at its triangle gives a true123 \(b\). The two marked endpoints are private zero neighbors of the positive pivot \(z\) in \(b\), and the other positives of \(g\) are a subset of the negative \(b\)-shore missing that triangle.

In case (a) both other \(g\)-edges survive as disjoint negative edges of \(b\). Thus \(b\) has one positive edge and two negative edges, both disjoint. The pivot \(z\) has to miss the preserved endpoints. Even one of these negative edges has at least five positive sites in its union of neighborhoods, so there is at most one possible \(z\). At such a pivot the link contains no negative-negative pair (it misses both negative edges), so it has at most one zero-zero pair. Hence case (a) costs at most \(E\) flags in total. In case (b), if \(b\) has no positive edge, its one negative edge must be preserved. Again there is at most one possible pivot missing it, and at most one zero-zero pair there. The \(T-E\) such fields give at most \(T-E\) flags across the two cases. Each remaining true123 has at most six zero-zero link slots in total, as in the 105,188 bracket. If \(z_3,z_2\) are the counted flags of (a),(b), then \(z_3\le E\) and \(z_3+z_2\le T+5E\). The total debit in the default inequality is at most \(z_3+z_2/2\le T/2+3E\).

By the actual negative-cap budget of the preceding bracket, \(\sum_g k(g)\le K-2P-F\). Summing the default inequality with the stated debit and using the isolated-site inclusion in \(Y\) gives the new matching-isolate row
\[
2Y\ \ge\ 8S_g-2K+4P+2F-T-6E.
\]

## Combine the edge bill with the rare 137 pools

The [fixed-Hoffman intersection brackets](https://github.com/mxym/math/commit/736eab6) give two refinements of the positive-edge bill which do not require any Hoffman hypothesis in their physical derivations:

* The positive-double 137s outside the \(14I\) true-028-pivot pool have a uniform seven-edge budget reduced by \(159T-29E\), distinguishing one and two positive doubles.
* The reserved singleton-double 137s from genuine236 isolates and the auxiliary unit137s from the private zero-zero neighbor pairs of one-isolate genuine236s allow an additional edge deficit \(8S_g-6Y\). In this argument the distinct auxiliary outputs are unit137s with a marked isolated positive edge. They are also disjoint from the \(V\) private-negative-cap/single-negative-double outputs of the preceding bracket: these latter are nonunit, and are disjoint from the isolated-site outputs because their inverse 236 is nonunit. Thus the same argument can replace \(Y\) by \(Y-V\), with the established linear lower bound \(V\ge6J_0+2D-2M-2X+F\). No positivity of any linear deficit is needed.

For clarity, the remaining \(14I\) group's edge budget can be counted exactly as \(4R_u+R_{\rm good}\), where \(R_u\) is the true native028 positive edge count and \(R_{\rm good}\) is the isolated positive edge count having negative cap. An edge survives on four negative pivots, except for an isolated edge with negative cap, which survives on five. This is the previous exact survival argument. In the upper bound substitute \(R_{\rm good}\le K-2P-F\), and any of \(R_u\le U,5I,R\). These independent substitutions and the two refinements just cited give the rows named new_rare or new_rareV. The 14I refinement does not touch either of the separate rare-137 pools.

## Exact replay

Use the six public inputs pinned by the preceding bracket and its same 143-coordinate normalization. The Hcaps.json.gz member is 19,420 bytes, SHA-256 4f4cc5dc1edfa7752f5f21cdace347859f7899ccc3a04c24e4ac0933e0532d66. Verify with Python 3 and the standard library:

    python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source

Each dual checks exactly on all 143 coordinates, with 48 positive multipliers and 90 signed zero rows plus its constant. The precise Hoffman-count equality is one of its signed rows.
