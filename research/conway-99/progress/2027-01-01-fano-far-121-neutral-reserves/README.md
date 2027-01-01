# Reserve the Fano–ordinary 022 and strong 020 differences before counting 121 transfers

Zhang, Yongxian

Consider any putative station-rank-38 SRG(99,14,1,2). Counts of neutral lines are genuine and unoriented. Let F be the Fano count and h its absolute-four pair count. Let M₃,M₄ count mixed pairs of one Fano and one ordinary 016 at the indicated absolute product (not pairs with an 018). Use L₂₀,L₂₂,L₂₄ for the genuine counts of those norms. Write b₄ for ordinary/ordinary pairs at absolute product four, H for double-121 edges, Q for unused centered direction capacity, and as in the [121-through-Fano theorem](../2027-01-01-fano-through-121-neutral-inventory/), put

    U = L₂₄ − b₄ − binom(F,2) + h − M₃ − 2H.

Then the following simultaneous refinements hold:

    28F − 2Q ≤ 12(L₂₀−h) + 4(L₂₂−M₄) + 6U,
    M₃ + M₄ ≥ (4F−100)Bₙ + max(0, 2h−d(F−Bₙ)),

where Bₙ counts the far ordinary pairs and d bounds the strong Fano degree (take 1 for F=26, otherwise 3). For T,N the genuine 026,018 counts this yields the following necessary conditions. The rows are separate; the last two columns need not be optimized by the same assignment.

| Condition | M₄ at least | 3L₂₀+L₂₂ at least |
|---|---:|---:|
| T+13N=667 | 115 | 336 |
| F≤25, T+13N=670, N=0 | 38 | 285 |
| F≤25, T+13N=670, N=1 | 50 | 305 |
| F≤24, T+13N=673 | 0 | 273 |
| T=0, N=61 | 0 | 41 |

These are lower bounds on other inventories, not exclusions of these endpoints.

## Two disjointness arguments

The cited transfer takes a Fano g on an edge pq carrying a centered direction z, with g(p)=1, g(q)=−1, a=(d_p−d_q)/2 and d_i=(3I−A)e_i. Orient z as in that theorem. It gives a unit neutral V=g−a−z with norm squared 26−2j, g·V=7−j for j in {1,2,3}. The difference g−V has doubles at p,q. The theorem bounds the numbers of incidences per target of norms 20,22,24 by 12,4,6, and uses only U in norm 24. We keep its proof unchanged except to remove two types of targets in the shorter norms.

* For every strong pair f,b orient f·b=4. Then f−b is genuine of norm squared 20. It determines the two axes: the absolute product with either is 10 and with any outside Fano it is at most eight. If V=f−b came from the transfer, its Fano g is neither parent since g·V=4. With [nonzero Fano products of magnitudes 1,2,4](../2026-12-30-fano-anypair-native/), g·f and g·(−b) must both be two. Neither summand has opposed sites with g (each acute difference has cost 24). Thus V cannot oppose g anywhere, contradicting the doubles.
* For f Fano and x ordinary with f·x=4, f−x is genuine of norm squared 22. The [mixed Sidon theorem](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md) gives M₄ different lines. Suppose V=f−x comes from a transfer. Here g·V=5, so g is not the parent f. By the [mixed bound four](../2026-12-24-fano-mixed-class-excluded/) the only (g·f, g·(−x)) are (1,4), (2,3), (4,1). In all cases f has no opposition with g; the first two also give none with −x. In the last case **both doubles must be supplied by x**, so x(p)=1 and x(q)=−1. But

      x·(a+z) = x·(g−f+x) = −1−4+16 = 11,
      x·a = 7,    x·z = 4.

  This is exactly the [excluded 121 through-angle four](../2026-12-28-121-through-016-universal-five/), with no assumption on missing 018 or 026. Hence this second family is disjoint as well.

All uses of the unit test above for squared norm at most 24 are justified by shifting a double to an absolute-charge-one field of squared norm at most 19, below 21. At Fano product one use the [one-common-site theorem](../2026-12-21-fano-angle-one-026-price/). In comparing unoriented targets, reverse both parents of a difference if necessary. No disjointness between arbitrary 020 or 022 decompositions is assumed.

## What a far ticket purchases at its two endpoints

By the [Fano-side injection](../2027-01-01-one-far-ticket-per-fano-667/) exactly Bₙ distinct Fanos w carry a far ticket

    x+y+w = d_p−d_q.

By the [ordinary-side matching](../2027-01-01-ordinary-far-matching-662/) all 2Bₙ ordinary axes x,y used in these equations are different. Write k for Fano support multiplicity and r_w for the strong degree of w. No other Fano g can meet w at both p and q: a red contact has one site, a blue contact an edge, and opposite shores of a strong square are adjacent. The ticket endpoints are on opposite shores and nonadjacent.

Orient any g through one endpoint so that g·w is positive. It agrees with w on their common sites. For a weak contact (absolute product one or two) this gives

    g·x + g·y = 7−g·w in {6,5}.

In particular at least one of these mixed pairs has absolute product three or four. At the two endpoints we thus get at least k(p)+k(q)−2−r_w such pairs. No two different contacts here can use the same mixed pair: its ordinary member fixes the ticket and the Fano member fixes the guest.

By the [support-plus-blind deficit identity](../2027-01-01-fano-four-at-a-point-26-total/), the nonnegative deficits 4−k on the support and blind set of w sum to 106−4F−2r_w. The last contact bound is therefore at least 4F−100+r_w. Summing on the Bₙ distinct w gives the second inequality, since the omitted Fanos have total strong degree at most d(F−Bₙ) by the [degree bound](../2027-01-01-fano-strong-degree-three/).

## Checking the endpoints

In the [one-ticket price](../2027-01-01-one-far-ticket-per-fano-667/#4-global-price) retain U in place of A₄, exactly as in the [original transfer summation](../2027-01-01-fano-through-121-neutral-inventory/#summation-and-endpoints). In particular use the excess

    964N + 292(M₃ + U + F−Bₙ) + 9506Q

over 1976524 + 292(binom(F,2)−h+2F) − 18600F. Do not add A₄ to U. The price forces Q=0 in each displayed case. At 667, for example, F=26 and h≥10, whence h=13 by the [strong matching gap](../2027-01-01-fano-four-at-a-point-26-total/). Each ticket purchases at least five contacts. Since M₃+U+26−Bₙ≤3, the right bank satisfies

    3L₂₀+L₂₂ ≥ 182+39+5Bₙ−M₃−3U/2 ≥ 336.

At 670 with F≤25 one has F=25 and 28−h+M₃+U+25−Bₙ≤6 for N=0, at most 2 for N=1. Thus 3L₂₀+L₂₂ ≥ 175+5h−3(25−Bₙ)−M₃−3U/2, giving 285 or 305. At 673 with F≤24 one has F=24, h≥35 and 36−h+U≤1. When T=0 and N=61, F=8 and U≤10. These give the remaining two bounds.

Run `python3 -IB verify.py` for the product possibilities, integer budgets and all five rows. The program checks arithmetic, not existence or a fresh verification of the cited geometric theorems.
