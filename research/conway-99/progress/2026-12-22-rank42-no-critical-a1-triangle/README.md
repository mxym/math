# No critical triangle in a full no-Fano Hoffman intersection graph

Zhang, Yongxian

In a fixed maximal extension of a hypothetical Conway graph, suppose
there is no eligible Fano line and there are M ≥ 48 eligible Hoffman
22-cocliques. Form A_1 on the full family, joining two cocliques when
they meet in exactly one station. Then A_1 has no connected component
which is a triangle. This is a conditional structural theorem, not a
bound on the total number of triangles and not a graph exclusion.

No Fano line means the only distinct overlaps are one and eight.
The centered negative-indicator Gram, divided by seven, is
2I − A_1 + (4/9)J; it is positive semidefinite and has rank at most
44. The positive-semidefinite condition on the subspace of zero total
shows that there is at most one component with adjacency spectral
radius greater than two. Such a supercritical component cannot
coexist with a critical component of radius two: take their two
positive Perron vectors and scale/subtract to obtain zero total
and a strictly negative quadratic form for 2I − A_1.

If every component has radius at most two, let c be the number of
critical components. Then 2I − A_1 is positive semidefinite, and its
kernel has dimension c (one Perron direction per critical component).
The centered Gram has nullity c−1 if c is positive, since its
additional rank-one form removes exactly the sum direction.
Consequently the situation with a critical component requires
c ≥ M−43 ≥ 5. Moreover the normalized Perron weights of any two
critical components give exactly the same station-occupancy vector:
normalize each positive Perron vector to sum one. Their difference
lies in the kernel of both 2I − A_1 and J, hence in the real
centered-indicator Gram kernel. The corresponding weighted sums
of ordinary coclique indicators are therefore identical.

Suppose a triangle is a connected component. Its three cocliques
meet pairwise in one. If these intersections coincide at a root x,
their disjoint 21-point tails are subsets of the 84 nonneighbors
of x. In the remaining 21 points each vertex already sees twelve
vertices in the three tails (four in each coclique) and two points
in the neighborhood of x. It has no neighbor within the remaining
21. Adding x gives a fourth independent 22-set, and the four
indicator vectors sum to 1+D_x with D_x=(3I−A_G)e_x, because the
three tails and remaining 21 partition the nonneighbors of x.
Thus this fourth eligible coclique, obtained by subtracting the
others from a literal station and constant translate, meets each of
the three in x. The three are in a K4 and are not a triangle
component.

The three pair intersections are therefore distinct. Put
g = 1_{C1}+1_{C2}+1_{C3}−1,
a true charge-3 norm-39 field whose three positive stations
p1,p2,p3 are those intersections. Any two positives lie together
in one coclique and are nonadjacent. The field equation is
(A_G+4I)g=−6·1, so each positive has ten negative and four zero
neighbors. Write Z_i for those four zero neighbors of p_i.
The unique one of the three cocliques omitting p_i uses no negative
g sites, sees four neighbors of p_i, and must therefore contain
all four sites of Z_i. Each g-zero station has occupancy one in
the original triple, so the three sets Z_i are disjoint. Its 60
zero sites split into these twelve mandatory sites and 48 free
stations. The original three cocliques each have 16 free stations,
and partition these 48.

The triangle's Perron weights are uniform. Every coclique C of
any other critical component is supported where g≥0, because the
shared Perron-weighted occupancy is (1+g)/3 and all its weights are
positive. For each i, C either contains p_i and omits all of Z_i,
or omits p_i and then must contain all four of Z_i (once again it
needs four neighbors of p_i, none of which can be a negative
g site or another positive station). If C contains k of the three
positives, it therefore has 10+3k free stations. But its
intersection with each of the original three is eight, because
the components are distinct. With an original member omitting
a p_i that C omits, the two share 4+k mandatory stations, leaving
4−k free overlap. With a member omitting a p_i that C contains,
the two share k−1 mandatory sites, leaving 9−k free overlap.
Summing the three free overlaps, using the partition, gives
10+3k = (3−k)(4−k)+k(9−k) = 12+2k.
Therefore k=2.

Classify every coclique in the critical components, including the
original three, by which of the three positive sites it omits.
Each class shares six mandatory stations (two positives and its
four zero neighbors). Distinct members of a single class meet
in eight, so their 16-element free parts meet in two. If there
were four members, their occupancy on the 48 free stations would
sum to 64 and its sum of squares would be
4·16 + 4·3·2 = 88. The minimum possible integer sum of squares
for total 64 on 48 sites is 32+16·4=96, contradiction. Each class
has at most three members; all critical components together would
have at most nine vertices, hence at most three components.
This contradicts c≥5 and proves the theorem.

## Independent reusable multiplicity bound

For any family of actual 22-cocliques having only overlaps one and
eight, a true 339 arising from a non-common-root overlap-one triangle
comes from at most three such unordered triangles in that family.
Indeed the three positive and twelve zero-neighbor sites of g are
fixed. Every preimage has one member in each of the above three
classes, and has the same sum of indicators. Distinct triples have
no common member: if two triples shared a member, any unshared
member would have cross-intersection row sum 24 with one entry 1
and two entries from {1,8}, impossible (a shared member gives
22+1+1). Thus four preimages would yield four members of each
class and contradict the same free-part squared-multiplicity bound.

This multiplicity assertion also applies to the nonendpoint family
in the one-Fano setting, since that family still has overlaps one
or eight. The *critical-component exclusion* requires the full
eligible family; it should not be transferred to that nonendpoint
subgraph, where the completing spread member can be an excluded
Fano endpoint.
