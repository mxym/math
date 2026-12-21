# Negative pentagons with both roots hit: the 337 to 135 flag transfer

Zhang, Yongxian

Work graph-wide or in one fixed maximal seven-extension, with no unit026 in the chosen scope. A negative pentagon means an induced C5 on entries −1. Let C5_both count marked 337 pentagons to which each of the two positive roots has at least one contact. Write U135,U121 for the true unit populations and t3(v) for the number of negative triangles of a unit135. Then
```
                 5 C5_both + 3Σ_(unit135 v) t3(v) ≤ 19 U135 + 180 U121 .
```
This is independent of rank and of any assumption on the negative triangle count of 337.

## Isolation of exterior contacts on a 337 pentagon

Let C be a negative pentagon of b. An exterior negative hitting two adjacent corners forms a negative triangle sharing an edge. Reflect at that triangle to −b−1−D_T, which is again genuine337. The other three pentagon corners form a three-path. Its two endpoints touch T, becoming the two positives. Its center must miss T (else it becomes a third positive), so it is their common zero, which transfers to eligible 026 by the [026–337 transfer](2026-12-20-unit-26-37-transport.md). This is excluded. An exterior negative hitting two nonadjacent corners instead gives a tight six-set of seven edges of shape θ(2,2,3). Indeed there can be no third contact without an adjacent pair, because C5 has independence number two. This shape is excluded by the [tight-six classification](2026-12-20-conway-337-negative-density/SIX-ONE-SHAPE.md). Thus each exterior negative hits C at most once.

## The flag involution and edge packing

Use R_C(f)=−f−1−D_C for D=3I−A. On C it preserves value −1, since D_C=1 on C. Outside C its value is −f_i−1+d_C(i). We have ||D_C||²=85. If f=b is 337 then R_C(b) is charge one of norm 70+85−120=35. When both roots hit, its entries are never below −1: this uses the formula separately on old negatives, zeros, and the two old positives. Therefore the raw field is either unit135 (cell 00) or exactly one positive double and no negative double (cell 01), by the [double-profile census](2026-12-20-conway-135-double-profile/README.md) (cell 02 empty).

Conversely R_C of a raw135 with a negative pentagon is charge three of norm 112+85−160=37, hence genuine337. If the raw135 is in cell 00 or 01, it has no negative double; then any reflected positive has a contact to C by the exterior formula. This proves the exact flag bijection between C5_both and all negative pentagon flags in the two 135 classes.

In fact for any raw135 f with a negative pentagon, each exterior **negative single** site hits it at most once, because otherwise the true reflected 337 has a positive double. Apply this to intersections of two negative pentagons Q,C of f. If 2≤|Q∩C|≤4, every consecutive outside block of Q must have length at least two (a singleton block would hit two C sites). With intersection size four this is impossible. With size three the sole outside block has length two, and its two adjacent endpoints reflect to adjacent 337 positives, impossible. With size two the outside block has length three (the common vertices are adjacent); its endpoints reflect to the two positives and its middle must miss C, becoming their common zero and forcing 026. Distinct induced pentagons cannot share all five vertices. Thus they intersect at most once and are edge-disjoint in both 135 classes of interest.

For a genuine unit135 let e=e(P). From the three eigenfield rows, the sums of the numbers of positive neighbors over the positive, negative, and zero sites are 2e, 72+2e, and 96−4e, respectively; the three group sizes are 12, 23, and 64. Count common-neighbor witnesses for pairs of positives. On the positive and zero groups use binom(k,2)≥k−1, and on the negative group use binom(k,2)≥3k−6, valid on integers. Their total is at least (2e−12)+(78+6e)+(32−4e)=98+4e. The exact budget is 132−e, so e≤6. A unit135 therefore has 13+e≤19 negative edges. Its negative triangles are isolated by [the 135/234/444 triangle switch](2026-12-21-triangle-switch-moments-sharpened.md), hence disjoint from its pentagon edges. So 5t5+3t3≤19 per unit135.

For a raw135 of cell 01, use the no026 positive-double classification in the [raw 135 positive-edge budget](2026-12-21-135-raw-positive-edge-budget.md). Subtracting at its +2 site x gives the positive-only raw026 class: an old +2 site a adjacent to x drops to +1 when adding back d_x; the remaining eight +1 sites are independent, miss a, and miss x. Thus in f its nine ordinary positive sites are independent and the +2 has exactly one positive-single neighbor a. The ordinary positive vertices have a total of 8+8·6=56 negative neighbors (weighted positive contact degree two at a, zero at the other eight), and x has eleven negative neighbors by its eigenfield row. The 22 negative singles therefore have total internal degree 56+2·11−2·22=34, so e(N)=17 and t5≤3. The profile census gives exactly 12U121 such raw01s under no026. The exact flag correspondence now gives the displayed inequality.

Combining with the independent [triangle balance](2026-12-21-triangle-switch-moments-sharpened.md) 11J=Σ_135 t3+Σ_234 t3 and the [height-four triangle price](2026-12-21-height-four-020-234-injection.md) Σ_234 t3≤6U234−15U121−2H yields, in the same no026 scope,
```
         5 C5_both + 33J + 6H ≤ 19U135 + 18U234 + 135U121 .
```
Here J counts charge-four norm44 fields, and H counts the oriented independent-shore height-four 020s. The 135 pentagon transfer itself neither uses this external triangle price nor concerns five-cycles missing one root; it does not force that any pentagon or triangle exists.
