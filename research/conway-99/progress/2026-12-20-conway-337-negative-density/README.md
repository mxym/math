# Seven negative sites of a 337 field span at most eight edges

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2). A signed-unit 337 field b has exactly two positive sites p,q, exactly 35 negative sites, and satisfies A b = −4b−6·1. **Every seven negative sites of every 337 field span at most eight edges.** No condition on triangles in the negative shore, absence of any field, automorphisms, or the rank modulo seven is needed. This restriction on the negative shore does not assert that such a field or graph is impossible.

## The field change and its two local rules

Write D=3I−A. The SRG identity is A²=12I−A+2J, so D²=7D+2J. For r negative sites T spanning e edges, put v=b+D1_T+1. Its charge is r−6 (meaning Av=−4v−2(r−6)1) and
```
||v||²=70−3r+2r²−14e,      v_i=3−deg_T(i) on T.
```
Indeed b·D1_T=−r, ||D1_T||²=21r+2r²−14e and the sum of b+D1_T is −33−11r. At r=7 the cost is 147−14e, so at e≥10 it is at most 7, below the absolute signed sum 11. At e=9 this is a charge-one cost-21 field. By the [cost-21 classification](../../unpublished-neighbor-sieve/shared-norm-18/cost21-hoffman-edge.md) it is signed unit. Its five positives induce precisely one edge; its 16 negatives are independent. Every negative has exactly two positive neighbors.

A zero of v has j positive neighbors and j+2 negative neighbors. Its number of two-step walks to the five positives is 10−j, by A². Its negative neighbors already account for 2(j+2), so j≤2. At j=2 every other neighbor of the zero has **no** positive neighbor. In particular its two positive neighbors cannot be endpoints of the unique positive edge. These statements apply to the whole graph, including when only some sites are being inspected.

For the *original* 337, each negative i has 2+|N(i)∩{p,q}| negative neighbors. The positives are nonadjacent ([unit transfers](../2026-12-20-unit-26-37-transport.md)). For any all-negative triangle S, the field b' = −b−D1_S−1 is another signed-unit 337: the [triangle reflection](../2026-12-20-337-negative-triangles.md) shows in particular that each exterior negative touching S becomes a positive. Thus two such exterior negative sites cannot be adjacent.

## The only nine-edge shape before the last reflection

Suppose seven negative sites T induce H with nine edges. Use P,Z,N for the sites of T whose **new** v-values are positive, zero, negative. They have respective H-degrees 2,3,4. If k=|N|, then |P|=k+3 and |Z|=4−2k, since the sum of degrees is 18.

* If k=2, then Z is empty. The two N are independent and therefore see four members of P apiece, impossible for v.
* If k=1, there are four P and two Z. The only N needs four neighbors and sees at most two P, so sees both Z and exactly two P. Summing the eight degrees at P shows that there must be a P-edge and exactly four P–Z edges: at most two incidences come from P–P, two from N and four from Z. Each Z already sees two P. Neither Z can see an endpoint of the P-edge, by the zero rule above. The two Z therefore both see the other two P and the N, giving three common neighbors.
* Now k=0, with three P and four Z. If P has no internal edge, the P-degrees into Z sum to six. Some Z sees two P and has one Z-neighbor; that neighbor must see no P. Hence the P-degrees of the four Z are 2,2,2,0. The zero-degree Z is adjacent to all three other Z. Those three sites each take a two-subset of three P. Each pair of them shares at least one P and the zero-degree Z. Each has H-degree three in the original negative shore, so must see at least one original positive. Since their pairs already have two common neighbors, their three nonempty sets of original positive neighbors must be pairwise disjoint. There are only two such positives p,q.
* Finally suppose the three P have one internal edge. The only isolated member of P is x. No Z can see two members of P, since it would have to avoid both endpoints of that edge. There are four P–Z edges, so each Z sees exactly one P. The four Z therefore form a four-cycle. The two neighbors of x on that cycle are adjacent: opposite vertices already have the other two cycle sites as common neighbors. The other two adjacent cycle sites see the two distinct P-edge endpoints. Up to naming, this leaves H with edge set 01,02,13,23,25,36,45,46,56, unique at this step.

In this last shape the original negative triangle consists of x and its two consecutive cycle neighbors (labels 4,5,6). The remaining two cycle sites (2,3) are adjacent original negatives, and each sees that triangle. Its reflection would make them adjacent positives, impossible. This eliminates the last shape.

## Consequences and scope

If six negative sites span seven edges, each exterior negative has at most one contact with them. If they span more than seven, the field change at r=6 has neutral squared norm at most 12; a nonzero neutral field of this norm is impossible by the standard short-shell bound (an 8-edge set gives cost 12; no integer e makes the cost zero). Thus every six-site tight set has an exterior negative boundary with no twice-used site. As always, this does not force any tight set to occur.

Two nearby bounds follow without enumerating shapes. At r=9, e≥13 gives charge three cost at most 23, below the absolute sum 33. At e=12 the transformed field would be another signed-unit 337, but the sum on T is 27−24=3, exceeding its entire positive mass of two. Hence **nine negative sites span at most eleven edges**. At r=10 and e≥14, the charge is four and cost at most 44; equality requires entries only 0 or −1 since their sum is −44. At e=14 the sum on T would instead be 30−28=2 (at e>14 the absolute-sum bound already fails). Thus **ten negative sites span at most thirteen edges**.

The seven-site proof is entirely by hand. The optional standard-library script enumerates all binomial(21,9)=293930 labelled nine-edge graphs on seven sites; it is a check of the shape split, not an assumption about an induced seven-site shape being present.
