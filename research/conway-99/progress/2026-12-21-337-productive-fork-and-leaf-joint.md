# At most one productive leaf or productive fork on a 337

Zhang, Yongxian

Let \(b\) be a true unit \(337\) on a hypothetical SRG\((99,14,1,2)\) with no true unit \(026\). All arguments also work with this absence and the corresponding fields in a fixed maximal extension. There is no assumption on negative triangles. Write \(P=\{p,q\}\) for its positives, \(H\) for its two common negative neighbors, and \(L,R\) for their exclusive zero links. The companion \(g=b-D_P\) has positive shore \(K=H\sqcup L\sqcup R\), a path forest. Here \(D=3I-A\), \(D_S=D1_S\), and \(D^2=7D+2J\).

A **productive leaf** is the flag of the [previous leaf theorem](2026-12-21-337-productive-leaf/README.md): a component \(t-x-y\) of \(K\) with \(t\in H,x\in L,y\in R\) up to interchanging \(p,q\), whose cross edge \(xy\) has a far-zero cap \(s\). A **productive fork** is a component \(z-h-u\) of \(K\) with \(z\in L,h\in H,u\in R\), for which the other common neighbor \(s\) of the two nonadjacent leaves \(z,u\) is far zero. The result is that the **sum of the two flag counts on one \(b\) is at most one**.

## The new fork and its inverse

For the fork, \(h,s\) are nonadjacent: they already have the two distinct common neighbors \(z,u\). On \(T=\{h,z,u,s\}\) the induced graph is a four-cycle. Put \(Q=P\cup T\). Its eight edges are the four of \(T\), the two old roots' contacts with \(h\), and \(p z,q u\). All other edges are absent by the old shore labels, the path component, and the far cap. The old label sum on \(Q\) is \(1\). Since \(\|D_Q\|^2=21\cdot6+2\cdot6^2-14\cdot8=86\) and \(b\cdot D_Q=7+2\cdot3\cdot6=43\), the transformed mark
\[
 b'=D_Q-b
\]
has charge 3 and norm \(86+37-86=37\), so is a genuine signed-unit \(337\). Its coordinates on \(p,q,h,z,u\) are zero, and \(s\) is one of its positives. At any exterior point \(w\) the value is \(-b(w)-d_Q(w)\). In particular the other positive of \(b'\) misses \(Q\).

The far-zero cap \(s\) misses every other old \(K\)-site. Indeed any old \(L\) or \(R\) site outside \(T\) already sees one of \(P\), so could not also meet \(s\) without giving a negative double in \(b'\). An old \(H\) site outside \(T\) already sees both of \(P\) and could not meet \(s\) for the same reason. For productive leaves the same locality was proved in the cited leaf theorem; it also follows from this exterior-coordinate argument.

**Exact target flags.** Conversely, start with a true \(337\) \(b'\), two distinct all-zero triangles \(\{h,z,p\},\{h,u,q\}\) sharing \(h\), and a positive \(s\) meeting both triangles away from \(h\), at \(z\) and \(u\), respectively. Mark the two triangles as an unordered pair. Among the five zero sites there are no edges between their two distinct mate pairs in \(N(h)\). By the triangle co-degree rule \(s\) misses the other three points; thus \(Q=\{p,q,h,z,u,s\}\) again has eight edges and label sum 1. Reflection \(D_Q-b'\) gives a true \(337\) \(b\) with \(p,q\) positive, \(h\) a common negative, and \(z,u,s\) zero, with \(s\) far. If a site outside \(\{h,z,u\}\) of the old companion positive set \(K\) touched a leaf, then that site would have value at most \(-2\) in \(b'\): a near zero already touches one old root, while another common negative already touches both. The same root-link rule gives that \(h\) has no third \(K\)-neighbor. Thus the old component really is a productive fork. All ingredients of its inverse are unique, and the other positive of \(b'\) must miss \(Q\) by the forward formula. This is an exact bijection of flags, not a claim about a number of distinct unmarked target fields.

## A two-flag obstruction that covers both templates

For either template let \(T_i\) be its four-site set and \(s_i\) its far-zero cap. Its switched field \(b_i=D_{P\cup T_i}-b\) is true \(337\), \(b\cdot b_i=6\), the old roots become zeros, and \(s_i\) becomes positive. Two distinct chosen flags use disjoint \(K\)-components: the three-path has the common-negative color at its end for a leaf, and in the middle for a fork. Their caps miss the other \(K\)-component by the locality above and cannot coincide. Hence the only possible edge between \(T_1,T_2\) is \(s_1s_2\). Write \(\varepsilon=[s_1\sim s_2]\). Each \(T_i\) has four internal edges, so
\[
 \|D_{T_i}\|^2=60,\qquad D_{T_1}\cdot D_{T_2}=32-7\varepsilon,\qquad
 b_1\cdot b_2=9-7\varepsilon.
\]

Put \(v=b+b_1+b_2+\mathbf1\); its charge is zero and cost \(54-14\varepsilon\). On \(X=\{p,q,s_1,s_2\}\) its values are \(2,2,2-\varepsilon,2-\varepsilon\), since in the other switched field a far-zero cap has value \(-\varepsilon\). The only possible edge on \(X\) is \(s_1s_2\). For either flag there are two additional sites with \(v=0\), each seeing exactly two sites of \(X\):
* In a productive fork, these are its two leaves. Their three labels in \(b,b_i,b_{3-i}\) are \(0,0,-1\), and they see their own old root and their own cap.
* In a productive leaf \(t-x-y\), the two sites are the common-negative endpoint \(t\) and the near-zero endpoint \(y\). Their label triples are respectively \((-1,+1,-1)\) and \((0,0,-1)\). The site \(t\) sees the two old roots, and \(y\) sees its own old root and cap. The switched labels follow either from the leaf theorem or from \(D_{P\cup T_i}-b\) directly.

Now \(w=v-D_X\) has charge \(-4\) and norm
\[
 (54-14\varepsilon)+(116-14\varepsilon)
       -2\cdot7(8-2\varepsilon)=58.
\]
At all four \(X\)-sites it is \(-1\), and on the four extra sites just described it is \(+2\). These eight distinct sites contribute \(16\) to \(\sum_j w_j(w_j-1)\); every other integer entry contributes nonnegatively. But the charge and norm give this sum as \(58-44=14\), contradiction. This proof does not need to rule out adjacency of the two caps in advance.

In particular if \(F_{\rm targ}\) is the total number of the marked pairs of zero triangles in the exact target formulation, \(L\) the total number of productive leaves, and \(B\) the oriented true \(337\) population, then
\[
                        F_{\rm targ}+L\le B .
\]
Using the already proved productive-leaf linkage, \(L\) may equivalently be counted by the internal-common-negative four-paths of the companion graph. This is a population price, not a claim that such a pair or path must occur.

