# Any pentagon in the physical 042 transfer graph is an entire Petersen component

Zhang, Yongxian · 2026-12-27

Assume only the parameters of a hypothetical Conway graph. In its [subcubic, girth-at-least-five 042 transfer graph](../2026-12-27-native042-transfer-girth/), **any five-cycle is contained in an isolated Petersen component (10 axes, all triply represented)**. One of the two possible physical corner patterns for a five-cycle is excluded by a count of 63 versus 60. For the other, the 99 host sites split into 30 named triangle sites, 45 four-contact sites, 15 six-contact sites and nine sites blind to the named ones. At least four separate actual native 339s then each have three independent positive sites and exactly three physical prism components. We do **not** exclude that residual Petersen component here. Thus outside Petersen components every transfer component has girth at least six.

## Corners of a putative five-cycle

Use centered physical triangle images T=(3I−A)1_T+1/3 and suppress E in formulas. For two triangles T,U, the SRG equation gives T·U=7[1+3|T∩U|−1_TᵀA1_U]; a shared single vertex gives zero inner product, since its neighbors form a matching. Norm squared is 28. Dot products 7 and −14 between distinct triangle images mean respectively disjoint anticomplete triangles and disjoint triangles joined by a prism matching.

An edge of the transfer graph is a square of **four different physical triangle images**, with opposite edges giving the two representations of each of its two perpendicular 042 directions. This is exactly the [physical two-prism inverse](../2026-12-25-rank38-anticomplete-triangle-axis-graph/). At a triply represented direction the three incident squares use the three pairs of its three representation edges. Thus neighboring squares around a five-cycle share precisely one representation edge at that direction.

Let h_i (indices modulo five) denote its five axes with either orientation. Adjacent directions are perpendicular; directions at cycle distance two have intersection of absolute value 21 because they are neighbors at a triply represented axis. Each h_i has squared norm 42. **Any proper subset of these five directions is linearly independent.** Indeed their Gram matrix divided by 21 has diagonal 2 and signed unit entries exactly on the distance-two cycle. A proper principal submatrix is a disjoint union of path matrices: after sign changes their leading determinants are 1,2,3,... by the two-term recurrence.

Let e_i be the shared representation edge in direction h_i. Inside the square for h_i,h_(i+1), the edges e_i,e_(i+1) have different directions and meet at a unique physical triangle T_i. Hence along e_i the difference T_i−T_(i−1) is either zero or ±h_i. Around the cycle the sum vanishes. By the independence just proved either **none of the five corners move**, or **all five move**. No traversal orientation was assumed.

### All corners equal is impossible

In this case write T for the common corner, U_i for the other endpoint of e_i, and V_i=U_i+U_(i+1)−T for the opposite corner in the ith square. Orient h_i=T−U_i. Then T·h_i=21. Nonconsecutive h_i,h_j have dot product +21, not −21: the latter would make U_i·U_j=−35, impossible. Using the Gram table gives these eleven distinct, disjoint triangle fibers and all their prism links:
* T is anticomplete to every U_i and prism-matched to all five V_i.
* U_i is prism-matched to U_(i−1), U_(i+1), V_(i+1), V_(i−2).
* All remaining fiber pairs are anticomplete; in particular the V_i are pairwise anticomplete.

Each point of T has two mates inside T and five V-neighbors, leaving seven neighbors outside the 33 named vertices. Thus exactly 21 exterior vertices see T. For such a vertex let u_i,v_i be its binary contact counts to the indicated faces. Its T contact is one. The image identities give v_i=u_i+u_(i+1)−1. It can visit at most one V_i: on a prism between T and V_i any exterior site visiting both must meet matched endpoints, and the same T endpoint in the exterior vertex's neighborhood cannot have two partners there. Consequently 0≤Σv_i=2Σu_i−5≤1, so Σu_i=3. Together the 21 exterior vertices account for 63 T-versus-U contacts. For each individual anticomplete pair T,U_i, the nine cross pairs have two common neighbors each. Exactly six of these 18 witnesses are named, the sites in their two common V prism partners. All other witnesses are exterior, giving 5(18−6)=60, a contradiction.

