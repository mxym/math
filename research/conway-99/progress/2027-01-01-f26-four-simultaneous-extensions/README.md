# One pair of strong Fano squares with at least four simultaneous extensions

Zhang, Yongxian

Suppose a station-rank-38 SRG(99,14,1,2) has 26 genuine Fano axes and thirteen strong pairs. Either two of their common squares meet, or the following holds. Give two squares weight w equal to the number of axes of either pair whose support meets the other square, counting both directions. Then **one fixed pair of weight two** has at least four distinct third squares making triangles of weights 221 or 222 with it, and their total score (one per 221, two per 222) is at least six. The two requirements hold on the **same** pair. No restriction on the palette is used.

In particular a search in the disjoint case may anchor at two squares and require one of three simultaneous extensions:

* six 221 triangles;
* four 221 triangles and one 222;
* four triangles of these types, at least two of them 222.

Here all third squares in a selection are different. Checking one triangle in isolation need not suffice. This is a reduction, not an exclusion of the perfect matching.

## From physical squares to edge weights

By the [deficit theorem](../2027-01-01-fano-four-at-a-point-26-total/) the strong pairs are a perfect matching, and every covered vertex lies on four supports. The [physical contacts](../2026-12-30-fano-anypair-native/) and [strong-square rule](../2026-12-31-fano-four-no-cheap-edge/) give a square as the intersection of the two supports in a matched pair. Two axes from different pairs meet either in a single vertex or in an edge.

Write Q_i for the four-site square of pair i. Assume the squares are vertex-disjoint. An outside axis cannot contain two corners of Q_i: it would meet both hosts in the same edge, violating [at most two supports on an edge](../2027-01-01-fano-coedge-at-most-two/). Each corner has exactly two outside axes through it. Consequently each square receives eight visits, and the total edge weight on the thirteen pairs is 104.

In fact w is at most two. Otherwise both axes C,D of pair j would visit Q_i, at distinct corners p,q since Q_j misses Q_i. Some host A of pair i would visit Q_j at r. Then A and C share p,r and A and D share q,r. Thus r is adjacent to both p and q. In the bipartite support of A this forces p,q to be opposite corners. They have both common neighbours already in Q_i, a contradiction. This proves the cap, including mixed directions, without an enumeration.

## A weighted complete graph lemma

The rest needs only the weights 0,1,2 on the edges of K13 and their sum 104. Let d_i,z_i be the counts of twos and zeros at i, and put x_i=d_i−z_i−4. Then Σx_i=0 since the excess of the total weight over 78 is 26.

For each edge ij of weight two, let a,b be the numbers of third vertices giving 221,222 respectively. Its score W=a+2b counts the other twos at i whose outer ends have nonzero weight to j, and conversely. Hence

    W ≥ (d_i−1−z_j) + (d_j−1−z_i) = 6 + x_i + x_j.

Suppose every edge of weight two fails at least one of W≥6 and a+b≥4. Then W≤6, and if W=6 necessarily a=0 and b=3. Thus x_i+x_j≤0 on each such edge. If x_i+x_j=0, both terms in the displayed bound must be exact, each with value three. So d_i=4+z_j and d_j=4+z_i.

Charge edge ij the number x_i/d_i + x_j/d_j. This is nonpositive, and strictly negative unless x_i=x_j=0. To see the only delicate case, take x_i=t>0 and x_j=−u, u≥t. If t=u, the equality relations give d_i−d_j=t>0. If u≥t+1, we have d_i≥4+t and d_j≤8−u/2 (use d_j+z_j≤12), so

    t d_j − u d_i ≤ 8t − (4+3t/2)u
                    ≤ −(3t²−5t+8)/2 < 0.

The sum of all charges is Σx_i over the vertices with d_i positive. Every omitted vertex would have x_i<0. Since the full sum is zero, no vertex was omitted and all x_i vanish.

Every edge of weight two now has exactly three common neighbours of weight two, with no 221 triangle. Equality in the score bound says that for any weight-two edge ij, **each zero neighbour of i is a weight-two neighbour of j**. In particular two vertices joined by a zero edge have identical weight-two neighbourhoods, by applying this in both directions. Conversely, any two nonadjacent vertices at distance two in the graph of twos must be joined by a zero edge, by absence of 221. They therefore have identical neighbourhoods. A shortest path of length three would give a shortcut, so every connected component is complete multipartite. It is regular by the equality relations on each edge, and thus has equal parts.

With p parts of size r the common-neighbour count on an edge is (p−2)r=3. The components can only be K5 or K3,3,3. Their sizes 5 and 9 cannot sum with repetitions to 13. This proves the lemma.

## A count over all anchors

Let m be the number of weight-two edges. In summing scores, each zero edge ij blocks twice the number of its common weight-two neighbours, at most d_i+d_j. Thus the total score is at least

    Σ d_i(d_i−1−z_i) ≥ 4m+52.

Indeed d(d−3−z)−6(d−z−4)=(d−4)(d−5)+4+(6−d)z≥4 for integers d,z≥0 with d+z≤12 (for d≥7 use z≤12−d). Sum this using Σx_i=0. Equivalently, over unordered triangles, the number of 221 plus three times the number of 222 is at least 2m+26. This aggregate estimate is not needed for the simultaneous conclusion.

## Sharpness of the abstract reduction

The two constants cannot individually be raised using just this weighted graph premise. For score six, put weight two at cyclic distances one and two on thirteen vertices and weight one elsewhere. Every weight-two edge scores six. For four distinct third vertices, put weight two inside a five-set and weight one across its cut. On the remaining eight vertices put zero on alternate edges of an eight-cycle, one on the other cycle edges and two on its chords. No weight-two edge has more than four qualifying third vertices. Both examples have total weight 104; neither is asserted to come from Fano axes.

Run `python3 -IB verify.py`. The direct proof above is independent of computation. The checker tabulates all 75,582 histograms of the eleven third vertices at a fixed edge, verifies the charge and equality conditions with exact fractions, and checks the aggregate estimate, component sizes and the two examples.
