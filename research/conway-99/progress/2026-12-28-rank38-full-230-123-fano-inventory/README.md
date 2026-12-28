# Genuine 123s and induced Fano matchings price the entire rank-38 fourth entry

Zhang, Yongxian

For rank 38 with neither genuine 018 nor genuine 026 let D be the number
of unoriented ordinary 016 lines, A,V the numbers of genuine positive-charge
125s and 230s, respectively. On **both** fourth-branch survivors, regardless
of 228, the following bounds hold simultaneously:
```
D <= 339,       V <= 11,536,       A+V >= 15,357,       A >= 3,821.
```
This removes D=340,...,433 (94 inventory levels) and reduces the previous
230 ceiling from 19,323 by 7,787. The last displayed bound follows by
subtraction; it is not an exclusion of either support or of the graph.
These are necessary integer bounds, not counts attained in a graph.

Let F=G014/2 be the number of unoriented actual Fano axes, and J the total
number of positive edges of genuine 230s. Use the distinction between the
entire norm-23 inventory and the signed-unit part:
```
N = G123 - 99 - 7 G014,           E = 693(344 a769 - 343 a770) <= N.
```
Here E counts genuine 123s with a positive edge (there is at most one edge).
This [classification and exact count](../2026-12-22-123-ordinary-edge-stock/)
is valid on both supports; no small-face upper bound on N is used.

## 1. Single-root and square needs

