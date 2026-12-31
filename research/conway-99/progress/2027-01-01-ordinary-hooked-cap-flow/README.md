# At least nine ordinary core edges have a height-two triangle cap

Zhang, Yongxian

Fix any genuine ordinary 016 line f in a putative SRG(99,14,1,2); no rank or palette restriction is needed for the single-line result. At any support site x, orient f positively there and call its four negative neighbors Q. Its two additional remote positives each have one negative common neighbor with x (a private endpoint in Q) and an external common neighbor i, which is a height-two site of f. Call i the receiver. Call this receiver **hooked** if its mate in the physical neighborhood of x is in Q. **At least one of the two receivers is hooked, at every x.** Among all 32 receiver incidences of one line, at least 18 are hooked: **at least nine distinct edges of the 16-site ordinary core have their triangle cap at height two**. At most seven of those edges are private at their endpoints; at least three are nonprivate there.

## Local proof and active-edge identities

The two four-hit receivers see two sites on each shore. At each, its pair of negative neighbors must have only one common positive inside f: ordinary pairs have one or two internal common neighbors, and this external vertex uses a further common-neighbor slot. The four negative sites of f not adjacent to x contain **exactly one** such weak pair, seen directly on the [ordinary C8 board](../2026-12-29-018-angle10-four-hit-stars/README.md). Hence if both receivers saw no negative site in Q the same weak pair would have three common neighbors. Whenever a negative neighbor q belongs to Q, it is the receiver's mate among the physical neighbors of x, and the receiver is the unique triangle cap of xq. The other endpoint q contributes a hook to that same cap (reverse the chosen sign of f). In particular hooks occur in pairs on actual core edges, not on unrelated lines.

For simultaneous counts over ordinary lines assume station rank 38, so the [same-shore and tip-pair rules](../2026-12-28-rank38-ordinary-016-cap142/README.md) apply. For **any** edge xt, active or not, its a through lines and c distinct occupied full squares are symmetric in the endpoints; each full square's load is also preserved. For each of these a lines count other full squares out of tip t: there are two when t belongs to its private pair at x, three otherwise. This is the number of full squares of the line on the fixed physical edge, unchanged at t. Hence its private-end flag and the number b of such flags are symmetric too.

Let p(x,t) count ordinary lines through x external at t with height two. Let u(x,t) count far labels of x involving tip t with no ordinary positive at that label (orient through lines positive at x). The twelve labels involving t split into c full labels, b extra positives with t as their selected private tip, p(x,t) extra positives with t as receiver, and u(x,t) uncovered labels. They are distinct slots by the same-shore rule. Thus
~~~
p(x,t)+u(x,t) = 12−c−b = p(t,x)+u(t,x).
~~~
Sums at x of p(x,t), p(t,x), u(x,t) are, respectively, 2m_x, 4z_x, 2U_x as in the [height-flow](../2027-01-01-ordinary-height-flow/README.md) counts. The identity above is pointwise on **active as well as unused edges**.

For any physical triangle xqi, let H(xq;i) count the ordinary lines through xq external of height two at its cap i. This actual edge count uses both directions of the hook and obeys
~~~
H(xq;i) ≤ min(a(x,q),p(x,i),p(q,i)).
sum over q adjacent to x of H(xq;cap(xq)) ≥ m_x.
~~~
Its private subset costs at most b(x,q), its nonprivate subset at most a(x,q)−b(x,q). The first single-line bound below strengthens the global sum of this incidence: the sum of H over all physical edges (one cap per edge) is at least 9D, for D ordinary lines.

## Whole-line finite census

Use the two sets of eight weak pairs, one on each ordinary shore. Each weak pair has exactly one external common neighbor of height two, so eight actual height-two stations pair the two lists bijectively. The verifier rebuilds all 40,320 bijections. It retains just the 1,820 labelled boards whose partial 24-site graph respects common-neighbor capacities on the native board, between a four-hit and a core vertex, and between four-hits. Setting the unassigned four-hit edges to zero for this test relaxes the codegree inequalities; independence is in fact already known. We use all labelled boards, without a symmetry quotient. By the [rank-free conflict-forest theorem](../2026-12-20-rank-free-conflict-forest/README.md), the graph of four-hits whose footprints meet twice is acyclic; peeling leaves is an exact test for this condition. The remaining 1,816 boards include every realizable case. This census is necessary only; no host is asserted to realize a graph.

For each core vertex and receiver label its type O if unhooked, P if hooked to the other private endpoint of Q, or S if hooked to a nonprivate endpoint. The private pair of Q is its unique pair with just one internal common neighbor. Across all 16 sites of a single candidate, the number O can be 0,2,4,6,8,10,12,14, with labelled board counts respectively 50,184,336,344,486,248,136,32. The minimum number of S incidences in those eight classes is 24,16,16,12,12,8,6,8. Always P≤14, and at most four sites on one line have both receivers of type P. In particular P and S count each corresponding cap-edge twice: private status on the supporting edge is symmetric, as above. The identical single-line symmetry uses only the literal C8 full-square incidence, not station rank 38.

Run `python3 -IB verify.py` in this directory. Standard library only, all integer, no external inputs.
