# Occupancy restrictions on an empty eight-Hoffman binary relation

Zhang, Yongxian

Fix an eligible family of Hoffman 22-cocliques in the Conway graph
with no eligible Fano line. Suppose eight of them meet pairwise in
eight and their actual binary indicators sum to zero. Their abstract
overlap-one support is the empty eight-vertex case of b8e6b9ef.

No three physical stations can belong to all eight cocliques. If
two stations belong to all eight, no station belongs to exactly six.
If there is one common station, at most two stations belong to
exactly six. Even without a common station, the graph of missing
label pairs of six-occupancy stations has only K2 and P3 nontrivial
components and no repeated missing pair. These are restrictions on
the empty eight relation, not an exclusion of the entire relation,
M52 or a rank.

## Basic occupancy and the norm-28 halves

Write m(x) for the occupancy of physical station x among the eight
cocliques, and n_j for the number of stations of occupancy j.
Every m(x) is even. The sum of m is 176 and its squared sum is 624,
so n_4=34−3n_6−6n_8. Let g=one half of the eight positive indicator
sum, minus the all-ones vector. It is integral of charge 1, norm
79 and has value m/2−1.

For each four-label set S, let f_S be one half of the sum of the
four indicators in S minus the other four indicators. This is an
eligible integer neutral field of norm 28, and f_{S^c}=−f_S.
At a four-occupancy site with label S, f_S=2.
There cannot be two same-sign doubles of any neutral norm-28 field:
for two positive doubles subtract their station vectors; the
result has charge −2 and norm 22 if nonadjacent, or 8 if adjacent.
The first case violates equality in the integer mass floor
because both pivots are negative; the second is below the floor.
Negate for two negative doubles.

Consequently the four-occupancy stations have distinct four-label
sets. Two of them can be adjacent only if their labels are
complementary, by coclique independence. In that case they must be
adjacent: for positive and negative doubles at nonadjacent sites,
subtracting the positive pivot's station and adding the negative
pivot's station gives an eligible neutral norm-14 field, forbidden.
Thus their induced adjacency is precisely the matching of the
complementary labels actually present.

## Counting missing pairs

For label i, write t_i for the number of six-occupancy stations
that miss i, and v_i for the number of four-occupancy stations
that contain i. Compare the size 22 of coclique i with the sum
of its seven intersections of size eight. This gives
    v_i = 17 − 3 n_8 − 2 n_6 + 2 t_i.

Fix a missing pair P={a,b} of an actual six-occupancy station.
Among six-occupancy stations let r have missing pair P, s have a
missing pair meeting P once, and d have a disjoint missing pair.
Among four-occupancy stations let o have label disjoint from P.
The number lambda_P of their labels containing P is
    lambda_P = v_a+v_b−n_4+o = 2(t_a+t_b)−n_6+o.
The number of two-occupancy stations labeled by P is therefore
    8−n_8−d−lambda_P = 8−n_8−3r−s−o.
An actual six-occupancy station can only be adjacent to a
zero-occupancy station or a two-occupancy station with its exact
missing pair P. Since outside either missing coclique it has four
neighbors in that coclique, at least four of those two-occupancy
stations exist. Hence
    3r+s+o ≤ 4−n_8.

In particular n_8≥2 forces n_6=0. For n_8=1 the missing pairs are
distinct disjoint pairs, and every four-label block meets every
one of them. For n_8=0 no missing pair is repeated and each
missing-pair edge has at most one other edge incident to it,
so the nontrivial components are single edges or two-edge paths.

## No three common stations

Four physical common stations would be independent and their
station sum minus g would have charge 3 and norm 11, impossible.
If there are three, call them T. Then D_T−g has charge 2 and
norm 22, so it is the negative indicator c' of a true additional
Hoffman coclique C'. For each of the original eight, its product
with c' is 8: their negative indicator has product −9 with D_T
and −17 with g. A four-occupancy site is nonadjacent to all T,
so belongs to C'. There are 16 such sites; other members of C'
are the six zero-occupancy stations adjacent to two of T.
There is no six-occupancy station by the missing-pair bound.

The 16 four-label sets are distinct and complement-free, since
their stations all lie in C'. Every old label occurs exactly
eight times on them, by its intersection count with C'. Fix one
four-label set S with station x. Put b=D_x−f_S, of charge 1 and
norm 23. It is genuine: the only double of f_S is +2 at x, and
it becomes +1 in b. An exterior station of positive f_S value
must share a label with x, hence is nonadjacent to x and cannot
produce a negative double under the station shift. There is no
other source of a double. Since f_S is orthogonal to c', while x
lies in C', the field b+c' has charge 3 and norm 39.

If another four-label set S' meets S in three labels, at its
station y the field f_S is +1. The stations x and y are nonadjacent
in C', so b+c' takes value −2 there. A raw339 has at most one
negative double: shift either double alone to charge four and norm 46, where
its positive pivot uses the entire defect and the other negative
double cannot be accommodated (if they were adjacent, the first
shift only enlarges it). Thus
each S meets at most one other block in three labels.

Write s_j(S) for its number of other blocks intersecting it in j
labels. Since every label occurs eight times and there are no
complements, s_1=s_3+2. The 28 label pair frequencies lambda_ab
sum to 96. Summing pair frequencies over each fixed block yields
    sum lambda_ab² = sum_S (6+s_2(S)+3s_3(S))
                    = sum_S (19+s_3(S)) ≤ 320.
The minimum integer square sum for 28 frequencies of total 96
is 12·16+16·9=336, a contradiction.

## At most two six-occupancy stations when there is one common station

We already know the missing pairs are a matching; call them axes.

If there are four axes, all 16 four-label sets are transversals of
the axes, so all 16 transversals occur. Any cross-axis two-label
set has exactly one two-occupancy station: of the eight pair
intersections, one is the common station, two are six-occupancy
sites of other axes, and four are four-label transversals.
A transversal station is adjacent to its complement. Its
remaining compatible neighbors have occupancy zero or two.
Each of the four missing labels needs four neighbor incidences;
the complementary four-site supplies four, and exactly six
two-occupancy neighbors must supply twelve. The only eligible
two-label sets are the six cross-axis pairs in the complement,
each with its unique station. They are all neighbors. Two
transversals differing in one axis therefore share three distinct
two-occupancy neighbors, contrary to the nonadjacent codegree two.

If there are three axes, two residual labels remain. Every four-set
meets each axis and the two residual labels each occur eight times.
At most one residual label can appear in a four-set, and there are
exactly 16 choices taking one per axis and one residual label.
They must all occur. The other three blocks each double a distinct
axis: each missing-pair concurrence is one, by the displayed
frequency formulas. Every ordinary transversal station again has
its complementary transversal, and needs six two-occupancy
neighbors. Among its four complementary labels, the three pairs
combining a residual label with an axial label each have exactly
one two-occupancy station. Each axial cross pair has two less the
number of exceptional double-axis blocks that contain that pair.
Thus among the three complementary axial signs, the sum of
the exceptional pair contributions must be at most three. Choose
the two single-axis signs of one exceptional block, making its
contribution three, and choose the remaining free axis sign to
agree with a singleton in a second exceptional block. The latter
then contributes at least one, impossible.
