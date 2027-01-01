# Joint 018/026 count at least 657; at least 659 below the Fano cap

Zhang, Yongxian

At station rank 38 in a putative SRG(99,14,1,2), let N and T count the genuine unoriented 018 and 026 lines. On every palette,

    2399 T + 30223 N ≥ 1966949 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

Here F is the number of genuine Fano axes and h their strong pairs. M₃ and A₄ count Fano/ordinary-016 contacts of absolute product three and Fano/018 contacts of absolute product four, respectively. Consequently

* **T+13N≥657**. If N=0 this gives T≥657.
* **F≤25 implies T+13N≥659**.
* If T=0 we still need N≥61. At N=61, F=7 forces M₃+A₄≤2 and F=8 forces M₃+A₄≤59. No other F is possible at N=61 in that entrance.

These are lower bounds and necessary conditions, not examples or whole-entrance exclusions.

## Inputs that change the uniform bound

Use the [two-way threshold-21 proof](../2027-01-01-ordinary-two-way-21-653/) and all its notation. At a nonempty vertex let m count through ordinary lines, k active tips, s distinct full tip pairs, and P the sum of binomial(load,2) over those pairs. We change the domain in the following ways only.

* At twelve tips the [line cap is 22](../2027-01-01-ordinary-twelve-tip-cap-twenty-two/). The full-pair count must be [at least 36 for 22 lines](../2027-01-01-ordinary-twelve-22-requires-36/) and [at least 34 for 21 lines](../2027-01-01-ordinary-twelve-21-requires-34/).
* At thirteen tips and 23 lines, [marking the lone active tip with inactive mate](../2027-01-01-ordinary-thirteen-singleton-marked-edges/) excludes s=36 and proves P≥129 at s=37. For s=38 we use the earlier P≥121. No exclusion at s<36 is needed.

The local cost C=19012k+292P−13133m, all transfer bounds, both original heavy charges and the threshold-21 charge are as before. In particular the new limit on twelve tips is **not** a ban on 23 lines at thirteen or fourteen tips. Both ordinary-neighbour and empty-neighbour transfers remain in the proof.

## Rates and the large single population

Row fields of weights.txt are the rate identifier, γ, β, t, p, θ, λ, χ, ν, η, followed by the 78 entries of the antisymmetric W, at the previous scale of 10000. A single vertex belongs to exactly one ordinary line. Write e for the number of empty vertices. The boundary price is λ per nonsingle boundary vertex; χ multiplies the single test. For minimum scaled charge q, lower bound a on the boundary count and upper bound b on the sum of the single test, the lower bound on the inventory constant is

    K = 2354099 + ceil(((99−e)q + (9−e)t + (17e−3e²)p + aλ − bχ)/40000).

The ceiling is valid since the sum of ordinary multiplicities is a multiple of sixteen. As in the cited proof, the nonnegative extra triangle coefficients multiply charges with nonpositive sum. Each W cancels on actual edges and is monotonic in the outgoing count. The finite price handles all eleven rate rows and all 2,523 initial tip entries, with no reliance on a minimum found by a numerical optimizer.

Rates 0,1,2,3,4,10,11,12 keep their prior domains and tests. Rate 6 is e=3 with no restriction on singles as in the [one-sided proof](../2027-01-01-ordinary-one-sided-arrows-649/); it has no boundary or single fee. Rate 13 covers e=0 with at least eight singles on one line. With U the number of uncovered nonedges from the vertex (84−2m−s), its single test is max(0,5−U). For clarity, choose eight singles on a line. At most eight other sites of that line can have U<5, since all singles have U=77. An exterior site with U<5 must see at least four of the selected sites, because each missed one gives an uncovered nonedge. It then has height two and sees precisely four. Each selected single has only two exterior neighbours of height two for this line, by [height flow](../2027-01-01-ordinary-height-flow/). Thus at most four such exterior sites exist. As in the [large-support count](../2027-01-01-ordinary-mixed-651/), at most twelve vertices contribute, giving b=60 for the chosen test.

| rate | e | singles | a | b | q | K |
|---|---:|---|---:|---:|---:|---:|
| 0 | 0 | none | 0 | 0 | −156424448 | 1966949 |
| 1 | 0 | one | 4 | 1 | −156424446 | 1971447 |
| 1 | 0 | two | 6 | 2 | −156424446 | 1972471 |
| 2 | 0 | at least three, at most seven per line | 7 | 63 | −136425001 | 1995272 |
| 13 | 0 | eight on some line | 0 | 60 | −126868612 | 2024744 |
| 3 | 1 | none | 0 | 0 | −160160000 | 1971086 |
| 10 | 1 | one | 4 | 1 | −164269311 | 1972338 |
| 4 | 1 | at least two, at most seven per line | 4 | 14 | −152241670 | 1979700 |
| 11 | 2 | none | 0 | 0 | −146391003 | 2012461 |
| 12 | 2 | nonzero, at most seven per line | 4 | 21 | −156901200 | 1982837 |
| 12 | 2 | eight on some line | 0 | 8 | −156901200 | 1978432 |
| 6 | 3 | arbitrary | 0 | 0 | −161555618 | 1970382 |

The same rate-12 row is used twice. At e=1 with eight singles on one line the inherited bound is 1969355. For e=4,5 the previous bounds are 1969274 and 1976894, at e=6,7 at least 1997838, and for e≥8 at least 2047247. Thus the minimum certified lower bound is 1966949. In fact **every vertex has multiplicity at least two if T+13N=657**, since every case except rate zero costs more than 657·2399+392496=1968639.

## The remaining endpoints

By the [Fano correction](../2027-01-01-fano-four-at-a-point-26-total/) the correction term excluding M₃,A₄ is at least −392496, or at least −388204 for F≤25. Therefore

    2399 (T+13N) ≥ 1574453 + 964N + 292(M₃+A₄).

At 657 we must have F=26 and

    964N + 292(13−h+M₃+A₄) ≤ 1690.

Thus with N=0 one must have h≥8. With N>0 only **N=1,T=644** is possible, h=13 by the strong-pair gap, and M₃+A₄≤2. In this last case the [heavy-target separation](../2027-01-01-fano026-heavy-source-disjoint/) applies with the new T. Its disjoint families start with 130+2·13=156 targets. With M₂,A₃,ν,X₄ in that proof's notation, at most one ordinary/018 target can be counted twice, so M₂+A₃+ν+X₄≤489 (≤488 without an eligible collision). These are fresh counts, not an assumption that 653 still occurs.

For T=0 use [F≤8 and h=0](../2026-12-31-fano-two-clique-cap-eight/). At N=61 the remaining allowance before charging 292(M₃+A₄) is 722 or 17278 at F=7 or 8, respectively. Even F=6 is too costly. The upper bound on F also rules out N≤60.

Run `python3 -IBu verify.py` with the [two-way tip enumerator](../2027-01-01-ordinary-two-way-price-546/) as a sibling, or supply `--tips PATH` pointing to that directory. Python 3.10+ and GNU C++17 suffice. A second calculation enumerating the incoming total in reverse order and using a different edge-allocation recursion gave the same eleven integer minima.
