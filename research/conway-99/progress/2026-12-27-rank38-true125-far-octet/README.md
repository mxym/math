# A far octet on one signed square: twelve rank-38 Gram types, one physical charged field, four paid caps

Zhang, Yongxian

Use the physical rank-38, six-dimensional square-discriminant residue space over F7 for **neutral** integral fields, with the ordinary products reduced modulo seven (as in the [clean-edge proof](../2026-12-27-rank38-clean-edge-seventeen/)). Consider eight distinct genuine 125 fields using the same oriented actual square. Call its nonadjacent positive roots p,x and the two common negative gates m,n. A gate need not be clean for this result; in particular the eight fields may choose different clean gates or be clean at both. Write d(i,j)=||Y_i−Y_j||² for the **squared** distance. There is a dichotomy:

* Some two fields have d(i,j)≤38; or
* Among all 28 distances, the excesses a_ij=(d(i,j)−40)/2 form just **twelve possible unlabelled weighted graphs**: one at total weight h=2, three at h=3, eight at h=4. In each case all eight fields jointly determine **a single genuine physical field of type 337, 335, 333 respectively**. All four distinct ordinary triangle caps of the four square edges must receive a negative mark, supplied by an actual member of the octet.

This is a necessary restriction, not an assertion that any of the twelve configurations extends, nor a bound of seven on square occupancy. The case of a pair at squared distance ≤38 remains. In the two rank-38 no-230 supports of the fourth branch, the previously established [clean square demand](../2026-12-27-true125-clean-negative-square/) forces at least one occupied eight-field key, but does not determine which side of this dichotomy occurs.

## The complementary field and paid caps

Set P={p,x}, M={m,n}, D_R=Σ_(v in R) (3I−A)e_v and S=ΣY_i. Put
```
T = S − 2D_P + D_M + 1 .
```
Here 1 is the constant vector. T has charge −3 and sum 33, with T(p)=T(x)=1 and T(m)=T(n)=0. Station norms are 23, products are 2−7A_uv off the diagonal, and a station's product with a charge-q field is 7y_v+2q. Consequently
```
T²=S²−439=1161−Σ_(i<j) d(i,j) ≥33 .
```
If all distances are at least 40 they are even, h≤4, S²=480−2h and T²=41−2h. The F7 argument below excludes h=0,1. Thus the only possible costs are 37,35,33. A negative entry ≤−2 is impossible by the integer defect ΣT_v(T_v−1)/2≤2. At a positive double v, subtracting d_v gives charge −4 and square at most 37+23−2(14−6)=44, yet with a negative entry at v, impossible. A larger positive entry already exceeds the defect. Therefore T is signed-unit, with 4−h negative sites and 37−h positive sites; −T is the naturally signed 337,335,333. Every member has the individual product
```
Y_i · T = 3 − Σ_j a_ij.
```
Indeed Y_i·S=60−Σ_j a_ij, and Y_i·(−2D_P+D_M+1)=−57.

For any square edge, its unique cap c is outside Q and touches exactly its two endpoints in Q (either extra root would give a third common neighbor for an opposite pair). The four caps are distinct by the same test. At each, T(c)=S(c)+2. Since T(c)≤1, S(c)≤−1, so **at least one field actually marks that cap negative**; more precisely the net negative mark count is 2−T(c). The incident negative gate and this cap form an actual negative edge capped by the incident positive root. No single field is asserted to pay all four. A source which has no negative-neighbor gate on this square cannot pay. If all eight sources are on the proven extremal two-clean-square shape where each singly dirty gate has negative degree one, at least four different sources must contribute. That final implication is conditional on this extra source hypothesis.

## Modular list and what a repeated row really means

Take x_i=Y_i−d_m. These are genuinely neutral fields; their diagonal products are 58 and off-diagonal products 58−d(i,j)/2. Thus their full 8-by-8 modular Gram is
```
G = −I + 3J − (a_ij)      mod 7       (a_ii=0).
```
It has rank at most six; if rank is six, its nonsingular six-dimensional part must have square determinant. This uses **all eight charged sources** by subtracting the same station, not only seven differences. Enumerate all edge multisets of weight 0,1,2,3,4 on eight labels, allowing integer weights, and divide by relabelling (isolates implicit). The exact second checker included in the code rediscovers the labelled counts by summing orbit-stabilizer sizes. Counts before and after the necessary rank/determinant sieve:
```
h                       0     1      2       3        4
all labelled            1    28    406    4060    31465
retained                0     0    210    2156    17045
retained unlabelled     0     0      1       3        8
```
The verification output records one explicit edge list for every survivor; a repeated edge denotes weight two. At h=2 the excess graph is two disjoint edges. Its residue rank is six; both indicated pairs have identical residue vectors (therefore their actual neutral differences have square 42 and zero residue). At h=3 the rank-six possibilities are K3 and P3+K2, each with an identical residue pair; the third is 3K2 of rank four. At h=4 there are six rank-six and two rank-four layouts. Among the rank-six layouts the sole one with no identical residue pair is a five-vertex path (and three isolates); its complementary field is a genuine 333. Equal rows at rank six are equal vectors because the span is the whole nondegenerate physical residue space. We **do not** automatically treat equal rows at rank four as equal vectors, do not identify a square-42 difference with a particular triangle construction, and do not claim sufficiency of any retained Gram.

## An all-rank nine-source bound and its actual short-pair debit

For **any nine** 125s on that oriented square, put R=ΣY−3D_P+D_M+1. It has charge −4, square ||ΣY||²−543, and entries −1 at p,x and +1 at m,n. Since its coordinate sum is +44, the two negative singles force R²≥48. Hence the 36 squared distances sum to at most 9²·25−591=1434, less than 36·40. No nine on the same key can all be mutually far, regardless of rank or clean gates. At equality −R is a genuine 448 with positive pair p,x and both common gates negative.

Given a retained rank-38 far octet of weight h above, any ninth source on its key must satisfy Σ_(i in the octet)(40−d(i,9))≥6+2h. If just one distance to the octet is short (≤38), that distance is at most 34−2h: 30,28,26 in the three cases. If all eight distances to it are at least 38, at least 3+h of them are 38. This prices a ninth source, not a proof that it cannot be present.

## Other genuine boundary prices on the same physical key

For a triple of sources let V be their sum. V−D_P has charge one and square V²−58, so V²≥79. Equality issues a genuine 121 which is negative on both gates and zero on p,x. For a common clean gate m its two positive neighbors in this 121 are precisely the two triangle caps of mp,mx; the 121 and the marked gate then recover the unordered square. This is uniqueness of the key, **not uniqueness of its source triple**.

For any four sources, V−D_P+D_M has charge four and cost V²−84. Its values at m,n are both +1, so V²≥132. Equality necessarily issues one true 448 with positive pair m,n and both common neighbors negative. Its positives recover the key; at a common clean gate its only zero neighbors are the two ordinary caps on its two positive-root edges, which are nonadjacent in its matching link. Thus this positive is not paired in the [448 inverse ledger](../2026-12-27-true448-common-zero-inverse/); if both gates are clean for all four, neither positive is paired. Again an inverse count of distinct decompositions is not claimed.

Use Python 3, no dependencies: python3 -IB verify.py. The verifier checks all small matrix forms with exact arithmetic, all weighted orbits, duplicate-row conclusions where applicable, and the direct station-norm identities used above.