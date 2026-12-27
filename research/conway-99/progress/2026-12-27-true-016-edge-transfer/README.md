# True 016 edges: a 127 transfer, a three-way split, and the middle double-site stock

Zhang, Yongxian

For a fixed source size i let E(i,k) count **all unordered, actual 016-difference pairs** of equal-size neutral sources at their common eligible positive root p and slot Q. This can include unselected edges. Count each unordered edge once per issuing root, not once per orientation. A subset (true star leaves and actual rectangle sides, for example) is priced just once by the same inventory. Every edge has a well-defined k in {-1,0,1}. We give physical upper prices for all three cases, in particular for the costly middle case **without charging any field with no real double**. The original rank-38 atom formulas below cover i=20,22,24,26. At 18 the prior [same-slot 018 theorem](../2026-12-24-unrestricted-slot-018-pairs-four-differences.md) already includes the 43-per-true-016 stock; at 16 the same-slot actual 016 repeat is absent.

## Two signed 127 markings give an exact edge map

Orient the difference u so y=x+u; write S for its 16-site support, P,N for its shores, H for its eight height-two sites and Z for its eleven blind sites. Other exterior sites have height one. Let d_S=sum_(r in S) d_r. The two negative-charge-one, norm-27 signed units
```
 eta_P = 1 + (d_S+u)/2 = 1_Z-1_H+1_P ,
 eta_N = 1 + (d_S-u)/2 = 1_Z-1_H+1_N
```
are actual fields: d_S is -1 on S, -4 at H, -2 at height one, zero at Z. Their opposites are the two genuine 127s on this one positive eight-set. The [positive eight-set matching](../2026-12-21-u127-positive-fiber-two.md) means either eta determines the other and the unoriented 016, although we never assume an **image** without eta recovers the slot.

Equal source norms give x.u=-8; put 2k=sum_S x, even by parity. Since x.d_S=7 sum_S x, the eta products are 7k-4 and 7k+4. Define
```
 z=x-eta_N,           q=x+eta_P,           b=d_p-q.
```
These are invariant under exchanging endpoints and negating u (high/low eta swap in precisely the necessary way). The first two are charge +1/-1, norms i+19-14k and i+19+14k. The absolute-charge-one minimum 21 and i<=26 force |k|<=1. At an eligible blind p we have z(p)=0 and q(p)=2. The third field b has charge two, norm i+18+14k, and b(p)=1 since d_p.q=12. On S, z and b are both in {0,-1}, and they are complementary there: z has exactly 4-k negatives on each 016 shore, b has 4+k. This follows directly on P,N from x being a unit and x+u being a unit; zero product with u gives equality of the two shore counts. As a check their sum is d_p-2*1-d_S; their product is 29-i.

Fix either the unsigned 016 and z, or the unsigned 016, b and p. Then the original **unordered pair** is determined: use either orientation of the fixed line in the displayed equation, yielding the two original endpoints. A surviving p then recovers its own Q. In contrast z,p alone need not determine Q or an axis.

On the actual C8 8x8 support board the minimum number of induced edges in an m-by-m choice of sites is 2,4,10 for m=3,4,5. All 64 minimizers for m=3 are matchings of size two. Every graph edge belongs to at most 20 genuine unoriented 016 supports by the [physical three-tip theorem](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca). With a prescribed blind vertex r, an edge whose two ends are remote from r is in at most 16 such supports with r blind: at one edge endpoint a, the 4-tip opposite-shore block must include the other endpoint c. Of the two common neighbors of a and r neither is c, and at least one is outside the matched pair of c. That tip cannot be in the block. At most 50 of the 60 transversal triples containing c survive (a further prescribed nonmate occurs in ten). Each support spends three different surviving triples, with no repeated triple, giving floor(50/3)=16.

## k=-1: genuine small charge-two shapes

Here b has charge two and cost i+4<=30 and is signed-unit. A positive double would shift by its station to charge one below 21; a negative double shifts to charge three of norm <=33 but with a positive pivot, also impossible. Larger entries only strengthen the inequalities or are excluded by the integer signed defect. Put m=(i-18)/2, its actual positive count. A negative site of b has as many negative as positive neighbors by the eigenrow, so every negative-negative edge has an endpoint adjacent to at least one positive. The total number of negative-negative edges of b is 4m+e_plus(b), where e_plus counts its positive-positive edges (sum the positive and negative rows). Each actual axis contains three b-negative sites on each shore, hence at least two such negative edges. Its p is positive and misses both ends of each because it is blind. For a fixed b and negative edge, at most m-1 positive p miss both ends, and at most 16 actual axes for each such p. Thus for m>=1
```
 E(i,-1) <= 8(m-1) sum_(true b of charge 2, norm i+4) [4m+e_plus(b)].
```
At i=20 this vanishes; equivalently the sole b-positive p makes all negative edges lie entirely in N(p). For i=22,24,26 it yields at most 72,240,528 per genuine 226,228,230, respectively, without omitting fields with e_plus=0. At i=22 the two negative edges required on the axis are a matching capped at the *other* b positive: each vertex of both edges needs that sole available positive neighbor. It is a true height-two site of the axis (an outside graph site sees at most four 016 support points). Three or more induced negative edges are impossible in this case: every such edge has to sit in that positive's link matching, on at most four 016 neighbors.

