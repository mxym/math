# A reused actual 121 charges four short physical 337 pairs

Zhang, Yongxian

Assume no actual neutral unit 026. Fix a true 121 field f. Each same-positive r=7 Fano exchange lifting to f is a pair b_i^+, b_i^- of fields with a shared two-site positive set P_i. The input fields are f minus the two endpoint Hoffman indicators of the Fano direction. By the [fixed-label injection](https://github.com/mxym/math/commit/4b98843e3a16ccb6428fc7a6937bb5b8f9689d1d), different exchanges at f have different P_i. All these pairs belong to the single global matching of actual same-positive r=7 pairs (998773d7).

Consider any two distinct such exchanges i,j. The lines are different, since f and the line determine both endpoints. Their blind sets contain respectively the three positive sites of f complementary to P_i and P_j. These triples in a five-set have a common site. Their blind intersection w is therefore positive. In the [six exact intersection tables](https://github.com/mxym/math/commit/a72f90bce7a837f28b3e0e7d4e54479a7d7dc748) the two smallest tables, including the all-ones table, require w=0. The two tables using 9 are forbidden by no026. Thus the four cross intersections k are either (3,6,6,10) or (4,4,5,5). Since b_i^s−b_j^t is exactly the difference of two Hoffman indicators, all four ordinary half-distances equal 22−k. They are (19,16,16,12) or (18,18,17,17), hence all four are short. No cross edge can be one of the original high-weight same-positive Fano edges. Every cross edge identifies its unique original two matching edges via its two endpoints; thus quadruples from different choices are disjoint, even across different f (each original exchange has a unique midpoint).

For the numerical application only, assume rank 38, the pure 337 face (no 016, 018 or 026), and zero negative triangles T. Fix fourteen remote zero triangles on each 337 field. The published truncated-bin certificate gives total weight at least W=ceil(8700*((28B)^2/(124*13860)−28B)). Define E **to include every physical unordered pair at ordinary half-distance at most 19**, whether it shares a root and a retained triangle or not. Give all unmarked pairs weight zero. The standard upper price per edge is 106400, except that a same-positive r=7 edge can reach 184184. Every cross edge above has at most one common positive root, since its two positive pairs are different; its flag weight is at most 14*(20−r)*(29−r)*(30−r). So an entire quadruple has total weight at most 14*max(110+2*728+2448,2*264+2*468)=56196. It returns at least 4*106400−56196=369404 of the four generic prices, including cross edges without any marks. This deduction would not be justified for the earlier, narrower count of only pairs carrying a flag.

Let k_f be the number of high edges lifting to the true f, zero allowed. Then
```
W ≤ 106400 E + Σ_f (77784 k_f − 369404 binom(k_f,2))
  ≤ 106400 E + 77784 G121.
```
The maximum positive credit per f occurs at k_f=1; this does not assume that k_f cannot exceed one. With B≥89608 and G121≤2772 the exact integer result is E≥92323 and the common-end two-edge wedge count is at least 2E−B≥95038. For all larger B the real weight expression has derivative >106400 throughout, so the bounds persist. The fixed-label result's 82190 bound for pairs actually sharing a flag remains valid independently; these numbers cannot be added. This is a necessary structural demand, not a nonexistence proof.

Arithmetic replay (Python standard library):
```python
from fractions import Fraction as Q
from math import ceil, comb
b = 89608
w = ceil(8700*(Q((28*b)**2,124*13860)-28*b))
price = lambda r: 14*(20-r)*(29-r)*(30-r)
assert [sum(map(price,q)) for q in [(19,16,16,12),(18,18,17,17)]] == [56196,20496]
assert max(77784*k-369404*comb(k,2) for k in range(7))==77784
e = ceil(Q(w-77784*2772,106400))
assert (w,e,2*e-b)==(10038695771,92323,95038)
assert 8700*(Q(2*28**2*b,124*13860)-28)>106400
```
