# Mixed positives in a Hoffman K4,4 binary relation are impossible

Zhang, Yongxian

Work in one maximal extension with no eligible neutral norm-14
Fano line. Suppose eight actual Hoffman indicators sum to zero
modulo two, their overlap-one graph is K4,4, and hence their
other overlaps are eight. Split their labels into the two parts
A,B of this contact graph. Then there must be exactly six
four-occupancy physical stations: three labeled by all of A and
three labeled by all of B. Every other occupied physical
station has occupancy two. In particular the cross-part two-label
stations form a sixteen-site binary kernel word, one in each
of the sixteen cross cells. This does not yet exclude the
pure-three-plus-three layout, the whole K4,4 binary-relation
orbit, or M52.

## The unit charge-one field and the positive-label possibilities

Write g for half the sum of the eight positive indicators,
minus the all-ones vector. Its charge is one and its norm is 23:
the sum of pair intersections is 12·8+16·1=112.
Its value at an occupancy m is m/2−1. A value +3 would make
g the literal station there (subtract that station and get
norm zero), so all eight cocliques would have a common site.
That case was excluded in the short binary relation paper
b8e6b9ef. A value +2 would similarly give an eligible norm-14
neutral field. Thus g is a true unit123, with six positives,
seventeen negatives, and 76 zeros. Each old coclique contains
three positives: its product with g is half of
22+3·8+4·1, minus 22, equal to three. No old coclique
contains a g-negative station.

The positive graph of any true123 has at most one edge. Indeed
if the six positive sites are P and have e edges, D_P−2g has
charge four and cost 74−14e. At e≥3 it is below 44. At e=2
it has cost 46 and has +1 at at least two isolated positive
sites; the allowed defect at charge four is only two, so this
is impossible as well.

A positive site has four labels. It cannot have a three-one
split across A,B. If it has a positive neighbor, that neighbor
must have the complementary four-label set by coclique
independence. The four omitted cocliques each see four neighbors
of the positive site. In the absence of a complementary positive
neighbor these contacts are all at two-occupancy stations,
and give a regular weighted graph of degree four on its four
omitted labels. Opposite pair multiplicities coincide, as follows
by adding vertex degrees at a pair and subtracting the sum for
the complementary pair. Because the four omitted labels split
one-three, each of the three opposite-pair slots uses a
cross-part pair. Each cross intersection is one, so each slot
is at most one, whereas their sum must be four. If a
complementary positive neighbor exists, the same constraints
require degree three after deducting that neighbor. But all
three omitted cross cells are then occupied by that very
complementary positive station and have no two-occupancy
population at all. Again impossible.

Let c count the remaining possible mixed positive type,
two labels in each part. Each of the six positive sites is
now pure or two-two. The summed binary indicator of the
four A-cocliques equals that of the four B-cocliques. Its
support W consists solely of the cross-part two-occupancy
stations, because all positive sites have even occupancy in
each part. Thus |W|=16−4c. It is nonzero since otherwise
four old indicators would be a binary relation, which is
already excluded. It lies in the binary kernel of the actual
graph adjacency A_G. For any such nonzero support of weight
m, all d=d_W are even, and the strongly regular equation
gives sum d(d−2)=2m(m−8)−2e(W). The left side is nonnegative,
so m≥8. Consequently c≤2. The total of the positive
occurrences in each part is 4·3=12, so c is even. If c=2,
the parts each have two pure positive sites; each label needs
one remaining positive occurrence, so the two mixed labels
are complementary.

## Applying the exterior-height bound when c=2

Let t,t' be the two complementary mixed positive stations.
The signed half of the four indicators containing t minus
the other four is a neutral norm-28 field: its sign cut has
eight edges in K4,4. It has +2 at t and −2 at t'. If
these are not adjacent, removing the positive station shift
and adding the negative one gives a native norm-14 field.
Thus t,t' are adjacent, accounting for the only positive edge.

Let S be the four labels containing t, and put
    F = sum_{i in S} 1_{C_i} − 1 − D_t .
The four actual cocliques contain t, with the two same-side
pairs meeting in eight (including t) and all opposite-side
pairs meeting just in t. Their two sets of seven extra pair
intersections are disjoint, and no other site is repeated.
The other 56 selected nonroot sites occur once. These sites
all miss N(t). Hence F is zero on t and N(t), +1 on the
two seven-sets, −1 on the 14 uncovered nonneighbors of t,
and zero elsewhere. This is a genuine neutral norm-28 field.

At t' it is zero: t' is outside the four chosen cocliques
and is adjacent to t. Each of those four cocliques needs four
neighbors at t', of which t gives one. No other positive site
is adjacent to t'; unoccupied negative sites belong to none
of the four. The four cross cells among S already contain t
as their unique intersection, so no two-occupancy station in
one of those cross cells exists. The remaining contacts at t'
must therefore be precisely three two-occupancy stations on
each of the two same-side label pairs in S. They lie in the
positive shore of F. The other four members of that positive
shore are pure positive sites of g and so cannot be adjacent
to t'. This gives exact exterior height six, contradicting
the independent universal norm-28 height lemma below.

## Exterior heights of genuine neutral norm-28 fields

See also the [standalone proof](2026-12-22-rank-free-neutral-028-height.md).

For completeness the general argument is included. At a zero
station v the two shores have equal neighbor count h. Suppose
h=6 or 7, and let X,Y be the h positive and negative neighbors.
For X write j for the sum of same-shore degrees at these
vertices. The exterior negative shore has 14−h stations,
and they receive at least 3h+j contacts from X: each X site
needs 4 plus its same-shore degree on the opposite shore,
and at most one is in N(v) by adjacent codegree one.
Each pair of X vertices already shares v, so the exterior
negative contact pair moment is at most binom(h,2).

For h=6, the moment lower bounds on eight stations for totals
18,19,20 are 12,14,16. Thus j≤1 and X is independent. If
j=0, the unused pair budget among external zero stations is
at most 3, and if j=1 at most 1. The external zero contacts
from X total 54−2j, so in both cases at least 51 distinct
other zero stations are touched. The same holds for Y.
There are only seventy zero stations besides v, so at least
32 other zero stations touch both X and Y. But the neighborhood
matching of v has at least five X–Y edges (only two zero
neighbors and both shores here independent). Those five pairs
already have their unique common neighbor v, and each remaining
X–Y pair has at most one other. This bounds the number by
36−5=31, a contradiction.

For h=7, the moment on seven stations for total 21 is already
21, so j=0, all seven neighborhood edges join X to Y, and
the external negative sites consume the entire pair budget.
Each of X,Y touches 63 distinct other zero stations. At least
56 touch both, exceeding 49−7=42. Thus exterior height is
at most five.
