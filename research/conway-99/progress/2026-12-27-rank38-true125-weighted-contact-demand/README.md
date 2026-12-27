# A weighted global short-pair or paid-cap demand for 125 fields on a square

**Author: Zhang, Yongxian.**

In rank 38 consider any family of distinct genuine 125 fields assigned to each physical signed square Q: its nonadjacent positive pair P={p,x} has common neighbors M={m,n}, both negative. A field may clean either gate. One may in particular assign all fields for which at least one gate is clean. Let n_Q be the number of assignments to the key, C_s(Q) the number of their unordered pairs at squared Euclidean distance s, and ρ_Q the number of the four ordinary triangle caps of Q which are actually marked negative by one or more assigned fields. Let H_Q be 1 if ρ_Q=4 and 0 otherwise. Set
```
W_Q = C_{≤32}(Q) + (C_34(Q)+C_36(Q)+C_38(Q))/2.
```
Both of the following bounds hold, independently:
```
n_Q ≤ 7 + W_Q + ρ_Q/4,
n_Q ≤ 7 + C_{≤36}(Q) + C_38(Q)/2 + H_Q.
```
In each inequality C's count real **(signed key, unordered pair)** incidences; a pair occurring at different keys cannot be silently counted only once. The caps must be witnessed by actual negative values, not just by a missing proof of cleanliness. These are necessary inequalities, not a complete exclusion.

On either of the two fourth-branch supports without 230 and with 125, there are 4,158 keys, [at least 15,029 genuine 125s](../2026-12-27-rank38-no230-uniform-15029/), and each is assigned to at least two distinct keys. Thus the sum of either surcharge (the terms beyond 7) over the whole graph is **at least 952**, or more precisely at least Σ_Y B_Y−29,106, where B_Y is the number of distinct keys assigned to Y. The prior physical inputs are the [two-clean-square theorem](../2026-12-27-true125-clean-negative-square/) and the [far-octet norm/Gram framework](../2026-12-27-rank38-true125-far-octet/); the arithmetic here upgrades the short-pair price, not the 125 supply or the value 952 itself.

## Common translated-norm proof

Let Y_i be any k assigned fields, S their sum and J=Σ_{i<j}(40−d_ij)/2, with d_ij=||Y_i−Y_j||². J is **net** deficit and may be negative. Then S²=5k²+20k+2J. Put D_P=d_p+d_x and D_M=d_m+d_n, where d_v=(3I−A)e_v has norm 23. For R=S−aD_P+bD_M+1 (1 denotes the all-ones vector), its charge, sum and values on Q are
```
q=k−2a+2b−9,   sum R=−11q,
R(p)=R(x)=k−3a−2b+1,   R(m)=R(n)=−k+2a+3b+1.
```
At each edge cap c, R(c)=S(c)+a−b+1. Here D_P²=D_M²=50, D_P·D_M=−20 and S·D_P=18k, S·D_M=−10k. The integral coordinate inequality R²−ΣR_v=Σ R_v(R_v−1)≥0, retaining the four specified entries, gives the following table:
```
k     a b    P   M   sum R    R²              J≥
8     2 1    1   0      33    41+2J           -4
9     3 1   -1   1      44    42+2J            3
10    3 1    0   0      33     7+2J           13
11    3 1    1  -1      22   -18+2J           22
12    4 1   -1   0      33   -31+2J           34
```
For source residues y_i=Y_i−d_m, their neutral local Gram is −I+3J_all+((40−d_ij)/2)_off over F7 (J_all is now the all-ones matrix). It has rank ≤6, acting on all k sources. Only this necessary rank test is used. The verifier computes purely integral station formulas and Gaussian elimination modulo 7; it checks both versions under arbitrary relabelling.

## The first bound

