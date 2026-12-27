# An isolated angle-four root costs a place in a four-ticket 121 account

Zhang, Yongxian

At **any rank without a genuine 026**, let B₁ and B₂ count physical unoriented 016 pairs of absolute ordinary product four whose four common vertices induce one edge or two edges respectively. Then
```
2 B₁ + B₂ ≤ 4 g,       2 B₁ ≤ 3 g,       B₂ ≤ 3 g,
```
where g counts *all* genuine positive-charge 121 fields. No 018, 125, 228, 230 or Fano absence is assumed. The common-site graph at two edges is necessarily a star. The same rank-free [isolated-root receipt theorem](https://github.com/mxym/math/commit/eae67aa1196760019c6f1429add082fc9932a568) also permits the four-edge square, which pays nothing to this account. This is not an upper bound for every angular-four contact and is not a support exclusion.

## The 21-station 121 account has explicit source slots

For an isolated common vertex p, orient both 016s f,h positively there. Their two common negatives q,s are independent and nonadjacent to p, and
`Y=f+h + d_q+d_s−d_p` is a genuine 121 with p negative and q,s positive. For a fixed Y and unordered slot (p,{q,s}) the sum S=f+h=Y+Kv, v=e_p−e_q−e_s, K=3I−A fixes the source pair: an included f has product 20 with S, whereas an outside 016 has product at most 8 with it. The all-rank off-diagonal 016 absolute spectrum without 026 is 0,1,2,4 ([unrestricted angular spectrum](../2026-12-26-native-016-fortythree/) and [angle-three extraction](https://github.com/mxym/math/commit/2d4a466954342d7a6515f76dd6a75c8745aa1794)). Every included source has dot product −1 with Y.

The five positive stations of Y have a unique edge AB; name the three others C,D,E. Each negative vertex sees at least two positives, by AY=−4Y−2. The five positive neighbor requirements add to 7+7+6+6+6=32, exactly twice the 16 negatives. Thus the negatives are independent and each sees a pair of positives. There is one negative with label AB (the positive edge cap by the [121 edge reflection](../../unpublished-neighbor-sieve/shared-norm-18/cost21-cycle-edge-cap.md)). Each of AC,AD,AE (likewise BC,BD,BE) labels two negatives: the other six neighbors at either endpoint must fill the three codegree-two bounds. The remaining degree of C,D,E then forces one each of CD,CE,DE. Thus the induced signed core on 21 sites is completely prescribed.

The negative station p must have label disjoint from Q={q,s}; Q≠AB. The common positive r other than p is the unique additional site where S=+2. If Q is A or B together with an isolated positive i, the two common neighbors of Q are already core negatives; there cannot be an external +2 (which would have to neighbor both Q). The only possibility on the core is the other endpoint of the positive edge, and p cannot neighbor it. Thus p has as its label the other two isolated positives, giving **one candidate for each of six mixed Q**. Here the only shared edge is AB, with q or s its negative end. Conversely for Q two of C,D,E no other core station is +2; the other positive r must be the second common neighbor of Q outside the core, adjacent to both, giving the shared two-edge star. In this case p has either label AB or label A or B together with the remaining isolated positive: five possible physical p per Q, **15 candidates**. An exterior completion is not assumed.

## Distinct sources, parity and the last three incompatibilities

For two distinct slots write primes on the second. The coefficient vector x=v−v′ has entries ±1, with k=1,2 or 3 of each sign (p,p′ are negatives of the same Y; the members of Q,Q′ are positives). Since K²=7K+2J,
`|Kx|² ≥ 7(6k−2k(k−1))`: maximize within each sign's induced edges and discard cross-edges. The three lower bounds are 42,56,42. Thus the slots cannot share a source of the same orientation because the remaining two sources have difference of norm at most 40. Opposite orientations of a common source are impossible because every source pairs to −1 with Y. No two of the four physical lines coincide.

Write paired sums S=f+h, S′=f′+h′. Put a=f·f′, b=f·h′, c=h·f′, d=h·h′. Each row and column sum of this 2×2 table is congruent to −1 modulo 7, since all four sources pair to −1 with Y and to multiples of seven with any station column. In particular a≡d and b≡c. Different off-diagonal signed values in {0,±1,±2,±4} are distinct modulo seven; hence a=d, b=c exactly. Thus S·S′ is **even** and lies between −16 and 16. Also vKv=v′Kv′=9 (p,q,s are independent), so
`S·S′=40−7(9−vᵀKv′)=−23+7 vᵀKv′`.
It follows exactly that vᵀKv′ ∈ {1,3,5}.

One further incompatibility does not require any absence other than 026. Both mixed slots Q={A,i} and Q′={B,i} have the same p. Their sums differ by d_A−d_B of norm 56; therefore S·S′=12, a+b=6. One of a,b must be +4. But the first two sources are negative at A and positive at B while the second pair is positive at A and negative at B. This gives an opposing site for every cross pair, impossible at acutely signed product +4. Hence the two slots cannot both occur.

On the resulting 21 labelled vertices put an edge for the allowed integer inner products, subtracting these three explicit mixed-slot conflicts. Every actual collection at a fixed Y is a clique. Enumerating the graph in `node verify.js` gives the following nonzero counts of relaxed cliques, with (mixed,star) counts as labels:
```
(0,0) 1; (1,0) 6; (2,0) 12; (3,0) 8
(0,1) 15; (1,1) 54; (2,1) 72; (3,1) 36
(0,2) 48; (1,2) 72; (2,2) 24
(0,3) 64; (1,3) 48
```
Thus at Y there are at most four receipts in total, at most three mixed and at most three star. A physical one-edge pair contributes **two** mixed receipts, one for each isolated root; indeed if one gives Y, the other gives d_A+d_B−Y, the reflected genuine 121. They are distinct since at a private neighbor of A the station sum has an odd entry. A star pair contributes **one** star receipt from its isolated site. Summing over actual Y proves the inequalities stated at the top. No realized four-slot model or coverage of square-pairs is claimed.
