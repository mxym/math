# All five true 333 exchange shells: capacities 10,12,7,5,2 and an exact rectangle ledger

Zhang, Yongxian

Throughout we require the selected determinant-49 rank-42 face and its [actual signed 333 intersection spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd). Unlike the endpoint-specific outside-shape budgets, the bounds below need no special number 412 of marks, unique extra 123, or 17-core cap. They apply to the physical difference of two distinct true marks; they say nothing about the existence of arbitrary neutral short fields. No whole face is excluded.

Fix an **unoriented** physical difference axis of squared length 2s. Orient it once; its supports are disjoint s-sets P,Q, and its n actual edges are the exchanges between P∪Kᵢ and Q∪Kᵢ, each with the same fixed positive/negative shores. The Kᵢ are distinct (33−s)-sets in the remaining z=99−2s graph sites. Write e=e(P)=e(Q). Each shore is a subset of an equitable mark inducing a two-regular graph, so it has maximum degree ≤2 and e≤s. Then:

|squared length|333 overlap|maximum n by e=0,1,2,… (all unlisted higher e give zero)|
|---:|---:|:---|
|26|20|10, 6, 2, 2|
|28|19|12, 8, 5, 2, 1, 1|
|30|18|7, 4, 4, 3, 1, 1, 1|
|32|17|5, 4, 3, 3, 3, 1, 1, 1|
|34|16|0, 2, 2, 2, 2, 2, 2, 1, 1, 1|

All lower overlaps in the actual spectrum give at most one physical exchange per difference axis. The pair count J_(33−s) equals the sum of these n over the unoriented difference axes. The table is of necessary upper bounds, not the actual attained maxima.

## 1. Five exact rectangle moments

For a raw unoriented shell of squared length t let B_t=Σ_q binom(n(q),2), including zero if q is not a genuine difference. Use the [six exhaustive possible rectangle types](https://github.com/mxym/math/commit/998721245775dac91aaf00a9b5cb363208856127), with R_k denoting an unordered pair of independent splits of the *same* sum at intersection k. The subscripts at k=3 give its cross sizes. The exact full-domain identities are
```
B34 = R3;16,20
B32 = R3;17,19
B30 = 2R3;18,18 + R4
B28 = R3;17,19 + R4 + 2R5 + R6
B26 = R3;16,20 + R6 .
```
Indeed each pair of parallel equal-difference edges determines one rectangle, and conversely each rectangle has exactly two distinct unoriented side axes (one of each cross type, with multiplicity two when coincident in length, not in identity). If q recurs then its side is one of 16,17,18,19,20 in the exhaustive table. The 034 has two end labels; two distinct actual edges cannot use the same one, since Kᵢ∩Kⱼ must have size 3 and their equal-side overlap 20 gives product 2 rather than 1 mod seven. A 032 has just one admissible signed end label.

The 030 ledger can itself be resolved by signed labels. The normalized difference has square 30 (mod 7); the oriented positive endpoint has two possible signed labels c and ρ(q)−c. Equal labels on two edges force |Kᵢ∩Kⱼ|=4, unequal labels force 3. Thus B30 splits into Σ(C(n₊,2)+C(n₋,2))=R4 and Σ n₊n₋=2R3;18,18. The analogous refined 026/028 formulas are in the previous rectangle note. Since each q has a chosen orientation only once, none of these formulas introduces a factor two by recounting q and −q.

## 2. Joint physical heights and integer variance

Each outside site y sees the same number b_y of points of P and of Q by the neutral field equation at y. Write m_y for the number of Kᵢ containing y in any chosen n-subfamily of exchanges. The true exact moments and upper moments needed here are
```
Σ b = 10s−4e,                 Σ b² ≤ 2s²−4s−22e,
Σ m = (33−s)n,                Σ m² = (33−s)n + 2 Σ_{i<j}|Kᵢ∩Kⱼ|,
Σ bm = n(2s−2e).
```
For x in a shore, if its own-shore degree is d_x, its opposite-shore degree is 4+d_x. Counting cross-edges shows e(P)=e(Q); summing outside neighbors 10−2d_x of x∈P gives the first moment. From A²=12I−A+2J one has ||A1_P||²=12s−2e+2s². Subtract the contributions from P and Q, namely Σ_P d_x² and 16s+16e+Σ_Q d_x². Both shores together have Σd_x=4e, hence Σd_x²≥4e. This proves the upper bound on Σb². Finally each actual P∪Kᵢ has degree two at all of P, and so e(P,Kᵢ)=2s−2e, giving the mixed moment. Double-counting edges between Kᵢ and P also gives e(Kᵢ)=e+33−2s≥0, used to reject e=0 on the 034.

For fixed s orient the physical residue δ of the difference consistently. The possible signed end labels are exactly the *candidates* c with c²=1=(c−δ)² over F₇²; a real root need not realize them all. For roots with labels c,d the two common cores have intersection h∈{3,4,5,6}, and their equal-side mark order is s+h. Thus h is determined, if it exists at all, by s+h in the original spectrum and s+h−11≡c·d. Any label with no self product of this form can occur only once. Any two incompatible labels cannot co-occur. The checker enumerates all subsets of signed labels and all positive compositions of n, and obtains an upper bound for Σm² by maximizing the actual-label formula above; no symmetry or population assumptions on the unknown graph are needed. It explicitly verifies norm-preserving bijections between the residue charts of *every* other orientation and the one considered.

Cauchy–Schwarz applied after subtracting the two sample means gives
```
(z Σb² − (Σb)²)(z Σm² − (Σm)²) ≥ (z Σbm − Σb Σm)² .
```
Each diagonal factor must itself be nonnegative. The maximum possible diagonal factors obtained above must satisfy the same inequality. Also the integers a m_y + b b_y (1≤a,b≤7 suffice for our listed bounds) have prescribed sum L. If L=z u+r, 0≤r<z, their squared sum must be ≥(z−r)u²+r(u+1)². Its upper bound follows from the same two diagonal bounds and the exact mixed moment. Each failure of an n-subfamily test disallows any larger family, by taking n of its actual edges. This proves the displayed table, using only integer arithmetic.

Reproduce: `python3 -I -B verify.py`. No third-party libraries or solver. These real-square upper prices are intended to be coupled to the independent lower demands; by themselves they do not assert that the entire endpoint is impossible.
