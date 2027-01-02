# Edge and vertex multiplicities of eighteen coherent ordinary fields

Zhang, Yongxian. Suppose eighteen distinct ordinary 016 axes in an SRG(99,14,1,2) can be oriented with every pair having real product +2. This theorem has **no rank or palette restriction**. It is not an existence assertion. Use their common sign on each occupied vertex and complete it arbitrarily at the at most one unoccupied vertex. Reverse the signs if necessary so that their total L is positive.

* Every vertex is on at most six fields. **At most one vertex can be on six**; all others lie on at most five.
* Every edge is on at most three fields. There are at most two three-field edges in the graph. If L=3 every edge is on at most two and every vertex on at most five. This applies to the eighteen selected fields, not to arbitrary ordinary axes outside them.
* If x is on six, L=1. Exactly one of two cases occurs. (A) There are exactly two three-field edges, both at x. Their triples partition the six fields; the nine other used edges at x realize the grid of pairs between the triples, with all nine edge loads two. These eleven edges are all the opposite-sign neighbors of x. (B) There are no three-field edges. At x exactly twelve edges each carry two of the six fields, inducing the edges of K6 minus a perfect matching on their labels. They are all the opposite-sign neighbors of x, and x has negative sign in the orientation L=1. In (B) there is no empty vertex: flipping its sign must either give |L|=3 or reverse the majority sign while retaining the same six-site.

## Defect counts

The [438-edge sign-cut theorem](../2027-01-02-ordinary-eighteen-cut-438/README.md) supplies the two real residual projectors and their one- and two-point inequalities. The [one-empty theorem](../2027-01-02-ordinary-eighteen-one-empty/README.md) supplies the unoccupied bound and the following integer ledger. With edge load l, let U count unused cut edges, a count field pairs whose two shared vertices are nonadjacent, and B=sum over all used edges of binom(l−1,2). Then U+a+B=15. The fields share exactly two sites with agreeing signs. Each field through x uses four neighbors of opposite sign; whenever ≥1 fields share an edge, the three other tips of each field at either end are distinct across those fields. Thus l≤4 and at least 3l+1 tips are used at either endpoint.

At x put m=vertex load, e=its sign, d=opposite-sign degree, q=9−d. Let c count nonadjacent-intersection field pairs at x, g count unused cut edges at x, b the local sum of binom(l−1,2) over occupied edges, and n_j the number of incident edges of load j>0. They satisfy

    b = n_3+3n_4,
    n_2 = binom(m,2)−c−3n_3−6n_4,
    n_1 = 4m−2n_2−3n_3−4n_4,
    d = n_1+n_2+n_3+n_4+g.

Each edge contributes l≤2+binom(l−1,2), so 4m≤28+B≤43. Thus starting with m≤10 loses nothing. Empty vertices have d=7. The totals of 1,m,m²,e,em,q²,eq,mq,q are 99,288,900,L,0,(105+L²)/2,9L,0,15. The totals of c,b,g are 2a,2B,2U. The signed totals of b,g vanish because all involved edges cross the cut. If there are K edges of load four then n₄ has unsigned/signed totals 2K,0, and n₃ at any one vertex cannot exceed B−3K.

For each L=1,3, U,a≥0 with U+a≤15 and K=0,…,floor(B/3), first.json contains either an integer price excluding the parameter tuple or one excluding any vertex with m≥7. The test includes a slack column for the upper bound of one empty, and, when relevant, an opposite slack column for the lower bound of one seven-or-higher site. There are 642 cases. The 75 cases requiring the latter price have K=0 and B≤3.

## A marked vertex

In one remaining budget, keep only necessary vertex types x=(m,e,c,b,g,d). Take another vertex y=(n,f,c′,b′,g′,d′), with physical adjacency h and number l of common fields. Check the two residual-projector principal minors from the 438 theorem. With H=(5967+L²)25−145152, J=165−L², E=e((63−18q)25−504m)+25L, W=11eq−L, the diagonal entries are H((56−9m)25+9m²)−2E² and 42J−2W². The off-diagonals are H((2−18h−9efl)25+9efmn)−2EE′ and J(11h−2)−2WW′. All arithmetic is integral.

On an edge with opposite signs its load l is present at both ends (with g for l=0); on a monochrome edge l=0. For l>0, d+d′≥6l+3 by the unoccupied triangle mate. For a nonedge with l>0, both degrees are ≥4l; l≤2 on a like-sign pair by the private-diagonal theorem and l≤3 on an unlike pair, where also d+d′≥8l+2. These are the same physical two-site conditions as in the 438 theorem. The two c ledgers at x,y are disjoint except for binom(l,2) shared entries when nonadjacent; each then contains those entries individually. The b and g ledgers can only overlap on the actual connecting edge, with overlap binom(l−1,2) for a positive load or one unused opposite-sign edge. In particular, only the same physical item, not all same-type items, may be counted twice.

Add the totals of all other vertices (the original total minus the fixed vertex), and the following rooted demands for sums over y≠x, where f is the sign at y, q′=9−d′:

    quantity: h, hef, hefn, hfq′, l, l², ln, lf, lq′, hl, h binom(l,2), h [l>0]binom(l−1,2), h [e≠f and l=0]
    demand:   14, 14−2d, −4m, 3eq+L, 15m, m(m+14), 50m−m², −em, −qm, 4m, binom(m,2)−c, b, g

The first nine follow from the adjacency equations and the Gram 14I+2J for the sums of the fields at x, as detailed in the 438 theorem. The last four just count incidences on occupied and unused edges at x. Each root-removal receipt has a nonnegative integer price on all allowed possibilities for other vertices and on empty-count slack but a strictly negative value on these demands. The subsequent removal may use only previously excluded types. A final global price may rule out the remaining types together. Otherwise the six-site types retained by the checker are precisely restricted to (A) or (B) above, and in the B=0 budget an additional global price, when needed, excludes two or more six-sites.

In (A), each of the six fields uses four tips and meets each of its five peers once on a tip. Since all used tips have load two or three, each field uses exactly one triple tip. This gives the 3+3 partition and the nine distinct grid entries. A second (A) center would have to be a second common endpoint of the same two distinct triple edges, which is impossible in a simple graph. In (B), each of the six meets four peers on the four double tips, missing exactly one peer. The two cases are mutually exclusive for the same family because their global B values differ.

Run `python3 -IB verify.py`. The verifier needs only the Python standard library and uses exact integer prices. Passing a necessary vertex column does not establish that it extends to a graph.
