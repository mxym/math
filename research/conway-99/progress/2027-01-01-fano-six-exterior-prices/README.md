# A signed six-Fano obstruction from the 85 exterior vertices

Zhang, Yongxian

In a hypothetical Conway graph of station rank 38, no six genuine oriented Fano axes can have the following Gram matrix, in any palette.

    14   4   4   4   4   1
     4  14  −1   1  −1   1
     4  −1  14  −1   1  −4
     4   1  −1  14  −1  −1
     4  −1   1  −1  14  −1
     1   1  −4  −1  −1  14

In particular this excludes the [nine-axis pattern](../2027-01-01-fano-no-two-bridge-nine/) already on its first six axes. There is no assumption about the other axes. It is the specified signed pattern that is excluded, not all six-element families or all four-neighbour stars.

Here is an equivalent description. Orient four strong neighbours of a centre to have product +4 with it. Between those four let the positive products form a matching of two +1 pairs and the rest be −1. Consider a fifth neighbour with product +1 with the centre and −4 with one arm. It cannot have product −1 with that arm's matched partner, +1 with one of the remaining two arms, and −1 with the other.

## Traces on the centre

Work on the 14 support sites of the centre, the old sites. Each Fano partitions the graph into positive, negative, blind and bright, of sizes (7,7,15,70), in that order. Blind means no support neighbours and bright means one on each shore. The neighbour counts from a site of each type are the rows

    0 4 0 10
    4 0 0 10
    0 0 0 14
    1 1 3  9.

Use the [Fano contact table](../2026-12-30-fano-anypair-native/) with the [exclusion of the alternative four-contact](../2026-12-31-fano-four-no-cheap-edge/), and the [physical projection and four-contact rules](../2027-01-01-fano-five-neighbours-at-least-three-one/) as in the nine-axis calculation. Denote the signed, support and blind indicators for a satellite i by f_i, s_i, w_i. For a pair with product g=±1, put r_ij=〈f_i,s_j〉. This is ±1 and r_ji=g r_ij. There is one support intersection, at sign r_ij on i and r_ji on j; the three points of support i blind for j also have sign r_ij, and conversely. The blind sets meet in three. At product ±4 the common square has two points per shore with signs agreeing for +4 and reversed for −4. Each blind set meets each shore of the other in one, and the blind sets have five common points. Here r_ij=r_ji=0. The bright cells follow by subtraction.

Construct the old bipartite graph on two copies of the nonzero binary triples by joining opposite triples of odd binary dot product. Each strong arm cuts out one of its 21 squares and the unique separated blind pair. The four arms agree with the centre on their squares. Generate all ordered four-square lists with intersection at most one for each pair, positive product on intersecting squares, and consistent directed signs on the support and blind traces. There are 168. The verifier checks set equality with a single orbit under the 168 binary linear maps (contragredient on the other shore) and shore interchange. The interchange can be accompanied by simultaneous sign reversal of all six fields; all signs of the mixed products are tried. The last satellite has one point of the central support with the central sign and three blind points on the same shore, giving 280 options. Try the directed signs for every absolute-one pair and check the full four-by-four quotas on the old sites.

## Gram tests

Write P=(27I+J−9A)/63 and Q=I−J/99−P for the two nonconstant orthogonal projections, where A is physical adjacency. In the minus space take the fourteen vectors 63P e_t, the five f_i and the five 63P s_i. In the plus space use the fourteen 693Q e_t and the five 693Q s_i. At a vertex with a specified flag the traces of f_i,63P s_i,693Q s_i are, respectively,

    (1,−1,0,0),    (5,5,14,−4),    (540,540,−252,−54).

These follow from As_i=2·1+2s_i−2w_i. The Gram values k_ij=63〈P s_i,P s_j〉 are 70,7,16 on the diagonal, at absolute one and at absolute four. The signed–support block is 63r_ij. The plus support block is 480249|g_ij|−950796−7623k_ij (diagonal g_ii=14). These formulas fix both Grams exactly. Requiring positive semidefiniteness leaves just **16** signed states, with the directed signs retained.

## A linear obstruction on actual exterior sites

The other 85 vertices have a constrained inventory. An exterior vertex has either no old neighbours (15 vertices) or one on each shore. For a particular opposite pair t,u there must be exactly 2−A_tu vertices with precisely these old neighbours: the old bipartite graph supplies no common neighbours of opposite sites. Each exterior vertex also has five flags, one per satellite. Enumerate the 50 old-neighbour types T and all 4⁵ flag choices. A column contributes one to its old-neighbour type, one to its cell in each satellite pair, and one to its flag count at every incident old site for every satellite.

The 490 required totals, in zero-based order, are:

* 0–49: the empty type, then the 49 opposite pairs in lexicographic order;
* 50–209: the ten unordered satellite pairs in lexicographic order, each with sixteen flag cells in row-major order, subtracting the old sites from the full quotas;
* 210–489: old site, satellite, flag, in that order, subtracting known old neighbours from the four-entry degree row of that site for that satellite.

A column using a zero total is impossible. Also, the neighbours in T already seen from a proposed vertex must fit each of its five prescribed degree rows. For a remaining column test whether the two Grams can each be extended by that vertex, using vectors 63P e_y and 693Q e_y. Their diagonals are 63·28 and 693·378. Against an old coordinate t their entries are 63(1−9[t in T]) and 693(−18+99[t in T]); against the satellite vectors use the traces above scaled by 63 or 693, respectively. The routine `borders` records the elimination operations once per state. It uses the same fraction-free Schur calculation as `psd`, with exact divisibility checked, and rejects a zero pivot with nonzero coupling.

For each signed state, `prices.json` supplies integer weights on the 490 totals. The key is the single intersection point of the last satellite, its blind mask, and the ten directed mixed products r_ij for i<j. The next entry is the claimed price of the required totals; the last is a sparse list of (row,weight) pairs. The sixteen prices are all strictly negative. Every column with negative price not already ruled out by the count checks fails at least one extended Gram test. Thus any actual sum of columns would have nonnegative price and could not give the prescribed totals.

There are 240 nonzero weights over all states, of magnitude at most 24. In total only 28 negative columns require the final PSD test. A separate check using the unscaled new vectors P e_y and Q e_y, rational elimination with largest-diagonal pivots, and independently assembled quota rows rejected all 28. A numerical optimizer was used to find weights, not to verify infeasibility.

Run `python3 -IBu verify.py` from this directory. Only Python 3.10+ and the included integer certificate are needed. The contact and projection facts cited above are mathematical inputs.
