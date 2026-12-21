# The positive single-site graph of a raw 137 field, and the exact positive-claw bridge to 339

Zhang, Yongxian

For every proposed strongly regular graph \((99,14,1,2)\), at every rank and with no missing-shell or negative-triangle hypothesis, let \(h\) be an integral field of charge \(1\) and squared cost \(37\). Its positive single-site graph is induced by the sites where \(h=1\). **Every component is one of** \(K_1,K_2,P_3,P_4,K_{1,3},K_3\). If it has a triangle, all other vertices are isolated. At most one claw occurs; a claw excludes a \(P_4\). At most two \(P_4\)'s occur; two require exactly two negative doubles, no other nonunit coordinates and three other positive sites. The proof below also yields an exact unoriented-leaf, positive-charge correspondence with a distinguished class of genuine 339s; it does not assert that this class has nonzero population.

Here charge \(a\) means \(\sum h=-11a\) and \(Ah=-4h-2a\mathbf1\). Write \(d_i=3e_i-Ae_i\), \(D_K=\sum_{i\in K}d_i\). For \(r=|K|\),
\[
 \|D_K\|^2=21r+2r^2-14e(K),\qquad h\cdot D_K=7\sum_{i\in K}h_i+2ar.
\]
For any integral field of charge \(a\), squared cost is at least \(11|a|\). In a positive-charge field \(g\) the excess \(\sum g_i(g_i+1)=\|g\|^2-11a\) counts defects from the two values \(0,-1\).

## Four single positives and the triangle

For four positive singles \(K\), set \(g=D_K-h\). It has charge 3 and cost \(81-14e(K)\). Thus \(e(K)\le3\); in particular no induced four-cycle is possible. If \(K\) is a tree then \(g\) has cost 39, with defect allowance six and \(g_i=2-d_K(i)\) on the four sites.

* For a claw, the three leaves are positive in \(g\), exhausting the allowance, and the center is negative. All other sites of \(g\) are zero or negative singles. Thus \(K\) is an entire component of \(h=1\): \(h(u)>0\) for \(u\notin K\) can only mean \(h(u)=1,\ g(u)=-1,\ d_K(u)=0\). Moreover all such outside \(h\)-positives are \(g\)-negative sites seeing no \(g\)-positive, so each has only two \(g\)-negative neighbors by its sign equation. The remaining positive graph of \(h\) thus has maximum degree two.
* For \(P_4\), the two endpoints are \(g\)-positive, the interior vertices \(g\)-zero. Any negative double of this raw 339 must be adjacent to both endpoints: shifting that site by its \(d_i\) gives charge 4 cost 46, with its new positive single spending the entire two-unit defect. No negative triple is possible by the six-unit allowance with two fixed positives. An \(h\)-positive outside \(K\) which meets \(K\) would make \(g(u)\le-2\). Equality forces adjacency to both endpoints, i.e. \(d_K(u)\ge2\), contradicting equality. No positive double or larger can occur anywhere in \(h\), either: equality at a missed \(+2\) similarly forces touching both endpoints. This proves that a positive \(P_4\) is a whole component.
* For a positive triangle \(T\), \(D_T-h\) has charge 2 cost 22, so is a negative indicator \(-1_C\) of 22 points; its field equation makes \(C\) independent. Thus \(h=D_T+1_C\). The triangle is disjoint from \(C\), and an outside vertex sees at most one triangle vertex. Every other positive is in \(C\), misses \(T\), and is isolated in the positive graph; this field is unit. Conversely each such disjoint \((T,C)\) yields \(h\), and the unique positive triangle recovers \(T\) and then \(C\). In the native class there are exactly \(77H\) such fields for \(H\) native Hoffman cocliques: of 231 triangles, \(22\cdot7\) meet a given coclique. This identifies the full triangle fiber of the already known forward construction; it is not an additional disjoint stock beyond those sources.

It follows that in the triangle-free positive graph any vertex of degree at least three belongs to a whole claw (as its neighborhood is then independent); all other components are paths or cycles. An induced \(P_4\) is already an entire component, so no longer paths or cycles of length at least five remain.

## Two distinct four-vertex tree components

A field with one positive four-tree has no positive double, as above. Nor does it have a negative triple: at a site \(v\) valued \(-3\), \(h+d_v\) has charge 2 and cost 22, so \(h=-1_C-d_v\); all its positive singles are in the matching \(N(v)\). A still lower coordinate would give cost below 22. Two negative doubles must be nonadjacent (shifting both adjacent sites would give charge 3 cost 25), and three pairwise nonadjacent negative doubles are impossible (shifting them gives charge 4 cost 46 with three positive singles). Write \(k\le2\) for the number of negative doubles. There are exactly \(13-k\) positive singles by the defect identity.

