# The 650 endpoint forces 141 ordinary lines and just three possible multiplicity lists

Zhang, Yongxian

Work at station rank 38, without any palette restriction. Let N,T count genuine unoriented 018 and 026 lines. If **T+13N=650**, then in addition to [N=0, F=26 and thirteen strong pairs](../2027-01-01-ordinary-mixed-651/), the number of ordinary 016 lines must be **141**. No site is empty or single. Counting the ordinary lines through each site, the entire multiset of 99 counts m is one of:

| exceptional entries | number of 22s | number of 23s |
|---|---:|---:|
| 11 | 9 | 89 |
| 17, 17 | 9 | 88 |
| 17, 19 | 11 | 86 |

The list is necessary, not asserted to be attainable. It does not rule out 650 or the no-018 entrance.

## The price budget

Write e for the number of empty sites (m=0); a single is a site with m=1. Use the notation and [four-rate calculation](../2027-01-01-ordinary-mixed-651/) with the same C, K, U and edge prices. For precision let

    K_raw = 2354099 + ΣC/4,       C = 19012k + 292P − 13133m.

Here k is the number of active tips, s the distinct full-pair count, P the full-pair collision count, and U=84−2m−s. By the [two-way inventory](../2027-01-01-ordinary-two-way-price-546/) and the mixed bound, at 650 we have

    K_raw ≤ 650·2399 + 392496 = 1951846.

The earlier bounds already exclude e≥3 (the smallest lower bound there is 1961180), a line with at least eight singles when e=0, and a line with at least eight singles when e=1. We add just the [new twelve-tip bounds](../2027-01-01-ordinary-hot-twelve-plus-one/): for 12 active tips with five mate pairs, P≥123 when m=22,s=35 and P≥127 when m=23,s=37.

## Repricing nonzero e or ordinary single sites

The rate convention and edge recurrence are those of [the one-sided arrow proof](../2027-01-01-ordinary-one-sided-arrows-649/). Write q for the minimum charge at scale 10000, t for the even-m price and p for the price on vertices with exactly one empty neighbor. Let λ be the nonsingle boundary price and χ the price for the single count or selected-single bound. With A,B as below the integer lower bound is

    2354099 + ceil(((99−e)q + t(9−e) + p(17e−3e²) + Aλ − Bχ)/40000).

The two rate-1 rows concern one and two singles respectively; rate 2 has at least three. Rates 3 and 11 have no singles. Rates 4 and 12 have at least one single. Rate 5 does not impose a single count. The following replays include all tip types of each listed rate, not just extremal local rows.

| rate | e | A | B | q | lower bound |
|---|---:|---:|---:|---:|---:|
| 1 | 0 | 4 | 1 | −165050000 | 1952712 |
| 1 | 0 | 6 | 2 | −165050005 | 1953284 |
| 2 | 0 | 7 | 66 | −144941670 | 1957116 |
| 3 | 1 | 0 | 0 | −178162316 | 1951754 |
| 4 | 1 | 4 | 22 | −170355004 | 1952644 |
| 5 | 2 | 0 | 0 | −166224609 | 1951005 |
| 11 | 2 | 0 | 0 | −165828000 | 1982261 |
| 12 | 2 | 1 | 22 | −164463780 | 1952784 |

The last row is used only after showing that at least one nonsingle boundary site exists. For that row choose one single x. At any nonempty y put U′=U−e+b, with b the number of empty neighbors. This is the number of uncovered nonedges to other nonempty sites. If U′=0 then y belongs to the union of the 14 neighbors of x and the eight sites on x's unique shore (including x): otherwise xy is an uncovered nonedge, since no second line passes through x. Thus Σ max(0,1−U′)≤22, giving B=22 even for two empties. The local boundary conditions of the [active-gap proof](../2027-01-01-ordinary-active-gaps-58-619/) apply irrespective of e.

### One empty, no singles

Rate 3 has only 3,688,502 charge units of slack at scale 10000, namely 40000·(1951846−2354099) less the numerator before division. The minimum local charge outside m in {3,11,22,23} is −148096160, which exceeds q by 30,066,156. No such site fits.

There are at least nine even counts including the empty site. The number is odd since Σm is a multiple of 16. Two more even counts would cost 2t=31,952,308, also too much. Thus the 98 nonempty sites include exactly eight with m=22. Every other m is congruent to 23 modulo four. This gives Σm congruent to 98·23−8=2246 modulo four, impossible.

### Two empties

By rate 11 there is a single. By rate 5 the slack is only 33,667,073, while the minimum charge with m≥2 and U≥12 is −106836347, exceeding q by 59,388,262. Consequently every nonsingle nonempty site has U<12. Such a site exists: 97 ones cannot sum to a multiple of 16.

Take any line containing a single. If all sixteen sites on it were single, the nonsingle nonempty site would be exterior. It sees at most four of the sixteen, by the [height count](../2027-01-01-ordinary-height-flow/). Each of the other at least twelve sites would give a different uncovered nonedge to it, since that single belongs to no other line. This contradicts U<12. Hence the chosen line has both single and nonsingle sites. Its connected bipartite core has an edge from a single to a nonsingle, providing the one boundary vertex needed in rate 12. This excludes e=2 without any seven-single restriction.

## The residue calculation

Only e=0 with no singles remains. It suffices here to keep the **old**, weaker twelve-tip costs. Rebuild the first rate-zero table of the [mixed proof](../2027-01-01-ordinary-mixed-651/) and let M(m) be the least nonnegative first-price excess c at that m. If E counts even m then

    1599(E−9) + Σ M(m) ≤ 4(1951846−1949198) = 10592.

This follows before the second prices, using cancellation of the directed charges and the nonpositive total triangle charges. Each entry m≤21 costs at least 2588. There can be at most four such entries. Enumerate their multisets, the odd E≥9 and the resulting forced counts of m=22,23. Keep only nonnegative counts with 16 dividing Σm. The three lists in the statement are the entire output, at costs 5986, 5176 and 9458 respectively. All have Σm=2256, and each ordinary line uses exactly sixteen sites.

## Replay

Run `python3 -IBu verify.py` (Python 3.10+, GNU C++17). Keep the linked two-way and mixed proof directories as siblings, or supply `--tips PATH --mixed PATH`. The verifier pins all four upstream files it runs, regenerates the 2,523-row entrance, checks the eight prices, the two restricted minima and the complete small residue calculation. The eight prices and both extra minima were also reproduced with the reverse edge-allocation recursion. No floating point optimizer result is needed.
