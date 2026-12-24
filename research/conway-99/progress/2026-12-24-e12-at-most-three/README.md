# The crossing-twelve half-colour has at most three physical decompositions

Zhang, Yongxian

In any SRG(99,14,1,2), orient a true 016 axis q and write q=x_i+y_i as sums of true 018s. At the unique crossing-twelve half-colour, there are **at most three** unordered decompositions. In particular **E10 ≤ 19 L016** at all ranks: the other eight crossing-eleven half-colours contribute at most 16 in total by the [disjoint private packing theorem](https://github.com/mxym/math/commit/dc6151bf3d4852608109caa57af7e68f3b63229a). No condition on 020, 026 or 337 is imposed. This theorem does not exclude a single crossing-twelve pair.

Use the [half-colour and true private-intersection conventions](https://github.com/mxym/math/commit/52a61b60a7573ebde14de78d80abff0748affd7e). Put A,B for the positive and negative four-subsets of q occupied by x_i; the other signed four-subsets are A',B'. The crossing-twelve pattern has each chosen host adjacent to three opposite-sign hosts in its own selected half and one in the other half. These two opposite four-by-four, degree-three graphs are cubes. In the private cancellation set write C_i,D_i for the five positive and five negative x_i sites. In either five-set there are four q-height-one sites and one q-blind site. All ten-site private sets are mutually disjoint at this half-colour (the height-two argument in the [disjoint-box theorem](https://github.com/mxym/math/commit/dc6151bf3d4852608109caa57af7e68f3b63229a)). Write p_i,s_i for the blind sites in C_i,D_i.

### The private blind pair and the entire blind graph

The private graph between C_i,D_i has degrees 4,3,3,3,3 on both sides: a private site of height h has 4−h neighbours on the opposite private five-set. If p_i and s_i were adjacent, p_i would meet just three of the four nonblind D_i sites. Any two other C_i sites adjacent to s_i have at most one further common neighbour; more directly, use the following pair count for p_i. Its four private neighbours contain s_i and three sites of private degree three. They yield (4−1)+3(3−1)=9 common-neighbour incidences of p_i with the other four C_i points, greater than 4·2=8. Hence **p_i and s_i are not adjacent**, and each sees every nonblind site on the other private shore. Deleting both blinds leaves a bipartite graph of degree two on four plus four points. Two remaining sites on the same shore share their opposite blind, so a four-cycle is impossible; the remaining graph is one eight-cycle. In particular these facts are not assumptions on an extra matching.

The full graph on the eleven q-blind sites has exactly **five edges**. To verify this, let z be off the support of q of height h, so it sees h vertices on each native shore. Let n_j count its neighbours off the support of height j. Counting common neighbours of z with all eight positive native sites gives 16−h. Its h negative native neighbours already contribute 4h, and its h positive native neighbours contribute zero. Thus
```
n0+n1+n2 = 14−2h,     n1+2n2 = 16−5h,
n2−n0 = 2−3h.
```
The eight q-height-two vertices form an independent set, hence each has four blind neighbours. A blind vertex has n2=2+n0. Count the edges from the eight height-two to the eleven blind sites: 32=22+2e, as claimed.

### An exact eigenvector supported on one native colour and the active height-one sites

Define v on the native support by (v=2x_i-q) there and zero elsewhere; it is independent of i, is signed unit on sixteen sites and has zero sum. Write M for the graph adjacency matrix. On the native support Mv=−2v by the three-to-one cube pattern. Every height-two site has one positive neighbour in A and one in A', and one negative neighbour in B and one in B': two same-shore points in the same cube already have both common neighbours inside the cube, so cannot be the two neighbours of a further height-two site. Thus
```
u=(M+2I)v/2
```
vanishes both on the native support and at all height-two/blind sites. On height-one sites it is 0 or ±1. Since M²=12I−M+2J and v has zero sum, Mu=5v+u. Moreover vᵀMv=−32 and ||v||²=16, so ||u||²=(16·16+3·(−32))/4=40. Its sum is zero: there are exactly twenty active sites of each sign. The integral vector **5v−2u lies in the −4 eigenspace**. No assertion that v alone is an eigenvector is being made.

For every decomposition its centred half is the −4 eigenvector w_i=x_i−q/2=v/2+t_i, where t_i is the signed unit private vector on C_i,D_i. At the eight height-one sites it uses, t_i=−u: a positive site connects to A' and B, which both have v-value −1, and a negative site connects to A and B', of v-value +1. Its other two entries, on p_i,s_i, are +1,−1.

### Four decompositions are impossible

Suppose four distinct decompositions occur, and select them even if more were present. Form the actual signed-unit norm-24 eigenfield
```
x_* = q/2 + (5v−2u)/2 − Σ_{i=1}^4 w_i
    = (q+v)/2 − u − Σ_{i=1}^4 t_i .
```
On the support of q it has just eight nonzero sites; off that support it has the eight unused active height-one sites (four of either sign, values −u) and the eight used blind sites (four of either sign, values −t_i). These counts use disjointness. This gives an actual integral field, not an assertion that an arbitrary residual has a small cost. As a check, with five decompositions the half-residual without q/2 would consist just of ten signed blind sites and would be a nonzero norm-ten neutral, also impossible; the four-case proof is stronger and suffices.

Each used blind of positive x_* sign must see **at least four** negative sites by the −4 eigenfield equation; it cannot see the native support. In the bipartite incidence between those four blinds and the four unused negative active sites there are at most twelve edges: thirteen would, by integer convexity of the four degrees, give at least 6+3+3+3=15 pairs of common neighbours, more than the budget of (2\binom42=12). Consequently at least four **opposite-sign blind edges** among the eight used blinds are needed. These are also opposite-sign for the original private labels, since all eight signs were reversed together.

For each such edge, say p_i adjacent to s_j, necessarily i≠j. The field x_j is zero at p_i; because p_i is q-blind it has equal numbers of neighbours in C_j,D_j. Thus p_i must meet C_j. Likewise s_j must meet D_i. If neither p_i meets p_j nor s_j meets s_i, these extra neighbours belong to the nonblind parts of C_j,D_i, respectively. All nonblind C_j vertices see s_j, and all nonblind D_i vertices see p_i. This gives two **different** common neighbours of the adjacent p_i,s_j, impossible. Therefore at least one of the two same-sign blind edges p_i–p_j, s_i–s_j must exist. Each such same-sign edge can support at most two of the counted opposite-sign edges (the two possible orientations within the same unordered pair of decompositions). Four opposite-sign edges therefore force at least two *additional* same-sign edges. This exceeds the five-edge budget of the entire blind graph.

The argument proves the three-decomposition cap without requiring any symbolic bound on 020 same-shore edges, any full 99-vertex candidate, or any numerical solver.

