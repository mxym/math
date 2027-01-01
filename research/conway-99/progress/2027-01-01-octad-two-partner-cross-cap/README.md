# Two partners of one matching octad cannot make full cross contact

Zhang, Yongxian

This is a statement at **every rank and for every palette** about an
SRG(99,14,1,2). A matching octad is an induced four-edge matching whose
outside sites see either zero or two of its points. A split of it signs
two matching edges plus, two minus, and yields the signed-unit field
f=D(1_plus−1_minus)/2 with D=3I−Adj. We call two octads partners if
two such splits represent the same unoriented 028 field. Use the previously
proved [literal double-grid facts](../2026-12-21-native236-reciprocal-bad-caps/literal-octad-double-grid.md)
and [octad split bound](../2026-12-25-eight-root-native-028-inventory/README.md):
partners are disjoint, every point has two contacts across, and at most two
octads represent one unoriented axis. The graph on actual octads is simple
(two different splits on one octad cannot give the same pair of octads as
different axes: the two connected cubic components of their union
determine the signs, up to reversal). Its degree is at most three.

**Theorem.** Let O₁,O₂ be distinct partners of the same O₀. If O₁,O₂
are disjoint, at most 12 edges run between them. In particular the octad
partner graph is triangle-free. They can intersect in at most one point.
Writing Pᵢ=D1_{Oᵢ}/2 for the unsigned octad's actual 460 field,
P₁·P₂≥11, whereas a partner pair has inner product 4. This does not
exclude two partners altogether.

## Distinct splits, possible common caps, and arithmetic

A vertex in both partners must see two O₀ points of equal signs in
each of two different two-plus-two edge partitions. Thus they are the
two ends of one O₀ edge. Each such edge has exactly one cap, its unique
common neighbor. In a half of either split the two old edges must each
receive four incidences from the four partner points assigned to that
half (two per endpoint). Any noncap uses one end on each old edge,
and any cap uses both on just its own old edge. Consequently the caps
of those two edges occur together or not at all. When present, they
must be mates in the partner octad: a selected noncap meets an
endpoint of the first old edge, and cannot meet its cap, since the
edge from the endpoint to its cap already has the other endpoint as
its unique common neighbor. If one partner contains all four caps,
the other cannot contain any: the two different partitions pair the
caps in two different ways, whereas their induced matching edges are
fixed. Otherwise each partner selects at most one pair of caps from
two distinct perfect matchings of the four cap labels, and these pairs
intersect in at most one.

For k=|O₁∩O₂| and E=1_{O₁}ᵀ Adj 1_{O₂}, D²=21I−7Adj+2J gives
4 P₁·P₂=128+21k−7E. At k=1, E≤15 (one internal mate on the shared
site and at most two contacts on every other site), hence P₁·P₂≥11.
At k=0, integrality gives 4|E and E≤16. The exact finite proof below
rules out E=16. It assumes only that both octads are partners of O₀,
**not** that O₁ and O₂ are partners of one another.

## Full enumeration of the underlying 16-root charts

Fix O₀,O₁ and choose an orientation of their common axis. Their union
consists of two anticomplete cubic eight-sets U,V. Each consists of four
positive and four negative field sites; each color induces two edges,
and the bipartite graph between the colors is two-regular. O₀ takes
the positives in one component and the negatives in the other; O₁
takes the remaining eight. As D1_U=D1_V, an exterior site meets both
components in the same number of points. This number is 0,1 or 2:
there are at most two per octad and hence at most four total. Let n_j
count these sites. Internal pairs in U require exactly 20 further
common-neighbor incidences: 2·28−12−8·3=20. Hence n₂=20. The total
number of contacts to U is 8·11=88, hence n₁=48,n₀=15. One-touch
sites hit opposite field signs across U,V, because both contacts must
land in one octad. Two-touch sites hit the same number of positives
per component, because they meet each octad exactly twice.

The generator charts.cpp checks every 4-by-4 zero-one matrix with row and
column sum two, fixes each within-color matching as 01,23, removes
codegree violations, and quotients by permutations preserving those
matchings. There are four colored component classes; label order
U,V is free (we later try either octad as center), hence ten class pairs.
For each component list its pairs of roots i,j repeated exactly
2−Adj[i,j]−(Adj²)[i,j] times: these slots must be filled by the twenty
two-touch sites. Their types by positive count have sizes 6,8,6.
Pair the slot multisets across the two components by all permutations
in each of the three types, retaining the multiplicities and checking
upper codegrees. Cross-component root pairs of the same sign must
receive both remaining common neighbors from two-touch sites. For the
other pairs the deficits determine the 48 one-touch sites, counted
with multiplicity. Here only independent sign-preserving automorphisms
of the two components are divided out; equal-type components need not
be further identified under exchange. This accounts for the 732 charts.

