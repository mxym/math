# A matching on ordinary axes from nonadjacent opposed points

Zhang, Yongxian

Assume station rank 38 in a hypothetical SRG(99,14,1,2). Let D be the number of unoriented ordinary 016 axes. Join two that occupy the same alternating square, have absolute product two, and whose two **oppositions** after alignment on that square are **not adjacent**. Each ordinary axis has **at most one** such partner. Hence the number Bₙ of these unordered pairs satisfies

    Bₙ ≤ min(3F, floor(D/2)) ≤ 70,

where F counts Fano axes. The new bound floor(D/2) does not concern adjacent oppositions or arbitrary product-two pairs not sharing a square.

For the unoriented genuine 018 and 026 counts N and T we obtain **T+13N≥662** on every palette. The argument also forces **every physical edge to carry all its available 121 directions** at this endpoint, or at F≤25 and T+13N=664, or at T=0 and N=61. This is not an exclusion of a whole entrance.

## Reduction to two exterior footprints

Use the [same-shore and square theorem](../2026-12-31-ordinary-square-palette/) and its references. Fix an ordinary axis f and orient each candidate partner g alike on its square with f. There are four agreements and exactly two oppositions, say at u on the positive and v on the negative shore of f. In particular f−g has squared norm 28. When u,v are nonadjacent and d_x=(3I−A)e_x, put

    w_g = f−g−d_u+d_v.

This is an integral neutral −4 field with squared norm 28+42−2·28=14, hence a Fano. This is a sign choice in the [nonedge ticket theorem, section 3](../2026-12-28-rank38-full-230-123-fano-inventory/), which also gives the separate Bₙ≤3F. At a site t outside f adjacent to sites of **both** signs of g, one has g(t)=0 by independence of the shores. Thus at such a site

    w_g(t) = [t adjacent to u] − [t adjacent to v].

At every one of the sixteen sites of f, its value is fixed by the induced core and signed trace of g.

We use the following very short terminal test. Suppose two such partners g,h give distinct Fano traces on the sixteen sites even up to negation. If two exterior sites have forced signs (+,−) and (−,+) on (w_g,w_h), respectively, they must be adjacent. In fact the Fanos are different axes; by [Fano intersections](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) and [no perpendicular pair](../2026-12-24-no-orthogonal-fano/) two common sites require absolute product two or four. At two use the [edge theorem](../2026-12-26-all-rank-fano-light-edge/); at four these points are on opposite shores of the shared square. But two sites each seeing two points of each shore of f **cannot** be adjacent, by [independence of the eight height-two sites](../2026-12-20-independent-height-two/).

## Finite domain and necessary tests

The program regenerates the [ordinary atlas](../2027-01-01-ordinary-light-reciprocal-seven/) and the [two-ended and row tests](../2027-01-01-ordinary-light-site-three-edge-two/). We describe the domain to specify exactly what is and is not eliminated.

* Label the two shores of f by 0–7 and 8–15. The masks of the latter's neighborhoods in the former are 43,86,89,101,149,172,178,202. All 1,820 admissible exterior multisets on the 83 other sites are generated from bijections of the two deficiency cycles. Matching height-two pairs must give internal degree at most one on each four-set, since an edge has a unique common neighbor. The remaining pair counts give the height-one masks, with eleven empty masks. The checker verifies 163 orbits, using only relabelings of the core.
* Each square has two blind sites of each sign on this core. Choose one of each as the oppositions and keep only nonedges: 32 out of 80 signatures. Two distinct partners cannot have identical signatures because after alignment they would agree on at least three sites of one sign. Use all singleton keys and then all unordered compatible pairs of surviving keys on a common host. Each orbit reduction on signatures uses only automorphisms of that same host. For any two chosen axes that share two sites in one signed cell, both common neighbors are forced in the opposite cell; only the chosen hypergraph of necessary incidences is tested, never a declaration of existence.
* For a proposed partner choose ten further signed sites on the 83 actual labels. Check that it has the ordinary induced core and that every exterior projection can still be a physical ordinary host in the reverse direction. The checks of degree, common neighbors, sign incidences, height types, and matching to possible reverse hosts in simultaneous.cpp and receipts.cpp are the necessary checks of the cited atlas. No floating-point positivity threshold is used. An exhausted assignment-list bound aborts the program.
* In physical.cpp also recover each w_g. Check its unit signs and size, the signed-product and support intersections of the recovered Fanos, and their four-regular incidence designs: enumerate all relabelings of the matrix [i·j=1] on the seven nonzero binary triples. Each shore order admits thirty possible unordered row sets. Assign rows bijectively subject to the current forced and forbidden entries by subset dynamic programming, propagating only entries common to every completion. Enforce the outside Fano rule (equal counts of the two signs, at most one each). A row or edge search that exhausts its budget **accepts provisionally**; no budget stop counts as an exclusion. In particular the last two cases do not need to be decided by these graph searches.

