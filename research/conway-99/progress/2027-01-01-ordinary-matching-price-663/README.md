# Pricing the ordinary matching at its actual size: joint threshold 663

Zhang, Yongxian

Let T,N count genuine unoriented 026 and 018 lines in a hypothetical SRG(99,14,1,2) at station rank 38. Let F count Fano axes and h their absolute-four pairs. With no palette restrictions we have

    T+13N ≥ 663,
    F≤25 ⇒ T+13N ≥ 665,
    F≤24 ⇒ T+13N ≥ 669.

In particular without 018 we need at least 663 different 026 axes. The argument does not exclude the presence of 26 Fano axes, any of the remaining main entrances, or the whole graph. Without 026 the earlier N≥61 is stronger than dividing this bound by 13.

## Where the saving comes from

Let D count ordinary 016 axes, Bₙ their square-sharing pairs with two nonadjacent opposed sites. In the [matching theorem](../2027-01-01-ordinary-far-matching-662/) replace Bₙ by **D/2**, not by 70. Keep the raw local star expression

    K = 2354099 + Σ C / 4,     C = 19012k + 292P − 13133m,

where m is the number of ordinary axes through a site, k the number of active neighbors and P the sum of binom(load,2) over full pairs there. Empty sites have C=0. Restoring the exact nonnegative slack D/2−Bₙ gives

    2399(T+13N) ≥ (K−146D) + 292(binom(F,2)−h+3F) − 18600F
                    + 964N + 292(M₃+A₄+D/2−Bₙ) + 9506Q.

Here M₃,A₄,Q have the meanings there. In particular Q counts unused 121 direction capacity. We prove **K−146D≥1957891**. One cannot substitute an unrelated minimum of K and maximum of D to obtain this number.

## Five local integer minima

Use the domains and pricing rules of the [wider source bound](../2027-01-01-ordinary-wider-sources-664/) and the [zero-empty cases](../2027-01-01-ordinary-star-restrictions-661/). In both domains keep the full bounds 130 on the thirteen-tip, 23-line, 37-pair stars and 106 for the nineteen-load mate test on thirteen-tip, 22-line, 39-pair stars. Keep the other restrictions, including the twelve-tip 22-line lower bound 36 on the number of full pairs when only five pairs of tips are mates. With no empties use the same unused-mate loss as the zero-empty cases. With one empty keep the revised unmarked-source definition unchanged: at a neighbor of the empty site require twelve active tips, five pairs of active mates, 22 lines, at least 36 full pairs and exterior height-two count at most three. No new transfer hypothesis is needed.

At each nonempty site replace C by **C+μ(23−m)**. For e empty sites the total extra amount is exactly μ(23(99−e)−16D). Use the five rows of weights.txt in the previous order of coefficients; α is the extra price on the unmarked-source balance. For e=0 we use α=0, hence taking n=0 in the extra receiver minimization suffices. The first three rows respectively have zero, one and two singles (sites on one ordinary axis). The last two have one empty site with no singles, or with singles but at most seven on any one line. A is the boundary lower count and B the single-test budget.

| row | e | A | B | μ | α | scaled local minimum q | constant J | K−146D at least |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 36 | 0 | −151330374 | 1979557 | 1958782 |
| 1a | 0 | 4 | 1 | 36 | 0 | −152086000 | 1980340 | 1959565 |
| 1b | 0 | 6 | 2 | 36 | 0 | −152316250 | 1979758 | 1958983 |
| 3 | 1 | 0 | 0 | 0 | 20700000 | −160160000 | 1978331 | 1957891 |
| 4 | 1 | 4 | 21 | 36 | 2700000 | −151141667 | 1979627 | 1959061 |

Specifically, t,p,λ,χ are the even, adjacent-to-empty, boundary and single-test prices. The prices use a scale of 10000. Summing and dividing by four gives

    J = 2354099 + ceil(((99−e)q+(9−e)t+14e(p+α)+Aλ−Bχ)/40000),
    K−146D ≥ J − μ(23(99−e)−16D)/4 − 146D.

This rounding is valid since μ is divisible by four and K is integral (Σk is even and Σm=16D). At μ=36 the coefficient of D on the right is only −2. Minimize over 0≤D≤min(141,floor(23(99−e)/16)), using the [site and parity bounds](../2026-12-31-second-active-star-tariff/). In particular at e=1 the maximum is 140, not 141.

For e=0 with at least three singles use K≥1995272. For e=1 with eight on one line use 1981261. For e=2,3,4 use respectively 1978432,1982154,1989412. These are the inherited bounds of the wider source proof. For e≥5 use [K≥1984092](../2027-01-01-ordinary-661-forces-2196/) from its independent local estimate for five or more empties, which does not assume the value of T or N. Subtraction of 146 times the corresponding upper bound on D still gives at least 1957891. For example at e=2 it is essential to retain D≤139 in this calculation.

## Final arithmetic

Use [F≤26 and h≤13 at 26](../2027-01-01-fano-four-at-a-point-26-total/), [h≤28 at 25](../2027-01-01-f25-strong-pairs-28/) and [h≤floor(3F/2) for smaller families](../2027-01-01-fano-strong-degree-three/). At F=26 the right hand side is at least **1588171=662·2399+33**. At F=25 it is at least **1594215**. For F≤24 it is at least **1602595=668·2399+63**. These strict integer margins give the claims.

Equality at 663 requires F=26 and leaves at most 2366 for 964N+292(13−h+M₃+A₄+D/2−Bₙ)+9506Q. If F≤25 and equality holds at 665, it requires F=25 and leaves at most 1120 for the analogous expression with 28 in place of 13. In particular then N≤1. In both cases Q=0.

Run `python3 -IBu verify.py` with Python 3.10+, GNU C++17 and the [tip generator](../2027-01-01-ordinary-two-way-price-546/) alongside (or give its directory via `--tips PATH`). All five minima were also reproduced with a second implementation iterating incoming amounts in reverse and explicitly pricing each boundary option.

