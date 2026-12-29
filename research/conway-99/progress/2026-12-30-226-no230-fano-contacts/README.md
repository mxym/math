# No common-positive Fano pair of genuine 226s without genuine 230

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2), let P7 count unordered pairs of genuine charge-two norm-26 fields sharing at least one positive and differing by squared norm fourteen. These are **exactly** the extreme, unoriented, physical Fano/018 contacts of the previously published mass-two classification. Consequently P7=0 whenever there is no genuine 230, at any rank and without a restriction on 026. Even with 230, the three positive vertices in any such source are pairwise nonadjacent and have no common neighbor. In particular no two genuine 226s sharing a positive and any common cap of their two positive pairs can be an s=7 source. These are consequences joining earlier physical theorems; no new classification of the two shells is required.

**Both maps and their scopes.** Each genuine 226 has exactly two positives, which are nonadjacent. The [full-positive-shore theorem](https://github.com/mxym/math/commit/e3967acf397abde42eb85f1161c44bf72d200dd2) excludes a Fano difference when both positives agree. Otherwise let p be the common positive, q,t the two private positives and F the unoriented Fano difference with shores A,B. By the [Hoffman-to-018 inverse](https://github.com/mxym/math/commit/3759e857e44884a5008ba2ae9b4c0e1e598d7b31), the oriented transfer U has as its positives q in A, t in B, p in the bright exterior and six sites among the 15 Fano blinds D. Its nine negatives are bright. Thus the sum of U on the *union* of A and B is +2, not the signed inner product with the Fano field. This is exactly an extreme contact. Conversely orient an extreme U by this positive mass. The [published extreme-contact decomposition](https://github.com/mxym/math/commit/7be566da126de6f3432f16899debbcd02a598a21) gives precisely the same three sites and six blinds; subtracting the negative-shore support indicators in the following actual pair recovers both mothers:
~~~
             { U − 1_(A union D),   U − 1_(B union D) } .
~~~
The positives are respectively p,t and p,q. The difference is the Fano up to orientation. The initial Fano difference fixes the axis; the two original mothers and its two physical Hoffman shores fix U, and switching names just permutes the two outputs. Thus the identification counts the actual unordered sources once, with no assumption on their two zero/negative caps.

The [six-blind theorem](https://github.com/mxym/math/commit/7183286285348ad118f86cb4e72d295001c3e279) gives q nonadjacent to t and no exterior height-three station for U. No station on its independent positive shore can neighbor the three positives p,q,t. Could a site on its negative shore see all three? The same six-blind theorem excludes this too: a negative meeting p,q,t is Fano-bright (all U negatives are), has four U-positive neighbors and hence needs just one of them in the six D-positives. Its two other neighbors in D must be among the three D-neighbors of p, since the rest of D outside the six positives is U-blind. This site is adjacent to p, so the two common D-neighbors would violate lambda=1. Thus no graph site, whether U-zero or U-nonzero, can see p,q,t. This last negative-shore argument is essential: the absence of exterior height three alone would not prove the cap claim.

Let N0 count genuine unoriented 018s with no exterior height three, F the unoriented Fano population, and B0,B1 genuine 230 fields with respectively zero or one positive edge. The [all-rank uniqueness on an unoriented 018](https://github.com/mxym/math/commit/d5528875f9ceff401b556578ba45cdb721419fc2), the six-blind flag bound, and the [actual pair-230 injection](https://github.com/mxym/math/blob/2a1b5ab8590a566143c4d28e16e0f8169b38c87d/research/conway-99/progress/2026-12-24-extreme-fano018-pair230.md) now give
~~~
           P7 <= min(N0, 84F, 12B0+6B1).
~~~
The last construction explicitly gives two distinct signed-unit 230s of mutual inner product 23. In its notation y=Adj 1_(U-positive)−3 1_(U-negative)−1 has norm 36, is −1 on fourteen sites of each physical Hoffman endpoint C, and is zero on its others. Thus −y−1_C has norm 36+22−28=30, charge two and all unit values; the two endpoint choices give different fields. The upper bounds price the same events, not independent supplies. In particular the physical absence of 230, not just the absence of its positive edges, kills the complete P7 bank. This need not kill pairs having **no** shared positive, or larger half-distances.

**Consequences at low N on the rank-38 six-marker L+226 support.** Let N be *all* genuine unoriented 018s. Reuse the original all-field 226 lower prices and [positive-root sphere bounds](https://github.com/mxym/math/commit/3759e857e44884a5008ba2ae9b4c0e1e598d7b31), together with the [root-weighted total-pair formula](https://github.com/mxym/math/commit/459eba379d8986fe7e0fccf90afba0e0f6a32641). No c1-only, zero-cap, direction-retention or saturation premise enters. All counts below are lower bounds on non-Fano pairs sharing at least one positive:

|N upper cap|true 226 lower bound|half-distance cut|disjoint pairs|distinct pairs (need not be disjoint)|
|---:|---:|---:|---:|---:|
|500|7944|16|1027|2054|
|500|7944|17|2933|11358|
|500|7944|18|3601|38603|
|550|7660|16|885|1770|
|550|7660|17|2791|10506|
|550|7660|18|3459|35763|

At cut 16 only 9,10,11,14,15,16 remain: 8 and 12 would be the absent truly unit 016/024, and a nonunit at 13 would produce absent 121, while true 026 is absent. The demand is not for 9 alone. Distinct-pair totals divide the available *root-weighted* bounds by two and round up, since a pair with two common positives is counted twice. These are not in addition to the disjoint-pair bounds. No entire marker support or interval of N is excluded here.

Run `python3 -IB verify.py` for the integer checks (the geometric input results are explicitly linked above).