### All corners move: ten physical faces, ten structural axes

The five T_i are distinct: a repetition would give a dependence on a nonempty proper consecutive subset. Consecutive T_i are anticomplete (endpoints of an e); triangles at distance two are opposite corners of a square and form a prism. The remaining physical corner of that square is
```
 V_i=T_(i−1)+T_(i+1)−T_i.
```
Index ten triangle images by the edges e of K5 on the indices modulo 5, assigning T_i to {i,i+1}, V_i to {i+2,i+4}. Two distinct edge-fibers are anticomplete if their index edges meet, prism mates if their index edges are disjoint. This follows immediately by taking dot products with the five T_i, whose Gram divided by 7 has diagonal 4, cyclic neighbor entries 1, remaining entries −2 (determinant 162). Thus all ten physical triangles are distinct and disjoint, and these exact inner products do not leave hidden cross-edges.

There are independent real vectors w_i with T_i=w_i+w_(i+1), since the unsigned edge-to-vertex matrix of an odd cycle is invertible and the T_i are independent. The V_i identity now says every indexed triangle has image w_i+w_j. For each unordered ij there is a different structural line ±(w_i−w_j), represented by the three pairs (T_{ik},T_{jk}) for k outside {i,j}. Three is the global maximum. Its three neighbors are exactly the lines ±(w_k−w_l) with k,l outside {i,j}. Thus all ten lines give one entire Petersen component (Kneser graph KG(5,2)), containing the original five-cycle.

### The actual 69 exterior sites

Each of the 30 named sites has five neighbors within the named set. Off these fibers its contact bits on the V_i equal the sum of the two neighboring T bits minus the center T bit. Of the 32 binary choices for the five T bits, exactly 12 give binary bits on all ten faces: no faces; the four edge-fibers incident to one label i; the six edge-fibers avoiding one label i; or all ten. The all-ten pattern is physically impossible: the choices would have to be matched along all three prism partners of each named neighbor, but the exterior vertex's neighborhood is a matching.

Denote the five four-contact classes by X_i and the five six-contact classes by Y_i, with Z the class of no contacts. Every prism on index edges ab and cd (disjoint) has three rung caps, outside all named fibers since the Petersen graph is triangle-free. Its caps are precisely Y_i for the one omitted index. Indeed only that class visits both faces. Hence |Y_i|=3, shared by the three different prisms partitioning the remaining four index labels into two pairs. For the face ij the 27 exterior contacts split among X_i,X_j and the three Y others. Thus |X_i|+|X_j|=18 for all i≠j, giving |X_i|=9 for all i and |Z|=9.

Write g_i for the actual uncentered native 339 image of each of those three prisms with positive triple Y_i. On the 99 sites its negative positions are the six named faces avoiding i, X_i, and Z; all others are zero. This follows by evaluating the prism image g_i=−1−D1_prism. For any i≠j, choose k outside {i,j} and let ab be the remaining pair. Subtracting the equations for the prisms (jk,ab) and (ik,ab) gives g_i−g_j=w_i−w_j. If both Y_i and Y_j were triangles, each g would be the literal uncentered image of its positive triangle (the completed-grid identity, equivalently all its 36 external private neighbors are negative). Their difference would be a fourth distinct physical representation of the line w_i−w_j; the triangles are disjoint and anticomplete by the same norm calculation. Therefore at most one Y_i is triangular. The [physical prism-image theorem](../2026-12-22-native-C339-prism-fibers.md) excludes two positive edges for any prism and a single positive edge for an image with multiple prisms. Each of the other at least four Y_i is independent and its image has exactly three prisms, the maximum allowed for that type. No claim about adjacency inside Z is used.

Run `python -IB verify.py` for the small Gram and binary-contact tables. No solver is used.
