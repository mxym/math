# Higher paired-mode closed-star expansion

Zhang, Yongxian

Suppose an induced station set Y of an SRG(99,14,1,2) contains the entire support of a true signed unit-123 field s (six independent positive sites and seventeen negatives spanning exactly one edge), and contains the closed star of some vertex. For 10≤k≤18, if Y supports at least k linearly independent genuine −4 eigenvectors and at least k−7 genuine +3 eigenvectors, then **|Y|≥2k+26**. This is a threshold for simultaneous support of both mode families in the stated signed, closed-star setting, not an unconditional rank bound or a proof of nonexistence.

**Physical consequence.** In the selected E=C=212 single-anchor rank-42 subcase with native |X|=36 and seven independent negative modes, let t=4 and F the four ordinary negative sites. For every native vertex x put D_x=(N(x)∩O)−F and g_x=1_(N(x)∩O)−1_F. If g_x over a collection of these vertices have linear rank d with 3≤d≤11, then **|⋃D_x|≥2d**. The same conclusion for d=1,2 follows from the previously published 8,9-mode signed closed-star thresholds. For the proof, X∪F∪⋃D_x contains the signed support, and the complete star of any x in the nonempty collection. The [paired footprint projection lemma](https://github.com/mxym/math/commit/9cc7654172ab091f3b26c4deaa71bd4bc8afac68) supplies seven plus d genuine −4 modes and d genuine +3 modes supported there, because all g_x belong to B(1_X^⊥). Consequently its 40+|⋃D_x| sites must number at least 40+2d. No permutation lifting an automorphism to the whole graph is assumed.

**Proof of thresholds.** Enlarge a smaller witness to n=2k+25 vertices, preserving all assumptions. Apply the exact rational spectral and signed-star bounds in the [previous full-star ladder](https://github.com/mxym/math/commit/e2cb01d88992227b7ffa87258f5d6d17317d78f9), now also retaining j=k−7 localized +3 modes. The complement has at least max(0,45−n+j) minus modes and max(0,54−n+k)+1 plus modes in this range; the affine offset comes from the full star. The same star gives the open-pair floor R≥99−n. The 14 neighbors of the star center span seven independent edges; hence T≥7. Summing the remote-vertex neighbor/triangle lower bound of that ladder gives 2e−2n−12≤7(n−15)+3(T−7). For every permitted (e,M) use the same rational spectral upper limit on T with k and j specified, and retain the greatest T cap at fixed e (a safe relaxation); upper-bound edges by the maximum of the three signed-center caps. The nontrivial remaining Ritz eigenvalues of a principal block lie in [−4,3] after the Perron root by interlacing. Both average degrees are at least 4 in all cells sent to the Perron interval verifier, as checked by exact arithmetic. The public two-sided trace-4 moment checker enumerates all admissible degree-square sums M and induced square counts c against both Y and complement; no walk, station or floating point exclusion is needed.

|k|n|edge upper cap|tested (e,T)|remaining (e,T,M,c)|
|--:|--:|--:|--:|--:|
|10|45|170|245|0|
|11|47|184|239|0|
|12|49|198|239|0|
|13|51|213|253|0|
|14|53|228|273|0|
|15|55|243|316|0|
|16|57|259|387|0|
|17|59|276|517|0|
|18|61|294|699|0|

Recompute using Python standard library only: `python3 -IB verify.py PATH_TO_2026-12-26-all-minus4-six-at-least33 PATH_TO_2026-12-27-fullstar-open-ladder [min_k max_k]`. The optional inclusive windows 10–12, 13–15, 16–17 and 18–18 are disjoint. All counts and emptiness are asserted; no optimizer or precomputed spectral list is accepted.
