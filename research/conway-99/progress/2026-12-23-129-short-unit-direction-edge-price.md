# Actual edge-capped prices for repeated true-129 directions

Zhang, Yongxian

Work in the last rank-38 seven-support face. Let ν, D3 and D4 have the same meanings as in the full-repeat low-32 theorem. Remove the at most 2ν vertices covered by a maximum matching of the same-complete-star cost-at-most-46 graph. From now on all source pairs are in the remaining family; in any one k=2 complete signed-star bin there are at most two fields. In particular the root and its six-set R specify at most one unordered cost-50 pair, not just one candidate type of its companion. This independent-bin hypothesis is essential to the inverse bound below.

A rectangle is an unordered pair of different one-common-positive cost-50 source pairs with the same (unoriented) four-double direction h. The two pairs are disjoint since, on a sphere, a fixed endpoint and unoriented nonzero difference determine the other endpoint. Write their two centers m_i, their roots p_i, and their common negatives S_i=R_i∪{y_i}. Then their center difference is a genuine signed unit u of cost 28, 30 or 32. This is the preceding low-32 theorem. For each line {u,−u} choose one orientation once and for all. There is exactly one labeling of the two centers with m_1−m_2=u; p_1 is positive in u and p_2 negative, because a root never lies in the other S. There is no factor two for choosing an orientation of h: its endpoints are unordered.

At p=p_1, u vanishes nowhere in the following count unless the two old source entries cancel. All of N(p) is h-zero, m_1 is −1 precisely on R_1 there and zero elsewhere, while m_2 is −1 precisely on its two S_2-neighbors there (p_2 is not adjacent to p). If l=|R_1∩S_2|, the number of positive neighbors of p in u is a=2−l and the number of negative neighbors is 6−l=4+a. The known arrow classification gives l≤1: when |S_1∩S_2|≤1 this is immediate; even the formerly possible two-site fully exchanged case had l=1. Thus a=1 or 2. Every member of K=N(p)∩{u=−1} belongs to R_1, which has exactly two full edges of the link matching. Write m for the number of edges within K.

* If a=2, the six elements of K give R_1 exactly. This requires m=2 and contributes at most one candidate.
* If a=1, K has five elements and the missing sixth must be a u-zero seat. If m=1, the sixth must be the mate of one of the three singleton seats of K, so at most three choices. If m=2, p has only 14−5−1=8 u-zero neighbors, so at most eight choices. Other m give zero choices.

Conversely no existence is implied: given an eligible p and R_1, the bin contains at most two actual source fields. If it contains the pair, it determines h and m_1. With fixed u the other center must be m_1−u, and the two field vectors there must be m_1−u±h/2, an unordered pair independent of which h sign was used. Thus each candidate pays at most **one rectangle**, including across different h's and any choices of second root. This proves the oriented price
```
Q(u) = ∑_{p:u(p)=1} ( [a=2,m=2] + 3[a=1,m=1] + 8[a=1,m=2] ).
```
Both orientations work separately for every rectangle, giving the minimum of Q(u),Q(−u) as an upper bound. Put T(u)=the number of actual triangles with one u-positive and two u-negative vertices. The summand is at most 4m, and every edge within K defines exactly such a triangle. Hence Q(u)≤4T(u). Since an adjacent pair has a unique common neighbor, each negative-shore edge can occur in at most one of these triangles. The two shores of a neutral signed unit have the same internal edge count e(u), by summing d_opposite=4+d_same over each equal-sized shore. In particular every unoriented u pays at most **4e(u)**, and a line without a suitable triangle in either sign contributes nothing.

If a four-double direction has k incidences among the excess bins, its k−1 surplus is bounded by its binomial(k,2) rectangles. Three-double directions have unique decompositions. Summing the preceding inverse bound gives
```
6ν+D3+D4 + ∑_{unoriented true u, costs 28,30,32} min(Q(u),Q(−u)) ≥ 29,210.
```
Replacing each minimum by 4e(u) gives the edge-stock version. The integer right side is the same exact terminal-face demand after removing ν; before rounding it is 3U129−20G335−8G016−555786. This is not an assertion that a 50 direction repeats or that these low shells individually have a specified stock.

**Direct linear relaxation.** Bound the sum of minima above by 2∑_{all signed actual units u}T(u). Allowing nonunit fields in the signed sum gives an upper bound, not an equality with the original physical price; count only triangles with marks exactly (+1,−1,−1). In the standard 138-coordinate rank-38 ordinary station atlas this raw supply upper bound equals
```
2·693·(344(a3659+a3666+a3670)−343a3660).
```
Indeed the three signs in one triangle give three choices for the distinguished positive vertex; 231·3=693. The triangle chart's station-translation canonical labels for the three raw whole-sector cells are T3,W,(-7,91,0,2,2), (-7,93,0,2,2), and (-7,95,0,2,2). Only norm 28 is originally isotropic, giving its C subtraction at raw index 3660. A finite stock estimate depends on the actual face constraints and on this being the ordinary normalization. No positive numerical shortage for these three unrestricted raw cells is claimed here.
