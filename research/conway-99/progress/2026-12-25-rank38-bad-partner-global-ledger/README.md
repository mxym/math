# Retaining bad partners: the actual 337 matching pays for all marked 026s

Zhang, Yongxian

In every rank-38 entry, for every positive nonedge P and **every** family of m genuine 337s at P with b zero-hat (bad) sources, let N_m be its number of real unordered short exchanges (radius at most eighteen). Then
~~~
    N_m ≥ m + b − 19,                 N ≥ B + H26 − 79,002;
   2N_m ≥ 2m + b − 37,               2N ≥ 2B + H26 − 153,846;
   3N_m ≥ 3m + 2b − 56,              3N ≥ 3B + 2H26 − 232,848;
   4N_m ≥ 5m + b − 91,               4N ≥ 5B + H26 − 378,378;
   6N_m ≥ 8m + b − 146,              6N ≥ 8B + H26 − 607,068.
~~~
The right column sums over the 4,158 possible P. The H26 ledger counts marked oriented 026s (a negative three-path component), not the full 026 population; each corresponds to just one bad source, by the [whole-rank transfer](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02). None of these bounds has a bad–bad edge correction. The previous independent-transversal bound t+z≤19 counted at most one bad per component; the new matching bound t+b≤19 counts **both** endpoints of every bad–bad component.

There is an actual stronger exception price. Let K count only those P **whose entire fiber is exactly eighteen all-long sources, exactly one bad**. The second and third pointwise inequalities can be equal only in such a family. Therefore
~~~
   2N + K ≥ 2B + H26 − 149,688,
   3N + K ≥ 3B + 2H26 − 228,690.
