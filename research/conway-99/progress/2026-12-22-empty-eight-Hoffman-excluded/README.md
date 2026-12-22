# No binary relation on eight pairwise-eight Hoffman cocliques

Zhang, Yongxian

In the same maximal extension with no eligible Fano line, eight
actual Hoffman 22-cocliques meeting pairwise in eight cannot have
binary indicators summing to zero. The conclusion concerns the
empty overlap-one orbit of an eight-label relation. It does not
exclude all eight-label binary relations, the M52 branch, a
Seidel rank, or the hypothetical graph.

The [preceding two-common-station theorem](../2026-12-22-empty-eight-Hoffman-two-root.md) shows that such a relation would have
exactly two common stations T, no six-occupancy stations, and
22 stations U that each belong to exactly four of the eight
cocliques. Their distinct four-label sets have adjacency precisely
between complementary labels, and there are at least nine
complementary pairs. Every old label occurs eleven times on U.
The remaining geometry we need is elementary.

## Pair capacities and exact local options

For a two-label set P write lambda_P for the number of U labels
containing P. Its two-occupancy physical population is
    a_P = 8−2−lambda_P = 6−lambda_P
by the pair intersection count. In particular lambda_P≤6.
The number of U labels disjoint from P is also lambda_P:
subtract from 22 the union of the two eleven-block columns.

In fact lambda_P≥2. In the partition of the preceding checkpoint,
B is the pair of common neighbors of T, and
h=D_T−g is a genuine charge-one cost-37 field. Its negative shore
is B∪U, its positive shore is the 13 zero-occupancy sites far
from T, denoted R, and it is zero at every two-occupancy station.
For a station y labeled by P the field equation reads
    d_U(y)+d_B(y)=d_R(y)+2≥2.
The two B-stations already share both T as their two common
neighbors, so y can see at most one B-station. Its compatible
U population is lambda_P. If lambda_P=0, all six such y
would violate the inequality. If lambda_P=1, each of the five
such y must see one B. Each B is outside every old coclique
and already sees its two T-sites. For any fixed label in P,
its remaining two neighbor places in that coclique bound its
neighbors of label P by two. The two B's cannot cover five.

For an actual four-label station with label S, every two-label
neighbor has label a two-subset of S^c. Among nonzero-occupancy
neighbors of any other size it can only see the complementary
four-label station, if present, since the common stations and
all overlapping label sets are excluded by coclique independence.
For each of the four labels not in S the actual station therefore
requires four two-occupancy contacts if unmatched, or three if
its complementary neighbor is present. The six possible contact
multiplicities form a regular weighted graph on the four labels
in S^c. Equal four vertex degrees imply equality on opposite
edges: subtract the equations for complementary pairs of
vertices. Thus the three independent opposite-edge multiplicities
are nonnegative integers summing to 4 (unmatched) or 3 (matched).
Each is bounded by the smaller of the two populations a_P
of its opposite pair. These are all, not sampled, local options.

For two different U-labels S,S' sharing three labels, the
actual stations are nonadjacent. The possible common
two-occupancy labels are exactly the three pairs P in
S^c intersect S'^c. If their local options use m_P and m'_P
contacts at a given P, they have at least
max(0,m_P+m'_P−a_P) common physical neighbors of that label.
The sum over those three labels is at most two. Iterating the
deletion of any local option with no compatible option at some
other such station is therefore safe. No realizability beyond
these necessary constraints is assumed; every case will fail
already in this relaxation.

## Exhaustive case normalization

Let p be the number of complete complementary pairs. The
earlier proof gives 9≤p≤11. At p=10, after the twenty paired
blocks each label occurs ten times. The other two blocks have
each label exactly once, hence must be complementary,
contradicting p=10.

At p=11 the eleven projective lines of length-eight balanced
sign vectors cannot be pairwise orthogonal in the seven-dimensional
zero-sum space. Two distinct nonorthogonal such lines have
intersection size one or three between representative four-sets.
Complementing one representative interchanges one and three;
permuting the eight labels is transitive on those pairs of
four-sets of a given intersection. Therefore one fixed pair
with odd intersection may be pinned. All choices of the other
nine lines among the remaining 33 are included.

At p=9, the four unmatched four-sets contain every label twice.
Each label can be viewed as an edge between the two unmatched
sets containing it, giving a four-vertex multigraph of
degree four at every vertex, with eight edges. Opposite edge
multiplicities are equal, and each is between one and three:
zero would make two of the four sets complementary, four
would make them identical. The three opposite multiplicities
sum to four and so are 2,1,1. Relabeling the four sets and
permuting the eight underlying labels gives the unique
representative {0146,0157,2347,2356}. The nine paired directions
can be any among the 31 others (neither an unmatched block nor
its complement can be in a pair). This is a label equivalence,
not an assumption of a physical graph automorphism.

## Exact replay

Compile the C++17 standard-library checker and run it:
    c++ -O3 -std=c++17 verify.cpp -o verify
    ./verify

The four successive outputs are counts satisfying the pair upper
cap, also the lower cap, nonempty local options at all 22
vertices, and survival of the common-neighbor deletions.

| p | Upper | Both caps | All local options nonempty | Residue |
|---|---:|---:|---:|---:|
| 9 | 887,265 | 794,666 | 2 | 0 |
| 11 | 681,669 | 565,938 | 174 | 0 |

All decisions are exact integer comparisons. No optimization
solver, partial graph realization, floating rank threshold, or
selected cutoff occurs. The three values 9, 10, 11 exhaust the
only remaining occupancy configuration of an empty relation.
