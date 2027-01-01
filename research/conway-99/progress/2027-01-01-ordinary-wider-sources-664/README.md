# Near-saturated sources at a unique empty vertex: joint price 1,976,524

Zhang, Yongxian

In a hypothetical station-rank-38 SRG(99,14,1,2), write N,T for the **unoriented** genuine 018 and 026 counts, F for the number of Fano axes, h for their absolute-four pairs, and M₃,A₄ for the Fano/ordinary-016 absolute-three and Fano/018 absolute-four pairs. On every palette,

    2399T + 30223N ≥ 1976524 + 292 (binom(F,2) − h + M₃ + A₄) − 18600F.

In particular **F≤25 implies T+13N≥664**, and **F≤24 implies T+13N≥668**. Without a restriction on F this argument keeps T+13N≥661 but at that level it removes (N,T)=(2,635). In the absence of 026, equality N=61 now requires M₃+A₄≤26. We do not here exclude F=26 or an entire rank-38 entrance.

## More sources of unmarked arrows

We use the notation, edge costs, physical triangle constraints and boundary discounts of the [661 proof](../2027-01-01-ordinary-star-restrictions-661/), including the [one-empty and single-vertex cases](../2027-01-01-ordinary-missed-arrow-660/). The only rates recomputed here have one vertex r lying on no ordinary 016. Call such a vertex empty and call a vertex on exactly one ordinary line a single.

For a nonempty vertex x let b record adjacency to r. Write m for through lines, k for active tips, j for active mate pairs, s for full pairs, z for exterior height-two lines, d=14−k−b, and π for the half-square count with x in the middle and r missing. On unused edges write O for the lower bound on total outgoing transfers, I for the upper bound on the total incoming from nonempty neighbors, and cap,L for the respective individual caps. A **source** is now a vertex satisfying

    b=1, k=12, j=5, m=22, s≥36, z≤3.

There are exactly two unused neighbors: r and a nonempty y. They are not mates and hence are nonadjacent, since x's link is a matching. The s+44 occupied positive labels leave at most four uncovered nonmate pairs at x, including the pair of the two unused tips. Each unused tip has eleven active nonmates. At most three of these eleven labels can be absent, and all occupied ones are transfers to that unused tip. Therefore x sends at least **eight** units to y, while y sends back at most **three** by the individual z cap at x.

At a nonempty y let n count these sources pointing to y. If n>0 then

    b=π=0,   1≤n≤min(2,d),   L≥8,   I≥8n,   O≤(d−n)cap+3n.

Indeed the sources belong to the two common neighbors of r,y. A half-square at y with r missing needs both common neighbors on the ordinary line through y, impossible since xy is unused. The other constraints sum actual transfers. A marked site (k=13, m≥22, m+O≥34, or k=12, m=23) sends at least eleven on each unused edge by the [one-sided rule](../2027-01-01-ordinary-one-sided-arrows-649/), so y is not marked. No source x is marked either. In that rule only, the receiver allowance a=min(d,floor(I/11)) if L≥11, zero otherwise, may thus be replaced by min(a,d−n). The other rules keep their original allowances. In particular, we do not assume each of the n edges receives eleven transfers.

## Integer prices

At each nonempty vertex add α([source]−b−n) in the local units scaled by 10,000, allowing n=0 as well as the above possibilities. Summing gives exactly −14α: every source is counted at its recipient. At n>0 the one-sided allowance change adds θ max(0,a−d+n), where θ is the one-sided price. The separate edge-price minimization is allowed to ignore the designation of these n edges; enlarging its domain is safe.

Compared with the 661 calculation we use [P≥130 at (k,m,s)=(13,23,37)](../2027-01-01-ordinary-thirteen-37-130/), and the full [P≥106 at (13,22,39) with mate sum at least nineteen](../2027-01-01-ordinary-mate-nineteen-at-39/), not 104. P is the collision count on full pairs. In the latter case one may instead forego the mate discount. As before, any boundary and mate lower bounds on P are combined by maximum. Rate 4 permits singles, with the same boundary lower count A and test budget B as in the one-empty proof; its case of eight singles on a line is handled separately by inheritance.

| rate | singles | A | B | α | local minimum q | lower bound on K |
|---|---|---:|---:|---:|---:|---:|
| 3 | none | 0 | 0 | 16000000 | −160160000 | 1976686 |
| 4 | some, at most seven on any line | 4 | 21 | 1800000 | −152241670 | 1976617 |

Here K=2354099+Σ(19012k+292P−13133m)/4, the sum over nonempty sites. With t,p,λ,χ the even, adjacent-to-empty, boundary and single-test prices of the cited proof, the last column is

    2354099 + ceil((98q + 8t + 14(p+α) + Aλ − Bχ)/40000).

The remaining cases use the [661 lower bounds](../2027-01-01-ordinary-star-restrictions-661/): with no empty vertex and 0,1,2,≥3 singles these are 1976723, 1976524, 1976786, 1995272. With one empty and eight singles on one line use 1981261. With 2,3,4,≥5 empty vertices use 1978432, 1982154, 1989412, 1976894. Thus K≥1976524.

## Rounding

For F≤24 use [h≤floor(3F/2)](../2027-01-01-fano-strong-degree-three/). The numerator is at least 1600204 before adding the nonnegative mixed terms. For F=25 use [h≤28](../2027-01-01-f25-strong-pairs-28/), giving 1590948, strictly above 663·2399 by 411. At the maximum [F=26, h≤13](../2027-01-01-fano-four-at-a-point-26-total/), equality T+13N=661 requires

    964N + 292(13−h+M₃+A₄) ≤ 1711,

hence N≤1. For T=0 use [F≤8, h=0](../2026-12-31-fano-two-clique-cap-eight/); only F=8 could reach N=61, with at most 26 mixed payments.

Run `python3 -IBu verify.py` with Python 3.10+ and GNU C++17 and the [tip generator](../2027-01-01-ordinary-two-way-price-546/) as a sibling (or pass `--tips PATH`). All prices are integer. A second calculation looping over incoming totals in descending order and evaluating the boundary choices explicitly reproduced both local minima.

