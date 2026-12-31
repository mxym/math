# A joint 018/026 frontier at rank 38: 321 without 018, 40 without 026

Zhang, Yongxian

Let N,T,F count genuine unoriented 018, 026 and Fano axes in a hypothetical SRG(99,14,1,2) of station rank 38 over F7. With no palette restriction,
~~~
 T + 12N ≥ 321,       T + 11N ≥ 316.
~~~
In particular **N=0 forces T≥321**, and **T=0 forces N≥40**. These are minimum population requirements, not an exclusion of either branch. The point of this short corollary is to require one and the same number of product-four pairs in the signed frame, the unsigned occupancy and the ordinary square count, with integer occupancy retained. It does not use a seven-per-station bound.

Let p=binom(F,2), h count Fano pairs of absolute product four, d the subset with five common blind points, and a the number of pairs of absolute product one. By the [ordinary square-star inequality before eliminating h](../2026-12-31-rank38-ordinary-square-stars-313/) and the [edge correction](../2026-12-31-rank38-edge-projection-198/),
~~~
 292(p−h) ≤ 2399T + 18600F + 30223N − 1380562,
 40302h ≤ 65745T − 12296F² + 352251F.
~~~
Write t_x for the number of Fano supports through x, M=Σ t_x(8−t_x), and R for 63 times the squared norm of the projection of t onto the −4 space. The [support-occupancy identity](../2026-12-31-rank38-support-occupancy-191/) gives t_x≤8, F≤54 and
~~~
 9M + R = 972F − 20F² + 36(a+2d) − 72h.
~~~
Since Σ t_x=14F, for r the least nonnegative residue of 14F modulo 8 we have M≥r(8−r). Indeed replacing any two occupancies x,y by 0,x+y or x+y−8,8 as appropriate never increases their combined contribution. This is a scalar inequality only; no realizability of a changed histogram is needed. Now R≥0 and [a+2d≤T](../2026-12-31-fano-016-026-bank/), giving a second upper bound:
~~~
 72h ≤ 972F − 20F² + 36T − 9r(8−r).
~~~

For small T also retain the [ten-class matching theorem](https://github.com/mxym/math/commit/517653f56e9a7dff7b5a00b931b29294aeb30abe). It gives T≥τ+d with τ=Σ_{i=0}^{F−1} floor(i/10). Thus T≥τ and d≤min(floor(T/2),T−τ). Using R=2F(36−F)+18a+72d−36h≥0 with a+2d≤T gives
~~~
 18h ≤ F(36−F)+9T+18 min(floor(T/2),T−τ).
~~~

For each F=0,…,54 with τ≤T intersect the four bounds with 0≤h≤p over the integers. The first T at which at least one such interval is nonempty is listed below. Lower T cannot be feasible since the lower endpoint only increases and the upper endpoints only decrease when T falls.
~~~
 N= 0.. 9 : 321 309 297 285 273 261 250 239 229 218
 N=10..19 : 208 197 187 176 166 155 145 134 124 114
 N=20..29 : 104  95  85  76  66  57  48  41  36  30
 N=30..39 :  26  22  18  15  12   9   7   5   4   2
 N=40     :   0
~~~
At N=0, T=320, even dropping the residue correction only F=49,50,51 could survive. Their respective upper budgets for 9M+R are 40,112,0, whereas 9r(8−r) is respectively 108,144,108. This rules out the entire boundary without a claim that any passing count extends to a graph. For N beyond the table the two linear bounds follow already from T≥0.

Run `python3 -IB verify.py` to check the residue inequality, the complete integer frontier and both linear bounds.
