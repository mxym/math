# Whole-graph same-residue demand and native diagonal uniqueness for true 337 pairs

Zhang, Yongxian

At rank 38 let B count physical positive-charge true 337 fields: each b has two positives and 35 negatives, coordinate sum −33 and squared norm 37. The corrected original six-space residue of b−3d_s has square 5; the class does not depend on s. For example for positive s, b·d_s=13 and (b−3d_s)²=166≡5. There are 16856 possible directed residues (also see the exhaustive finite-space count in 2026-12-21-rank38-ten-noncoeligible-337.md). Use the native charge-zero minimum: no native norm-14 vector at rank 38 (C014=0); this is not an assertion G014=0. Two distinct fields in the same residue bin give an original/native neutral difference, of squared cost divisible by fourteen. Its half-distance is at most 41 since b·c≥−4. Thus the only four possibilities are r∈{14,21,28,35}, giving native 028,042,056,070. They need NOT be signed-unit when the positive pairs differ; no assumption that the sites are shared.

A subset of one residue bin with no pair of half-distance ≤28 must have every pair at 35. Center the b's by adding 1/3 on every site: squared norms 26 and unchanged differences. For m such vectors the sum of unordered squared distances gives 35m(m−1)≤26m², hence m≤3. Using β(n,k)=k C(floor(n/k),2)+(n mod k)floor(n/k), plain equalization across all bins proves
```
number of actual unordered same-residue true-337 pairs ≥ β(B,16856);
number of these with native cost 28,42,56 ≥ β(B,3·16856).
```
For the second row use Turán at each bin (or in the whole disjoint union of the corresponding graphs, whose independence number is ≤3·16856). At B=100000 the two bounds are 247160 and 49432. The second is part of the first, and neither is added to a separately selected rooted or positive-pair forest.

**Global equal-direction bound, with all possible doubles.** Fix the sign of any actual h=b−c of cost 2r (not necessarily native). Let I be all its singleton sites, d the number of double sites of either sign combined, and k the common positive count of b,c. At a double, (b+c)/2 vanishes. At a singleton its value is −1/2 unless an endpoint is a positive and the other zero; exactly 4−d−2k singleton sites A have mean +1/2. Each of the k common positives P lies off supp(h). Let W consist of all common negative sites, also outside supp(h). Write 
```
(b+c)/2 = −1_I/2 + Y,       Y=1_A+1_P−1_W.
```
Since |I|=2r−4d and the mean's squared norm is 37−r/2, one has |W|=37−r+d−k. Thus Y has 4−d−k positive sites, of which only k are outside I; its squared norm is 41−r−2k. For another oriented receipt (b',c') giving exactly the same h, its Y' can meet Y with signs opposite only at the k+k' possible outside-I positive sites. Subtracting the two means thus gives, on putting t=||b−b'||²/2,
```
2t=||Y−Y'||²≤(41−r−2k)+(41−r−2k')+2(k+k')=82−2r.
```
If r=35 (native 070), 2t≤12, so no second receipt in the entire graph; this also applies to a nonnative h at the same norm. Reversing the sign labels the same unordered pair. If r=28 (native 056) and both receipts lie in the same directed b-residue bin, the cross difference b−b' is native of half-cost ≤13, below the native half-minimum14, so there is at most one such receipt in that bin for each unoriented h. At r=21 (native 042) with repeated receipt in the same bin, all cross differences among positive endpoints have half-cost at most 20 and therefore, if distinct, exactly 14: every pair of receipts for the same oriented 042 there spends an actual native 028 direction. These equal-difference statements permit doubles or disparate positive pairs. They bound particular physical expenditures, not the entire source shells or all of rank 38.

The stated finite integer maxima or balanced pair totals were independently evaluated by direct arithmetic.
