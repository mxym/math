# All equality configurations for eight-point optimized quartic energy

Let \(X\) be eight distinct unit vectors in any Euclidean space with \(x\cdot y\le1/2\) for \(x\ne y\). Set \(f(t)=t^4-t^2/4\), and minimize \(\sum_{x,y}p_xp_y f(x\cdot y)\) over probability weights \(p\) on \(X\). The maximum of this minimum is \(3/16\). **Equality holds exactly for four antipodal pairs whose distinct lines have inner products in \(\{0,\pm1/2\}\)** (with either choice of orientations). No dimension, span, transitivity or generic-position assumption is imposed.

The [earlier eight-point theorem](https://github.com/mxym/math/blob/652b474f5b2ae5b65bbb2d81d2013867145d9755/research/euclidean-tensor-geometry/KissingSharpEvenEightPointEnergy.md) proves the value and the classification except when the graph of the strict inequalities \(x\cdot y<-1/2\) has a *unique* independent four-set. This supplement rules out exactly that last possibility. The elementary degree-two cap observation below grew out of the non-author review of the earlier manuscript; the stronger planar concentration, root-frame reduction, and final rigidity and exclusion are additional arguments. This is an equality theorem for this specific energy, not an unrestricted kissing-number upper bound.

## Reducing the unique support

Let \(S=(s_1,\ldots,s_4)\) be the putative unique maximum independent set. From the earlier theorem,
\[
 s_i\cdot s_j\in\{0,\pm1/2\}\quad(i\ne j),\qquad
 F(u):=\sum_i f(u\cdot s_i)\ge3/4
\]
for each of the four **negated** outside vectors \(u=-y\). In particular \(u\cdot s_i\ge-1/2\); distinct outside vectors satisfy \(u\cdot v\le1/2\). Write \(D(u)=\{i:u\cdot s_i>1/2\}\). Each \(D\) has at least two members since otherwise the independent set can be enlarged or modified by one swap. The strict graph is triangle-free by the squared norm of the sum of three unit vectors. There must be an edge between two outsiders, since otherwise the four outside vertices form another independent set. Its endpoints, called \(u,v\) after negation, have disjoint \(D\)'s, necessarily complementary pairs \(12,34\).

**Connectivity.** Every \(D\) induces a connected graph of **positive** products \(s_i\cdot s_j=1/2\). The angle between two of its roots is strictly less than \(120^\circ\), so its internal products are 0 or \(+1/2\). If the positive graph were disconnected, partition it into two nonempty mutually orthogonal groups. Each has at most three members. Its frame operator has norm at most 2, by the row sums of its Gram matrix. If \(q\) is the squared length of the projection of \(u\) onto the group span, every squared product is at most \(q\) and their sum is at most \(2q\). Thus the group's contribution is at most \(2q(q-1/4)\). For the two groups \(q_1,q_2>1/4\) and \(q_1+q_2\le1\); summing gives strictly less than \(3/4\), by convexity on that triangle (the bound is reached only at \((1/4,3/4)\) or its swap). All other terms are nonpositive. This contradicts the row inequality.

**Two-neighbor cap and plane.** For \(D(u)=ij\) the paired roots have inner product \(1/2\) by connectivity. The two strong terms must contribute at least \(3/4\). Put \(t=(u\cdot(s_i+s_j)/\sqrt3)^2\). Their arguments equal \((\sqrt{3t}\pm b)/2\), with \(b^2\le1-t\) and \(t>1/3\). The sum of their quartics is increasing in \(b^2\) in this range, so is at most \(-t^2+7t/4\). Hence \(t\ge3/4\); attaining \(t=3/4\) would require the two arguments to be 1 and \(1/2\), which are not both strong. Thus \(u\) lies in the **open** \(30^\circ\) cap about \((s_i+s_j)/\sqrt3\). Two distinct outsiders with the same two-element \(D\) are impossible.

Let \(q\) be its squared projection onto the paired plane. For projection angle \(\phi\) from \(s_i\) towards \(s_j\), write \(c=\cos(2\phi-60^\circ)\). Expanding the two terms gives
\[
 q^2(7/8+c/2-c^2/4)-q(1/4+c/8)
 \le 9q^2/8-3q/8+1/64.
\]
The bound is completion of a square in \(c\). Thus \(q\ge(2+7\sqrt2)/12>99/100\). The projection has strictly positive coefficients on both roots: if \(a=u\cdot s_i,b'=u\cdot s_j\) then \(a-b'/2>0,b'-a/2>0\). If all cross products between the pairs \(12\) and \(34\) were nonnegative, the two projected endpoints would have nonnegative dot product; the other three terms in \(u\cdot v\) sum to more than \(-1/10-1/10-1/100>-1/2\). This contradicts the chosen strict edge.

## The eight marked frames

Double the Gram matrix of \(S\); its diagonal is 2, and entries \(12,34\) are 1. List its four cross entries in row-major order. Up to the swaps within each marked pair and interchange of the pairs, the positive-semidefinite tables having a negative entry are
\[
 (-1,-1,-1,-1),\ (-1,-1,-1,0),\ (-1,-1,0,0),\
 (-1,-1,0,1),\ (-1,0,0,-1),\ (-1,0,0,0),\
 (-1,0,0,1),\ (-1,0,1,1).
\]
The replay checks all \(3^4\) tables by principal minors. For the five without a positive cross entry, connectivity leaves only \(D=12,34\), and each corresponding open cap holds at most one outsider.

For \((-1,-1,0,1)\), \(s_4=s_2-s_1\), and for \((-1,0,1,1)\), \(s_3=s_2-s_1\). These follow by taking the squared norm of the difference. Three lines thus make a regular \(A_2\) in their plane. Their total quartic potential at a unit vector is \(9q^2/8-3q/8\), where \(q\) is the squared projection onto the plane: the sums of the squared and fourth powers of the three planar cosines are \(3/2\) and \(9/8\). Use the endpoint with \(D=12\). The fourth cost is nonpositive, so \(q=1\) and the fourth cost must be zero. But here \(u=\alpha s_1+\beta s_2\) lies in the open \(60^\circ\) arc, with \(0<\alpha,\beta<1\) by the sine interpolation formula. The remaining product is \(-\alpha/2\) or \(\beta/2\), respectively, hence its cost is strictly negative.

## The \(D_4\) frame

Only \((-1,0,0,1)\) remains:
\[
 2G=\begin{pmatrix}2&1&-1&0\\1&2&0&1\\-1&0&2&1\\0&1&1&2\end{pmatrix}.
\]
Its positive graph is the path \(1,2,4,3\). Call the four outsiders \(U,V,W,T\), with \(D(U)=12,D(V)=34\). Each of \(W,T\) must have 2 and 4 as neighbors: its connected \(D\) cannot contain the negative pair \(13\); if it is a pair different from \(24\) it repeats one of the already occupied open caps. No second outside strict edge can meet \(UV\), since triangle-freeness would require repeating the complementary two-neighbor set. Nor can \(WT\) be a strict edge, since its ends share a neighbor. Thus all outside pairs except \(UV\) have inner product in \([-1/2,1/2]\).

**Local rigidity.** First suppose each outside vector \(u\) has distance at most \(1/10\) from some \(s_i\). No two can be that close to the same root, so relabel these negated outside vectors \(u_i=s_i+e_i\). Put \(E=\sum_i\|e_i\|^2\) and \(b_{ij}=e_i\cdot s_j\). Since \(u_i\cdot s_i=1-\|e_i\|^2/2\), convexity of \(f\) on \([199/200,1]\) bounds the sum of the four diagonal terms by \(3-1.73E\) (the exact secant deficit at squared distance \(1/100\) is greater than 1.73). Entries at formerly zero or negative roots have nonpositive cost: they are at least \(-1/2\) by kissing and at most \(1/2\) by closeness. At a positive root,
\[
 f(1/2+b)=b/4+5b^2/4+2b^3+b^4\le b/4+1.46 b^2.
\]
Each root's distinct positive neighbors are mutually orthogonal in this table, so the sum of these directed \(b^2\)'s is at most \(E\). For every undirected positive edge, \(b_{ij}+b_{ji}\le-e_i\cdot e_j\) by \(u_i\cdot u_j\le1/2\). The sum of their absolute error products is at most \(E\) by the path's maximum degree two. Consequently \(\sum_i F(u_i)-3\le(-1.73+1.46+0.25)E\). The four row inequalities force \(E=0\); exact antipodes do not have this unique-support graph.

**Away from the roots.** Otherwise one outsider has all four root products \(\le199/200\). The frame symmetry \((13)(24)\) exchanges \(U,V\), and \(W,T\) are interchangeable, so it suffices to test the designated far point \(U\) or \(W\). In each closed chart take the \(8\times8\) Gram matrix of the **four roots followed by the four negated outsiders**. Impose its fixed root block, the above weak and strong support conditions with all strict endpoints relaxed to equality, the outside pair bounds, and the four necessary inequalities \(F\ge3/4\). The attached integer certificates show that neither chart is feasible.

To be explicit about what is certified, each chart starts with closed bounds in the integer coordinate \(x=4096\,g_{ij}\), enclosing the continuum (not restricting \(x\) to integers), with the far threshold rounded **up**. Spherical triangle inequalities on the signed vectors propagate necessary bounds using integer square roots rounded outwards. Each internal node splits a single interval into closed children meeting at the split. A leaf supplies affine majorants of \(4x^4-4096^2x^2\) on the actual intervals, along with nonnegative integer weights on the resulting necessary row inequalities and on inequalities \(v^T G_{\rm full}v\ge0\) for supplied integer vectors \(v\). Maximizing the combined affine function over its box gives a **strictly negative integer**, although feasibility would require it nonnegative. The replay verifies every quartic majorant by concavity or the Bernstein coefficients on rational intervals, every leaf inequality, and the coverage of both trees. Each chart has 127 nodes, 64 terminal contradictions. No SDP, floating point, eigenvector computation or optimization package is needed to check this data.

This excludes the unique-independent-set case. The earlier exchange argument handles all other cases. Conversely the energy on four signed lines of the indicated kind is \(3/4\) times the sum of the four squared total line masses, giving \(3/16\) under equal line masses.

**Replay:** [standard-library Python verifier](verify_kissing_even_eight_equality.py) and [two frozen certificate trees](kissing_even_eight_equality_witness.json). Put them together and run `python3 verify_kissing_even_eight_equality.py` without `-O` (Python 3.10+). For the original sharp value and exchange theorem use the linked earlier proof and its own verifier.
