# No paid matching C6 edge can give a single-path 028

Zhang, Yongxian

At the [rank-38 L+226 boundary F=0, N=749](../2027-01-02-rank38-shell-boundary-749/), orient a matching 028 axis z so a chosen paid edge is positive. Suppose the edge is in a six-cycle component of the anticompleteness graph of the matched edges. The mixed-edge inverse described below gives **another native 028 axis w containing a three-vertex path, and w must have a path on its opposite shore as well**. This result does not by itself forbid all paid edges in six-cycles. In fact the proof excludes the two required opposite-edge signatures on any native 028 with just one path.

Use [the native 028 payment rules and the C6 inverse](../2027-01-02-native028-forced-double-grid/), [the path geometry and single-path bounds](../2027-01-02-native028-nonmatching-complete/) and the [one-path-per-shore theorem](../2027-01-02-native028-one-path-per-shore/). All counts below concern actual graph sites. Write D=3I−Adj, with D_S denoting D applied to an indicator.

## A necessary opposite edge

Within the six-cycle label the three positive and three negative edges E_i,F_i so the three nonempty cross blocks are E_i versus F_i. They are perfect matchings. Mark E_0 as the paid edge, and let t be the fifth negative site missing E_0 besides the four endpoints of F_1,F_2. The [C6 fold](../2027-01-02-native028-forced-double-grid/) gives a high native 339 G with
~~~
 X = G−d_t = D_(E_1 ∪ E_2) − D_(F_0) − z .
~~~
Here t is G-positive and misses every F_i: it is outside those three edges on the negative matching shore. It sees three of the four ends of E_1,E_2. Relabel the latter so that E_1 is the mixed edge of X: its ends are u (G-positive, not adjacent to t) and b (G-zero, adjacent to t). Then
~~~
 w = D_(E_1) − X = D_(F_0) + z − D_(E_2)
~~~
is the actual native unit 028 given by the spoke inverse. Its values at u,b,t are +1. They form a path, necessarily a component. The two ends of F_1 have value −1 by the second expression for w, since they see neither F_0 nor E_2. Each sees one end of E_1 and neither sees t.

Orient the path as (x,b,y) with x central and y peripheral in its high 339, as in the path geometry. A negative site's mask is the sum of 1,2,4 for its contacts with x,b,y respectively. Thus F_1 is an opposite edge of mask pair **(1,2) or (2,4)**. The same 339 G is read back because X=D_(E_1)−w has its unique negative double at t.

## Four forced negative edges

Suppose there is exactly one path. Then the negative shore is a matching. The fourteen negative masks have populations (1,3,4,1,3,1,1,0) in order from 0 to 7. The three disjoint forced negative edges (1,1),(4,4),(0,1) already consume every site of mask 1. Hence (1,2) is impossible. Assume the fourth pair (2,4) occurs.

Write e for the common number of edges per shore, d for the number of one-hole edges per shore (hole degree means the number of anticomplete opposite edges). Every shore edge has hole degree one or two. An isolated edge whose triangle cap is on the opposite shore is paid, and paid edges have hole degree two. In particular (1,1) and (4,4) are paid, so d≤e−2. Now 4≤e≤5, and the prior single-path exclusions force d≥2 for e=4 and d≥3 for e=5. Thus **d=e−2**, with no further negative edge paid.

At e=5 the unused mask multiset is 2,2,2,3,5,6. The last edge can only have pair (2,2) or (2,5): mask 3 already sees both ends of xb, and 6 both ends of by. An edge against an edge has at most two links, and each unused mask meets both path edges. The pair (2,2) would be paid with cap b. In (2,5) the mask-5 site and b have at least three common neighbors: x,y and the mask-2 site. Both cases are impossible.

## The four-edge case

The positive core has seven sites (path and two isolated edges), the negative core eight. Let i be the number of links between their residual sets of seven positive and six negative isolates. The positive core sends 36 links to the entire negative shore; the negative residuals receive 24−i of these. Thus the old core crossing count is 12+i. The path center b sees just one old negative, the mask-2 site t' of (2,4), and five negative residuals. Count links in all edge-by-edge blocks: b is counted twice, so the total is 13+i. There are ten occupied blocks since each side has two one-hole and two two-hole edges. Two are already singletons, xb against (0,1) and xb against (2,4). Hence 13+i≤18.

Each residual neighbor of b has four positive neighbors, of which three are different from b. Together they give at least 15−i two-step walks to other old positives. The budget is 2·6−2=10 since b is adjacent to two of those six. Thus i=5. The two-step budget is exhausted, so t' sees no other old positive. Every occupied block except the two specified singletons has two links.

The negative edge (2,4) has one hole, using two of its three occupied blocks against the path. Its remaining block is against an isolated positive edge R. Both links must use its mask-4 end q because t' has no other old positive neighbor. Thus q caps R. The paid R has just one further occupied block, also of size two. Its two links must use different ends of R: otherwise that same positive vertex caps another negative edge, yet each negative edge is either unpaid or already capped on the path. Each end of R therefore has two old negative neighbors and needs three negative residual neighbors. At most two of those three can also see b, by the codegree bound. But five of the six negative residuals see b. Both ends of R must therefore see the unique remaining residual, giving the edge R a second cap besides q. This is impossible.

The proof is independent of discrete optimization. Run `python3 -IB verify.py` for a small integer replay of the mask, crossing, and residual checks.
