# Rank 40: the three-population lower bound is 710, or 6,967 without 018

Zhang, Yongxian

At station rank 40 let D count **unoriented** genuine ordinary 016 axes. Let N,T be genuine 018,026 populations counted **with both signs**, and B the genuine positive-charge 337 population (not a number of antipodal pairs). On the original 139-coordinate rank-40 chart the following inequalities hold:
~~~
                      83(N+T+B) +   142 D ≥    72,260;
            N=0:       11(T+B) +   168 D ≥    92,421;
          N=B=0:           569 T + 16,580 D ≥ 12,734,450.
~~~
By [D≤94](../2027-01-02-rank40-complement-ninety-four/), the conclusions are N+T+B≥710, T+B≥6,967 when N=0, and T≥19,642 when N=B=0 (T is even). In particular B≥6,967 without both neutral stocks. These replace 477, 4,985 and 11,530 in the corresponding cases of the [original three-station census](../2026-12-21-rank40-42-original-three-station/). None of these three lower bounds uses a new Fano cap. The inequality for missing 018 does not set 026 to zero.

Two upper bounds on B, from the same chart, are B≤38,185 on every palette, and B≤27,587 when N=T=0 (formerly 48,331 and 30,517). The first uses [F≤26](../2027-01-02-rank40-fano-26-star-cover/); the second only needs the older [F≤11 without 026](../2026-12-21-rank40-no026-Fano22/). The multiplicities of the Fano-slack and ordinary-slack rows in both certificates are strictly positive, so either cap may be improved or specialized separately without recomputing a dual.

For N=B=0, the signed 026 positive shores induce matchings of size at most four, by the original census. Each field then has at least five isolated positive sites, giving at least 98,210 isolated-positive flags. Deleting the distinguished positive neighbor and its cap where present as in that census, at least 13·19,642−99,099=156,247 incidences are excesses above the first per reduced seed. This is not a bound on pairs with identical full stars. The five inequalities are necessary conditions, not a rank exclusion.

**Exact checking.** In the cited rank-40/42 source run its restore.py, then run `python3 -IB verify.py` here, passing the source directory if not under the expected sibling name. The two input gzip files are hash-pinned. For each of the five price lists we check the sign of every inequality multiplier, the preconditions for each absence or colored row, and exact cancellation of every one of the 139 rational coefficients. Whole-graph genuine counts are 50 times the fixed-extension U rows; G014 (not 50 times W014) is 2F. The three D coefficients in the display come from keeping rather than discarding the nonnegative terms of weight 71/83, 84/11, and 8290/569 on 188−2D. Four lower-order physical rows and the conditional no-337 edge rule are exactly those in the original chart; its optional source verifier matches the colored row decompositions to the public physical atom certificates. No rank-38 linear equations, unsupported colored rows, or numerical feasibility tests enter the proof.
