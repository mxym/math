# Four negative components and an isolated-edge price for 127/P3

Zhang, Yongxian

In an SRG(99,14,1,2), let \(f\) be a genuine 127 with an induced positive three-path. Its negative graph has **at most three degree-two vertices**. It is therefore a linear forest with at least four nontrivial components, maximum component order at most five, and at least one isolated negative edge. This is rank-free, with no missing-shell hypothesis. We do not assert realizability of a five-vertex path.

The isolated edges give a graph-wide inventory inequality. Let \(Z_1\) be the number of genuine single-negative-hat 226s on nonadjacent positive pairs, equivalently these path-carrying true127s. Let \(U_{343}\) count genuine 343s and let \(R_j\) count physical raw charge-four norm-50 fields with independent positive set, no nonunit entries except exactly \(j\) negative doubles, and \(3-j\) positive singles. Then
\[
 Z_1\ \le\ \sum_{f\text{ true127 with positive }P_3}(7-2n_2(f))
 \ \le\ 2U_{343}+3R_0+2R_1+2R_2 .
\]
The \(R_j\) are not unqualified raw 450 masses and must not be replaced by fixed-extension counts without the proper eligibility accounting. No upper bound small enough to contradict a full marking branch is asserted here.

## Excluding four negative degree-two sites

Use the [negative forest theorem](../2026-12-21-127-positive-p3-negative-linear-forest.md), the [previous degree-two cap](../2026-12-21-127-positive-p3-degree-two-cap/README.md), and the same two A zero wings, B_z zero wing, and five dark positives L. The sixteen possible nonisolated negative sites have \(d_{N^-(f)}=d_L-1\), the total negative edge count is seven, and exactly one negative edge lies within B_z. If there are four degree-two negatives, the sixteen \(d_L\)'s are four 3's, six 2's and six 1's. Each A wing has five positive degrees summing to ten. The possible numbers of 3's across A wings are \((0,2),(1,1),(1,2),(2,2)\) up to swap: no wing can have more than two 3's, and two wings with at most one 3 in total would require more than six 2's.

The first two alternatives consume all six 2's in the A wings and leave precisely two 3's in B_z. These would have to be the two endpoints of the unique B_z negative edge; since they would share an L as well as their old corner z, the edge is impossible. For \((1,2)\) the one-3 A wing's dark-pair graph has degrees \((3,2,2,2,1)\), so it is either a square with a leaf or a triangle with a two-edge tail (connected unicyclic, by the same five-seat count as before). The two-3 A wing is a triangle with leaves attached to distinct corners. B_z then has spectrum \((3,2,2,1,1,1)\). For \((2,2)\) both A wings are the latter triangle type and B_z has \((2,2,2,2,1,1)\).

The two-3 A wing has **no** physical negative edge inside it: any two of its three nonisolated vertices share their A root and an L. Hence there is no physical negative edge inside the other A wing either. Indeed each A wing's internal f-negative edges are exactly the zero-zero link pairs under its associated positive corner of \(u\). The two counts are equal by the usual symmetric 226 negative matching count; equivalently this is the same \(m\) in each wing at one negative hat. The zero hat is paired to its negative cap, so these zero-zero edges are all within the A wing. With each A wing's negative degree sum five, and B_z degree sum four of which two spent on its unique own edge, there are four A-cross edges and one A-to-B_z edge from each A wing.

The accompanying standard-library certificate reproduces the following finite necessary projection:
1. Fix the five dark labels in the first A shape. The three rows are triangle-tail with a triangle-with-two-leaves partner, square-leaf with the same partner, and two copies of that triangle shape. Enumerate all dark relabelings of the second wing; enumerate B_z by its larger incidence masks (triples and pairs), with singleton masks determined by each dark label appearing twice. Two B_z seats have at most one common L, after their shared corner. Require each L pair to share at most two seats across the three wings. The three rows give 280, 275 and 177 representations.
2. Enumerate the four A-cross edges with adjacent mask overlap at most one and the required nonnegative remaining degree vector. Try the physical B_z edge with disjoint L masks, and the one residual A-to-B_z edge from each wing. This yields 1,882 degree-compatible seven-edge projections.
3. Recheck each pair of known negative sites \(x,y\): their common L labels, shared old root if in the same wing, and common negative neighbors in the proposed seven-edge graph give a lower bound on their codegree. It must not exceed \(2-[xy\text{ is an edge}]\). For each \(x,l\) with \(l\in L\), the number of proposed negative neighbors of \(x\) whose L mask includes \(l\) must likewise not exceed \(2-[l\in N(x)]\). These are necessary lower-bound checks; no unknown outside codegrees are imposed. Every candidate fails.

Run `python3 verify.py`; expected output `three mask rows, edge probes, residual: 280 275 177 1882 0`. All computations are exact integers. This rules out **all** four-degree-two configurations, not only a negative path on six vertices.

## Isolated-edge inventory transfer

In a seven-edge linear forest with \(n_2\) degree-two sites there are \(7-n_2\) nontrivial components. If \(I\) are isolated edges, then \(7\ge I+2(7-n_2-I)\), so \(I\ge7-2n_2\ge1\). For each isolated negative edge \(xy\) of \(f\), let \(t\) be its unique physical triangle cap. It is not negative (there is no negative triangle).

**Positive cap.** Use \(g=f+d_x+d_y\), charge three and norm \(27+36-20=43\). The edge \(xy\) becomes positive and its cap, formerly positive, becomes negative. There are no other doubles: the old negative edge is a component, and only its cap can meet both edge marks. Every old positive adjacent to either new positive loses positivity, so the new edge is a whole positive component. A true343 has five positive vertices, hence at most two such isolated positive edges. Marking the edge recovers \(f=g-d_x-d_y\), bounding these inverse flags by \(2U_{343}\).

**Zero cap.** Use \(g=f+D_{\{x,y,t\}}\), charge four and norm \(27+39+2(-5-5+2)=50\). The edge sites become zero and cap t becomes positive. Every external vertex meets the triangle at most once. The only negative doubles in \(g\) come from old negative neighbors of t other than x,y, because x and y formed an isolated negative edge. In particular all j doubles are adjacent to the marked positive t.

The new positive shore is independent. An old same-wing negative edge could not be in the zero-cap case since its physical cap would be that wing's old positive corner; in particular this applies to the B_z internal edge with cap z. Thus x and y are in distinct private wings among \(A_p,A_q,B_z\), and their mark-neighbors among the old positive path meet at least one endpoint of each positive path edge. No old path edge survives; L was isolated on the old positive shore and disjoint from the corners. Finally every old positive adjacent to t loses positivity, so t has no new positive neighbor. The three old isolated negative sites never enter an isolated negative edge.

The norm-and-charge budget gives \(j+|N^+(g)|=3\), and positive t ensures \(j\le2\). For an inverse choose t among the \(3-j\) binary positive labels. As its neighbors contain no positive and contain all j doubles, the charge-four row at t says that exactly \(2+j\) of its neighbors are zero. The original \(xy\) was a zero-zero edge in the matching on \(N(t)\). There are at most \(\lfloor(2+j)/2\rfloor\) such choices, each reconstructing \(f=g-D_{\{x,y,t\}}\). The inverse bound per field is \((3-j)\lfloor(2+j)/2\rfloor=3,2,2\) for \(j=0,1,2\). Summing both cap cases gives the asserted inventory inequality.


An independent replay reproduced the exact result `280 275 177 1882 0` from the attached source.
