# Three mixed 226 profiles on one square: exact margin cuts

Zhang, Yongxian

On the last rank-38 support under consideration the implication of the first cut below is particularly simple: coexistence of a clean 226 and a single-negative-hat 226 on the same physical square supplies an **independent signed-unit neutral 022** with a prescribed placement. We do not assume this field is absent. The cuts themselves hold without a rank assumption.

Let P={p,q}, H={h,z} be the two square diagonals; M_h,M_z the two pairs of edge caps, A the twenty sites touching only P, B_h,B_z the two private H-wings of ten, and D the 51 dark sites. A unit226 has charge two, two positive and 24 negative sites. Write C, S_h, S_z and T for true 226s with positive pair P, respectively zero on both H, negative just at h, negative just at z, or negative on both H. The preceding [positive-pair theorem](../../unpublished-neighbor-sieve/shared-norm-18/u226-positive-pair.md) implies all four caps are negative. If any field is dirty the caps are independent, since each opposite pair of caps contains a cap with its unique negative-neighbor slot used by its negative hat. Each cap meets exactly one A on the opposite P-wing and one B on the opposite H-wing, and has ten dark neighbors. For S_h or S_z the four cap-adjacent A sites are distinct; write A* for their 16-point complement. Each S or T field chooses eight ordinary negatives in A*, four per P-wing. An S field also chooses the two cap-adjacent A sites corresponding to its zero H corner, four B negatives all on that zero-hat wing, and five dark negatives. A T field chooses no cap-adjacent A, no B, and ten dark negatives. The statements about A* for T in this comparison are used in the presence of an S. The dark negatives always miss M.

