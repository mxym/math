# Concentrated axes in the pure sixteen-edge Hoffman grid

Zhang, Yongxian

Use the actual pure K4,4 eight-Hoffman relation of c479b72b and
b5a0cc74b. Assume the sixteen cross-label sites W have precisely
sixteen edges. For a within-part label pair q put rho(q) equal to
its total number of contacts to the three opposite pure positive
stations. The quantity is unchanged by taking the complementary
pair. Each of the three opposite-pair axes thus has one rho value.

* If the six pure positives are independent, neither part has
  three rho values (3,3,6). Each part's sorted triple is (3,4,5)
  or (4,4,4).
* If there is a positive edge, it is not possible that both
  parts have sorted triple (3,3,5). The other possible sorted
  triple is (3,4,4).

This does not exclude sixteen edges, all pure grids, or M52.

## Axis reduction

There are 36 oriented balanced half-fields F(q,r) of norm28,
with true signed-unit shores, where q and r are two-label
subsets in opposite parts. Write e(q,r) for the equal number
of positive and negative edges of this field. The label quota
identity of c479b72b gives

    sum_r (5-e(q,r)) = 2 rho(q) - 6.

It is a nonnegative even integer. The three rho values sum to
12-epsilon, since their six counterparts sum to 24-2epsilon.
Hence the complete deficit triples are (0,0,6),(0,2,4),(2,2,2)
when epsilon=0 and (0,0,4),(0,2,2) when epsilon=1.
Each part's label permutations realize all permutations of its
three opposing-pair axes, independently of the other part.

Label each part by F2 squared. Aggregate only the *necessary
linear coordinates* under all sixteen independent translations
of the two label parts. These translations preserve all three
opposite-pair axes in each part. No automorphism of the graph
is assumed. The square Half-field orbit has four members,
q/q-complement times r/r-complement, so its total same-shore
edge degree equals twice its total edge count; its capacity is
40. (Equality across the four e(q,r) individually is not
assumed.) Neighbor profiles under these translations may be
canonically represented by the W-mask orbit of a physical
center's stabilizer. The actual old roots' coordinates are
used only through the two positive-side populations and the
complete negative-root populations, with separately scored
values of epsilon.

## Valid physical profiles and rows

The full exterior classes consist of six five-site within-part
labels per part and sixteen single cross cells. At every vertex
an old coclique has respectively zero or four incident sites
according as it contains or avoids the vertex. After the known
old positive neighbors are subtracted, choose the W-neighbor
mask (all even sizes) and use every within-part label-neighbor
multiplicity meeting these eight quotas. For an exterior
center the old-sign counts are p positive and p+2 negative.
In any real link, neighbors are paired by triangles, and no
matched pair can share an old coclique label. Test this
necessary physical matching condition on the exterior profiles;
the old within-N links there are allowed freely, so there is
no false exclusion by unknown old adjacency.

Use the known positive contact histograms (10,16,4)/(11,14,5)
for epsilon=0 and (10,18,2) for both sides when epsilon=1.
For epsilon=0 an isolated mono-A negative has d_W<=2: its
opposite three positives require six common-neighbor incidences,
all exterior through at least three V_A sites, and its total
A-label quota is eight. An ordinary (1,1) negative has d_W<=6:
five common-neighbor incidences with either opposite pure part
require at least three within-part exterior neighbors on each
side; its corresponding two-label quota is twelve. The two
(1,2) negative-edge endpoints have d_W<=4: five required common
incidences with the three A positives, at most one witnessed
by their negative mate and none by old positives, require at
least two V_B neighbors, leaving at most four W contacts.
For epsilon=1, the published positive-edge core gives caps two
for an ordinary pure negative and six for a negative-edge
endpoint. An ordinary (1,1) has d_W<=8 because the unique
positive edge supplies at most one of five common-neighbor
incidences on each side, requiring at least two within-part V
neighbors and leaving at most eight of its twelve per-part
label incidences. These caps need only true123's positive and
negative matching and the two-neighbor maximum of pure
positive contacts at each exterior site.

Strong regularity gives the doubled pair-label common-neighbor
rows (see b5a0cc74b): the off-diagonal pair of label classes
contributes twice its neighboring-stub product at each witness,
plus one adjacency count at each endpoint. Also balance the
oriented incidence for each unordered different-class orbit.
W sees 32 negatives in total. Each W-site is nonadjacent to
all six pure positives, hence the common-neighbor incidences between W and either positive
triple sum to 16·3·2=96. The total grid
adjacency incidence is 2w. The excess W-pair witness moment
is exactly 3w-16: subtract (5/2)d_W-4 at each within-part
two-label vertex and d_W/2 at old negatives and W vertices;
use the respective neighbor counts 192-2w, 32 and 2w and
actual W-pair budget 240-w.

At an exterior-zero station in any F use height at most five;
at a signed support site use same-shore degree at most two.
The total angular cost of F, with term binom(height-1,2) at
zeros and binom(same-shore degree,2) at nonzeros, equals
29-5e(F). This is the true neutral028 moment of c479b72b.
Thus twice its sum, plus five times twice its edge count,
gives 232 in each four-element orbit. These cost and edge rows
use only exact integer entries. The common within-side pair
degree cap follows because a shore vertex with three same-sign
neighbors would have at least seven opposite neighbors; each
of those three neighbors has at least four opposite neighbors
outside its neighborhood, with their pairwise intersections
at most one (each pair already shares the center). Their union
has size at least nine, but the opposite shore leaves at most
seven outside. This is independent of rank and of the palette.

## Replay

Run `python verify.py` in this directory. It regenerates 6,666
necessary profiles in 117 coordinates for each of the five
independent-positive subcases, and 9,494 in 121 coordinates
for the positive-edge subcase. Every exact rational dual is
then checked against every regenerated column by integer
arithmetic and has negative value on the prescribed right
side. The coefficients do not presume any numerical optimum.