For an absolute-product-two pair of 016s orient f,g acutely and write q for
the number of opposition sites. A red pair has two agreements on the same
sign. Its 2+q agreements have at most two in either sign, so q=0,1,2.
Let M count its actual opposite-pencil nonedges whose two endpoints are
*both agreements*, summed over physical red pairs. Let H2 count physical
angle-two pairs sharing an entire square. Such a pair has four agreements,
two of each sign, q=2, its two marked root flags come from the two diagonals,
and it has no agreement-cross nonedge. For each other red pair, the limits
on agreement-cross nonedges at q=0,1,2 are 0,1,2, respectively. At q=2,
no two missing crosses in one row/column: each site on the negative shore
has unit entry 2 minus its number of neighbours on the opposite root side
of the corresponding real 230. The other shore satisfies the same rule.
The [physical single-root opposite tariff](https://github.com/mxym/math/commit/ec37af4a04f9a2975fda5ffbb1bece9f2ef6a3c2)
shows each of the M records is paid by a different actual single-root
230 with a positive edge. Such a field cannot be charged by H2: its one
physical root uniquely fixes its nonsquare parent pair by Sidon. As a
result, if T counts disjoint doubles then
```
M <= min(J,V-T),       2H2 + M <= V+T,       H2+M <= V.
```
For the last inequality charge the 2H2 flags only to the at most V-M
remaining fields with at most two flags each. Shared doubles have been
[excluded](https://github.com/mxym/math/commit/a2a1bc12abf267e9205eeed47b2d6f940a3dd27f).
The section below gives a complementary tariff not depending on the
230 supply itself.

## 2. Two-difference roots on genuine 123s

Write d_u=(3I-Adj)e_u. If h=f-g has its unique opposition double at u,
orient it by h(u)=2. Its norm is 28. Then Y=d_u-h has charge one and
norm 23; Y is signed-unit. Indeed the two signed sources x=f and y=-g
are both positive at u, hence both are nonpositive at every neighbor of u
by independence of their positive shores. Away from u, h takes only unit
or zero values. Consequently Y has an **isolated positive u**.
The unordered signed pair is fixed by Y and u, since d_u-Y=x+y is
nonzero and [016 Sidon](../2026-12-24-all-016-sidon/) applies.

When q=2 its two doubles have opposite signs: two positive doubles u,v
would be nonadjacent on the positive shore of f. Then d_u+d_v-h would
have charge two, norm 50+28-56=22, forcing every coordinate zero or
minus one by the sum -22. Yet at u it is +1. Negation handles two negative
doubles. Write h(u)=2,h(v)=-2. If u~v, Y_u=d_u-h and Y_v=d_v+h
are again signed-unit genuine 123s. At u and v they are positive; at
any neighbor other than the other double the previous sign argument
excludes a positive neighbor of their respective marked roots. Thus u,
respectively v, has precisely one positive neighbor. If u,v are not
adjacent, Section 3 gives a different receipt.

For any of these physical roots at u we have x+y=d_u-Y with signed
distinct 016s, each positive at u, x.y=-2. Suppose the same Y has a second
such root at v. Two same-oriented summands cannot be shared, since subtracting
would give d_u-d_v as a difference of two 016s. Its norm is 42 or 56;
the norm between different 016 lines is at most 40, while for the same
underlying line it is 0 or 64. Oppositely shared summands are also
impossible: for x in the u-pair,
```
x.(d_v-Y) = 14+7(x(v)-1).
```
Its minimum is zero, whereas summing against -x and a different 016 is at
most -12. Now if u,v were not adjacent, x(v)+y(v)=-1 (since Y(v)=1),
so one of the two is zero there. Its dot product with d_v-Y would be
seven. The two distinct-line cross products are in {0,+/-1,+/-2,+/-4}:
no true 026 excludes three, and the full fourth-entry angular spectrum
has no magnitude above four [as in the unrestricted source
invoices](../2026-12-26-230-roots-global/). Two allowed values cannot sum
to seven. Therefore the roots of Y form a clique of positive sites.

Let C1 count red pairs with q=1, B_e count red q=2 pairs with adjacent
doubles, and B_n count red q=2 pairs with nonadjacent doubles. A field
paying C1 has only its isolated root. A field paying B_e has at most the
two ends of its one positive edge as roots. A root determines its signed
summands, and hence the unordered physical original 016 pair, uniquely.
Every B_e pair gives two flags, one from each signed direction (distinct
marked sites even before counting fields). Thus
```
C1+B_e <= N,                  B_e <= E.
```
These inequalities use the genuine 123 stock just defined as N, not a
no-230 ceiling. In particular C1+2B_e <= N+min(N,E).

## 3. Only three double-nonedge bills per actual Fano

For u not adjacent to v, the norm-14 Fano
w=d_u-d_v-h has w(u)=1 and w(v)=-1. Fix one orientation on its underlying
axis. A ticket is an opposite *nonedge* p,q with w(p)=1,w(q)=-1 and
```
H_pq = d_p-d_q-w = x+y,
```
where x,y are distinct signed ordinary 016s. At the endpoints both sources
are +1,-1, they have product -2, and x.w=y.w=0. Indeed x.(d_p-d_q)=14
and x.(x+y)=14. A ticket identifies a unique original physical parent
pair up to signs and order by Sidon, so B_n is at most the number of
tickets across all Fanos.

First the tickets on w form a matching. If (p,q),(p,s) are distinct, q,s
are independent negative sites and p is nonadjacent to s. Thus H_pq(s)=1;
one of the first two sources, say x, is zero at s. It would have
x.H_ps=7. Any common same-oriented summand would give the other two
sources a difference of norm (d_q-d_s)^2=42, impossible as above.
An opposite summand is impossible since both are positive at p. Hence
seven is the sum of two distinct-line products, impossible. Replacing
w,p,q by -w,q,p proves disjointness at negative endpoints.

For two distinct tickets (p,q),(r,s) put alpha=[p~s], beta=[r~q].
Four endpoints are different by matching; p,r are nonadjacent as are q,s.
If the two source pairs have no common underlying line, for EACH first
source x the total x.H_rs = 7(x(r)-x(s)) is a sum of two allowed
products. The only available multiple of seven is zero. It follows that
H_pq(r)=H_pq(s), i.e. beta-1=1-alpha, so both cross adjacencies are present.
If they share a same-oriented source x, then x(r)=1 and x(s)=-1.
Imposing H_pq(r)=beta-1<=0 and H_pq(s)=1-alpha>=0 on the other **unit**
source again forces beta=alpha=1. In the remaining case of an oppositely
shared source, H_pq+H_rs is the sum of the two remaining 016s, including
the possibility that these remaining sources are on the same line. But
```
||H_pq+H_rs||^2=28+14(alpha+beta)
```
because H_pq.H_rs=7(alpha+beta)-14. The values 42,56 are impossible for
a two-source sum, also when its two lines coincide (then 0 or 64).
Hence this last possibility requires alpha=beta=0. It cannot happen:
the opposite-nonedge incidence between the two seven-point shores
is a 2-(7,3,1) Fano plane (the complementary design to the ordinary
2-(7,4,2) opposite-neighbor blocks). Two different positive points p,r
cannot have two different common opposite nonneighbors q,s.

This proves that the selected nonedges form an **induced matching in the
Fano point-line incidence graph**. For four selected points with no three
collinear, at any of them each of its three lines hits another selected
point. If three are collinear, the three lines through the fourth all
meet that selected triple. Four collinear points cannot occur. In all
cases it is impossible to give every one of four selected points a
private line. At most three tickets remain per unoriented axis:
```
B_n <= 3F.
```
The checker additionally enumerates all point subsets and line matchings
on the seven-point plane. The tally by positive size 1..7 is
21,84,84,0,0,0,0; this permits triples combinatorially, not necessarily
in an actual graph.

## 4. Assembling the price

For each physical nonedge with t opposite 016s, the non-red pairs form a
triangle-free graph by the hereditary clean-pencil theorem. There are
32D total incidences on 4,158 such pencils. Mantel as in the
[preceding tariff](https://github.com/mxym/math/commit/ec37af4a04f9a2975fda5ffbb1bece9f2ef6a3c2)
requires debt d_k=32kD-4158k(k+1) for every k>=0. Red records with both
sites agreements cost M, while those with both sites oppositions are
a subset of the B_n pairs, at most one per pair. Hence d_k<=M+3F.
The q=0,1,2 agreement-cross limits together with H2 being all four
agreements in a square give M+2H2<=C1+2(B_e+B_n), whence
```
d_k + 2H2 <= N+min(N,E)+9F,
T <= V + 3F - d_k,       J+3F >= d_k.
```
The no-228 equality and any no-230 limit are *not* used. This proof does
not assume that Fanos spent in other valid inequalities are disjoint.
Every ledger inequality above holds on the very same physical graph.

The retained original-coordinate rows (RHS nonnegative) include:
* `123MH/Y123/.../0/1` is 2N+9F-d_1; the earlier 21F comparison
  uses 2N+63F-d_1. In its comparison with h=3 the lower H2 bound is
  60D-12,474-H4max, with H4max=L24+1386-G121, from the existing
  [square tariff](https://github.com/mxym/math/commit/870d1f230efca132d8bd50f3271b85d1ce7ceccb).
* `pair/opp230/1/k` substitutes T<=V+3F-d_1 in the same published
  same-shore need 56kD-4158*C(k+1,2)<=V+T+U+2b4, where U is true
  228 and b4 counts unoriented angle-four pairs. The comparison with
  21F, or with the previously proved 022 capacity, works identically.
* `E022bound` is J<=4L22 from the [positive-edge bijection and
  022 shore matching](https://github.com/mxym/math/commit/019a5d6be0d3b7a39407aa84f0c14ce9a7111fa2).
  `true123edge` is E<=N; `opp230J/1` is J+3F-d_1. Other rows
  are inherited unrestricted physical/cone, Fano, color, and native
  042 prices. Only non-color equalities are absence of real 018,026.

Run `python3 -IB verify.py` in a full repository checkout. The
checker uses integers and exact fractions; no optimizer or network is
needed. As a comparison it also replays three weaker receipts obtained
by charging 21 per Fano (D<=417,V<=16,629,A+V>=14,631). Then it checks
the sharpened receipts for -D,-V,A+V: respectively 47+39,47+50,52+50
nonnegative/signed terms and every one of 221 coefficients. Fractions
with certified floors -340,-11537,15356 give the integer conclusions.
The arguments to run against split cached inputs are source verify.py,
four-family ZIP, small-shelf verify.py, six-type replay.tar.gz, fourth-angle
joint.b64, in precisely the same order as the preceding stock publication.

