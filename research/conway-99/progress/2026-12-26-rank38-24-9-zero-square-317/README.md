# Global 24/9 root price from the zero squares of paired true native 123s

Zhang, Yongxian

Let S count original-native signed-unit 123 fields with ordinary sum +11 (one fixed charge orientation), and E those having an edge on the six-point negative shore. At rank 38 every extremal 24/9 physical root counted in K24 has an actual such Y, zero on the root nonedge *and* its common-neighbor diagonal, by the [physical marking theorem](https://github.com/mxym/math/commit/bbebe634a7b73b42dcc028450f2726f9aca2af9f). Across the whole graph, with no absent marking class,
~~~
E is even,   K24 <= min(4158, 1404 (S-E) + 1125 E).
~~~
This is a further upper price in the published short-pair inequality 4N >= 7B - 544698 - K24. With S=1 it lowers the allowance from 4158 to 1404, with two paired fields to 2250. For large S this particular row can saturate. The bound counts diagonals, not source embeddings or oriented edges. It does not exclude either 24/9 type or an entire rank. The support-square bounds below apply at any rank to actual unit fields for which the stated station mate is also unit; at rank 38 native station closure guarantees this.

## Counting zero squares of one 123

In SRG(99,14,1,2), all induced squares are chordless, there are 2079, each vertex lies on 84, each adjacent pair on 12, and each nonedge on one. For a vertex set T of size m, edge number b, triangle number t, total wedges h=sum_(x in T) binom(deg_T x,2), and square number Q(T), inclusion-exclusion gives
~~~
Q(outside T) = 2079 - 84m + binom(m,2) + 11b - h + 3t + Q(T).
~~~
Indeed three vertices lie in a square exactly when they induce a 2-edge path, then in a unique square, since the nonadjacent endpoints have exactly two common neighbors.

Write L (six negatives), C (17 positives). From A Y=2·1-4Y, a vertex on L sees 6+its L-degree vertices of C, a vertex on C sees 2+its C-degree vertices of L. As in the [pointwise theorem](https://github.com/mxym/math/commit/af4ef07bf0cd451e16d8d69bc24c2b097ab32100), L spans b=0 or 1 edges and C spans b+1.

If b=0, C has one edge xy. If their three-element L neighborhoods are disjoint there is no triangle; otherwise they intersect in just one point and t=1. Put n_ij=number of C vertices seeing a pair ij of L; all n_ij<=2, their sum is 21, and every square of the support alternates shores, hence corresponds to a pair with n_ij=2. In the t=1 case exactly four L sites have odd weighted degree sum_j n_ij (the four sites in exactly one of the two triples, weighted degree 6+number of those triples containing that site). Thus at least two pairs have n_ij=1. The number of singles is odd, so at least three; there are at most nine alternating squares. For t=0, even the raw upper ten suffices. Here the support has 37 edges and h=117, yielding at most 702 zero squares.

If b=1, the two edges in C must be vertex-disjoint. Otherwise the center of their path sees four L points, and each endpoint sees three with at most one overlapping the center's four, since the endpoint and center are adjacent. Both endpoints therefore see both remaining L points as well as their common path center, impossible for distinct nonadjacent vertices. Now there are at most three triangles, one per internal same-sign edge; the alternating squares number at most 12, since sum n_ij=25. Every nonalternating square uses the one L edge and one of the two disjoint C edges (at most two squares). The support has 41 edges and h=153, hence at most 721 zero squares.

## Two 123s with the same negative edge share at least 317 zero squares

For such Y with L edge uv, let d_i=(3I-A)e_i and Y'=-Y-d_u-d_v. This is another original-native charge-of-sum +11 field of squared norm 23: Y·d_u=Y·d_v=-9, and (d_u+d_v)^2=36. At u and v its coordinates are -1, so it is not a negative station and is unit by the published native-123 classification. It too has the same unique negative edge, the transformation is an involution, and it cannot fix Y (the station sum is odd at all 24 sites adjacent to just one of u,v). Thus edge-marked fields are paired. Let c be the common neighbor of u,v. There Y=Y'=+1 since Y+Y'=2. On the 24 sites adjacent to exactly one of u,v, Y+Y'=1, exchanging 0 and +1. Far from u,v, Y'=-Y. Both fields have 17 positive and 6 negative sites, so each uses 12 of the 24 private neighbors; the other four positives and the four negatives outside the edge lie far. There are exactly eight far support sites F with four on each shore. The union T of the two supports equals the 27 sites B=N(u) union N(v), plus F.

Within F the two four-point shores are independent (each is among the negative sites of one of the mates). At a far positive site for Y, its degree across F equals 2+its positive Y degree, since u,v are far and all its negative neighbors lie in the other four sites of F. Likewise use Y' on the other shore. Consequently the F degrees are two or three; the number of F edges is 8+s with 0<=s<=2, since the only two positive edges of Y are disjoint and no Y-positive edge lies within F. Exactly 2s vertices have degree three. Let q=|F intersect N(c)|. For a far site f, the two common neighbors with each of u and v supply 4-1[f~c] distinct neighbors in B. As a negative of one field it needs six positives, thus deg_F(f)>=2+1[f~c]. In particular q<=2s.

The 24 boundary sites of B other than u,v,c each have three neighbors in B. Indeed the two private 12-sets on u,v each induce a matching (every vertex's 14-neighborhood induces seven disjoint edges); a private site sees one private site on the opposite root by the nonedge common-neighbor count, and does not see c. The singleton c sees only u,v in B. In total B spans 51 edges, and T spans 91+s-q. Writing x_i for the number of F neighbors of private boundary station i gives sum x_i=32-2q. Write
~~~
H_F = sum over unordered pairs in F of their number of common neighbors in T.
~~~
Its contributions come from the 24 private sites, c, and F, giving H_F=sum binom(x_i,2)+binom(q,2)+8+4s. The degrees of T are 14,14,2+q, followed by 3+x_i for the 24, then 6+delta_f-1[f~c] over F, where delta_f=deg_F(f)-2 is 0 or 1. Since 1[f~c]<=delta_f, exact summation gives h(T)=463+8s-10q+H_F.

Let a be the number of edges of F whose unique common neighbor is in T, g the number of F pairs with two common neighbors in T, and Q_F the number of squares entirely in F. Then
~~~
t(T) >= 13+a,    Q(T) >= 12+16+g-Q_F,
H_F-g <= 20-s+a,    Q_F <= 2+s.
~~~
For the first inequality the 13 different triangles through u or v are distinct from the a triangles with two F sites; F is bipartite. The 12 squares on edge uv are in B. For each of the eight f the pairs (u,f),(v,f) give two distinct squares with exactly one F site, using their two common neighbors in B. Each counted pair for g gives a square with at least two opposite F sites; the only double counts are the Q_F all-F squares. H_F-g counts F pairs with at least one common neighbor in T, so is at most the 20-s nonedges of F plus the a edges. On one shore of F the partners have degrees two or three, summing to 8+s, so the sum of pair incidences used to make alternating F squares is 4+2s; each square uses two. This proves the last bound.

Apply the identity for T of size 35:
~~~
Q(outside T) = 272+3s-q-H_F+3t(T)+Q(T)
             >= 319+4s-q+2a-Q_F
             >= 317+3s-q >= 317.
~~~
Thus for a paired Y,Y' the *union* of their available zero squares numbers at most 2*721-317=1125. An unpaired no-edge field contributes at most 702. Each physical square offers at most two root diagonals. Summing the union bound over S-E single fields and E/2 pairs gives the stated K24 price. Overlaps between different pairs were not assumed absent. No sufficiency of a zero square is used.

Replay the integer bounds with python3 -I -B verify.py.
