# Deep 125 collisions: the crossing degree of the two 018s and genuine endpoint receipts

Zhang, Yongxian

For a physical induced square S and middle edge E carrying two deep 125 reflection middles in different parallel directions, the [two-axis theorem](https://github.com/mxym/math/commit/68e80a19e07b6386c81aae75d6bfc10c5ddbcd45) supplies two disjoint genuine 018 lines. Denote their supports by U,V. All local assertions here are rank-free. In the absence of 026, each physical frame carries at most one bidirectional collision. Writing C for their number, we prove
```
 A2 − 3A1/2 ≤ R + C,
 C ≤ min(Rfull, 72n, Σ_(k=6..12) 2k O[k]).
 C6 ≤ 3 E123;   C7,unbalanced ≤ 420 F;
 C12 ≤ 6237 + 3 Π + 45 N123 + 39 E123 + 1512 F.
```
Here O[k] counts actual *unordered disjoint* 018 pairs with 4k crossing edges; n counts the unoriented 018s, F the unoriented Fano lines, N123 the genuine norm-23 charge-one fields, E123 their total positive-edge marks, and Π the physical induced triangular prisms. Ck is the part at k. R and Rfull are geometric frame counts, not raw shell totals. The endpoint prices may be intersected with their respective 2k O[k] bounds; the balanced k=7 and the intermediate layers do not pay the displayed endpoint receipts. This does not exclude the first rank-38 entrance.

## Geometry and physical multiplicities

For an 018 f, its independent nine-point shores have four opposing neighbors per vertex. An exterior station's height is its equal neighbor count on each shore. The two signed square roots are diagonally opposite, with opposite signs; their two common neighbors are of height two in f and are opposite signed in the other field. The four S-blind points H of the support of f are two of each sign, in the private E wings. In a balanced frame each E end sees an opposite-sign pair of H. In an unbalanced frame one sees all four, the other none, and the other field has the reverse high end. All four square caps and both E ends are outside both fields. These are consequences of the 34 surviving sign models, checked again below. E ends and their common cap τ miss S. Each E end misses the four square caps and sees two private sites for each square root. Thus it has exactly six neighbors blind to S.

Fix f,S. For either of the two opposite-sign partitions of H, the up to two candidates for the first balanced endpoint cannot share a mate: they already have their two H points in common. Thus at most two balanced edges per partition. If there is a vertex b seeing all four, it is unique; it consumes one of the common-neighbor slots for each H pair, leaving at most one balanced edge per partition. If b is an admissible high end, four of its six S-blind neighbors belong to H, leaving at most two choices for its blind mate. Thus *at most four* E occur for f,S. An 018 supplies at most 36 squares, since it has at most 18 height-two sites, each occurring at most four ways as a marked common neighbor for an opposite-signed diagonal; two such sites are required. The bound of 18 follows by subtracting the 9 binom(4,2) common-neighbor incidences inside the negative shore from 2 binom(9,2). Each collision uses two real fields, yielding 72n. More finely an 018 with t exterior height-three stations contributes at most 72−12t to this half-count.

By the signed field equations the four numbers of edges from a given sign on U to a given sign on V all equal the same integer k. The 18 sites of V have total U-height 2k. At most k have height two, each can mark at most four possible diagonals of S, and two marks are needed per square. At fixed axes and S, E is unique by the published binary parity argument: modulo 2 the sum of the two supports equals (3I−G)1_(S∪E); the indicator of two or four sites cannot belong to the binary kernel. Thus at most 2k collisions per unordered pair.

## Four integer field norms

Let G be adjacency, D=3I−G, d_i=D e_i, and D_X=D1_X. Put
```
 m=(D_S−D_E)/2,   u=D_U/2+1,   v=D_V/2+1.
```
The last two are neutral, m has charge one. The field u is 1/2 on U and 1−height outside, and similarly for v. The parity identity above proves that all m±u±v are integral graph fields. The values of m are 1/2 on S, −1 on E and on all four square edge caps, +1 on τ. On each of U,V the doubled field 2m is +1 at its two square roots and four private E-wing sites, −1 on the other twelve (as checked via the full sign ledger). Applying d_i²=23, d_i·d_j=2−7G_ij for distinct sites, and d_i·y=7y_i+2q for charge q gives
```
 m²=16,    u²=v²=63/2,    m·u=m·v=−7/2,    u·v=63−7k.
 (m+u+v)²=191−14k, (m−u−v)²=219−14k, (m±(u−v))²=14k−47.
```
For example U spans 36 edges, whence (D_U)²=522; the added constant removes 99 from its quarter-square. Since m·1_U=−3, m·u=(7·(−3)+2·18)/2−11. The charge-one floor 21 gives k≤12.

Let X be the diagonal on U and X' that on V. Q=m+u−v has values +2 on X and −1 on X'. Hence T=D_X−Q has norm 14k−61: D_X²=50 and D_X·Q=32. Define T'=D_X'−(m−u+v). These are integral charge-one fields and T+T'=D_E. On X,X', T takes +1,−1 respectively and T' takes the reverse. On E the values of T are 1+height_U−height_V. The charge-one floor gives k≥6.

## Low endpoint prices

At k=6, T,T' have norm 23. In an unbalanced frame each has a +3 at its high E end and so is exactly that station (subtracting it gives norm zero), contradicting its square +1s. The frame must therefore be balanced; T,T' both have an actual ++ edge E. The [raw 123 classification](https://github.com/mxym/math/commit/32cb31a7091f11bc09eacee1c8da4acf21813453) leaves only genuine 123s: besides station vectors, the exceptions are d_z+f with f an oriented Fano negative at z, whose positive singles are independent. The two fields are distinct since D_E has odd coordinates. Given a marked (T,E), at most six choices of a nonedge among the other four positive sites can supply X, whose two common neighbors recover S. Every collision uses two such marks. This proves C6≤3E123.

At k=7 in an *unbalanced* frame let z be the E end with T(z)=3. The neutral field T−d_z has norm 37+23−2(21+2)=14. This is an actual Fano and it alternates around S (z misses S). Each Fano has 21 alternating squares: its two positive roots have exactly two common opposing points in the complementary Fano plane. At most 20 admissible E exist for any such square by the [cap-frame bound](https://github.com/mxym/math/commit/fccfb170e85a55ed6962165ea31ae1c7492f0155). This gives 420F.

## High endpoint price

At k=12 let H=m+u+v, a charge-one raw 123. It vanishes on S and is −1 on E, by the known heights. A square edge cap meets a root from each of the two supports, so both heights are at least one. Its m-value is −1, giving H≤−1. But no raw 123 has a negative double: adding d_i would give charge two of norm 22 with a positive coordinate (or norm below 22 for a larger negative). Thus all four square caps have H=−1, heights exactly one each.

For fixed H, a zero corner r marks its two negative incident cap sites in N(r). Their partners in the matching of N(r) determine the two other adjacent square roots. The second common neighbor of those roots recovers the opposite corner. Thus four marks per square, each mark used for at most one S. Each pair of negative vertices has at most two common neighbors, only one if adjacent; none of the marks uses a positive common neighbor.

If H is genuine, its six positives induce a matching of size e≤3 and its 17 negatives induce 1+e edges (sum the signed equation at the positives and negatives). The positive stations see 6+d_pos negatives each, so they consume 90+12e of the common-corner budget. Hence 4·#S(H)≤2 binom(17,2)−(1+e)−90−12e=181−13e. There are at most 1+e choices of the marked negative edge E. The products (1+e) floor((181−13e)/4) are 45,84,114,140 at e=0,1,2,3, each ≤45+39e. The genuine part pays at most 45N123+39E123.

In the exceptional H=d_z+f with f(z)=−1, H has three positive singles (the f-positive sites missing z) and +2 at z. Its 16 negatives split into the six other negative Fano sites and the ten f-zero neighbors of z. The six form a coclique and none meet the ten: each already shares two positive Fano neighbors with z. Among the ten there are exactly three matching edges, since four mutually nonadjacent f-positive neighbors of z need four distinct mates. Thus E has only three possibilities. The double itself has ten negative neighbors; each positive single, nonadjacent to z, sees at least six negatives by the field equation. Hence 4·#S(H)≤2 binom(16,2)−3−binom(10,2)−3binom(6,2)=147. There are at most 3·36=108 frames per exceptional H and 14 such fields per unoriented Fano.

Finally H=d_z forces z=τ and z adjacent to all four square caps, giving at most one possible station for each S. If c opposite cap pairs are adjacent, the caps occupy 4−c of the seven matching pairs of N(z). Consecutive caps cannot be adjacent, by the triangle uniqueness on their incident square edge. E uses another pair, allowing at most 3+c choices. There are 2079 squares and Σ_S c=3Π, the three rectangular faces of each physical induced prism. The station term is at most 6237+3Π.

In the unrestricted original rank-38 chart, n=172v135, F=172v124, N123=G123_raw−99−7G014, E123=693(344a769−343a770). Thus the endpoint family prices are original linear stock, while O[k] and Π are literal graph statistics. Run `python3 -IB verify.py`; an optional argument gives the upstream progress directory to verify the pinned chart.

Independent maintainer-side replay from a persistent cloud workspace exited 0: all 34 sign models, four endpoint coefficients 45/84/114/140, original atlas raw SHA a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459, and all four literal 221 row hashes checked.
