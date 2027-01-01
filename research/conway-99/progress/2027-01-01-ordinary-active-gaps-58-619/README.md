# Active gaps and singleton boundaries: 58 and 619 at rank 38

Zhang, Yongxian

Work on any palette at station rank 38 of a hypothetical SRG(99,14,1,2). Write N,T for the numbers of genuine unoriented 018,026 lines. We obtain

    2399 T + 30223 N ≥ 1875727 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

Here F is the number of genuine Fano axes, h counts unordered pairs of absolute product four, and M₃,A₄ count the Fano/ordinary and Fano/018 pairs of absolute products three and four, respectively. In particular

    T+13N ≥ 619,      N=0 ⇒ T≥619,       T=0 ⇒ N≥58.

At T=0, N=58 requires exactly seven or eight Fanos. At T+13N=619 there must be exactly 26 Fanos and N≤1. None of these inequalities excludes a whole entrance.

## Underlying price

Use the [two-way transfer](../2027-01-01-ordinary-two-way-price-546/), the [separated inventory](../2027-01-01-ordinary-full-edge-price-571/) and the [exact-37 cuts](../2027-01-01-ordinary-exact37-price-579/). It is legitimate to use g=3 **even with genuine 018 present**: the [46-site exclusion](../2027-01-01-ordinary-no-opposite-triple/) makes δ identically zero in the [exception rule](../2027-01-01-ordinary-exceptional-pair-bill-561/). The two affected inequalities are I≤z+3v+12w and O+z≤m+R+2v+12w in the same notation.

At a station y, let m count ordinary 016 lines through it, k their active tips, j the complete mate pairs among active tips, s their distinct full tip pairs, P the sum over full pairs of binomial(load,2), and z the external ordinary lines having height two here. We use

    C = 19012 k + 292 P − 13133 m,
    U = 84−2m−s,   G = binom(k,2)−j−m−s.

The inventory constant sought is a lower bound on 2354099 + Σ C /4, where an empty station (m=0) costs zero. In the [uncovered nonedge graph](../2027-01-01-ordinary-uncovered-opposite-diagonals/) a nonedge is uncovered when no ordinary line takes its endpoints on the same shore. Its degree at y is U, and it induces exactly U+m−2z uncovered pairs on the fourteen neighbours of y. These are counts in the full family.

## Charging both shores

Let d count nonempty neighbours on unused edges at y. In the physical graph write w′ for the number of mate pairs among them and v′=binom(d,2)−w′. By the [active-gap theorem](../2027-01-01-ordinary-active-pair-height-budget/) each height-two exterior line has either an entire shore pair of active tips (spending a different G-slot) or an opposite pair of nonempty unused tips. The latter pairs cost at most 2v′+12w′ by the no-triple result and individual contact caps.

Use w=min(7−k+j,floor(d/2)), an upper bound on w′, and v=binom(d,2)−w. Add the bounds

    z ≤ G+2v+12w,        I ≤ z+2v+12w+min(G,v),        2z ≤ I+G.

Indeed the middle inequality holds first with actual v′ and w′, because the exceptional line signature consumes both one active gap and one unused same-shore pair. Increasing w′ by one increases 2v′+12w′ by ten and decreases min(G,v′) by at most one. Thus it is the **whole right-hand side** that is relaxed, without asserting that the actual number of unused same-shore receipts is at most the smaller v. The last inequality counts the two shores, each needing either an unused tip or an active gap. These tests still hold on replacing I by its admissible upper endpoint. Keep the previous outgoing bound without subtracting any receipt twice.

## One-line vertices and their boundary

Call a vertex single if m=1. An ordinary line induces the bipartite 4-regular C8 type on 8+8 sites. An exterior site sees 0, 2 or 4 points of this support, and only eight exterior sites see four; see the [height count](../2027-01-01-ordinary-height-flow/).

Suppose y is not single and on an ordinary line containing a neighbour x that is single. Then m≥2, and we have three additional necessary bounds:

1. **G≥k−5.** The tip x is active; at least k−2 other active tips are nonmates of x. Only the one line can use a pair involving x, and that uses just three such pairs. Of all active nonmate pairs exactly s+m are used: one private pair per through line, and the s full pairs.
2. **U+m−2z≥9.** Of the twelve nonmates of x in the neighbourhood of y, only its three fellow tips on the line can be on the same ordinary shore as x, since the line through x is unique. The other nine pairs are uncovered.
3. At least two of the full labels have load one. Indeed five of the six pairs on the line are full, so at least two full ones contain x. After setting those two aside the other s−2 loads sum to 5m−2. Hence for each integer i from 0 to 5 use
   P ≥ i(5m−2)−binom(i+1,2)(s−2),
   by the elementary inequality binom(a,2)≥ia−binom(i+1,2).

We show how often such a boundary has to be paid. Assume for now there are no empty vertices.

