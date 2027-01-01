# Crossing heavy mate pairs and the joint lower bound 659

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2) at station rank 38 let N,T denote the counts of genuine unoriented 018 and 026 lines respectively. Let F count genuine Fano axes, h their strong pairs and M₃,A₄ their absolute-three contacts with ordinary 016 and absolute-four contacts with 018. Without any palette restrictions,

    2399 T + 30223 N ≥ 1971086 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

Thus **T+13N≥659**, in particular T≥659 if N=0. At F≤25 the joint bound is at least 660. If T=0 we still need N≥61, and now N=61 requires **F=8**. These are necessary conditions, not realizations or complete entrance exclusions.

## A local collision charge for multiple mate pairs

Keep the [657 price and notation](../2027-01-01-ordinary-two-way-657/), including both one-sided tests and the joint traffic threshold 21. We also use the [full support theorem](../2027-01-01-ordinary-thirteen-23-requires-37/): with thirteen active tips and 23 ordinary lines, s is 37 or 38.

In the ordinary star at a vertex, let l be the number of mate pairs of active tips whose total through-block load is at least 19. By [the load theorem](../2027-01-01-ordinary-mate-nineteen/) and [uniqueness on at most thirteen tips](../2027-01-01-ordinary-mate-nineteen-unique/), l can exceed one only on fourteen tips with 19≤m≤22, s≥39, and then l≤4. Each heavy pair in the two earlier tests (both loads at least ten) is one of these l pairs. Where those tests permit a deduction for a heavy pair we may use l as their common upper bound, instead of four. Take the maximum of l and one for the computation, so the zero case is still allowed.

Consider **two** of the l pairs. At least 38−m blocks meet both, since no block meets both ends of the same mate pair. Every such block accounts for exactly one use of one of the four cross pairs. Give a cross pair weight n equal to its multiplicity if full, zero otherwise. A private pair is used once, a gap never. For a full pair define

    R(n)=binom(n,2)−2n+3=(n−2)(n−3)/2.

This is nonnegative for integral n and at least n−3. For private pairs and gaps use R=0: still at least their number of uses minus three. The four cross pairs therefore cost at least 38−m−12=26−m in R. Different unordered choices of the two mate pairs have **disjoint sets of cross pairs**; a block meeting three or four pairs causes no problem. There are 5m full uses on s full pairs. Summation gives

    P ≥ 10m−3s + binom(l,2)(26−m).

The verifier charges the maximum of this and the previous lower bound on P. At l≤1 the old lower bound already includes 10m−3s. For l>1 all the tips are active, so this additional cost need not be combined with a nonsingle boundary discount: in fact none of the four new rates uses such a discount. The individual contact tests retain their old eligibility conditions.

## Sites with exactly one empty neighbor

Write e for the number of vertices on no ordinary line. Suppose there are t₀ edges between them. Among the nonempty vertices there are 14e−2t₀ incidences with the empty set. At a site with b≥2 empty neighbors we may discard b incidences for a cost of at most 2 binom(b,2). But across *all* sites the common-neighbor identity gives Σ binom(b,2)=2 binom(e,2)−t₀. Thus at least

    14e−2t₀−2(2 binom(e,2)−t₀)=16e−2e²

nonempty sites have exactly one empty neighbor. Keeping the adjacent-pair correction cancels t₀. For e=3 this increases the previous payment count from 24 to 30, so rate 6 of the 657 proof with q=−161555618 and p=6692987 gives K≥1971386.

## Four local prices

Each row of weights.txt consists of case number, γ, β, t, p, θ, λ, χ, ν, η, then the 78 entries of W at scale 10000. Here λ=0 throughout. As in the [threshold proof](../2027-01-01-ordinary-two-way-21-653/), write U′=84−2m−s−e+b for the uncovered nonedges from a nonempty site to other nonempty sites and call a site on just one ordinary line a single. The only single test used is max(0,1−U′), with upper budget B. With one or more singles, take any single: the site must lie in its eight-site shore or its fourteen neighbors to contribute. The single itself has U′≥77−e>0 in our ranges, giving B=21. If eight singles are on one line, an exterior vertex sees at most four of them and misses the others by uncovered nonedges. Only the eight remaining sites of the line can contribute, giving B=8. Rates 0 and 7 disallow singles and have χ=0.

For each row the integer minimum q gives

    K ≥ 2354099 + ceil(((99−e)q + (9−e)t + (16e−2e²)p − Bχ)/40000).

| rate | e | singles | B | q | bound on K |
|---|---:|---|---:|---:|---:|
| 0 | 0 | none | 0 | −153725246 | 1973630 |
| 4 | 1 | eight on some line | 8 | −149607110 | 1981261 |
| 7 | 4 | none | 0 | −136162000 | 2033412 |
| 8 | 4 | at least one | 21 | −143184344 | 1989412 |

For the untouched cases the 657 proof already gives 1971447 or better at e=0 with singles, 1971086 at e=1 without singles and at least 1972338 at e=1 with singles but no line containing eight. It gives at least 1978432 at e=2 and 1976894 at e≥5. Together with the revised e=3 payment this leaves K≥1971086 in every case.

## Endpoints

By the [Fano deficit bound](../2027-01-01-fano-four-at-a-point-26-total/) the minimum correction is −392496, and at F≤25 it is at least −388204. Since 13·2399−30223=964,

    2399(T+13N) ≥ 1578590 + 964N + 292(M₃+A₄).

At 659 necessarily F=26 and

    964N + 292(13−h+M₃+A₄) ≤ 2351.

In particular the mixed case is confined to (N,T)=(1,646) or (2,633). The latter needs h=13 by the strong-pair gap and M₃+A₄≤1. At 659 there must be an empty or single site, since 1973630>659·2399+392496. For T=0 use [F≤8 and h=0](../2026-12-31-fano-two-clique-cap-eight/). Then N=61 with F≤7 is too expensive; at F=8 the allowance for 292(M₃+A₄) is only 13141, so M₃+A₄≤45.

Run `python3 -IBu verify.py` with the [tip enumerator](../2027-01-01-ordinary-two-way-price-546/) as a sibling, or give its path with `--tips PATH`. Requires Python 3.10+ and GNU C++17. The verification regenerates the 2,523-entry tip table and uses only integer tests. A separate reverse-order allocation recursion with explicit descending incoming totals reproduced all four minima.

