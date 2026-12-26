# An exact exterior height deck for a true unit 123

Zhang, Yongxian

This concerns actual signed-unit 123 fields of ordinary sum +11, with six negative sites L and seventeen positive sites C, in any SRG(99,14,1,2). It does not assume that the graph is known, that a selected palette is missing, or that the 123 is used at a 24/9 root. No case is claimed empty merely because its height deck is small. At a zero site x, write k(x)=|N(x) intersect L|; the eigenfield identity AY=2·1-4Y gives |N(x) intersect C|=k(x)+2.

Let b be the number of edges of L. From the [support argument](https://github.com/mxym/math/commit/cae15db935e4005bc9540322aeffe25b627e46fa), b is 0 or 1, and C spans a matching of b+1 edges. Write d_L,d_C for internal degrees (0 or 1) of their respective vertices. At L, the number of C neighbors is 6+d_L; at C the number of L neighbors is 2+d_C. With P_0 the 76 zero sites, for x in P_0 put
~~~
h(x)=sum_(u in N(x) intersect L) d_L(u) + sum_(t in N(x) intersect C) d_C(t).
~~~
Then the complete row identity is
~~~
sum_(z in N(x) intersect P_0) k(z) = 8-3k(x)-h(x).
~~~
Indeed A²=12I-A+2J, so (A² 1_L)(x)=12-k(x). Remove the L neighbors' true degrees and the C neighbors' (2+d_C) contributions. The nonnegative left side proves k<=2 everywhere on P_0. Summing k gives 48-4b; pair-counting the six L sites gives sum binom(k,2)=30-b-[21+4b]=9-5b (no vertex inside L has two L neighbors). Therefore:
~~~
b    k=0   1   2
0     37  30   9
1     36  36   4
~~~
Each height-two exterior reaches precisely its two L stations and four C stations. For a negative pair uv, its number of exterior height-two stations is exactly 2-1[u~v]-|N(u) intersect N(v) intersect C|. For u in L, their number adjacent to u equals 4-2d_L(u)-j_u, where j_u is the number of marked endpoints of the C matching adjacent to u (sum the pair formula over v). For t in C, the weighted exterior height sum is 10-4d_C(t)-|N(t) intersect {negative-edge endpoints}|: apply A²1_L at t and note that any neighbor in C has d_C=1. Two high stations can be adjacent only if h=0 at both; then neither sees any height-one station. In particular the graph of high stations itself is a matching. Two high stations assigned to the very same negative pair are nonadjacent and have disjoint four-C neighborhoods; any further common neighbor would exceed mu=2.

## Actual boundary of an edge-mated pair

In the edge case at rank 38 let uv be the negative edge, c its common neighbor, Y'=-Y-d_u-d_v the second unit 123, and let B=N(u) union N(v), T be the 35-point support union; see the cited [common-zero square theorem](https://github.com/mxym/math/commit/cae15db935e4005bc9540322aeffe25b627e46fa). Both have c positive. There are 24 private boundary stations P=B minus {u,v,c}; each belongs to exactly one positive shore. They form two private matchings connected by a perfect matching, i.e. a disjoint union of even cycles. The eight far support stations F consist of four positives and four negatives for Y; signs exchange for its mate. Write sigma=+ on Y-positive P and on Y-positive F, minus otherwise. All P signs are balanced, and the value of Y-Y' there is sigma, while on F it is 2sigma. The field is zero at u,v,c and on all remaining 64 stations.

Let b_P be the number of ++ edges within P, also the number of -- edges there since every P station has exactly two P neighbors and both colors have 12 stations. Each color's same-sign P edges form a matching, since they are positive edges of a 123. If 8+s is the edge count in the bipartite F, with degrees 2 or 3, and q=|N(c) intersect F|, then
~~~
s=2-b_P,   q is 0 or 2,   q<=2s.
~~~
Indeed each color has s degree-three stations in F and these are exactly its positive F sites with a positive neighbor in the corresponding field. No same-color edge joins two such F stations. Every one of the two positive edges not internal to P is incident to precisely one F station (c has no private boundary neighbors), proving s=2-b_P. At c the positive neighbors and negative neighbors outside {u,v} are equally numerous by the eigenfield, and its positive degree is at most one, giving the claimed q.

The actual F-neighbor counts on the 24 boundary stations are now determined:
~~~
number seeing 1, 2, 3 stations of F:
             16+2s+q,   8-4s,   2s-q.
~~~
At a private station i let a_i=0 or 1 count its same-color P neighbors and z_i=0 or 1 count its same-color F neighbors; a_i+z_i<=1 since its positive shore is a matching. The eigenrelation for Y-Y' gives total F-degree 1+a_i+2z_i. There are 4b_P boundary endpoints of same-color boundary edges, and 2s-q same-color private-to-F edges, the two field contributions combined after removing the q same-color c-F incidences. Thus every boundary station is attained and the exact histogram follows. This removes the freedom to place the F adjacencies arbitrarily among the 24 boundary sites. It does not assert one of the remaining distributions is realizable.

Replay the small integer checks below with python3 -I -B verify.py.
