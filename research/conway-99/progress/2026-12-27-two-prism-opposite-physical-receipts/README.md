# Opposite two-prism cells: repeated occupancy charges actual native 014 and 028 axes

Zhang, Yongxian · 2026-12-27

Work in any putative SRG(99,14,1,2), with adjacency A. Fix a root triangle P and an **unordered pair of distinct** complete prism components in its 36-site wing. These are two grids on P. Call the two faces of each component its signs. The 60 remote vertices fall into four 15-site sign cells. Each contains at most two whole triangles (triangles monochrome on both axes). Split the four cells into their **two unordered antipodal pairs**, called blocks here. A doubled block of type 12 or 22 has, up to swapping its cells, respectively (1,2) or (2,2) whole triangles. We count physical blocks, not chosen triples of labels.

* In type 12 at least one of the two cross pairs pays a nontrivial receipt: a third real anticomplete-triangle representation of the underlying 042, a Fano, or a signed-unit native 028. In type 22 either there is such a third representation, or a Fano, or at least **two distinct unoriented signed-unit native 028 lines**. There need be no full support or rank hypothesis.
* For a fixed unoriented true Fano there are at most 196 triangle pairs that can issue its receipts; for an unoriented unit 028 at most 20. Each such pair is charged by at most two blocks anywhere and at most one if restricted to roots on three or more grids.
* With B12,B22 counting only those latter roots, F the number of true unoriented Fanos, U the number of physical unoriented signed-unit native 028 lines, and H_k the number of actual unoriented 042 lines with exactly k anticomplete-triangle representations, one consequence is
```
             B12 + 2 B22 ≤ 3(H_3 + 4 H_4) + 392 F + 20 U.
```
F and U may be reduced to the axes actually eligible as the indicated receipts. This is an inventory inequality, not a branch exclusion or an assertion that either side is attained. In particular U is not the stock of centered shell labels of norm 28 regardless of coordinates.

## Physical opposite-face difference

Let E_V=(3I−A)1_V+1/3 for a triangle V. From A²+A=12I+2J these are −4 eigenvectors and E_V·E_W/7=3|V∩W|−1_VᵀA1_W+1. A grid's three parallel E's sum to zero (their sum has zero squared norm). For one block call the selected faces F1,F2 on the first cell, G1,G2 on its opposite. Let T and U be actual whole triangles in the respective cells, with e=0,1,2,3 matching edges between them. Write
```
 h = E_F1−E_G2 = E_F2−E_G1,          y = h + E_T − E_U.
```
Each F_i is joined by a matching to T and anticomplete to U; reverse this for G_i. In particular y has **two literal six-site minus six-site descriptions**: (3I−A) applied to 1_(T∪F1)−1_(U∪G2), or with the indices exchanged. Each six-site set is a real prism. The Gram identity gives |h|²=42, h·E_T=−21, h·E_U=21, |y|²=14e. The vector y is integral, centered and in the −4 space.

