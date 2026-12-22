# The pure K4,4 Hoffman relation has tight grid degrees

Zhang, Yongxian

Work with an actual eight-label binary Hoffman relation whose
overlap-one graph is K4,4, in a maximal extension without an
eligible Fano line. In the remaining pure case of the mixed
exclusion the associated true123 field h has six positive
stations: three (P_A) each with label A, three (P_B) each
with label B. This paper gives necessary facts about that remaining case. In
particular it gives a unique signed core conditional on no positive
edge; a positive edge is not ruled out here. It does not exclude
the K4,4 orbit or M52.

The 76 zero stations have two-label occupancies: V_A and V_B
contain the six within-part label pairs of their part, each
with multiplicity five (30 physical sites per part); and W
has one station per cross cell of the 4-by-4 grid. Thus all
old cocliques meet W in four sites. The set W is the support
of the binary sum of the four A-indicators and satisfies
A_G 1_W=0 modulo two; here A_G is actual graph adjacency.

The [rank-free unit-123 matching lemma](../2026-12-22-rank-free-true-unit123-matchings.md)
applies to both positive-edge branches.

## The unique 23-site signed core

This core calculation is made under the explicit hypothesis that
the six pure positives are independent. A priori two pure
positive sites on opposite sides could be adjacent. The
grid calculation below records separately where this matters.

Assume the pure positives are independent. The h-row equations
give d_N=6 at every positive root and d_P=d_N+2 on the
seventeen negative sites N. Hence N has exactly one edge.
Its two endpoints each see three positives, and the other
fifteen negatives see two. The nine pairs in P_A times P_B
have no common h-zero neighbor: pure A positives can only see
V_B and pure B positives can only see V_A. Their positive
common neighbors are also absent. Thus the negative sites
supply exactly eighteen cross-positive pairs. Their maximum
capacity is 15·1+2·2=19. A size-three positive neighbor set
contributes either 2 cross pairs or zero; it follows both
endpoints contribute two and exactly one ordinary negative
contributes zero. After swapping the sides, that exceptional
ordinary site sees two A positives.

For a pure positive a in P_A, the six required incident
cross-positive witness slots are realized by ordinary mixed
negatives plus edge endpoints whose opposite-part count
is one or two. An endpoint with two B contacts subtracts
one ordinary contact from that a in comparison with degree
six, while the ordinary two-A negative adds one to each of
its A positives. Thus both edge endpoints have two B
contacts and their single A contacts are the distinct
A-positives of the two-A negative. The two B-pairs must
intersect in exactly one B-positive by adjacent codegree one
(they are two-subsets of a three-set). Up to relabeling,
the endpoint patterns are {A0,B0,B1} and {A1,B0,B2},
the isolated two-A pattern is {A0,A1}, and each of the
nine cross pairs occurs in two negative footprints after
including the endpoints, with all remaining footprints at
ordinary negatives. The unique cap of the negative edge is
B0. This determines the 23-site signed core.

Consequently a V_A station cannot see all three B positives.
It is h-zero and would need five negative neighbors. Any
such neighbor seeing two of the chosen B sites is forbidden
by adjacent codegree one; there can be at most one negative
neighbor per chosen B site that sees that B site, also by
adjacent codegree one. Only the two-A negative sees none.
This gives at most four. The analogous V_B station would
get at most three (all allowed negative footprints see
one of the A sites). Thus every two-occupancy station has
at most two positive neighbors. By exact common-neighbor
counts of the three positive pairs of a part, the p=0,1,2
populations on V_A are 10,16,4 and on V_B are 11,14,5.

## Grid geometry and norm-28 edge caps

For two-subsets q of A and r of B, let F be the balanced
half-difference for the selected four-label set q∪r. It has
norm 28 from the K4,4 sign cut and is genuinely signed-unit:
on each pure four-occupancy label its value is zero, and on a
two-occupancy label it is +1, 0 or −1. Its positive shore
is exactly the five V_A(q) sites, the five V_B(r) sites, and
the four W cells of q times r. Its only possible positive
edges are V_A(q) to V_B(r) or the two W diagonals.

For any true unit neutral028, let e be the number of edges
in each shore, equal by the field equation. If p_2 and n_2
are the sums of binom(d,2) for the internal shore degrees,
then the common-neighbor and first-moment equations give
    sum_{zeros} binom(height−1,2) = 29−5e−p_2−n_2 .
Use the polynomial convention binom(j−1,2)=(j−1)(j−2)/2 also when j=0.
The identity follows from sum height=140−4e, from the
positive pair budget 182−e, and from the opposite-shore
contribution 84+8e+n_2 to that budget. Hence e≤5 universally.

Let w=e(W). Across the 36 choices q,r, each VA–VB edge
and each W edge contributes to exactly one positive shore.
Write epsilon for the number (zero or one) of positive edges of h.
For a VA site, the four B coclique quotas give
    2 d_VB + d_W = 16−4 d_{P_B}.