## k=0: every physical emitting root is covered by a real double flag

Write Z_plus,Z_minus,H_plus,H_minus for the counts of x values +/-1 on the two sets Z,H. Summing the neutral equation against S, or using the two eta products, gives
```
 Z_plus + H_minus = 6k + Z_minus + H_plus.
```
Indeed A1_S=2*1+2*1_S+2*1_H-2*1_Z. The eligible p are among the Z_plus sites. For the field z the negative doubles are exactly Z_minus, its positive doubles exactly H_plus (there are no doubles on S). Thus at k=0 no unit z can produce such a root. At k=1 there are at most six additional unflagged roots for the fixed (z,u) besides those covered by real doubles. This is a numerical assignment for each fixed z,u; it does not require identifying p with the paying station.

For an actual charge-one shell of norm n define:
* L(n): number of unordered edges with two -1 sites across all its fields;
* X(n): number of such field/edge pairs together with a separate +2 site anywhere;
* Y(n): number of such pairs together with a -2 site *nonadjacent to both endpoints*.
These are real marked stocks on raw fields, not signs on unrelated stations. For n=i+19 and n'=i+5,
```
             4 E(i,0) <= 20 X(n) + 16 Y(n),
             2 E(i,1) <= 120 L(n') + 20 X(n') + 16 Y(n').
```
In fact for fixed z,u the common-root count is bounded by the assigned double flags plus the possible six usual roots. Charge each assigned item at every negative edge of z on S (at least four or two respectively). For fixed z, edge, positive-double station one can use at most 20 axes; for a negative-double station it is blind and the edge remote, so at most 16. Each of the six unflagged labels costs at most 20 per edge. Distinct real axis/edge/root incidences are counted with these multiplicities; there is no separate factor 99 or undetected Q ambiguity. In particular 2E(i,1) can also be bounded by 160L(n') alone: in the cheap z shell there is at most one double of either sign. Shifting a positive double down gives neutral cost i-4<=22, a signed unit; shifting a negative double up gives a charge-two signed unit of cost i+4<=30. A second double of the same sign would persist or worsen. These alternative estimates pay the same population.

## Original rank-38 marked rows (i=20 through 26)

Rows list atoms (L; plus-double remote, one adjacent endpoint, triangle; minus-double remote). The multipliers for L, X's three terms, and Y are 344 times respectively 693,49896,16632,693,49896. The remote triple has a distinguished isolated third vertex and an edge: for each of 693 edges its closed endpoint-neighborhood union has 27 vertices, leaving 72. The induced path has 8316 choices and two positions of the distinguished site among its endpoints. On a triangle there are 231 choices and three positions. Every norm residue here is ordinary: (9n-11) mod7 is nonzero.
```
 i  k    L       X_remote  X_path X_triangle  Y_remote
20  0   unused    1927      2970     3775      2113
22  0   unused    1938      2984     3779      2124
24  0   unused    1949      2998     3783      2137
26  0   unused    1958      3011     3786      2150
20  1    553      zero      2848     3722      zero
22  1    558      1842      2862     3729      2028
24  1    563      1853      2876     3736      2034
26  1    568      1864      2890     3743      2046
```
The two zeros at 20,1 have **physical** proofs. With n'=25, a positive double shifted down gives a true 016, whose negative shore, including all remote -1 sites, is independent. A negative double shifted up gives a true 224 with its unique positive at the pivot; its remote negative sites have negative degree zero. In neither case can the marked remote negative edge exist. Neither zero is inferred from a missing index. Recompute all listed nonzero labels with the unchanged [station archive](../2026-12-21-rank38-five-support-54/station-atlas.tar.gz). This is an actual graph-wide price and a sign-resolved localization, not a numerical contradiction with the rank-38 lower bound. For instance in the localized tree, an entire 16x16 square has four distinct rooted physical 016 edges, a mixed rectangle two; the fourfold and twofold demands can be combined with any disjoint charged star leaves in *one* use of these E(i,k) stocks, rather than rebilling the very same E at each shape.