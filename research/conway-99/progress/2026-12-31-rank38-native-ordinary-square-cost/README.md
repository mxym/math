# Recovering the native ordinary-square cost at rank 38

Zhang, Yongxian

Assume station rank 38 over F7 for an SRG(99,14,1,2). Let J be the number of original-native Hoffman 22-sets and F,D,N,T the numbers of genuine unoriented Fano, ordinary 016, genuine 018 and genuine 026 axes. **If J≥1, then**
~~~
6508T + 86754N ≥ 8,256,572.
If T=0 the right hand side improves to 9,285,138.
~~~
In particular **without 026 at least 108 genuine 018 axes are required**, and **without 018 at least 1,269 genuine 026 axes are required**, both conditional on J≥1. The no-026 case at N=107 misses by 2,460. The improvements from [105 and 1,233](../2026-12-31-rank38-native-fano-global-prices/) come from separating the native and nonnative payments for a repeated square, and keeping a positive term in an existing 221-coordinate identity. These restrictions do not apply with J=0.

## Ordinary signatures and the real dimension left for singletons

Fix an orientation of each ordinary line. The signature of an oriented line f is its vector of inner products modulo seven with that fixed list. Include the entry with its own line. The signature is nonzero since the squared length is 16. Group the lines by signatures up to sign, then orient each group to have a common signature. By the [all-palette ordinary contact theorem](../2026-12-31-ordinary-square-palette/), scalar products between distinct ordinary lines lie in
~~~
0, ±1, ±2, ±4.
~~~
These are seven *different* residues. Consequently two distinct lines in one group have real inner product 2, and the products with any fixed external line are constant throughout the group. The Gram on a group of size l is 14I+2J_l (here J_l is the all-ones matrix).

Write r=Σ(l−1), q for the number of nonsingleton groups and s=D−r−q for the number of singleton groups. Each group has a difference space of dimension l−1. The difference spaces are pairwise orthogonal, and every group sum is orthogonal to them all. They lie in the 44-dimensional real minus-four space. Thus r≤43 when D>0, and all s singleton lines fit in dimension R=44−r. The number of pairs in common groups is at most
~~~
Z = binom(r−q+2,2) + q−1   if q>0,     Z=0 if q=0,
~~~
by concentrating all but one of the nonsingleton groups at size two. This argument does not equate arbitrary coincident projections with coincident physical lines.

Let b₄ count all ordinary pairs of absolute product four. Apply trace squared at most R times trace of the square to the singleton Gram. Bounding every off-diagonal square by 16 gives 16s≤R(s+15). Bounding instead by 4 except for the pairs at four gives
~~~
128s² ≤ R [128s + 4 binom(s,2) + 12 b₄].
~~~
Denote the implied nonnegative integer lower bound on b₄ by B. We do not add the singleton cost to a second count of the same pairs.

## Where the light square payments can go

Write S for the number of unordered pairs of ordinary axes on a common alternating square. By the [square decomposition](../2026-12-31-ordinary-square-palette/), each such pair determines its square uniquely and
~~~
S = b₄ + B_e + B_n,    B_n ≤ 3F.
~~~
Here the last two counts refer to pairs with product two after alignment on the square. Their two opposite-sign overlaps are respectively adjacent and nonadjacent.

For a pair f,g counted in B_e, the two distinct marked-field receipts are genuine 123 fields of the form d_u−(f−g), d_v+(f−g), with d_i=(3I−A)e_i. All these receipts across the pairs are distinct as field/positive-edge pairs by the cited physical theorem. For any neutral ordinary z, d_i·z=7z_i, and a native charge-one field has pairing zero modulo seven with z by the [original lattice congruence](../2026-12-30-native123-018-frame/). If **either** receipt is native, f and g have the same signature. Thus at most Z such pairs can use any native receipt. For the others both receipts are nonnative. A positive-charge genuine 123 has six positive sites and at most fifteen possible marked positive edges, even ignoring all graph restrictions. With V the number of genuine nonnative 123s,
~~~
2(B_e−Z) ≤ 15V,      b₄ ≥ S−Z−3F−15V/2.
~~~
No uniqueness of unmarked receipts is needed.

