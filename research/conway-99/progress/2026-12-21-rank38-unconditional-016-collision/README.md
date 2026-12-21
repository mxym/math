# A graph-wide norm-16 collision bound without assuming norm 18 absent

Zhang, Yongxian

Write N16,N20 for the actual oriented integral neutral fields of squared costs 16,20. Both are unit by the short cost bound. H2 is the number of oriented two-cube shadows of the actual norm-16 graph-wide shell, with H2+3H3=N16. It is not a count inside a chosen maximal extension. At rank 38, without any shell absence,

    52 N16 + 12 H2 <= 83160 + 9 N20.

The same formula holds at ranks 40 and 42 with coefficients 5 and 1 instead of 9. The corresponding Fano term of the older no018 version is NOT included here. These are necessary inequalities, not exclusions of these ranks.

**Why the absence can be removed.** The rank-free overlap proof in [norm16-packing, A bound on the overlap of two norm-sixteen vectors](../../unpublished-neighbor-sieve/norm16-packing.md#a-bound-on-the-overlap-of-two-norm-sixteen-vectors) shows that distinct 016 fields cannot have dot product seven, even in a graph with true 018s. In fact a product >=4 implies the difference is unit (norm <=24); if the two same-sign overlaps have sizes c,d then a size >=4 forces the other to be >=4, leaving only (4,4) at product >=7. The tight-kernel, unit and cube results are on actual fields, not rank-specific residue representatives.

Here are the two uses. Use the bad-root charging argument of [the nine-collision certificate](../2026-12-21-rank38-337-collision9/README.md), **without reserving any Fano flags**. At each of the 99 roots there are 280 independent triples in its link. A chosen charged good/bad or same-missing-center bad/bad pair has dot at least 6. Dot 8 makes the common cube contain the root, all three link sites and their three centers, so both triples would be good. Dot >=9 is impossible. The unconditional overlap theorem excludes dot 7, so every charged pair has dot 6. Its three common negatives force the charge root uniquely: two vertices cannot share three neighbors. The graph-wide number F of good-occupied flags is 12N16+4H2 by the physical C8-deck correction. Sum 3 times the good occupancy plus bad multiplicity across all flags. If good-occupied, charge every bad field to a chosen good one there; otherwise keep one per missing center and charge all extras. There are exactly 16N16 bad incidences, so the number C of charged unordered signed pairs satisfies 3F+16N16<=83160+C.

For the second use fix an orientation d of a norm-20 line. Consider decompositions d=a_i+b_i into an unordered pair of norm-16 fields. Cross products of summands in distinct decompositions are at most 7: product 8 would give a norm-16 difference with three distinct positive-dot-eight partners, impossible for the surviving C8 deck, as in the nine-collision paper. Product 7 is again unconditionally forbidden, for the SAME ordinary physical overlap reason, not by assuming no 018. For w_i=a_i-d/2, the two cross products with the other pair are 5 +/- w_i.w_j. Thus |w_i.w_j|<=1. The vectors w_i/2 in the native orthogonal quotient at 7 have norm 1 and mutual products 0,+2,-2. From this point the two pinned clique scans and determinant argument in the nine-collision paper are unchanged: at ranks 38/40/42, m<=9/5/1. Each decomposition contributes at most two signed charged pairs with difference +/-d; there are N20/2 absolute lines. Substitute the result in the preceding flag count.

**Physical rank-38 consequence.** Z is true oriented neutral 018, U true oriented neutral 026 (not the raw norm-26 mass), B true charge-three 337, all graph-wide. Without any type absence, the original chart gives
```
Z+U+B >= 285355/52, hence >=5488.
8Z+U+B >= 570710/13.
12Z+U+B >= 1669640/27, hence >=61839.
27Z+U+3B >= 15593633/116, hence >=134428.
```
The first proof uses only 24 positively weighted rows and NO added equality. At Z+U+B=5488, the second bound forces U=B=0 (otherwise 8Z+U+B<=8*5488-7); the first positive coefficient 1/2 on 2772−N121 then forces N121=2772. These exceptional requirements have not been realized by a graph.

Run `python3 verify.py rank38-135040-transfer-reduced.json.gz public-unrestricted-colored-cover/replay.tar.gz` (second input also accepts its extracted certificates.json.gz). Both sources are pinned by digest. The replay uses the canonical original nonnegative rows, unconditional colored fan sources only, the unconditional N016 and N121 caps from the preceding three-shell paper, and the newly justified row with the nonnegative H2 term dropped. No conditional shell equalities or measures occur.