* **Case 0:** at most two vertices are single. The chosen rate has zero singleton price, so in fact this rate is valid for every e=0 configuration. Cases 1 and 2 give stronger bounds when there are at least three singles.
* **Case 2:** some ordinary support has at least eight single vertices. Then at most sixteen stations have U<5. Inside this support at most eight are not single, and a single vertex has U=77. Outside the support, if a vertex sees fewer than four sites inside, it sees at most two. It then misses at least six singles, giving at least six uncovered nonedges since the line of each such single is fixed. There are only eight possible exterior exceptions.
* **Case 1:** otherwise there are at least three singles, but at most seven per support. **At least seven distinct nonsingle vertices obey the three boundary bounds above.** If one line contains three to seven singles, this follows by checking the boundary of each of those subsets inside the 16-site graph. For each size the minimum is seven, as reproduced in verify.py.

For the last assertion with one or two singles on each affected line, starlike neighbourhoods from different lines can overlap in at most one tip. More explicitly, let x,x′ be single vertices on different lines, and use only their four neighbours on their respective lines. Two common tips would be a same-shore pair on both lines. By the [same-shore rule](../2026-12-28-rank38-ordinary-016-cap142/) both lines would contain both common neighbours of the tips, including x, impossible. If all affected lines have one single, two such four-sets already give seven nonsingles. A line with two singles has at least six nonsingle neighbours of the pair: if adjacent use the two disjoint triples, otherwise subtract at most two common neighbours from eight. A single from another line gives at least three nonsingle neighbours on that line and overlaps these six in at most two. This proves the remaining case.

## Empty stations

In case 3 let e≥1 be the number of empty stations and b the number of empty neighbours of a particular nonempty y. All empty nonneighbours give uncovered nonedges and each empty neighbour supplies its twelve uncovered nonmate pairs, counted at most twice. Thus

    U+b ≥ e,             U+m−2z ≥ 12b−binom(b,2).

Over a range l≤e≤h′, use l in the first test and h′ in the older restriction b+π≤e. This only weakens the tests.

## The integer rates

The header of each weights.txt row is case, l, h′, γ, β, t, p, λ; it is followed by the 78 lower-triangular entries of the antisymmetric edge price W. All prices are integral at scale 10,000. For nonempty vertices use the same two-way charge

    Q = 10000 C + Σ W[a(y,x),a(x,y)] + γ(O₀−2π) + β(2z−m+π).

The sum over nonempty vertices is 10000 Σ C. Subtract t for even m and p for b=1. Additionally **add** λ in case 0 for m=1, in case 2 for U<5, and **subtract** λ in case 1 on the boundary. In case 1 take the minimum of an unrestricted nonempty row without this last adjustment, and a row with the three extra tests and the boundary discount. A genuine boundary vertex can use the latter row; the converse need not hold. The term λ is zero in case 3. The old recurrence still permits decreasing the total outgoing load and increasing the incoming load to the local endpoints because the new tests do not depend on their particular allocation and W is monotone.

For the resulting local minimum q, the lower bound is

    K = 2354099 + ceil(((99−e)q+t max(9−e,0)+p max(17e−3e²,0)+Bλ)/40000),

where B is −2, 7, −16, 0 respectively in cases 0,1,2,3. Apply the bonuses at the actual e, not its interval endpoint.

    case      e           q          minimum K
    0         0      −195710002       1876331
    1         0      −195710004       1892627
    2         0      −149354533       1950761
    3         1      −201238984       1875727
    3         2      −195299626       1904520
    3         3      −188627246       1928679
    3        4–5     −175127258       1943024
    3        6–7     −173778975       1950063
    3        8–99    −134880000       2047247

## Rounding

The [26-axis result](../2027-01-01-fano-four-at-a-point-26-total/) bounds the Fano correction below by −392496 and by −388204 if F≤25. Since 13·2399−30223=964,

    2399(T+13N) ≥ 1483231 + 964N + 292(M₃+A₄).

This exceeds 618·2399. At 619 the slack is 1750. Thus F=26 and N≤1. Here h≤13 and any unit of 13−h costs 292. For N=0 the bound requires h≥8, and for N=1 it requires h≥11 and therefore h=13 by the strong-pair gap. The costs also rule out two or more empty stations, and when e=0 at most two stations can be single.

When T=0 all Fano pairs have absolute product two, so F≤8 and h=0 by the [eight-axis theorem](../2026-12-31-fano-two-clique-cap-eight/). Even using F=8 gives 30223N≥1875727−140624>57·30223. At N=58 the possibilities are

    F=7, M₃+A₄≤4,      or      F=8, M₃+A₄≤61.

There is at most one empty station. If there are none but there are at least three singles, use the case 1 or case 2 bound K≥1892627. This forces F=8 and M₃+A₄≤3. No endpoint is claimed attainable.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler. Pass the path to the sibling `2027-01-01-ordinary-two-way-price-546` directory as the first argument if necessary. Its tip.cpp is checked by hash. The verification is integer only; a separate implementation enumerating incoming totals in reverse order reproduced all nine q values.
