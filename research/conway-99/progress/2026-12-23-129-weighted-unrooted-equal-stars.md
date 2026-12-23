# At least 87,642 different true-129 pairs have a shared isolated positive star

Zhang, Yongxian

On the rank-38 remaining seven-type face (no genuine 018, 026, 024, 228 or 230), take actual charge-one signed-unit norm-29 fields, with their literal signs. Let U count fields, I count their isolated-positive-root flags, and X count unordered pairs of *distinct* fields agreeing on the entire signed star at at least one common isolated positive. Then
\[
 X\ \ge\ \frac9{40}U+\frac38 I-\frac35\cdot297297
 \ \ge\ 87641.7,
 \qquad\text{so }X\ge87642 .
\]
This counts physical field pairs, once each, not orthogonal directions or residual classes. The lower bound improves the plain 293572/5 counting argument. It neither counts vertex-disjoint pairs nor excludes the face.

Inputs: the whole-face histogram gives U≥197529, I≥590869, and a true 129 has a matching and isolated sites on its nine positive vertices. The five-common-root theorem says that a pair contributes to at most five bins, and a pair contributing to five must consist of two fields with *independent* positive shore. In particular a field with k isolated positives can occur with the same partner in at most m(k) bins, with the table:
| k | m | b_m | k b_m | 9/40+3k/8 |
|---|---|-----|-------|-----------|
|1|1|3/5|3/5|3/5|
|3|3|7/15|7/5|27/20|
|5|4|17/40|17/8|21/10|
|7|4|17/40|119/40|57/20|
|9|5|2/5|18/5|18/5|

There are K=99 binom(14,6)=297297 bins, one for a vertex and the six negative sites specified in its link. A field contributes once for each of its isolated positive roots. Set
\[
 b_m=\min_{s\in\mathbb{Z}_{\ge1}}\left(\frac3{5s}+\frac{s-1}{2m}\right).
\]
The displayed finite values follow from consecutive differences \(1/(2m)-3/[5s(s+1)]\): minimum at s=1 for m=1, at 2 for m=3 or 4, and at 2 and 3 for m=5. In a bin containing s fields, sum the defining bound for its s participating fields i with m_i=m(k_i). This gives
\[
 \sum_{i\text{ in bin}} b_{m_i}
 \le 3/5+\sum_{\{i,j\}\text{ in bin}}
             (1/m_i+1/m_j)/2 .
\]
For an empty bin it holds as well. On summing, an unordered pair shared at t roots has total pair weight \(t(1/m_i+1/m_j)/2\le1\), since t≤m_i and t≤m_j. This is crucial: repeated roots cannot be counted as distinct field pairs. The left side is Σ_i k_i b_{m_i}; the last table column is a universal lower affine bound, giving the claimed inequality. At the two published integer minima the rational value is 876417/10. The new proof uses no information about three-field multiplicity in a five-star bin.

A separate inventory-sensitive version, not added to the first, follows by replacing the bin allowance 3/5 with 1/3. A field with k≥3 then contributes at least 1 to the total and a field with k=1 contributes 1/3; this is immediate from the same minimum formula. Thus for U_4 the count of fields with four positive edges (equivalently k=1), X≥U−2U_4/3−99099. The physical source U_4≤10G335 yields X≥U−(20/3)G335−99099. This is a symbolic inequality; a numerical improvement via it requires an upper bound on the genuine or raw 335 supply valid on this whole face.