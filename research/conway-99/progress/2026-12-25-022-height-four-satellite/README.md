# A height-four station with a nonblind satellite has no signed common neighbor

Zhang, Yongxian

This is a rank-free property of any genuine balanced signed-unit 022 field f in a Conway candidate graph with both eleven-site shores independent. It applies in particular to the [radius-eleven high–satellite exchange](https://github.com/mxym/math/commit/640abf5a416c1e640089b3f60f0bab99f3fa14ea), without requiring another mark, a 232 receiver, a square, or a seven-family palette. It does **not** say there are no height-four sites or no such satellites.

Write S,R for the shores, W for their union and h(v) for the number of neighbors in each shore at an exterior vertex v. The two counts agree since A f=−4f. Each signed vertex has four neighbors in the opposite shore. Let x be exterior with height four and suppose t is its exterior neighbor of height at least two. Then:

* h(t)=2, and the five other exterior neighbors of x are blind (height zero).
* The unique triangle on x,t has its third vertex outside W. Thus the entire high–satellite stratum with a height-four high and a signed common neighbor (|U|=1) is impossible.
* The eight signed neighbors of x form four disjoint, opposite-sign edges. The six exterior neighbors form three disjoint edges.

Indeed the SRG parameters give A²=12I−A+2J. At x, A²1_S has value 22−4=18. Its four R neighbors contribute sixteen; its S neighbors contribute zero. The six exterior neighbors consequently have total height two, consumed by t. In the perfect matching induced on the fourteen neighbors of x (the adjacent codegree is one), every edge crossing from the eight signed to six exterior neighbors has to end at t: a blind site sees neither shore. The number of such crossing edges is even by the handshake identity on the eight signed vertices. Since at most one can end at t, there are none. Independence of the shores gives the asserted opposite signs.

## Forced residual signed board, including all four one-incidence sites

Index the paired edges inside N(x) as (+i,−i), i=1,...,4, and keep the other seven vertices on each shore. A remaining vertex z, being nonadjacent to x, has two common neighbors with x. If z sees t precisely one of these is exterior (t); otherwise both belong to the eight signed neighbors of x. Hence the two neighbors of t from either remaining shore have one contact each with the four opposite signed neighbors of x. The other five have two contacts each with them. Each of the four physical labels occurs exactly three times, since its signed vertex has one paired neighbor and four opposite-shore neighbors in total. No pair of labels can occur twice: its two sites already share x and have codegree two. The five two-site labels are therefore the edges of a complete graph on four labels with one edge omitted; the two singleton labels are exactly the ends of this omitted edge. This holds separately on both shores. The missing pair on one shore may coincide with, meet, or avoid the other: no identification of them is assumed. On the remaining seven-by-seven signed board each shore thus has two vertices of degree three and five of degree two. The four vertices of degree three are exactly the neighbors of t in W. Particular boards need not be realizable. 

Run `python3 -I -B verify.py`. The elementary checker enumerates the marks on all seven neighbor pairs, all residual five-edge patterns with all possible singleton multiplicities, and the possible relative intersection sizes.