Let g be the positive-charge genuine 121 population, I=2772−g−8D. At a physical station let m count ordinary axes, k the number of used tips and P the number of coincident square pairs there. By the [station square count](../2026-12-31-rank38-ordinary-square-stars-313/) the s' different full labels satisfy s'≤84−2m and P≥15m−6s', so P≥27m−504. The [active-star caps](../2026-12-31-second-active-star-tariff/) imply m−k≤10 except at m=23,k=12. In that case [P≥125](../2026-12-31-rank38-ordinary-full-graph-364/). Hence always
~~~
P ≥ 27m−504 + 8(m−k−10).
~~~
Summing and using Σm=16D, Σk≤I+8D, and ΣP=4S gives
~~~
S ≥ 124D−14454−2I.
~~~

## Retain the positive term rather than using the same stock twice

Use the exact [native 026 identity](../2026-12-31-whole-native-026-tradeoffs/), taking the row named T in its [coefficient file](../2026-12-31-whole-native-026-tradeoffs/permanent.json). **The inequality multiplier of fullGcap is 70.** In the [original stock source](../2026-12-26-rank38-three-stock-whole-rank/check.py) that row is 1386+L24−g, with L24 counting unoriented 024. Retain precisely that row on the right after dropping the remaining nonnegative residuals. With U the number of Hoffman sets outside the Fano endpoints and U≥J this yields
~~~
6508T + 86754N ≥ 13929579J − 6954955 + 29806(54−F)
   +12906I +76022(141−D) +18600V +70(1386+L24−g).
~~~
Let h count four-contact Fano pairs. The [Hoffman separation](../2026-12-31-double-121-hoffman-separation-346/) gives L24≥b₄+binom(F,2)−h+2H, where H counts double-centered edges and 2H≥g−1386. In particular the last parenthesis is at least b₄+binom(F,2)−h. Using the maximum of the two lower bounds for b₄ and 18600≥70·15/2 gives
~~~
18600V + 70b₄ ≥ 70 max(B, 124D−14454−2I−Z−3F).
~~~
After including 12906I the total is increasing in I. We may therefore use the least nonnegative even I allowed by 13620(141−D)+3275I≥189950 from the active-star theorem. No independent optimization of a previously charged term is made.

## Sharper native Fano bounds

The [native Fano star certificates](../2026-12-31-rank38-native-fano-global-prices/) apply to every selected subfamily. The [global no-K₂,₃ theorem](../2026-12-31-fano-global-no-k23/) strengthens their four-contact upper bound: if 2h=uF+v with 0≤v<F, require
~~~
F binom(u,2) + uv ≤ 2 (binom(F,2)−h).
~~~
Indeed the middle wedge count is at least the left side by convexity, and the ends of a wedge must be nonadjacent. Keep h≤min(4F,floor(F²/4)), setting h=0 for F=0. With this one change, the six new prices in the same row order exclude (selected native labels, selected Fano axes)=(3,19),(4,13),(5,12),(6,10),(7,9),(10,7). The verifier checks every neighbor distribution by integer dynamic programming, covering 720 center states. For the remaining rows retain the published F bounds. At T=0 all Fano pairs have product two, so h=0 and the [native two-contact ladder](../2026-12-31-fano-two-native-ladder/) and [cap eight](../2026-12-31-fano-two-clique-cap-eight/) apply instead.

## Integer minimization

For each threshold use the smallest allowed J. Range over integer F up to the indicated cap, D=0,…,141, r=0,…,min(D−1,43) for positive D, and [r>0]≤q≤min(r,D−r). At D=0 use r=q=s=0. Minimize the joint expression above. In the J≥1 general bound the minimizing relaxation has F=44,D=141,I=58 and adjusted ordinary-pair cost 2592. At T=0 these values are 8,141,58,2699. None is claimed to occur in a graph.

| J at least | F at most, any palette | T at least if N=0 |
|---:|---:|---:|
|1|44|1,269|
|2|35|3,448|
|3|18|5,663|
|4|12|7,830|
|5|11|9,975|
|6|9|12,124|
|7|8|14,269|
|9|7|18,555|
|10|6|20,700|

At T=0 the lower bounds on N at J≥1,2,3,5,10 respectively are **108, 269, 430, 751, 1555**.

Run `python3 -IB verify.py` with Python 3.10 or later. Only the standard library is needed. The verifier checks the six prices and the full integer minimization. The linked earlier proofs, including the 221-coordinate identity, are inputs.