~~~
In particular 17K≤B−H26 and K≤H26; each exact fiber uses 17 distinct good and one distinct bad source at its own positive pair. The [real one-bad angle receipts](https://github.com/mxym/math/commit/1200e147951461cf026220051c7c9152f223e0f9) give K≤min(378 U018+168 U014, D6+D4) in their oriented convention. If a P has such a subfamily as well as any additional source it is **not** charged here. No claim of a whole-rank contradiction is made.

## Real partner theorem

Peel vertices of degree at least two in the physical short graph until there are only independent isolates and matching edges. In the remainder let t be the number of components, k its number of double groups, z the number containing any bad, h the number with both endpoints bad. Then b=z+h. Different components are mutually long. Choosing a bad representative whenever possible gives [t+z≤19 and the individual z caps](https://github.com/mxym/math/commit/5755d6e0406e8c3215314f4af7281e6c7a338d4f). Suppose t+b≥20. Keep this transversal and return exactly h'=20−t−z of its bad–bad partners; this is possible because 1≤h'≤h. Rename h' as h below. The resulting real family has m'=t+h, b'=z+h=20−t and exactly h disjoint short pairs, all bad–bad. It is not an averaged transversal.

For a family of m' with b' bads let L(m',b') be the physical balanced four-block upper bound for Σ(r−19) from the transfer above. Its sum of least native weights W equals L_actual+7Q with Q one per r=12..18 and two per r=7..11, so W≤L(m',b')+14h. The universal native lower floors are obtained **without any assumption on the physical distances** by the [rank-38 anchor tables](https://github.com/mxym/math/commit/ffa471f71a9d8a07c3c74b156ec698b245697ecb) and the [fourth short-circle cost checker](https://github.com/mxym/math/commit/2ad21de83e70b1bd8d36b76c9f9c0415609ed3b1) (the native part only). The included program enumerates every 0≤t≤18, 1≤h≤z≤Z_t with z+h=20−t. All but the following seven fail immediately:

|t|h|bad count|m'|L upper|native lower|
|--:|--:|--:|--:|--:|--:|
|12|4|8|16|−26|28|
|13|3|7|16|−13|28|
|14|2|6|16|0|28|
|14|3|6|17|−9|32|
|15|2|5|17|4|32|
|16|2|4|18|16|36|
|17|1|3|18|27|36|

For the first five rows W≤30,29,28,33,32 respectively. At sixteen and these ceilings the [full native reduction](https://github.com/mxym/math/commit/5df4f8c35bc3189956e6075b4cefde40387d2775) has six occupied axis lines, no outsider, and no minority sign: a minority already adds three to the minimum 28. At seventeen the [native W≤33 classification](https://github.com/mxym/math/commit/3c153be6f6eb2e99a09d80f9858573bb4c4a633c) likewise has all six wholly oriented. These anchor statements are about the native weights and hence apply to the **full short-containing family**; none of the later transversal conclusions of those papers is imported. Among fixed, wholly oriented axes the only short physical radii are 12 (different orthogonal lines) and 14 (equal oriented residues), since a native 014 is absent. Thus Q=h, inconsistent with the lower floor in each of those five rows.

In the sixth row W≤44. The [pure native eighteen-point sieve](https://github.com/mxym/math/commit/7d888dce551ff207a700e282b1e69178c2f18013) excludes four/five anchors and allows a six-axis frame with at most one outsider. More precisely the total of the numbers of minority entries and outsiders is at most one at W≤44, and is zero at W≤37. The script checks every signed six-axis allocation and every possible outsider of norm four; in the latter case it uses the majority-oriented coordinates with squared digits 4 modulo seven. Two disjoint early exchanges require at least two disjoint minorities/outsiders since early exchanges are impossible in the wholly oriented subfamily. Hence Q≤3 and W≤37. Now there is not even one such entry, so Q=2, giving W≤30<36.

In the final row the two possible long seventeen-transversals both retain two bads, hence are six wholly oriented axes of sizes 2,3,3,3,3,3 and W=32. Their shared sixteen entries contain all six orientations; the remaining short pair must be late. Then W≤27+7=34<36. In fact this proves that in **any** retained seventeen-component matching there are at most two bad endpoints in total: three would have required a bad–bad switch and a second group with a bad, giving this very reduced eighteen-point family. The conclusions hold for one or two retained endpoints per group; they do not bound an unrestricted group population unless it forms such a matching.

All seven rows have failed. Thus t+b≤19 in every residual matching. There N_m=k and m=t+k. Reintroducing one deleted source increases N_m−m−b by at least 2−1−1=0, proving the first row of the header.

## All-size mixed population table

For additional rows, each matching must also pass the [charged eight-for-eleven physical hat constraints](https://github.com/mxym/math/commit/26b0b4cab0a6bac56fec6c6816c30e611d569983). For each t,k the checker tests the number of actual early (r≤11) and seven switches, but uses a lower-cost bin for every r≥12. For each count of bad–bad, mixed, and bad-singleton groups it keeps the correlated upper bound with twice the expected bad count, which is b+(number of bad singletons). Each radius-seven switch is good at both ends.

A separate physical cut uses **every submatching** of the all-bad-when-possible transversal. Let e denote the total early switches and u the number of these on bad–bad groups. When s extra endpoints are added, of which j come from bad–bad groups, select the latest available partners in both classes. The early count for that choice is exactly
~~~
 max(0,j−h+u) + max(0,s−j−k+h+e−u).
~~~
The whole-native lower floor at t+s must be no larger than L(t+s,z+j) plus seven times s plus seven times this early count. For t≤13 the script conservatively allows all k switches to be early without color or seven restrictions. The printed complete table is an **upper envelope of bad endpoints**, not a list of realized configurations. Pinned-charge replay:

    python3 -I -B verify.py PATH_TO_rank38_charged_eight_for_eleven/verify.py

Each displayed supporting row dN_m≥am+cb−M passes a direct finite maximal check on this table. Restoring a source cannot decrease its slack because 2d≥a+c. For the 2N and 3N rows the only zero residual is (t,k,b)=(18,0,1) and 2d>a+c, giving the strengthened true K price. This is not a disjoint addition of several lower bounds on the same N.
