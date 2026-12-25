# Real common forks, the negative path, and the 14-label degree graph

Zhang, Yongxian

Work in the [three remaining common-center parameter classes](https://github.com/mxym/math/commit/0c9b99920ab94ac924e25c8f6b383e55a3cff95c), with all notation and absence assumptions of that note. These are conditions on the selected rank-42 N=412 endpoint, not a whole-rank exclusion.

## A fork occupied by both positive matchings

Suppose c in the three-site common positive set A is the matching partner of i in X for q and of j in U for w. Every one of the three classes has such a site: when t=2 there are two subsets of size two in A and no A-edge; when t=3 there is one common A-edge ab and the third site c is the fork. In particular i and j are not adjacent. The real q-positive edge ci has its unique triangle cap in Q_q, and j does not belong to Q_q. Thus cij induces a two-edge path. We have H_i=0,H_j=1 and q_i=1,q_j=0.

The genuine neutral field
[
 L=q+H+d_x-d_c-d_i-d_j
]
has squared norm **24−14H_c**. Indeed (q+H)²=46, (d_c+d_i+d_j)²=53, d_x is nonadjacent to the fork with station inner product 2 at each vertex, and (q+H)·d_x=−10. The other three station products of q+H are 11+7H_c, 11 and 11. The only possible H_c values are −1,0,1 since its two doubles have already been located. A zero gives the absent neutral square 24; a +1 gives square ten below the neutral nonzero floor. Thus **H_c=−1**, L has square 38, and c is adjacent to exactly **four B sites** by H_c=1+1+1−deg_B(c).

For the two t=3 classes, each of y and v is nonadjacent to c. This is automatic for the class with both optional cross edges, as neither lone site has an A-neighbor. Otherwise, c sees five Q_w sites, four in B, so if it saw the lone v it would see no matched V-endpoint. Every one of the four V-endpoints would then see a or b. Put z=q−w, and S=V∪{a,b}. The subgraph on S has seven edges: two inside V, the edge ab, and those four incidences. It has seven vertices, z sums to five on S, so D_S²=2·49+21·7−14·7=147 and z·D_S=35. The true field g=z−D_S−1 normalizes to charge two and square 48. Its value at v is −3 (v is positive for z, and has no neighbor in S). Hence g+d_v is a genuine charge-three square-37 field, absent on the endpoint. Interchange q,w for y. In particular each of the four actual matched-edge endpoints of Y and of V has its one A neighbor as before, but now exactly **one endpoint per shore sees c**.

## The ten real negative stations

Inside Y∪V, the two internal matching edges on each shore are joined by a genuine perfect cross matching. Only y and v have degree one, all eight other sites have degree two. The path from y to v starts and ends in the cross matching, and since y,v are on different shores it has an odd number of cross edges. Its length is therefore 1 modulo four. The length-one case is impossible by the [448-shift theorem](https://github.com/mxym/math/commit/8a1cf2a5d19e542d66fad6b08ee9d502b16d7576). With ten sites the only possibilities are the **path on ten vertices**, or the **path on six vertices plus a disjoint four-cycle**. No completeness of a search is used.

There is a second simultaneous necessary condition, now on the real 14 labels N(x). Each of the sixteen negative stations S₀=B∪Y∪V is a remote vertex and occupies its actual pair of labels. These are distinct nonpartner pairs: a remote vertex and x have two common neighbors, and a pair of near labels has x as one common neighbor already. Thus the 16 stations give the edges of a simple graph on the 14 labels. Its degrees are exactly **three at the four common H-positive labels T and two at the ten other labels**. In fact D_{P_q}−D_{Q_q}=7q (the station definition and Aq=−4q); substituting this and its w-analogue into H gives H=−3q−2w−D_{S₀}−2·1. On a near label both q,w vanish and D_{S₀} is minus the number of incident labels' edges. Consequently this graph, the actual ten-vertex induced negative path(s), and the seven partner pairs at x must all coexist on the very same graph, not on unrelated formal projections.

Run `python3 -I -B verify.py` for the integer arithmetic and the complete ten-vertex matching enumeration. No claim of complete exclusion is made for the three remaining parameter classes.
