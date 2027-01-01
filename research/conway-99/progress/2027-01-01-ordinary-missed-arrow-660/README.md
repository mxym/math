# A missed one-sided arrow at an empty station: joint bound 660

Zhang, Yongxian

For a putative SRG(99,14,1,2) of station rank 38, let N,T count genuine unoriented 018 and 026 lines. With F Fano axes, h strong pairs, M₃ Fano/ordinary-016 contacts of absolute product three and A₄ Fano/018 contacts of absolute product four, we have on every palette

    2399 T + 30223 N ≥ 1973630 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

In particular **T+13N≥660**, and **T+13N≥661 if F≤25**. No existence or entire-entrance exclusion is claimed. Compared with the [crossing price](../2027-01-01-ordinary-pair-crossings-659/), the decisive change is in the case with exactly one vertex on no ordinary line. A site sending eleven units need not be eligible to send a marked arrow. We locate this lost receipt at an actual second vertex.

## The unique empty point

Use the notation, bounds on actual transfers and integer pricing of the crossing proof, [the one-sided rule](../2027-01-01-ordinary-one-sided-arrows-649/) and the [threshold proof](../2027-01-01-ordinary-two-way-21-653/). Write m,k,j,s,z for through ordinary multiplicity, active tips, paired active tip groups, full pairs and exterior height-two lines. Write e for the number of empty vertices, b for adjacent empty vertices and d=14−k−b. The d edges under consideration go to nonempty vertices, and are unused, i.e. there is no ordinary line on both ends. O is the lower bound on all unused outgoing transfers, I the upper bound on unused incoming transfers from nonempty sites; cap and L are their respective individual caps. The [half-square](../2027-01-01-ordinary-half-square-transfer/) count π here only counts those with the local vertex as middle and the **missing** corner empty.

Suppose e=1, with empty vertex r. At a neighbor x of r define a source by

    k=12, j=5, m=22, s=39, z=0.

The two unused tips of x are r and another vertex y, not mates. In particular r and y are nonadjacent. Each such x sends eleven transfers to y and eleven to r: there are s+2m=83 occupied positive labels out of 84, the only missing one being the nonmate pair of unused tips. Equivalently O=22 and cap=11. The transfer from y to x is zero since z at x is zero.

At any nonempty y let n count the sources x pointing to it in this way. Then Σn is exactly the number of sources. For n>0 we have

* b=0, n≤2, because r,y have just two common neighbors;
* π=0: the half with middle y and missing r would have to use both common neighbors, in particular x, but xy is unused;
* L≥11, I≥11n, n≤d and O≤(d−n)cap, since none of these n edges can send anything back.

Recall that the one-sided rule marks k=13 with m≥22 and m+O≥34, and also k=12 with m=23. When n>0 the receiver y cannot be marked, since a marked vertex sends at least eleven along each unused edge. Crucially **the sources x are not marked either**, since m=22 and k=12. In the one-sided charge V₀ at y we may thus replace the allowance a=min(d,⌊I/11⌋) by min(a,d−n). This does not change any other charge, the physical triangle payments or the edge price. In particular the proof does not require the relaxed optimizer to return the actual n source transfers.

In rate 3, in addition to the revised V₀, add

    7800000 · ([source]−b−n)

at each nonempty station, in units scaled by 10000. Its sum is exactly −14·7800000 because Σb=14. Minimize also over the possible n, always allowing zero, testing the necessary conditions above for n>0. The change leaves the pointwise minimum unchanged but recovers 2730 units in K.

## Other rows and the arithmetic

Keep all crossing-price bounds, in particular the simultaneous mate-pair price. When a possible nonsingle boundary site also pays the crossing price, use the **maximum**, not the sum, of the two collision lower bounds. At e=0 the [mate loss](../2027-01-01-ordinary-mate-loss-650/) applies also in the presence of singles: its incidence proof at an unused mate pair uses the same two-shore and codegree bounds, not a minimum ordinary multiplicity.

A single has m=1. The boundary discount −λ is the [ordinary boundary rule](../2027-01-01-ordinary-active-gaps-58-619/): one or two singles give at least four or six boundary sites. For two, this uses the six-neighbor union on the same shore or the two other three-neighbor sets across an edge; on different lines two four-sets have intersection at most two. With singles but no line carrying eight of them there are at least four boundary sites by the threshold proof. These arguments concern actual ordinary lines, so all boundary sites are nonempty.

Use the weights.txt convention of the crossing proof, with t the even payment, p the one-empty-neighbor payment, and χ the single-test coefficient. The test for row 1 is [m=1]. Rows 4 and 6 use max(0,1−U′), with U′=84−2m−s−e+b counting uncovered nonedges to other nonempty sites. Their total test is at most 21. Row 7 uses max(0,5−U′) with eight singles selected on one line. Missing any selected single still spends one U′ since that single is nonempty. By the [large population count](../2027-01-01-ordinary-two-way-657/) at most eight sites of the line and four exterior sites contribute, hence a budget of 60. At e=3 each single has U′≥74, so none contributes. Write A for the lower bound on boundary sites and B for the upper test budget.

    K ≥ 2354099 + ceil(((99−e)q + (9−e)t + (16e−2e²)p
                         + Aλ − Bχ + [row 3]·14·7800000)/40000).

| row | e | singles | A | B | minimum q | K bound |
|---|---:|---|---:|---:|---:|---:|
| 1 | 0 | one | 4 | 1 | −154796212 | 1974445 |
| 1 | 0 | two | 6 | 2 | −154865006 | 1974241 |
| 3 | 1 | none | 0 | 0 | −160160000 | 1973816 |
| 4 | 1 | nonzero, at most seven on any line | 4 | 21 | −152241670 | 1975987 |
| 5 | 3 | none | 0 | 0 | −136864295 | 2032657 |
| 6 | 3 | nonzero, at most seven on any line | 4 | 21 | −161362390 | 1982154 |
| 7 | 3 | eight on some line | 0 | 60 | −110583064 | 2066320 |

For e=0 without singles, the crossing bound is 1973630. With at least three singles and e=0 the 657 proof gives at least 1995272. At e=1 with eight singles on some line the crossing proof gives 1981261. For e=2,4,≥5 the inherited bounds are at least 1978432, 1989412 and 1976894 respectively. Thus K≥1973630.

## Endpoints

The [Fano correction](../2027-01-01-fano-four-at-a-point-26-total/) is at least −392496, or −388204 for F≤25. At T+13N=660 we need F=26 and

    964N + 292(13−h+M₃+A₄) ≤ 2206.

Thus N=0 gives h≥6. The possible mixed counts at this level are (N,T)=(1,647) or (2,634); the latter forces h=13 and M₃+A₄=0. For T=0 the earlier N≥61 stands, and with N=61 the [eight-axis cap and absence of strong pairs](../2026-12-31-fano-two-clique-cap-eight/) force F=8 and M₃+A₄≤36.

Run `python3 -IBu verify.py` (Python 3.10+, GNU C++17). Provide the sibling [tip enumerator](../2027-01-01-ordinary-two-way-price-546/) or give its path with `--tips PATH`. Only integer arithmetic enters the verification. A separate implementation looping over the incoming totals in reverse and explicitly enumerating the boundary choice recovered all seven local minima.