Remove at most one endpoint per pair of distance ≤32 until no such pair remains. All remaining distances below 40 are 34,36,38; call these medium pairs, of positive deficit 3,2,1 respectively. Let k now count the surviving fields and t their number of medium pairs. Cap counts and pair counts only decrease under deletion. We prove k ≤ 7+t/2+ρ/4.

* k≤7 is immediate. At k=8, t≥2 suffices. For t=0, ≥2 units of positive **excess** Σ_{d>40}(d−40)/2 are forced by the full Gram (rank 7 or 8 otherwise). Hence J≤−2, R²≤37. Any unpaid cap c would have R(c)≥2; R−d_c has charge −4, and its square is R²+23−2(7R(c)−6)≤44. If R(c)≥3 this upper bound is at most 30, impossible from its sum 44. At R(c)=2 the entry at c is −1, contradiction again. Thus ρ=4. If t=1, at least two units of positive excess are again necessary: fix the medium edge by symmetry and test no excess or each of the 27 other edge positions at weight one, for each medium weight. The three minimum ranks are 7,7,7. Thus J≤1, R²≤43. Suppose c is unpaid. As before R(c)≥3 is impossible; at R(c)=2, R−d_c has sum 44, cost ≤50, a −1 at c and +2 at the incident positive root. These two sites already cost four units of coordinate excess. Each further unpaid cap c' gives (R−d_c)(c')≥2 (off the diagonal a station field is 0 or −1), costing a further two. Hence at most two unpaid caps in all and ρ≥2.
* k=9 requires J≥3. If t=0 impossible. If t=1, it must be one 34 and all other distances 40; the baseline Gram −I+3J_all has rank nine and a single edge update has rank at most two, contradiction. For t=2 or 3, an unpaid cap c would have R(c)≥3. The field R−d_c has sum 55 and value −1 at the nonincident positive root (the cap is adjacent to precisely one positive root), hence cost ≥57. Its cost is at most R²−3 since q=−4. Consequently R²≥60 and J≥9. For t≤3 this forces **exactly three 34s, no other non-40 distances**. All 7,140 labelled three-edge sets on nine vertices give Gram rank at least eight here, contradiction. Thus ρ=4 whenever t≤3, and t≥2 makes the bound. If t≥4 nothing is needed.
* k=10: t≥5 since J≥13. If t=5, J≤15, R²≤37, R has sum 33, but an unpaid cap would have R(c)≥3, costing at least six extra, a contradiction. If t≥6 the bound is immediate. k=11: J≥22 forces t≥8. For all k≥12, double count the sum of net distances over every 12-subset: 3t≥J≥34k(k−1)/132≥6(k−7). The last quadratic has positive leading coefficient and strictly negative discriminant. This proves the result.

## The second bound, also retaining the all-four sponsor

Remove pairs of distance ≤36 in the same way, so now only distance 38 has positive deficit. At k=8 with t=1 the two excess units give J≤−1 and R²≤39. At any unpaid cap c, R(c)≥3 is impossible as before, and at value 2 the shift R−d_c must cost ≥48 because of −1 at c and +2 at its incident positive root, while the upper bound is 46. This proves H=1; the t=0 case was already shown. At k=9 a deficit ≥3 requires at least three 38 pairs. If there are precisely three then all other distances equal 40. The five isomorphism classes of simple three-edge graphs (triangle, star, three-edge path, two-edge path plus one edge, matching) have full Gram ranks 9,9,9,9,7 in that order. The verifier enumerates all labelled cases. Hence t≥4 and no sponsor is needed. For k≥10 the 10-subset bound gives t≥13k(k−1)/90≥2(k−7), again a strict negative discriminant. This proves the second bound.

Run `python3 -IB verify.py` (no packages). The two bounds can be minimized per key before summation. Neither assumes a common clean gate for all the fields, nor that five, eight or nine hypothetical fields can be extended to a graph.

**Strengthening.** [The distance-30 addendum](weighted-30.md) extends the half-price weights to distances 30 and 32, with its own exact replay (`python3 -IB verify_30.py`).