## Adding O₂ and pricing all 75 exterior sites

If disjoint E=16, each of the eight vertices of O₂ sees two vertices of
both O₀ and O₁. It is thus one of the twenty two-touch sites of the chart.
Either octad can be O₀; its remaining split has two choices (up to
global sign). Write A,B for its new positive and negative four-sets.
The four positive sites X of O₂ each see two in B; its four negatives
Y see two in A. This follows from D(1_X−1_Y)=D(1_A−1_B): the old field
takes values +1 on X and −1 on Y. Each old root receives two across;
on O₁ impose also the signed incidence equality. Both X and Y carry
a perfect matching, giving 3·3 labeled choices, and no other edges
of O₂. Thus the induced graph on all 24 named sites is known. Discard
a chart only for an exceeded pair codegree. The 218 survivors still
need not be realizable.

On the 75 remaining vertices keep the exact multiset of original
16-root profiles, subtracting the eight distinct chosen two-touch marks.
For each profile r its extension m to all 24 roots may add 0 or 2
neighbors in O₂. It must satisfy
|m∩Y|−|m∩X|=|r∩B|−|r∩A| and
|m∩N_K(i)|+[i∈m]≤2 for every named root i, where K is the induced
24-root graph. The nonnegative multiplicities of these complete masks
must reproduce the old profile counts, the degree deficits of all
eight new roots, and the exact pair codegree deficits for every root
pair with at least one new member. These are equalities Ly=b with
explicit zero-one columns. Each certificate z has zL≥0 and zb<0
in signed integers on the complete set of retained columns. The
proof uses no floating-point rejection, ceiling, or timeout.

Run `python3 -IB verify.py` with a C++17 compiler available. It rebuilds
the charts in a temporary directory without network access and checks
all prices. In lexicographic order of component pairs the chart counts
are 26,32,2,81,26,2,81,1,4,477, and surviving 24-root frames
0,0,0,24,0,0,24,4,0,166. Exactly 218 distinct frames, 80,406 columns,
1,760 nonzero integer coefficients, minimum strict separation 1.

## Consequence for three partners

If O₀ has three partners O₁,O₂,O₃, put Y=1+Σ_{i=0}³ Pᵢ. Each Pᵢ has
mass −44 and norm 60. Thus Y has mass −77 and squared norm
11+2Σ_{1≤i<j≤3}Pᵢ·Pⱼ. All three products are ≥11 and congruent to 4
modulo 7, by the formula above. If all are 11 then Y has norm 77,
so every entry is 0 or −1. The complement C=1+Y is the indicator of
a native Hoffman 22-set (D1_C=7 1_C−4, since each APᵢ=−4Pᵢ−8).
The three partners are then pairwise disjoint: on a shared site the
value of Y is at least 1 since P₀=−1 there. All partner-to-partner
edge counts are 12, with exactly six two-touch sites and two blind
sites on each side. Each point of a partner must see at least one
other partner (otherwise Y=1). Thus four points of each partner see
one other partner and four see both; the first four and only these
belong to C, one endpoint per matching edge since C is independent.
C misses O₀.

**The equality case is in fact impossible, even if native Hoffman sets
exist.** Consider the triangle cap t of any edge of O₀. It is external
to O₀ and has exactly the endpoints of that edge as contacts there.
For each of the three splits used by its partners the two endpoints
have the same sign. Thus the value of every one of these common
signed grid fields at t is nonzero. In each partner Oᵢ the point t
therefore either occurs (Pᵢ(t)=1), or has two neighbours there
(Pᵢ(t)=−1): zero contacts would give field value zero.

If t belongs to no partner, Y(t)=1−1−3=−3, impossible at norm 77.
Otherwise it belongs to exactly one partner by disjointness; then
Y(t)=1−1+1−2=−1 and t is not in C. But such selected caps occur in
matched pairs in their partner, as shown above. This would give a
matching edge of a partner with **neither** endpoint in C, contrary
to the one-per-edge conclusion.

Consequently any three partners have at least one pair of inner
product at least 18, and the sum of their three pair products is at
least **40**. The argument does not assert that three partners exist.
