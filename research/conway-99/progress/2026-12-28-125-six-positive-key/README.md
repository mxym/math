# Six positive stations determine a genuine 125 if an edge is present

Zhang, Yongxian

For any SRG(99,14,1,2), fix a six-set S. At most **one** genuine charge-one norm-25 field contains S in its positive shore if S contains an edge. If S is independent the bound is **13**. Both statements concern actual physical stations; no rank or palette assumption is made. The 13 is an upper bound, not an assertion that this many completions exist.

The positive shore of a genuine 125 Y is a matching with isolates, seven vertices, at most two edges. Its 18 negative vertices have induced maximum degree two. The equations are AY=-4Y-2 and sum Y=-11. Thus every negative sees between two and four positive stations, and every zero sees at most three (the [zero-centre conservation identity](../2026-12-27-125-zero-centre-graph/)). We may assume S induces a matching of e=0,1,2 edges. The [seven-positive inverse](../2026-12-28-125-positive-shore-unique/) (commit 4dd630ff251b928332bcebd6a76fd5129ea4e4c1) shows that **different fields through S have distinct seventh positives**.

**Separation.** Two such distinct fields have squared distance at least 20. Indeed, in [all-pairs transfer, Eq. (3)](../2026-12-27-true125-all-pairs-clean-transfer/), take t=1. Write Δ=Y−Y', j=sum|Δ|/2 and r for the number of double coordinates. Here r≤2, because the only possible crossed positive sites are the two distinct seventh positives. The quadratic distance is 2j+2r and the integer field Q=(Y+Y'+(3I-A)|Δ|)/2+1 has charge j−8, norm 116−29j+2j²−14u−4r for a nonnegative integer u (mean of the two weighted internal-edge totals of Δ). This equality does not presume a clean common vertex. For 14≤2j+2r≤18, the only options have j between 5 and 9. For j=5,6,7,9 the maximum norms even at r=u=0 are 21,14,11,17 respectively, below the charge floors 33,22,21,21. At j=8 the norm is 12−14u−4r, either negative or 4,8,12, hence never the norm of a neutral field. Here the absolute charge c has floor 11c by integrality and |sum X|=11c; the absolute-unit-charge floor is 21 and nonzero neutral floor is 14 (the latter also applies to Δ). Thus all smaller separations are excluded.

**A center shared by every completion.** Set d_i=(3I-A)e_i. With the 2e matched endpoints placed first, the following scalars define c=(sum_i u_i d_i + B·1)/D, taking u_i=p on a matched endpoint, q elsewhere:

|e|D|p|q|B|R²=25−c²|
|--:|--:|--:|--:|--:|--:|
|0|33|10|10|3|106/11|
|1|34|15|10|4|132/17|
|2|7|3|2|1|6|

In fact the Gram matrix of these seven vectors has diagonal 23 on the six stations, off-diagonal 2-7[i~j], last column −11 and last diagonal 99. Each Y has inner products (9,9,9,9,9,9,−11). Multiplication shows c has the same products and c=1 at every vertex of S. All completions have ||Y−c||²=R². If there are m distinct completions and L=sum Y, the elementary sum-of-squares identity gives

    ||L−m c||² = m² R² − sum_{i<j} ||Y_i−Y_j||² ≤ m²R²−10m(m−1).

**A physical integer lower bound.** Each of the 93 exterior stations v has a mask M of its neighbors in S, H=|M|, an indicator t that it is one of the m distinct seventh positives, and n fields in which it is negative. Thus L(v)=f=t−n. Take 0≤n≤m−t and t in {0,1}. Necessarily H≤4. For t=1, H≤1 and M contains no matched endpoint. If H=0, no completion sees enough positive neighbors for this site to be negative, so n=0. If H=1, each field in which v is negative must have its own seventh positive adjacent to v; only thirteen neighbors lie outside this single S neighbor, so n≤13. If H=4, v cannot be positive or zero, hence n=m. The individual squared contribution times D² is (Df−m(B−sum_{i in M}u_i))².

The multiplicities of these local types have exact linear margins. Number of stations: 93. Individual mask margins: 14−deg_S(i). Pair margins: 2−[ij an edge], since a matching has no internal common neighbors. The f margin is −17m. Its six neighbor margins are m(−6−deg_S(i)), subtracting the positive neighbors inside S from (AY)(i)=−6. Finally sum t=m. There are 30 equalities.

The accompanying standard-library verifier gives explicit integer prices for these equalities. For **every** permitted type, cost minus its priced column is nonnegative. Summing across the 93 actual vertices and dividing by D² gives the table below; no LP solver is needed to verify. The upper bound is the centered distance bound above.

|e|m|checked types|lower|upper|
|--:|--:|--:|--:|--:|
|0|14|710|822/11|756/11|
|1|2|148|256/17|188/17|
|2|2|144|18|4|

All gaps are strict, so such a subfamily cannot exist, and neither can a larger one. As a global key identity, writing A_i for the number of genuine 125 fields with i positive edges, their one-edge six-subsets are **5A_1+4A_2 distinct sets**, and their two-edge six-subsets are **3A_2 distinct sets**. These receipts do not by themselves exclude either support. Run `python3 -IB verify.py`.