The only remaining host/signature triples in this numbering are (45,25,62) and (47,25,62). For **both**, the two traces of g and h are

    g+: 1,4,13       g−: 0,9,14         (u,v)=(0,13)
    h+: 3,6,12       h−: 5,10,15        (u,v)=(5,12).

The Fano traces have supports {0,6,13,15} and {1,5,9,12}, respectively. Both hosts contain height-two sites with masks {5,6,9,13} and {0,1,12,15}. Each mask meets both signs of both traces; the forced Fano signs are (−,+) and (+,−). The terminal test contradicts independence. These labels explain the result, but the verifier uses the general sign test on every surviving orbit, not a list of forbidden IDs.

## Recovering the unused terms in the integer bound

Let h count strong Fano pairs, M₃ and A₄ the mixed contacts of the [near-saturated price](../2027-01-01-ordinary-wider-sources-664/), and Bₑ the analogous light pairs with adjacent oppositions. Let E count marked positive edges on genuine positive-charge 123 fields. There are L active edges (used by ordinary axes). Let g be the genuine positive-charge 121 count; its fields pair into g/2 directions. Every edge can have [at most two](../2026-12-21-all-rank-two-direction-cap/), and an [active edge at most one](../2026-12-29-rank38-double121-ordinary016-all-palette/). Write Q=1386−L−g/2 for unused direction capacity and R for edges without a direction. If H counts edges carrying two, then H=g/2−693+R.

In the [star identity](../2026-12-31-rank38-ordinary-square-stars-313/) retain the 2H companions in the [disjoint 024 inventory](../2027-01-01-double121-fano018-024-separation/). Substitute I=2772−g−8D=2L−8D+2Q and ΣP=4(b₄+Bₑ+Bₙ). Compared with the local price used for the bound K≥1976524 we retain the following **exact** additional terms:

    2399(T+13N) ≥ 1976524 + 292(binom(F,2)−h+M₃+A₄) − 18600F + 964N
                    + 9506Q + 584R + 146(E−2Bₑ) + 292(3F−Bₙ).

Indeed the coefficient of I is 5045 before inserting 584H and 4753 afterwards. The square term uses E+6F+2b₄=ΣP/2+(E−2Bₑ)+2(3F−Bₙ). All recovered terms are nonnegative by the same square theorem. These are not additional independent copies of existing payments.

By the [ordinary parity bound](../2026-12-31-second-active-star-tariff/) D≤141. Take F≤26, with [h≤13 at F=26](../2027-01-01-fano-four-at-a-point-26-total/), [h≤28 at F=25](../2027-01-01-f25-strong-pairs-28/), and [h≤floor(3F/2)](../2027-01-01-fano-strong-degree-three/) otherwise. At F=26 the right hand side is at least 1586364, exceeding 661·2399. Equality at 662 needs F=26 and leaves at most 1774 for the excess terms. At F=25 the lower bound is 1592408, leaving just 528 at 664, so there N=0 and D≥138. For F≤24 the previous lower bound 668 still applies. Without 026 at N=61, [F=8 and h=0](../2027-01-01-ordinary-star-restrictions-661/), leaving 7703. In each indicated case Q=0 is compulsory since one missing direction costs 9506.

## Replay

Run `python3 -IBu verify.py` (Python 3.10+, GNU C++17 with libstdc++), then `python3 -IB prices.py`. The former rebuilds all data in a temporary directory; the latter checks every coefficient and the integer frontier. No downloaded case files, graph sample or optimizer is required.

