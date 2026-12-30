# The disconnected twelve-edge ten-word is impossible

Zhang, Yongxian

Let A be the adjacency matrix of a putative SRG(99,14,1,2). At **every rank**, a ten-set O with A1_O even and twelve induced edges must have either two or four cross-star matching edges, never zero. In particular the 2,079 induced five-point butterflies in the graph have pairwise distinct binary adjacency syndromes. In the four-direction application, a genuine unmarked charge-three norm-63 receipt recovers at most four two-positive words W in this twelve-edge layer. This does not claim all twelve-edge words are impossible.

### The five-plus-five incidence identity

Use the [ten-word classification](https://github.com/mxym/math/commit/d937b530112328e58fce44bb1b79363815ffbefa): O consists of nonadjacent hubs h_1,h_2, each with four private arms, together with a matching on the eight arms. Write C_i for the hub and its four arms. Let k be the number of matching edges between the two stars; k is 0, 2, or 4. Let L_i be their k endpoints on side i. Outside O every site has zero or two O-neighbors. Let D_i be the exterior sites with two neighbors on side i, and B those with one neighbor on each side.

The exterior two-sites are **actual physical sites**, not merely pair labels: each pair u,v of word sites has exactly 2−[u~v]−|N(u)∩N(v)∩O| exterior common neighbors, all of which see no third word site. On side i an internal matching-arm edge has its hub as triangle partner; its two arms have no exterior common neighbor. Each other pair of arms has its hub as its only internal common neighbor and has exactly one exterior common neighbor. A hub and an internally matched arm already have the other arm as triangle partner. A hub and a crossing arm have precisely one exterior triangle partner. Thus |D_i|=4+3k/2, and all its sites have distinct two-labels; |B|=50−3k, since there are 58 incidences from C_i into the exterior.

The following vector identity counts neighbors of C_i at every graph site (j is the opposite side):
```
A 1_Ci = 1_B + 2·1_Ci + 2·1_hi − 1_Li + 1_Lj + 2·1_Di .
```
At a site x in D_i put u=[x~h_i] and l=|N(x)∩L_i|. Write d_S(x) for its number of neighbors in S. Apply A to the identities for both sides at x, using A²=12I−A+2J. The two values of (A²1_C)(x) are 8 and 10. Since x misses C_j, they give
```
d_B(x) = 4−2u+l−2d_Di(x) = 10−l−2d_Dj(x),
d_Dj(x) = 3+u−l+d_Di(x).
```

At k=0, each D_i consists of four sites: one for each pair formed by one arm from each of the two internally matched arm pairs. Every x in D_i has u=l=0 and at least three neighbors in the opposite four-set. Choose two distinct sites in D_1 whose arm-pair labels share one arm. They have that arm as common neighbor and at least two common neighbors in D_2. This contradicts the global maximum codegree two. This argument eliminates the whole disconnected topology, not just a choice of signs or a rank-38 projection.

### Injectivity on butterflies

By a butterfly mean the induced graph on h and two of the seven disjoint neighbor-pairs of h. It consists of two triangles sharing just their degree-four hub. There are 99·C(7,2)=2,079 distinct five-sets. For two different butterflies C,C' with A1_C=A1_C' over the binary field, the symmetric difference is a nonzero binary word. Every such word has size at least eight, and at size eight is independent: for n points and internal edge count e, even local degrees give 7n≤n(n−1)−e. Thus intersection of size at least two is impossible. At intersection one the resulting eight-set still contains an edge from C minus that point, also impossible. At intersection zero the ten-word already contains the twelve internal edges of the two butterflies. The maximal edge number is twelve, forcing no cross edge and giving exactly the topology just ruled out. This is injectivity in a fixed graph; no independence or existence assumption on the 2,079 syndrome vectors is required.

### Two-positive four-field invoice

Take the square-field W=b_1+b_2+b_3+b_4−D_square from four genuine one-negative-cap 226 mothers, or any field to which the [twelve-edge transfer and marked inverse](https://github.com/mxym/math/commit/d937b530112328e58fce44bb1b79363815ffbefa) apply. Here W has values +1,−1 on O and 0,−2 elsewhere, with two positive sites P. Write D_O=(3I−A)1_O, and Y=(D_O−W)/2. The cited result proves that Y is a genuine unit charge-three norm-63 field, and that an unordered pair of physical hubs and Y determine W uniquely. We now remove both hub marks at a cost of at most four. We are counting distinct W, not multiple decompositions or marked squares.

Every −2 site is independent of the other −2 sites at t=2, and there are four sign-crossing edges in O, by the [signed transfer](https://github.com/mxym/math/commit/33039186a5f8e1c29f1f8bb5999b3923d1ba29b4). Since the total degrees of the two positives are 4+2j where j counts positive hubs, we have j=e(P)=0 or 1. If j=1 the other positive is an arm of that positive hub. The positive sites of Y are the negative arms together with blind −2 sites, the latter isolated in the positive shore. Its positive edges are precisely matched pairs of two negative arms. Thus they form 2K2 if j=0 (the positive arms are not paired), or 3K2 if j=1. Every endpoint of such an edge has one Y-positive and eleven Y-negative neighbors by AY=−4Y−6, leaving exactly two Y-zero neighbors.

An internal positive edge has its own hub as its triangle partner. That partner is Y-zero for a negative hub and Y-negative for a positive hub. A crossing positive edge has an exterior triangle partner touching precisely the two negative arms. It cannot be W=−2: the field equation would require d_I=d_P−|N(x)∩O|/2=−1 there, with I={W=−2}. It is W-zero, hence Y-negative. Consequently any zero-colored triangle partner of a positive edge identifies a negative hub.

* **j=0.** Both hubs are Y-zero. Two zero partners must be the two hubs: if the partners coincide, all four arms on that side are internally matched, forcing k=0. With one zero partner the corresponding hub h is fixed; the positive edge with negative partner is crossing. Its endpoint not adjacent to h identifies the side of the other hub, which is one of that endpoint's two zero neighbors. With no zero partner both positive edges cross. The two zero-neighbor sets for the endpoints of *each* edge are disjoint, since its unique triangle partner is negative. Call them X_1,X_2 on the first edge and Y_1,Y_2 on the second. The possible hub pairs number at most a·d+b·c where (a,b;c,d) is the table |X_i∩Y_j|. All row and column sums are at most two, so this expression is at most four. Each unordered hub pair is considered with the two endpoints of the first fixed edge as its two distinct sides; no additional orientation factor.
* **j=1.** Let h be the negative hub; its four arms are negative. At most one of these arms fails to be on a positive Y-edge: only the sole positive arm can have a negative matched partner outside those edges. If a zero partner occurs it recovers h, and at least two of the six endpoints are not h-arms. The positive hub belongs to their common-neighbor set of size at most two. If no zero partner occurs, h cannot support any internal positive edge. At least three of its arms occur on the three edges; hence all three edges cross. A fixed one of them gives four candidate zero neighbors for h. For each such choice the three opposite endpoints are determined; three distinct stations have at most one common neighbor, since two common neighbors would have codegree at least three. This gives at most four possible hub pairs.

Therefore the number of these two-positive W is at most four times the actual number of genuine 363 fields with the indicated matching positive shore. It is not four times the number of marked edges. No assertion that this stock is small or zero is used.

Run `python3 -IB verify.py` for the standard-library audit of all 105 arm matchings, both copies of the D-incidence profile, the crossing/positive partner cases, and the zero-neighbor table bound.