If \(K,L\) are distinct four-tree components put \(S=K\cup L\). This is eight sites with six edges, so \(\|D_S\|^2=212,\ h\cdot D_S=72\). Consequently \(D_S-2h\) has charge 6 cost 72, and its constant fold
\[
 t=2h-D_S-\mathbf1
\]
has charge 3 cost 39. All \(5-k\ge3\) old positive sites outside \(S\) are positive in \(t\). At a site of \(S\) we have \(t_i=d_S(i)-2\); a claw center would make one excess positive. Necessarily both trees are \(P_4\), \(k=2\), and \(t\) is a true 339 with exactly the other three old positives as its positives. In particular a third four-tree is impossible; every old zero has at most one neighbor in \(S\), every negative single has two or three, and each negative double has four or five. Indeed none of these sites may be positive in \(t\). The two endpoint transfers \(g_K,g_L\) (each a raw 339) satisfy \(t+g_K+g_L=-\mathbf1\); neither the existence of such a double \(P_4\) nor its total exclusion is claimed.

## The unique positive-claw transfer

For any genuine \(g\) of charge 3 and cost 39 with independent positive triple \(W\) and a negative point \(n\) adjacent to all three, \(K=W\cup\{n\}\) is an induced claw. Such an \(n\) is unique because two different vertices share at most two neighbors. The field \(h=D_K-g\) has charge 1 cost 37 and is \(+1\) exactly as required at all four claw vertices. Conversely any positive-single claw in a raw 137 gives this \(g,n\) by the four-tree argument. No extra factor for ordering the leaves, and no multiplicity at \(h\) by the uniqueness of its claw. Station sums and the constant folds stay native when starting native; the claw bijection itself is graph-wide and rank-free.

There is a useful precise positive-pair cost. Every outside point sees at most two claw vertices: three leaves would give it and the center three common neighbors, and the center plus two leaves would give an adjacent pair two common neighbors. At an outside point \(u\), \(h(u)=-d_K(u)-g(u)\); the only \(g\)-positives are the leaves. Hence the \(k\le2\) negative doubles of \(h\) are exactly those \(g\)-zero sites which see two leaves, together with those \(g\)-zero sites which are triangle caps of the three spokes. The two types are disjoint; all three spoke caps are different. Every pair of leaves already has the negative common neighbor \(n\), so if \(z\) spoke caps are zero, at least \(1+z\) of its three positive pairs have two negative common neighbors. Each such pair gives the separate actual two-negative-double raw137 by subtracting its station pair; uniqueness there comes from its two doubles, not from the positive-claw theorem here. The two 137 constructions are not asserted to be disjoint. 

## At most seven positive-single edges, apart from one Fano transition

Write \(e\) for the number of edges induced by positive singles. In any unit 137, \(e\le7\). For an arbitrary raw 137, \(e\le8\), and equality requires two negative doubles, the three positive components \(P_4,P_4,P_3\), and an actual neutral norm-14 field in the same native lattice if \(h\) was native. In particular \(e\le7\) on every raw native 137 if the native 014 shell is empty.

A triangle contributes three edges and no others. If an entry is a positive nonunit (at least two), at most ten positive singles remain, since its defect costs at least six. The tree and triangle arguments exclude positive four-trees and triangles in that case; all components have at most three vertices and their total edge count is at most six. If a negative triple occurs, the positive graph is a matching as above. If no such value occurs, there are \(k\in\{0,1,2\}\) negative doubles and the \(p=13-k\) positive singles comprise the entire positive shore \(P\). Assume the positive graph is a forest. Set \(v=D_P-2h+\mathbf1\). Directly from the station-sum formulas it has charge \(p-11\) and norm
\[
 \|v\|^2=291-37p+2p^2-14e.
\]
On each positive vertex \(v_i=2-d_P(i)\). Each of the \(p-e\) tree components costs at least four in the nonnegative defect \(\sum v_i(v_i+1)\): a singleton gives \(+2\), costing six, and every larger tree has two leaves \(+1\).

* If \(k=0\) and \(e=8\), this is charge 2 cost 36, with defect 14; five components would use at least 20. If \(e=9\) the cost is 22 with no defect; higher \(e\) falls below the mass.
* If \(k=1\) and \(e=8\), charge 1 cost 23 has defect 12, but four components use at least 16. For \(e\ge9\) the cost is below the mass.
* If \(k=2,e=8\), charge zero cost 14 is a nonzero neutral field. Its coordinates are unit: one coordinate at least two in absolute value would shift to charge one cost at most nine. The positive graph of \(h\) must consist of three components of total size eleven, hence sizes \(4,4,3\); the four-trees are both \(P_4\)'s, and the third is \(P_3\). If \(e=9\) the cost is zero despite the positive leaves; larger \(e\) is impossible.

The \(e=8\) case above is a necessary shape and marking transition, not an assertion that it can occur. For instance on the rank-38 six-type face the \(e\le7\) conclusion for all native 137s yields the row \(693\,\mathrm{atom}_{786}\le7\,C137\), where the native positive-single edge atom counts the two endpoints without ordering when summed over the 693 edges. No claim here that this row alone strengthens a numerical optimum.