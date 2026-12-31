# Neither double-edge companion is a Hoffman difference

Zhang, Yongxian

At any station rank and with any marker palette, suppose pq carries two distinct centered genuine 121 directions. Neither of their two 024 companions f can be the difference of the indicators of **any** two Hoffman 22-sets. In fact, for every such set C,
~~~
                         |C ∩ supp(f)| ≤ 10.
~~~
The proof uses one test vector on 36 sites, not an enumeration of root panels. It strengthens the [one-extra-companion argument](../2026-12-31-double-121-extra-024-frontier-333/), which only separated one of the two companions from the selected product-one Fano receipts.

## A signed test on the wings and hexagons

Use the [39-site panel geometry](https://github.com/mxym/math/commit/f9c2ad505a1a55f4bc6f0c219b24c0a3f1339ddf). The exclusive wings of p and q have twelve sites each. The internal matching on each wing and the matching across wings reverse both centered signs. The support of one companion f consists of twelve wing sites U and all twelve dark sites R. The twelve other wing sites V carry the other companion, which also uses R. In particular each matching preserves the partition into U and V, so U and V each induce twelve edges, with no edges between them. The dark sites induce two anticomplete hexagons. Every wing site sees exactly one site of each hexagon.

Let A be adjacency and P=(27I+J−9A)/63 the orthogonal projector onto its real −4 space, with J the all-ones matrix. Take
~~~
 z = 1_U + 1_R − 1_V.
~~~
Its sum is 12 and squared norm is 36. The 24 edges from U to R and 24 from V to R cancel in its adjacency form; the three induced subgraphs each contribute twelve undirected edges. Thus
~~~
 zᵀAz = 72,    ||Pz||² = (27·36+12²−9·72)/63 = 52/7.
~~~

If f=1_C−1_D with C,D independent of size 22, then |C∩D|=10 since f has squared norm 24. Every site of C∩D is anticomplete to the support of f. In particular no such site lies in V, since every site of V sees the dark cycles. By Hoffman equality A1_C=4·1−4·1_C and likewise for D. Hence
~~~
 w = 1_C + 1_D − (4/9)·1,       Pw = w,
 ||w||² = 64−44²/99 = 400/9,
 w·z = 24−(4/9)·12 = 56/3.
~~~
This violates Cauchy–Schwarz: 7·56² > 400·52. The argument works with either choice of companion.

## No Hoffman set meets the support in eleven sites

Suppose C contains at least eleven of the twelve positive sites of f. No negative site is in C, since it sees four positives by independence of the two shores and Af=−4f. For b=1_C−f we have Ab=4·1−4b and sum b=22. If all twelve positives belong to C then b is the indicator of a second Hoffman set, contradicting the preceding result.

Otherwise b has one entry −1 at the omitted positive u and 23 entries +1. Exactly eight of these 23 are neighbors of u. Each of these eight sees exactly one positive neighbor by the equation for b; any positive not joined to u sees no positive. The eight therefore form four whole mate pairs in the matching on the neighbors of u. Each of the other fifteen positives must use two of the remaining six neighbors as its common neighbors with u. They cannot be mates (an adjacent pair cannot have two common neighbors) and different positives cannot use the same pair (a nonedge has exactly two common neighbors, one of which is u). Only binom(6,2)−3=12 pairs are available. This excludes eleven points of either shore by symmetry.

It remains to check mixed signs. Select any eleven independent points of this support meeting both shores, and let k be the smaller number on one shore. Write d_i for the degrees from the twelve opposite sites into these k vertices. The support graph is four-regular bipartite. Thus Σd_i=4k and Σd_i²≤4k+4 binom(k,2) by the two-common-neighbor bound. Only k+1 opposite sites are available, since 11−k have been selected. Cauchy–Schwarz would give 16k²≤(k+1)(4k+4 binom(k,2)), false for k=1,…,5. Any larger independent selection contains eleven points, so the total intersection bound follows.

## Two additional 024 axes per double edge

Retain the notation of the [previous four-source comparison](../2026-12-31-double-121-extra-024-frontier-333/). There are b4 ordinary product-four differences, M3 mixed product-three differences, and binom(F,2)−h receipts from Fano pairs: product-two differences and product-one endpoint differences. In fact the latter may again be enlarged to **all** distinct ten-intersection Hoffman pairs with at least one Fano endpoint, as in the [four-source theorem](../2026-12-31-global-024-four-banks/). Both companions of each double edge avoid the ordinary differences by the [independent-024 separation](../2026-12-26-independent024-disjoint-sidon/). Each has independent shores, whereas the mixed and product-two differences have one and two edges per shore respectively. The remaining receipts are Hoffman differences, now forbidden. Companions from distinct double edges cannot coincide by [the marked inverse](../2026-12-21-orth121-independent024-price-one/). Thus with H the number of double edges, at all ranks,
~~~
 L24 ≥ b4 + M3 + binom(F,2) − h + 2H.
~~~

At station rank 38 write N,T for the counts of genuine unoriented 018,026 axes. In the [ordinary square-star identity](../2026-12-31-rank38-ordinary-square-stars-313/), retain Z and use 584H≥292(g−1386)=292(1386−I−8D₀), where D₀ is the ordinary count and g is the genuine positive-charge 121 count. This lowers the coefficient of I from 5045 to 4753. On substituting I≥Σ k−8D₀, the coefficient of m in the local price stays unchanged. In the same local notation,
~~~
 4(Z+584H) ≥ 4(900172+292·1386) + Σ_x (19012 k + 292 P_x − 13133 m).
~~~
The lower bound for the sum over the 99 stars is −3634852 by the same integer recurrence with these prices. Therefore
~~~
 2399T + 18600F + 30223N ≥ 1445386 + 292(binom(F,2)−h).
~~~
The [joint integer frontier](../2026-12-31-rank38-ordinary-frontier-321/) with only this constant changed gives the following first values of T not rejected by those necessary inequalities:
~~~
 N= 0.. 9 : 346 334 322 310 299 287 275 263 252 241
 N=10..19 : 230 220 209 199 188 178 167 157 146 136
 N=20..29 : 126 116 105  95  85  76  67  58  50  42
 N=30..39 :  36  30  26  22  19  16  12   9   7   6
 N=40..42 :   4   2   0
~~~
Consequently **T + 12N ≥ 346** and **T + 11N ≥ 340**. In particular, without 018 one needs at least 346 genuine 026 axes, and without 026 at least 42 genuine 018 axes. Neither entrance is excluded.

Run `python3 -IB verify.py` for the projection arithmetic, star prices, 99-step recurrence and the entire integer frontier. No solver is used.
