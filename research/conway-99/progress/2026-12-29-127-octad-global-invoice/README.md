# Global octad payment for repeated three-edge 127 inverses

Zhang, Yongxian

Write A3 for the genuine 127 fields with three positive edges, M2 for
raw 341s with two negative doubles, and U for the number of **unoriented
genuine native** 028 axes. The native stock is in the original
station-column convention, not all 028 fields. Then
```
3 A3 <= 37 M2 + 90 U                           (every rank and palette),
3 A3 <= 37 M2 + 30 U                           (no ordinary 016).
```
No absence of Fano fields is needed in the second line. These are
aggregate incidence bounds; they are not a global bound of 90 or 30
on the number of 127 fields at an individual axis.

**Six endpoints and uniqueness.** Use the established
[three-edge translation](../2026-12-29-genuine127-three-matching/README.md)
and [31-site inverse bank](https://github.com/mxym/math/commit/747d8c8773756fcb200e90a1ad06e323e15091c8).
Write A for the graph adjacency *in the formulas below*, d_v=(3I-A)e_v,
and D_S for their sum over S. The six matched endpoints M induce 3K2;
there are two additional isolated positives i,j. In the associated
341 field F=2Y-D_M-d_i-d_j-1 the negative doubles are i,j, the
positives are their two common neighbors h,k, and all 31 negative
singles are among the 71 vertices seeing neither i nor j. Consequently
```
T=2Y-D_M=F+d_i+d_j+1 = 2*1_{i,j}+1_Z,
```
where Z consists of the other 40 vertices in that 71-set. At every
other vertex the displayed formula gives zero, including the common
neighbors h,k. In particular Z is determined by M as the binary
support of (I+A)1_M. For two inverses with the same M, their
difference Y-Y' is a neutral integral field equal to a difference
of indicators of two pairs, with squared norm at most four.
The minimum nonzero neutral cost is 14; thus these two fields agree.
This *global six-endpoint uniqueness* does not assume the same F to
start with.

For fixed F and marked positive edge e, denote by m(F,e) the number of
inverses containing e. There are at most 37 possible e per F. In a pair
of different inverses write M=e union R, M'=e union S. The weight-eight
equality proof in the inverse bank gives: R,S are disjoint induced 2K2s,
their union H is a binary octad, its four edges are a matching, and e
is blind to H (unjoined to all of it). Conversely, given H, its
unordered partition into two pairs of matching edges (its three splits),
and e, the two six-sets and hence the two entire 127 fields and F are
unique. We need only necessary conditions, not an assertion that any
given flag lifts.

**What a lifting edge actually does.** Eight-point binary octads have
the equitable partition H (8 sites), the 52 sites seeing two vertices
of H, and the 39 blind sites B, with rows (1,13,0),(2,6,6),(0,8,6).
Among the 52, O denotes the 32 with one neighbor in each of R,S; the
ten sites T_R and ten sites T_S seeing both in R or both in S account
for the rest. This follows by counting internal pair witnesses
(1 each at the two edges and 2 at the four nonedges on each side).
The blind graph has degree six. Each blind vertex v sees equally many
of T_R and T_S: the genuine neutral difference (D_R-D_S)/2 is zero
there, and its neighbor sum is zero; this difference is +1 on R,T_S
and -1 on S,T_R. Denote this common number by q(v); it has 8-2q(v)
neighbors in O.

Fix a lift with e=ab in B. Its two sites i,j are also in B since both
positive shores are matchings. Let Y_R have M=e union R. On R,S it
has values +1,0; Y_S has 0,+1. At every T_R site the difference
Y_R-Y_S is -1; since all positives are already named, this forces
Y_R=-1, Y_S=0. The opposite statement holds on T_S. Both fields
coincide on O and B. To count their common negatives on B, consider
H_R=D_R-Y_R of charge 3 and squared norm 43: D_R squared is 88, and
Y_R.D_R=36. This H_R equals +1 at R, zero at S; on T_R,T_S its
values are -1,0, on O its value is -1-Y_R, and on B it is -Y_R.
It is therefore genuine, with five positive sites. Exactly one is
in B, so Y_R,Y_S have exactly one common negative z there, in addition
to their four common positives a,b,i,j. Nonnegativity of 2Y_R-D_M
at z forces z to see both endpoints of e, so it is the unique triangle
cap of e. In particular e lies in a triangle of B. Each Y has 19
negatives, ten at T_R (or T_S) and one in B, so there are eight common
negatives in O.

At a (and similarly b), Y_R has one positive neighbor b and hence
seven negative neighbors. One is z, q(a) are in T_R, and 6-q(a) must
come from the 8-2q(a) neighbors in O. Hence q(a)<=2. The O-neighborhoods
of a,b are disjoint since their only common neighbor is z in B.
The two need 12-q(a)-q(b) of the eight common O negatives, so
q(a)=q(b)=2. Moreover those eight negatives are exactly
Q_a union Q_b, where Q_v=N(v) intersect O, and both sets have size four.
This fully determines the two fields except for their common two
isolated positive sites in B.

**One blind endpoint, with one fixed split.** Suppose edges ab,ac both
lift at this split, and select in both lifts the field on the R side.
On H,T_R,T_S the two fields agree. If b and c are adjacent, then the
true caps are c and b respectively. Their B profiles have opposite
doubles in their difference at b,c. Outside b,c the B discrepancy has
squared norm at most four (the indicators of the two isolated pairs).
On O the common Q_a drops out so the discrepancy has square at most
eight. This neutral integral difference thus has squared norm at most
20. Subtracting the appropriately signed station column at a double
would give a charge-one (up to sign) field of squared norm at most
20+23-28=15, below the minimum 21. So at most one edge is usable per
triangle in B at a split; in particular at most three edges at a
given a, since N_B(a) has six vertices and every usable edge needs
its mate there.

If b,c are nonadjacent, their two caps z_b,z_c belong to different
matching pairs in N(a). Each of the two isolated pairs misses all of
N(a), since a is matched in its positive shore. Write s for their
intersection size and t=|Q_b intersect Q_c| (at most one, because a is
already a common neighbor). The difference of the two fields is signed
unit: on B it is +1 at b,z_c, -1 at c,z_b, and the difference of the
two isolated pairs away from these four; on O it is the difference
of Q_c and Q_b. Its squared norm is exactly 16-2s-2t. It is not zero.
In the absence of ordinary 016 the only possibility below or equal
to 16 is a norm-14 Fano field. Every zero site of such a field sees
at most one point of each shore: each of its seven negative points
sees four positives, exhausting all 2*binom(7,2) pair witnesses of
its independent positive shore, and conversely. But the difference
vanishes at a, which sees b and z_c on its positive shore. This is
impossible. In this case each eligible split has *at most one* partner
at each a, whether Fanos are present or not.

**Sum all three splits.** For a physical v in B, its eight two-touch
neighbors carry labels of unordered pairs of H vertices. A label
joining mates lies on one side for every split; a label between
different matching edges does so for exactly one split. Let c(v) count
the mate labels among those eight. The total number on one side or
the other across all three splits is 8+2c(v), or
```
sum_split q(v)=4+c(v).
```
There are four mate labels and each has six B neighbors, hence
sum_B c(v)=24. Since every eligible (v,split) requires q(v)=2,
the number of such pairs is at most (39*4+24)/2=90. At each
such pair at most three edges can be used (one without 016).
Divide by two to unmark the endpoint. Each octad pays for at most
135 collisions in general, or 45 without 016.

Lastly, three actual native signed-unit 028 axes per physical octad,
each coming from at most two octads, gives
3*number_of_octads <= 2U by the [unconditional inverse theorem](../2026-12-25-eight-root-native-028-inventory/README.md).
Apply m<=1+binom(m,2) to the 37 possible edges at each two-double F
and sum over the actual F. The global uniqueness above shows no
collision counted twice as a fixed (H,split,e). This proves the two
stated inequalities.

In rank-38 original coordinates use
M2=4158*344*a334 (also 4158*344*a3296), and the [native unit-028 debit](../2026-12-26-028-clean-low-e/README.md)
U=C028/2-6(C123-99)+693*a770. Here C028/2 alone can contain nonunit
fields; do not silently replace the genuine stock by an assumed
zero. For clarity the debit does not use a global absence of 018 or 026.
If a native raw 028 line has a positive double at x then d_x-h has
charge 1 and norm 23, and equals +1 at x. A native raw 123 can be a
station or genuine: a positive double would translate to native norm
14, absent at rank 38 by the [unrestricted native-shell theorem](../2026-12-24-unrestricted-native056-070-fricke/README.md);
a negative double would translate to cost 22 of charge 2 with a
positive coordinate, impossible by mass. An absolute value above 2
either gives an ordinary station at its positive triple or contradicts
the translated norm or mass. No station has value +1 at x. Thus the
double corresponds to a genuine native 123 marked at one of its six
positives. The signed inverse d_x-u has no second positive double and
an opposite double precisely at any other positive neighbor of x.
Consequently its one count per unoriented line is 6(C123-99) minus
the genuine native positive-edge total 693 a770. Use A3>=E-2A_total with E the genuine positive-edge count. Absence of genuine
226 is required only to substitute 693*344*a774 for E without its usual
nonunit refund. These prices do not rule out a face on which all 127s
already have at most two positive edges.

Replay: `python3 -IB verify.py` for the finite arithmetic and local
incidence identities. For the raw-341 atlas hashes and lookup replay,
use the linked original inverse theorem.