The [clean-square theorem](../2026-12-21-226-zero-hats-unique.md) pairs C with the opposite-diagonal C'=D_{P∪H}−C on exactly the same square. In A, C is zero exactly at a set X of eight (four per P-wing); in B, it is negative exactly at a set Y of eight (four per H-wing); on D it vanishes. When C coexists with S, X is contained in A*. The sixteen selected light sites have: at a light center v, its numbers of X,Y neighbors are (0,2) if v∈X or v∈B outside Y, and (2,0) otherwise; on D they coincide. Indeed X,Y are the paired private negative-zero choices under the complementary clean fields. Each X site is isolated as a negative for the opposite clean field, so all its three A neighbors are outside X, both its B neighbors are in Y, and it misses M; similarly at Y. Counting from the opposite field's zero-row gives the complementary two contacts on light nonmembers. On D subtracting the two row counts gives equality. (Equivalently, use the clean theorem's exact description of the balanced charge-zero two-double vector.) If C occurs anywhere on the square, both diagonals have a C, so one may compare C on the same positive P as any dirty field.

Denote the one-sided negative exchange of two fields with positive P by r. Its difference is a genuine neutral field with r positive and r negative sites. The [226 midpoint](../2026-12-21-226-two-negative-hats-unique/README.md) gives r≥11. Also D_P−u−v or its negative gives a raw charge of magnitude two, norm 66−2r: both positive-site marks have norm-sum 50 and product 22 with each input. At r=18,19 the positive-charge orientation is automatically true 230,228, respectively, by short-shell purity. A positive double shifts to charge one below its minimum of 21. A negative double shifts to charge three of cost at most 33; at equality the cost equals the absolute signed sum, so every coordinate must be 0 or −1, contrary to the pivot becoming +1. Thus no230/no228 exclude these two distances for *any* co-positive pair.

## Margins and consequences

**C and S_h.** Let t=|X∩T_S| for the ordinary S_h selection on A*, and c=|Y∩U| for its negative B_z four-set U. Then r=10+t−c: the sites newly negative over C are h, five dark, t in X and 4−c in B_z. The only possible (t,c) are
```
(3,2) at r11; (4,2) at r12; (4,1) at r13.
```
Their difference always has independent shores. The newly negative sites are independent: h's negative neighbors are its old cap neighbors; B_z and dark negatives are isolated in S_h; and X is independent. The two difference shores have equal edge counts by the neutral row, so both are independent. Hence if unit024 and unit026 are absent only r11 remains, forcing the claimed true022. In this case the three newly selected X sites each see one Y_z, but cannot see either member of Q=Y_z∩U, which consists of two isolated S_h negatives. The allowed four X sites have two on each P-wing (each member of Y_z has one neighbor on each wing, and the incidences match on either side); thus the X distribution is 1+2 and the heights of the two original P corners in the 022 difference are 2,3, each also seeing h. The other opposite corner z has height two.

**S_h and S_z.** Let a be the one-sided exchange between their ordinary A eight-sets and d the exchange between their dark fives. The two forced A pairs are disjoint, the B four-sets are on different wings, and the hats swap. Thus r=7+a+d. The surviving margins are:
```
d=3: a=1,2;       d=4: a=1,2,3,4;     d=5: a=2,3,4,5,6,7.
```
In particular dark fives from different hat orientations on P have intersection ≤2; d≤2 is impossible. Under no024/no026/no228/no230 the list shrinks to d=3,a=1; d=4,a=3 or 4; d=5,a=2,3,4,5. The final six-type branch permits 022 and does not on its own eliminate the first of these cases.

**S_h and T.** Let a be their ordinary A exchange and k the intersection of their dark sets of sizes five and ten. Newly negative for T relative to S_h are z, a ordinary A sites, and 10−k dark sites. Thus r=11+a−k. The remaining margins are:
```
k=0: a=4,5,6,7;       k=1: a=3,4,5,6;
k=2: a=3,4;           k=3: a=3,4.
```
Under no024/no026/no230 this leaves k=0,a=4,5,6; k=1,a=4,5,6; or k=3,a=3. In particular a T dark ten-set meets the dark five of S_h in **at most one point**, except that the r11 case allows exactly three and forces a signed-unit 022 (and under no230 the standard same-sign edge switch makes its shores independent).

## Exact replay and physical row derivation

The standard-library-only checker enumerates stars separately in the three comparisons. In each, one vertex is colored by physical group and its two field memberships (for the first, use the fixed clean X,Y and the S_h selection). Group sizes appear explicitly at the start of each function. For each physical A center the A,B_h,B_z,D neighbor totals are (3−k,1−k_h,1−k_z,8+k); at B_h these are (2−k,1,2−k_z,8+k), at B_z (2−k,2−k_h,1,8+k), and at D (4−k,2−k_h,2−k_z,6+k). Here k_h,k_z are its M_h,M_z counts and k their sum. These follow from codegrees with the four corners; no B_h can see M_h and no B_z can see M_z. A corner sees its entire private wing, its two square-neighbor corners and its two incident caps. A cap row and its forced A and B colors are those derived above. At a noncorner, noncap center of negativity η_i in field i, the number of dark negative neighbors is
```
4 + [center is in A] − [center touches a negative hat] −4η_i
    − k − (# negative A neighbors) − (# negative B neighbors).
```
The enumeration chooses every class split consistent with those totals, subtracts the center from its own group capacity, and for a pair with two dark selections ranges over their shared-neighbor count. In the clean comparison it additionally enforces the X,Y contacts above and independence of the difference. No graph is constructed by the test.

For population s_i and column p centered in group g, every physical graph provides nonnegative multiplicities with row sums s_i, balanced i,j edge counts, and symmetric second moment sums Σ(p_i p_j+[g=i]p_j)=2s_i s_j+12s_i[i=j] for i≤j by A²=12I−A+2J. Every excluded margin comes with an integer linear combination of these exact columns, with nonpositive coefficient for every enumerated column and strictly positive target. The checker regenerates each:
```
C / S_h:  27 integer separators,   8,941 original columns,  3 residual margins.
S_h/S_z:  32 integer separators,  21,691 original columns, 12 residual margins.
S_h/T:    27 integer separators,  12,710 original columns, 12 residual margins.
```
Residuals are necessary possibilities, not existence statements. These restrictions do not give the total capacity two per square.

Run `python3 verify.py`. An independent run reproduced all 86 exact separators and all 43,342 original columns in the three comparisons.
