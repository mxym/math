# No independent 2:2 in an angle-ten common board; at most six balanced four-pin extensions

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), orient two genuine 018 lines to inner product ten. Their five shared positives and five shared negatives **cannot contain an independent set with two of each sign**. Consequently on four independent vertices with two specified positive and two specified negative signs, at most **six** distinct 018 lines have these values. No rank or palette assumption is needed. Together with [the 3:1 bound](../2027-01-01-three-one-six/), any prescribed mixed signing on four independent points has at most six owners.

## The missing rectangle

At product ten there are [exactly five agreements of each sign](../2026-12-25-all-rank-018-slot-and-support/), no opposite contacts, and degree four on the bipartite support of either line. The [private crossing](../2026-12-24-018-angle10-low-crossing-excluded/) has size e=11 or 12. The common five-by-five board has e+4 edges: on either field, subtract the same mixed incidence rectangle from the total degrees of five common positives or of four private negatives.

Suppose the upper left two-by-two block is zero. Call the first two vertices of each shore pins. Each pin has degree at most three within this board. Two rows, or two columns, can share at most two entries.

If e=11, there are fifteen edges. A shore with no vertex of degree four would be entirely of degree three. Its two pins would both see the remaining three vertices of the other shore, impossible. Thus both shores have a vertex of degree four. Each such vertex has no neighbour in the support of the short difference of the two fields: all its opposite neighbours are already shared, and its own shore is independent. This contradicts the [dual-blind theorem at crossing eleven](../2026-12-24-angle10-dualblind/).

If e=12, sixteen edges are needed. Each of the two rectangles from a pair of pins to the opposite three nonpins has at most five edges by the common-neighbour bound. The residual three-by-three board has at most seven. Hence one pin rectangle must have five. Transpose if necessary: two of the nonpin rows see both column pins, and the third sees one. The first two of these rows cannot share any of the three nonpin columns, so the three-by-three has at most six edges. To reach sixteen, equality is necessary: the third row must see all three nonpin columns, and the first two rows take three entries between them. One of those two therefore shares at least two nonpin columns and one pin with the third row. This is impossible as well.

## Integral projection

Suppose seven lines have the prescribed 2:2 trace s, zero-extended off the pins. Let G be their sum and D=3I−A, where A is adjacency. The missing rectangle forbids product ten and the support theorem forbids nine. Therefore
~~~
G² ≤ 7·18 + 2·8·C(7,2) = 462.
~~~
Since D²=21I−7A+2J, (Ds)²=84. Also DG=7G and G·Ds=196. Thus the integer vector Y=3G−7Ds satisfies
~~~
Y² = 9G²−84·49 ≤ 42.
~~~

Any vertex adjacent to pins of both signs is zero on all the fields. A vertex touching three pins alone would contribute 49 to Y². If a vertex touches all four, the two positive pins have at most one other common neighbour. Each field sends eight edges from these two pins to the seven unpinned negatives, hence needs this other common neighbour. It must see neither negative pin and be negative on all seven lines. Its entry of Y is −21+14=−7, again impossible.

Thus every pin pair has two common neighbours, all twelve distinct, none seeing a third pin. For the positive pin pair two sites see both and sixteen see exactly one and no other pin: of 28 incidences remove four to the common neighbours and eight to sites also touching a negative pin. Every site in the two groups is negative or zero in every field. Let T be the total negative frequency on the two common neighbours, with 7≤T≤14. The sixteen single sites have total negative frequency 56−2T. Their joint cost with those two common neighbours is bounded below by
~~~
min Σ_{16} (3r_i−7)² + min Σ_{2} (3s_i−14)²,
Σ r_i = 56−2T,      Σ s_i = T.
~~~
The integer minima occur at frequencies differing by at most one. For T=7 through 14 the bounds are respectively 75,48,39,30,39,48,111,174. The negative pins give the same lower bound on disjoint sites. Thus Y²≥60, contrary to 42. In particular this argument does not need to exclude opposite signs at other common sites.

Run `python3 -IB verify.py` to exhaust the labelled boards with the indicated empty rectangle at fifteen or more edges, and to check the projection and integer frequency arithmetic.

