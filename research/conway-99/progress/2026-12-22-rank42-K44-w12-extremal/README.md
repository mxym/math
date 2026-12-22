# Extremal degrees in the pure twelve-edge Hoffman grid

Zhang, Yongxian

Use the pure eight-Hoffman K4,4 relation and the notation of
[the pure-grid reduction](../2026-12-22-rank42-K44-pure-constraints.md),
[the positive-edge branch](../2026-12-22-rank42-K44-e20-positive-edge/README.md)
and [the axial chart](../2026-12-22-rank42-K44-e16-axial/README.md). Assume that the sixteen cross
cells W have twelve edges. The angle and actual common-neighbor
counts exclude the following two configurations, for either
zero or one positive edge in the true123 marking:

1. W has maximum degree at most four and four degree-four sites.
2. W has maximum degree at most four and three pairwise
   nonadjacent degree-four sites.

In the maximum-degree-at-most-four case there are consequently
at most three degree-four sites, and three require a nonempty
induced graph. The degree-six case, other twelve-edge layouts,
other W sizes, and M52 are not excluded here.

## The two underlying physical grids

The W degrees are even, their row/column sums are six, and all
W edges require distinct labels in both parts. If k cells have
degree four and W has no degree six, its active support has
12-k cells (the degree-two count is 12-2k). The active support
contributes 12+4k internal common-neighbor witnesses. Its
pair budget is (12-k)(11-k)-12. The inequality excludes k>=5.

For k=4 write H for the four degree-four sites and L for the
four low active sites. The degree equations give
    e(H)=4+e(L).
Neither K4 nor K4 minus an edge fits the common-neighbor cap
of one on adjacent pairs. Thus H has four edges and L is
independent. If H were a triangle with a pendant, every L
would have to neighbor the pendant as one of its two H sites,
because the three triangle edges already have their cap. That
would give the pendant degree at least five. Hence H is C4.
Neither opposite pair of H can meet any low site (they already
have two common neighbors inside H), so the four low sites
cap distinct cycle edges.

The high sites occupy distinct rows and columns and may be
labeled along the diagonal. Since each row or column also
meets exactly one low, the low labels form a derangement pi.
A low cell (i,pi(i)) must neighbor exactly the complementary
pair of high labels. All such pairs are different, so pi has
no 2-cycle and is a 4-cycle. Complementation swaps opposite
edges of that cycle; this gives exactly the first frozen grid,
including the labels, up to arbitrary grid permutations. Its
transpose is obtained by reversing the cyclic order, so it
needs no additional signed branch.

For k=3 with H independent, every high site has four low
neighbors. All twelve W edges connect H to its six low sites,
and each low joins two highs. The three high labels lie at
(0,0),(1,1),(2,2) after relabeling. Each of the associated
three rows and columns needs one low station to supply its
remaining degree two. An off-diagonal low in that 3-by-3 box
can avoid only one high label, so it cannot occur. Hence all
six arm cells (i,3),(3,i) for i=0,1,2 are present (and no one
else can occur), with both complementary high neighbors.
This recovers the second frozen grid. Transposition preserves
it.

## Necessary exact rows

The generation is the actual-grid moment encoding, not a
choice about realizations. At each stationary site there are
28 exterior two-label classes: a singleton W cell, or a
5-station within-part pair. Choose an even W neighborhood
mask allowed by the fixed physical W graph. Allocate the
remaining old-coclique quotas to compatible within-part
label pairs. If the center has an exterior label, it has p
old positive neighbors and p+2 old negative neighbors. The
core populations and p histograms are from c479b72b/b5a0cc74b.
Negative W-degree caps for the two signs are those established
in aedad873. Match the exact W-W edges already in the link;
all other link pairs must be possible on disjoint labels.

The W codeword gives 168 total W contacts at VA/VB, 32 at old
negatives and 24 inside W. The exact W pair budget is 228.
Subtract (5/2)d_W-4 from each VA/VB pair-witness count and
d_W/2 from each negative/W pair-witness count. The remaining
nonnegative surplus is 20. All local surplus terms are
multiples of four. The verifier uses five units of size four.

For every W pair enforce its exact remaining external common-
neighbor count, two minus the adjacency and the number of
already present W common neighbors. For all distinct classes
J,L involving V, the doubled pair-witness identity is

    2 sum_x d_J(x)d_L(x) + 2 E(J,L) = 4 |J| |L|.

The two actual adjacency endpoints each contribute once to
the 2E term. Thus the W-V RHS is 20, and V-V RHS is 100;
for repeated independent V classes the RHS is
4 binom(5,2)=40. Enforce adjacency incidence balance. Exact
W-site negative degree is two and its common-neighbor
incidences against each old positive triple total six.

Each of the 36 actual neutral028 half-fields has exterior
height at most five and same-shore degree at most two. The
angle cost is binom(height-1,2) on zero stations and
binom(same-shore degree,2) on its support. Its total is
29-5e for the number e of positive-shore edges. Count each
such edge once at VA for VA-VB, or at the ordered first W
endpoint for W-W, and use e<=5 with an explicit positive
slack. The angular moment identity and both local caps are
rank-free pure-grid facts used already in c479b72b/aedad873.

`python verify.py` regenerates all necessary columns in the
four cases and verifies each rational ray on every column
using integer arithmetic. It also reconstructs the two frozen
physical grid layouts by their formulas above. No numerical
optimum is used by the verifier. An optional integer argument
0 or 1 restricts replay to one of the two geometric shapes.