Here and below we use the [two-axis sign table](../2026-12-27-three-prism-joint-monochrome-five/#the-60-site-sign-table) (its first two-axis facts require only two axes), and the [two per cell theorem](../2026-12-20-arbitrary-shell-exterior-triangle.md). For a site in T, its two triangle mates use two of the three same-sign remote neighbors in **each** coordinate. The remaining agreement in each is its pivot sharing its actual prism station; the pivots are distinct by λ=1 and neither is a triangle mate. So at each triangle vertex the eight remote neighbors split as two in its own cell, one in each side cell, four in its antipode. External contacts of different triangle vertices are disjoint. Consequently each triangle meets twelve points of the opposite cell and three in either side cell. Its footprint in the 24 unselected wing sites has size 12: six wing contacts per vertex, minus two selected. Distinct whole triangles in the same cell are anticomplete and disjoint by the own-cell row.

In coordinates h is +1 on F1,F2 and the opposite cell, −1 on G1,G2 and the first cell, zero elsewhere. Thus y vanishes on P and all twelve selected wing sites. In the unselected wing and side cells its value is c_U−c_T, c denoting the contact indicator. On T it is +1 on the e matched sites and zero otherwise; off T in its cell it is −1 or zero according as U misses or meets it. Reverse signs on the opposite cell. Therefore y is signed-unit when nonzero. For e=0 we recover h=E_U−E_T, a third representation different from the two marked ones. For e=1 the norm-14 theorem gives a [real Fano](../2026-12-20-rank42-norm14-orthogonality.md); e=2 gives a true unit native 028. For e=3 no low receipt is counted.

## Two-walk budget and distinctness

Two distinct T,T′ in one cell have footprints in the unselected wing overlapping in at most three sites. Indeed their nine cross vertex pairs have 18 common neighbors with multiplicities. Six contributions are from the two selected faces, with one T and one T′ at each station; at least nine others are their shared antipodal neighbors (two 12-sets in a 15-set). Thus the remaining wing overlap o≤3. For the combined footprint counts d(w) on 24 sites, d=1+a, with exactly o entries each at +1 and −1 in a and all others zero.

For one T,U across the block the nine vertex pairs have 18−e common neighbors with multiplicity. Each matching edge contributes four two-walks through T∪U (the two other points on each end). Own- and opposite-cell points off T∪U do not contribute. None comes from the root or selected wing. The remainder is the intersection of the two unselected wing footprints plus a **nonnegative** contribution from side-cell points. Hence if a block has m,n triangles,
```
  18mn − 5 Σe ≥ Σ_w d_left(w) d_right(w).
```
For 12 the right side is at least 12−o≥9 (if o=0 it is 12); hence Σe≤5, or ≤4 if o=0. For 22 it is 24+Σ a(w)b(w)≥18 since the negative contribution cannot exceed six; hence Σe≤10. Thus the deficit Σ(3−e) is at least one or two respectively. With all e≥2, a 22 block needs at least two e=2.

For distinct pairs in the same block with the same **oriented** y at e>0, E_T−E_U agrees. Pairing with E_T and dividing by seven gives 3+e for its own pair, whereas for a distinct T′ the other expression is at most 1−(−2)=3; equal T also forces equal U. If two e=2 values are negatives, their T's and U's must both differ (on any shared T the two vectors are nonnegative, nonzero; similarly U). Then E_T−E_U+E_T′−E_U′=−2h; pairing against E_T gives 3+2+e(T,U′)=6, hence the crossing e(T,U′)=1. This cannot happen if all four e≥2. This proves distinctness of the two unoriented 028 lines in the stated fork; no disjointness between unrelated blocks is assumed.

## Inverting an unoriented receipt into roots

Orient a fixed nonzero y once. Swapping both sides of a block changes its receipt's orientation, so each occurrence is counted just once by labeling the side on which T has its e positive sites. Given T,U this determines h=y−E_T+E_U. Write its real ordered representations h=E_Ai−E_Bi. The [native 042 theorem](../2026-12-25-rank38-anticomplete-triangle-axis-graph/) gives k≤4, same-side triangles anticomplete, different opposite indices prism mates, and same indices anticomplete. A block issuing this receipt uses a pair of indices i,j: A_i∪B_j and A_j∪B_i are good prisms, both completed by P. For a fixed index pair each good prism's third parallel line is unique; this determines P and its two grids, and the opposite pair of cells. Conversely call a pair admissible when these two good prisms have the same completing line. The completing line has h=0 on it.

For e=1 or 2, T is an h-negative triangle and cannot equal any B_i, since y would equal E_Ai−E_U of norm either zero or at least 42 (A_i is an isolated triangle in the positive shore of h, as is each B_i in its own shore; a positive U is equal to or disjoint from A_i). T is disjoint from each B_i and each A_i. At each of its sites h=−1 forces contact to A_i, none to B_i. Thus T is a prism mate of every A_i. For admissible i,j, the anticomplete A_i,A_j have the distinct common prism mates P,T, and all B_l for l outside {i,j}. The [all-rank three-common-mates theorem](../2026-12-20-common-prism-mates.md) gives k≤3.

In general two admissible pairs (i,j),(i,l) sharing an index have different completing lines Pij,Pil: otherwise that line is the unique third parallel line alongside both A_i,B_j and A_i,B_l, impossible. Then Pij,A_i,Pil,B_i in cyclic order give four good prism pairs. These are four distinct grids in the [parallel rectangle](../../grid-isolated-rectangles/); for instance Pij's two grids are its distinct marked grids, similarly Pil's, and consecutive grids at A_i or B_i are distinct by uniqueness of the third line. Thus the two roots have degree exactly two. The four completing lines are B_j,B_l,A_j,A_l; their two diagonal pairs A_j,B_l and A_l,B_j cannot be good, by [the bad-diagonals theorem](../../rook-array-exclusion/bad-prisms.md#rectangles-of-good-prism-mates). In particular the three possible pairs on k=3 cannot all be admissible. Therefore there are at most two blocks per e=1,2 triangle pair, at most one if restricted to roots on at least three grids. Without the restriction k≤3 (e.g. for e=0), admissible pairs at high roots still form a matching on the k representations, hence number at most floor(k/2).

## Fano inverse: at most 196 pairs

The Fano has seven sites of each sign, no edges within either sign, four opposite neighbors per signed site and at most one neighbor of either sign at a zero. An e=1 pair must use one of the 28 signed edges tu. Here t∈T is positive, u∈U negative, all four other vertices neutral. Among the seven matched pairs in N(t), four contain a negative and its cap, so only three all-neutral pairs (six ordinary sites O_t) are available for T; define O_u oppositely. This starts with nine possible pairs of triangles.

For x∈O_t, vertices x,u are nonadjacent (tu already has its distinct cap). They share t and exactly one other neighbor v. This other neighbor cannot be a positive Fano site (x sees only t), nor the cap on tu (the edge xt already has its triangle mate different from that cap). Thus v is in O_u or among the three caps on the other signed edges at u. Each such cap can serve at most one x: it is nonadjacent to t, already shares u with t, and so has room for at most one further common point. At least three x therefore hit O_u, and these edges form a partial matching by the same uniqueness with t,u exchanged. Each extra edge forbids the corresponding choice of T,U (it would not have e=1); each of the nine choices can contain at most two matching edges. So at least two choices are forbidden and the 28 signed edges give at most 28·7=196 possible pairs.

## Unit 028 inverse: at most 20 pairs

Write k for the number of positive-positive edges in the 14+14 support; the negative side has the same k, because every signed site v has d_v neighbors of its own sign and d_v+4 of opposite sign. At a zero z the neighbor counts of each sign coincide, say j_z. Sum common neighbors of unordered pairs of positive vertices. The total 2 binom(14,2)−k equals the sums of binom(d_v,2) at positives, binom(d_v+4,2) at negatives, and binom(j_z,2) over the 71 zero sites. Since Σ_z j_z=140−4k, this simplifies to
```
 Σ_signed binom(d_v,2) + Σ_zero (j_z−1)(j_z−2)/2 = 29−5k.
```
All summands are nonnegative for integral nonnegative degrees, hence k≤5.

For e=2, T and U are determined by their positive-positive edge ab and negative-negative edge cd; each caps to its unique third (zero) site. The bridge edges between ab and cd are a perfect matching, so these four vertices form an induced square. At most one pair is possible for a given edge pair. Two incident positive edges ab,ab′ cannot both use the same negative edge cd: its cap is zero, so only one endpoint c of cd can see a. The other d meets both b,b′, giving the nonadjacent a,d at least three common neighbors c,b,b′. Interchange signs for the symmetric rule.

If 21 pairs occurred, k=5; both sets of five same-sign edges must consist of disjoint edges. Otherwise two incident edges share no partners and together cover at most five, the remaining three at most fifteen. The 20 endpoints would then induce at least 10 same-sign plus 42 distinct bridge edges, or 52. **Any 20 sites induce at most 51 edges.** Indeed let e be their edge count and d_i the induced degrees. The sum of binom(d,2) over 79 outside sites with d contacts inside is 380−e−Σ_i binom(d_i,2), by the common-neighbor rule. As binom(d,2)≥2d−3 for every nonnegative integer d, this is at least 2(280−2e)−237. Hence Σ_i binom(d_i,2)≤57+3e. At e=52 the convex lower bound (sixteen fives, four sixes) is 220>213. Each further edge increases the balanced convex lower bound by at least ten, versus three on the right. Contradiction.

## Summation, without multiplying by orientations

Counting just the marked 12 and 22 blocks at roots g(P)≥3, let A_i be the number of their actual pairs with e=i. The deficits above give B12+2B22≤3A_0+2A_1+A_2. An e=0 pair must be one of k−2 additional representations at an admissible pair of h. Conversely a fixed h, admissible pair and third representation determines the receipt uniquely (whether the resulting triangles actually belong to that block can only reduce the count). At high roots there are at most floor(k/2) admissible pairs. Thus A_0≤H_3+4H_4. The two inverse bounds, with at most one high root per triangle pair, give A_1≤196F, A_2≤20U. This is the asserted inequality. Over unrestricted roots use the looser A_0≤3H_3+12H_4 and A_1≤392F, A_2≤40U if desired.

The companion verifier checks only the explicit scalar and small finite bounds in this theoretical proof; it does not search for a graph or turn the displayed inventory constraint into an impossibility.
Run `python3 -IB verify.py` for the explicit arithmetic checks.
