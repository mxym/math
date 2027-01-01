# Three ordinary-star restrictions force the joint bound 661

Zhang, Yongxian

Let N and T count genuine unoriented 018 and 026 lines at station rank 38 in a putative SRG(99,14,1,2). Write F for the Fano count, h for strong Fano pairs, M₃ for Fano/ordinary-016 pairs of absolute product three and A₄ for Fano/018 pairs of absolute product four. On every palette,

    2399 T + 30223 N ≥ 1975846 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

Thus **T+13N≥661**, or **at least 662 when F≤25**. At T=0, N≥61; at N=61 in that entrance F=8 and M₃+A₄≤28. None of these necessary counts is an existence statement or an exclusion of a whole entrance.

## What changes locally

Use the [missed-arrow proof](../2027-01-01-ordinary-missed-arrow-660/), its notation and all the [crossing charges](../2027-01-01-ordinary-pair-crossings-659/). We retain the two distinct triangle tests: the first two payments (coefficients θ and ν) can charge a mate pair when **each tip has load at least ten**, and the threshold-21 payment (coefficient η) when the **sum is at least nineteen**. Each such pair is used for at most two marks in any one test. On at most thirteen tips at most one qualifying pair exists. These remain separate inequalities; a pair need not be reserved for just one test.

* With [nine active tips](../2027-01-01-ordinary-nine-tips-cap-ten/) there are at most ten lines. None of the extra collision values from that theorem is needed.
* At thirteen tips, 22 lines, 39 full pairs, the sum-nineteen payment is allowed only together with [P≥106](../2027-01-01-ordinary-mate-nineteen-at-39/). The checker weakens this to P≥104. Neither ten-per-tip payment is allowed at 39 pairs, as before.
* At thirteen tips, 22 lines, 40 full pairs, the ten-per-tip payments are allowed only with [P≥104](../2027-01-01-ordinary-saturated-mates-104/). The sum-nineteen payment is still allowed also without this condition.

Here P counts pairs of ordinary lines occupying a common full pair at the site. In both special rows, the program minimizes over allowing the indicated deductions with the increased P, or waiving those deductions. A boundary lower bound on P is combined by **maximum** with the resulting bound, never added as a second increment. The other star conditions are unchanged; in particular we still use only P≥129 at 23 lines, thirteen tips and 37 full pairs.

## Four integer minima

Cases 0 and 1 have no empty vertices and respectively no singles, or exactly one or two. Case 3 has a unique empty vertex and no singles. As before an empty vertex lies on no ordinary line and a single on one. For rate 3 use the same source and receiving counts as in the missed-arrow proof, replacing 7800000 by **13600000** in both the source and receiving terms. That is, at a nonempty site with b empty neighbors, use

    13600000 · ([source]−b−n)

in addition to the corrected one-sided receiver allowance, where n is the number of sources pointing to the site. This sums to −14·13600000 since the sources and arrivals cancel exactly. No new transfer rule is assumed.

The weights.txt columns are the case number, γ, β, t, p, θ, λ, χ, ν, η, then the 78 entries of the antisymmetric edge price, with the same scaling as before. For e empty sites, q the verified pointwise minimum, A the minimum number of nonsingle boundary sites and B the single budget, we use

    K ≥ 2354099 + ceil(((99−e)q + (9−e)t + (16e−2e²)p
                         + Aλ − Bχ + [case 3]·14·13600000)/40000).

| case | e | singles | A | B | q | K bound |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | −152475495 | 1976723 |
| 1 | 0 | 1 | 4 | 1 | −154065456 | 1976524 |
| 1 | 0 | 2 | 6 | 2 | −154135000 | 1976786 |
| 3 | 1 | 0 | 0 | 0 | −160160000 | 1975846 |

The remaining cases retain the bounds in the missed-arrow proof: at least 1995272 for e=0 with at least three singles, at least 1975987 or 1981261 for e=1 with singles (according to whether any line carries eight), and at least 1978432, 1982154, 1989412, 1976894 for e=2,3,4,≥5 respectively. The minimum is 1975846.

## The endpoints

The [Fano correction](../2027-01-01-fano-four-at-a-point-26-total/) is at least −392496 and at least −388204 if F≤25. The margin for ruling out 660 is **ten** in the integer numerator:

    1975846−392496 = 1583350 = 660·2399 + 10.

At T+13N=661 we must have F=26 and

    964N + 292(13−h+M₃+A₄) ≤ 2389.

The possible mixed populations at this level are (N,T)=(1,648) or (2,635); in the latter case h=13 by the strong-pair gap, and M₃+A₄≤1. If T=0 the [eight-axis upper bound with h=0](../2026-12-31-fano-two-clique-cap-eight/) applies instead. At N=61, F≤7 is impossible; for F=8 the remaining allowance is 8381, giving the stated cap of 28.

Run `python3 -IBu verify.py` with Python 3.10+ and GNU C++17. The [two-way tip generator](../2027-01-01-ordinary-two-way-price-546/) must be a sibling or supplied by `--tips PATH`. The verifier regenerates and checks all four integer minima. A second implementation iterating the incoming totals in descending order and taking the lesser of the collision increment and the foregone mate deductions reproduced these minima exactly.

