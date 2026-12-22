# The positive-edge pure grid cannot have sixteen edges

Zhang, Yongxian

In the existing physical K4,4 eight-Hoffman relation reduction,
assume the remaining pure three-plus-three layout has a positive
edge in its associated true123 vector. Its sixteen W stations
cannot have sixteen edges. This is a whole grid-size exclusion
in that sign case. It does not exclude the independent-positive
sixteen-edge case, the other W sizes, or M52.

## Two new physical rows and one local cap

Use the notation of [the earlier axial package](../2026-12-22-rank42-K44-e16-axial/README.md). If e(W)=16 each row and column
has W-degree sum eight. A W site of degree eight would zero
out all the six other sites in its row or column. The eight
neighbors must then lie in the complementary 3-by-3 grid.
They induce at most four edges, by the link matching property.
The one remaining complementary site has at most two edges
into the eight (it is nonadjacent to the marked site with
which it has at most two common neighbors). Thus there would
be at most 8+4+2=14 W edges. As all W degrees are even, the
only needed local cap for this proof is therefore six.

Distinguish the unique positive edge a0,b0. A zero in VA has
at most two positive neighbors, all in P_B; exactly two VA
vertices have two. Reverse A and B for VB. An ordinary
negative with two A-positive neighbors and no B-positive
neighbor needs six common-neighbor incidences against the
three B positives. At most one is supplied by the old
positive edge, and the ordinary negative has no negative mate.
If it has two W-neighbors it has exactly three VA-neighbors
(its total four A-coclique quota is eight). To obtain at least
five incidences it must see both of the two double-contact VA
sites. It must also see a0: otherwise all six incidences
would have to come from the three VA-neighbors, and there are
only two double-contact sites.

An ordinary negative with one positive neighbor in each
part and eight W-neighbors has exactly two VA-neighbors
and two VB-neighbors, by its old twelve-incidence quota on
each side. Against either positive triple five common-neighbor
incidences are required. The two appropriate V-neighbors
can supply at most four, so the remaining incidence must
come from the opposite old positive edge endpoint. This
forces both a0 and b0 in the negative's actual neighborhood:
it must be their unique common cap. It sees both double-contact
sites in each within-part set. Any ordinary same-side negative
of W-degree two as above would then share a0 and both VA
double-contact sites (or the B version) with that cap, which
is impossible by the physical two-common-neighbor bound.
Likewise two ordinary pure same-side negatives of W-degree
two cannot coexist: they already share at least one of the
three positives of that side and both opposite double-contact
sites. Thus each of the two following disjoint counts is at
most one:

    #ordinary 2A/0B negatives of W-degree 2
    + #ordinary 1A/1B negatives of W-degree 8,

and the counterpart with 0A/2B replacing 2A/0B. These are the
`Nhat` inequalities. Their positive slacks are explicit.

## Exact exhaustion of this grid size

All other profile identities are the old geometric axial
program of [the earlier axial package](../2026-12-22-rank42-K44-e16-axial/README.md): genuine norm28 balanced-half angular
conservation, strongly regular label-pair moments normalized
as 4*n_i*n_j for distinct classes and 4*binom(n_i,2) for a
repeated independent class, physical exterior heights and
same-shore degrees, and actual local link matching on
noncolliding old labels. In particular no auxiliary assumption
about the global W degree histogram is used: the reconstruction
simply restricts the W-station maximum to six and adds both
Nhat rows. The row and column deficits are (0,0,4) or (0,2,2)
in each part. The (0,0,4)/(0,0,4) pairing was already excluded
in [the earlier axial package](../2026-12-22-rank42-K44-e16-axial/README.md). The other three pairings are checked here.

Run `python verify.py` (standard library only). It regenerates
all 9,487 necessary profile columns in each 123-coordinate
matrix, and checks the three exact linear combinations on
all columns using integer arithmetic. Each combination is
nonnegative on all physical columns and strictly negative on
the required right-hand side. No optimizer is part of replay.
