# The exact-37 star and the global inventory: 56, 579, 567

Zhang, Yongxian

For a hypothetical Conway graph of station rank 38 let N and T count genuine unoriented 018 and 026 axes. We prove

    T=0 ⇒ N≥56,        N=0 ⇒ T≥579,        T+13N≥567.

In particular the entire N=55 case in the first entrance is excluded, including its remaining eight-Fano possibility. This is not an exclusion of an entire entrance.

## What changes locally

Use the mathematical domain from the [diamond price](../2027-01-01-ordinary-diamond-price-576/) with the same definitions. At a vertex, m counts ordinary through lines, k the active tips, j complete active mate pairs, s distinct full labels. Of the 84 remote labels, s+2m are positive somewhere. When k=12, j=5, the two inactive tips are nonmates and their label is missing. For m=23 this gives s≤37. The [exact-37 theorem](../2027-01-01-ordinary-23-star-exact-37/) now leaves **only s=37** for that signature; remove s=36 in addition to the earlier removals. This is the only new local exclusion in this calculation.

The predecessor defines the site cost C, local two-direction charge Q and the two bonuses. For clarity, the matrix W is antisymmetric, γ≥0 and W is nondecreasing in its first input. Q sums to 10000 Σ C. At a nonempty site subtract bonuses t for even m and p for exactly one empty neighbor. If e sites are empty, at least max(9−e,0) and max(17e−3e²,0) nonempty sites, respectively, earn those bonuses. In each row q is the minimum after the subtractions, on the local relaxation with integer transfer totals. For modes 3 and 4 this gives the integer inventory constant

    K = 2354099 + ceil(((99−e)q + t max(9−e,0) + p max(17e−3e²,0))/40000).

The second input of a row is the upper endpoint of an interval of e. The intervals are consecutive starting at zero, separately for each mode. In particular the cap on b+π in the predecessor uses the **upper endpoint**, while the global bonus and number of nonempty sites use the **actual e**.

## Direct prices

Mode 3 uses N=0. Mode 4 is unconditional. For a range the last entry is the minimum K over its e values.

    mode     e            q           K
      3      0      −205367294     1845815
      3      1      −211091149     1860607
      3      2      −216781218     1869436
      3      3      −221306666     1852935
      3     4–5     −212224546     1850096
      3     6–99    −218470698     1846155
      4      0      −218899778     1812323
      4      1      −234792666     1824298
      4      2      −234431166     1823983
      4      3      −230562208     1818997
      4     4–6     −224780828     1820964
      4      7      −224780828     1837391
      4     8–99    −235638291     1818276

The [inventory](../2027-01-01-ordinary-full-edge-price-571/) is

    2399T + 30223N ≥ K + 292(binom(F,2)−h+M₃+A₄) − 18600F,

where F is the Fano count, h the number of Fano absolute-four pairs, M₃ and A₄ the Fano/ordinary absolute-three and Fano/018 absolute-four counts. The correction after K is at least −454252 for F≤31 and at least −459128+292(30−h+M₃+A₄) for F=32, with h≤30. No larger F is possible.

For N=0 this gives 2399T≥1845815−459128=578·2399+65. At T=579 necessarily F=32 and 30−h+M₃≤7, in particular h≥23. For T=0 we have [F≤8 and h=0](../2026-12-31-fano-two-clique-cap-eight/), so 30223N≥1812323−140624>55·30223. At N=56 the only possible F values are seven and eight, with M₃+A₄≤14 or ≤71 respectively.

## Joint price

For N≥1 and e≥1 the mode 4 calculation gives K+964N≥1818276+964. With no empty site we use the [exceptional opposite-pair bill](../2027-01-01-ordinary-exceptional-pair-bill-561/): at a site count exceptions δ among nonmate unused neighbors, capped at v. Use the mode 3 bounds on incoming load and on the sum of outgoing load and external height-two count, **adding δ** to each of those two upper bounds. This does not assume N=0: the exceptions allow each nonedge carrying a third opposite source. The sum of δ over the graph is at most 18N.

The last row (mode 5, e=0) minimizes the charge including an additional 2140000 δ at each vertex. Its minimum after subtracting the even bonus is −216645422, with no bonuses needed. The total extra amount after division by 40000 is at most 963N. Thus K+964N≥1817902+N. In particular the two cases give K+964N≥1817903. Substituting in the inventory, with 13·2399−30223=964, proves T+13N≥567.

At T+13N=567 we need F=32 and 30−h+M₃+A₄≤4: the slack is only 1458, less than 5·292. We also need N≤7 by mode 4. In fact e=0: N=1 is excluded at equality by the previous opposite-pair bill, and for N≥2 with e≥1 the bound K+964N≥1818276+1928 is already too large.

## Replay

Use `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler. The sibling 2027-01-01-ordinary-two-way-price-546 directory can be specified as the first argument; its tip.cpp is checked by hash. The checker regenerates the one-tip inputs and imposes the linked star exclusions. The weights file has one row per case: mode, upper endpoint of e, γ, β, t, p, and 78 lower-triangular entries of W in row order. All bounds are checked with integers. A separate tabulation using the corrected tip table directly, iterating possible incoming totals and charging the smallest admissible exception count in mode 5, matched all fourteen minima.

