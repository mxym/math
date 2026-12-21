# Nineteen co-positive 337s cannot all exchange at least nineteen at rank 38

Zhang, Yongxian

Assume rank 38 and no unit026. For genuine 337s b_i on a fixed positive pair, the coordinate partition is the two roots, two common negatives, two twelve-site private decks (eight negatives each per field), and a seventy-one-site far deck (seventeen negatives per field). Let r_ij be the negative exchange. For m fields define q_n(s) as the least square sum of n integers with sum s: for s=nq+t, 0≤t<n, it is nq²+t(2q+1). Degree and coordinate signs give
```
 37m²−2 Σ_(i<j) r_ij = ||Σ b_i||²
                      ≥ 4m² + 2q_12(8m) + q_71(17m).
```
For m=19 the right side is 6,787, whereas the left side is 6,859−2L with L=Σ_(i<j)(r_ij−19). Thus L≤36.

## Native weights

The corrected native norm of each rank-38 field is five in the six-dimensional nondegenerate F7 space of square determinant. For distinct i,j its corrected product with b_j is 26−r_ij modulo seven. Define w_ij to be the integer in {0,…,6} that is r_ij−19 modulo seven. Off diagonal this is minus the corrected native product. Use diagonal w_ii=2; the weight matrix reduced modulo seven is the negative native Gram, of rank at most six.

A set whose mutual off-diagonal weights are zero consists of orthogonal norm-five vectors, so it has size at most six. Let k be a maximum such size. For any s and k, the nonzero-support graph of weights on s locations has at least T_k(s)=k·binom(q,2)+tq edges, where s=kq+t; this is the Turán bound applied to its complement. Each present edge has weight at least one.

For m=19 the total native weight is strictly more than 36:
* If k≤3, its Turán edge bound alone is greater than 36.
* If k=4, its Turán edge bound is exactly 36. To have total weight ≤36, equality and unit edge weights would be required, with support graph the union of cliques of sizes 5,5,5,4. The native Gram is then block diagonal and each block is 6I−J. All these blocks have full rank over F7 (their sizes are not six modulo seven), giving rank 19, impossible.
* If k=5, take five orthogonal norm-five anchors. Their orthogonal complement is a line of norm-five class because the full determinant is square and 5^5 is nonsquare. Scale its basis vector to norm five. For any outside native vector the weights to these basis vectors (the sixth need not be present) are coordinates a_i modulo seven with Σ a_i²=4. Explicitly if c_i are coordinates in that orthogonal basis then a_i=−5c_i=2c_i and 5Σc_i²=5. Its weights to the five actual anchors cannot all vanish, by maximality. Sum one would leave 3 as the sixth coordinate square, impossible. Thus the fourteen outsiders pay at least 28 weight to the anchors and at least T_5(14)=13 within themselves, totaling 41.
* If k=6, the same basis calculation applies directly. The nonnegative weight sum to six anchors is at least four, except for weight two of an exact same-oriented anchor duplicate (the sole allowable sum-two pattern is one 2 and five zeros; sums one and three have no square sum four modulo seven). Weight zero is impossible because the anchors span. Let z of the thirteen outsiders not be such duplicates. Their anchor weights total at least 26+2z. The 13−z duplicates grouped by their six identical anchor vectors add at least 2 max(0,7−z) among themselves, since mutual weight is two on each duplicate line and Σ binom(d_i,2)≥Σ d_i−6. The total is at least 40.

If all r_ij≥19, then all differences r_ij−19 lie in {0,…,6}, so their sum equals the total native weight just bounded. This contradicts the bound 36. Thus every such nineteen-field family has an exchange ≤18. It is not a cap on unrestricted co-positive fibers.

## Quantitative form for large fibers

For any m≥12, without the all-high assumption, let
```
Q = Σ_(r_ij<19) ceil((19−r_ij)/7).
```
The native weight sum equals L+7Q. The anchor proof gives the uniform lower bound
```
min(T_4(m), 2(m−5)+T_5(m−5), 4m−36).
```
At sizes 22,24,25 the integer coordinate inequality bounds L by 21,9,4, while these lower bounds on native weight are 50,60,64. Consequently Q≥5,8,9 respectively. At m=19 the sharper strict bound above gives Q≥1. If 016,018,020,026 and 121 are all absent, then r≥11 (the earlier exchange-seven and exchange-eight transitions and the neutral difference tests remove the smaller distances). An exchange below nineteen then charges one unit toward Q, except r11 which charges two. Hence the Q≥9 at size 25 guarantees at least five actual exchanges ≤18 in that stronger branch. These prices do not force any specific missing label.

Native rank inputs are as in the [ten-line theorem](2026-12-21-rank38-ten-noncoeligible-337.md); the exchange-seven midpoint is in the [Fano switch theorem](2026-12-21-337-fano-switch-fibres.md).