The pure B positive sites have 24−2 epsilon total neighbors
in VA: each sees two-label stations there, and an opposite
positive endpoint, if adjacent, uses one of the four quotas
in each of the four A-label cocliques.
At a W site, the other three A and B label quotas give
    d_VA=d_VB=(12−d_W)/2.
Summing yields e(V_A,V_B)=144+4 epsilon+w/2, so the
positive-shore edge sum over 36 fields is 144+4 epsilon+3w/2.
In particular w≤24, and w≤20 if epsilon=1 after using
the divisibility below.

For the lower bound, the total W-contact count on the sixty
VA and VB sites is 192−2w. Every d_W is even, so their
common-neighbor contribution to pairs in W is at least
240−5w, by binom(d,2)≥(5/2)d−4 for even d. Each W site
sees exactly two negatives of h, so the negative part has
total contact 32 and contributes at least sixteen. The W
part itself contributes at least w by its even degrees.
The actual pair budget is 240−w, giving 3w≥16.

More precisely, let D_i be the W degree sum in row i,
D_q the sum for its two rows in q, and w_q the number of
W-edges between the two rows of q. For a W site outside
the two rows q, its number of V_A(q) neighbors is
    2 + d_W(to the other complementary row) − d_W/2 ,
by solving the degree equations of the three remaining
A labels. Consequently
    e(W,V_A(q)) = 16+2w_{q^c}−D_{q^c}/2.
The total number rho_q of positive B contacts of V_A(q)
equals rho_{q^c}: each P_B station's four old A-label
quotas give an equally regular local multigraph (degree four
or three, as it has no opposite positive neighbor or one)
with opposite edge multiplicities equal. Thus the sum over r
of positive shore edges for q∪r is
    32−2rho_q + D_q/2−D_{q^c}/4.
It equals the same sum for q^c because a genuine neutral
field has equal positive- and negative-shore edge totals.
Comparing the two expressions shows D_q=D_{q^c} for every
q, so all four row sums are equal to w/2. Columns satisfy
the same conclusion. As all W degrees are even, w is
divisible by four. Together with the bounds above, the
only possibilities are **8,12,16,20,24** (or only **8,12,16,20**
when epsilon=1).

The positive-shore edge sum over the 36 oriented half
differences is therefore at least 156+4 epsilon. Since each
shore has at most five edges, at least twelve oriented fields,
or six distinct neutral028 lines, have five edges in each
shore, increasing to eight lines if epsilon=1.

## Excluding 24 grid edges also in the independent-positive case

In the independent-positive case, the preceding grid interval
can be shortened to **8,12,16,20**. Write F_S for all 36
oriented balanced halves. For each station y, define its
total cost over these fields as follows. When F_S(y)=0,
count binom(height−1,2); otherwise count binom(the same-shore
degree at y,2). The sum over all y is
    36·29 − 5(144+3w/2) = 324−15w/2
by the elementary neutral028 moment identity above. In
particular each cost is nonnegative.

For any zero angle height j, binom(j−1,2)≥j−2. A W station is
zero for eighteen half-differences. Its sum of heights on
these eighteen is 3d_VA+3d_VB+4d_W=36+d_W. The coefficients
3,3,4 simply count balanced four-label sets containing the
neighbor's pair and taking exactly one of the original
station's labels. So W contributes at least 2w.

A negative h-site is zero for all 36 halves. The sum of its
heights is 6(d_VA+d_VB)+9d_W, since there are six balanced
four-sets through a fixed within-part pair and nine through
a cross pair. If its positive h-neighbor count is p, its
negative h-neighbor count is p−2, so
d_VA+d_VB+d_W=16−2p. Across the seventeen negative sites
sum p=36 and sum d_W=32. Subtracting 36·2 per site shows
that these sites contribute at least 72.

There are 21 VA or VB sites with no positive h-neighbor,
by the positive-independent core above. Each contributes
at least two. To see this on VA (the other case is symmetric),
write k=d_W, which is even, and note d_VB=8−k/2.
For k=0 or 2, some opposite-part pair-label has at least
two neighbors. The half with that label and the station's
own label puts these neighbors into its same shore, and
the two orientations together contribute at least two.
For k≥6, of the 24 F-zero angles the sum of heights is
4d_VB+6k=32+4k, so their contribution alone is at least
8. For k=4, either a VB label contributes at least two
neighbors as above or each of the six VB labels contributes
one. In the latter case the four W neighbors have one in
each of the four B columns and two in each of the two
unused A rows, by the old-label quotas. Choose an unused
A row and its two W columns, and choose one A label of
the station to complete the balanced set. This is a zero
angle of height at least three (two W neighbors and the
selected VB pair). Its opposite orientation has the same
height, again contributing at least two.

Thus the total cost is at least 2w+72+42=114+2w, whereas
at w=24 its exact value would be 144. This is impossible.
No hypothesis of a realized solution of a linear
relaxation is made.

The [separate exact 289-column certificate](../2026-12-22-rank42-K44-e20-independent/README.md)
further excludes w=20 when the positive shore is independent.
