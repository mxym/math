# Independent 026 radius-eight triangles: 36 cube frames and a real 028 budget for the saturated layer

Zhang, Yongxian

Take physical signed-unit 026 fields up to sign in a hypothetical SRG(99,14,1,2); every field **participating in the triangle** has two independent 13-site shores. Join two at projective half-distance \(26-|u\cdot v|=8\). No rank condition or absence of another type is used. The graph need not have independent shores on other 026 fields.

## The frame and its four possible occupancy levels

Orient lifts of the three fields so the first has dot 18 with the others. If \(f=u_1-u_2,\ g=u_1-u_3\), then \(u_2\cdot u_3=10+f\cdot g\) is positive since distinct nonopposite true 016s have absolute product at most eight; opposite differences are in any case impossible since \(u_1\cdot f=u_1\cdot g=8\). Thus all three products are 18 and \(f\cdot g=8\). By the [three matched cubes theorem](../2026-12-20-dot-eight-cube/README.md) there are disjoint signed cubes \(C_i\) with signed indicators \(w_i\) such that \(u_i=t+w_i\). Each cube is \(K_{4,4}\) minus a perfect matching. The links between any two cubes are exactly one perfect matching on each intrinsic sign (the signs of \(w_i\)), and there are no other links between them.

At a cube site of intrinsic sign \(\sigma\), either \(t=0\) (only its own source is occupied, at \(\sigma\): a *minority* site) or \(t=-\sigma\) (only the other two sources are occupied, at \(-\sigma\): a *majority* site). The number \(q\) of majority sites per cube is the same on all three cubes by equality of source norms. The common signed exterior \(X\) then has \(18-q\) sites. No cross edge can connect two majority sites: in the third source they would be occupied with the same sign. The cross graph is 2-regular on 24 sites, so its independent majority subset has at most twelve members, or \(q\le4\). The \(q=0\) form was [excluded for three independent sources](https://github.com/mxym/math/commit/f279f7337de13fae62e903b2aabfbaae583faaf8). We bound \(T_4\), the number of distinct **unordered, projective triangles** with \(q=4\); no assertion of nonexistence for \(q=1,2,3\) is made.

## All thirty-six frames and forty-eight saturated colorings

Within each cube index its four sites on either shore by \(0,1,2,3\) so the omitted perfect matching is equal-index. Between cubes \(i\) and \(j\) write \(P_{ij}\), \(N_{ij}\) for the permutations giving the positive and negative cross matchings. The relative permutation \(P_{ij}^{-1}N_{ij}\) must be a four-cycle. Indeed \(w_i-w_j\) is a genuine 016 whose [defective same-shore pairs form a single eight-cycle](../2026-12-21-norm16-cap-2310-and-rank38-support.md). Within an original cube two sites of one sign already have two common neighbors. Across the split, the pair consisting of \(a\) in \(C_i^+\) and \(b\) in \(C_j^-\) has
\[
             2-[P_{ij}(a)=b]-[N_{ij}(a)=b]
\]
common neighbors in the opposite 016 shore. The defect multigraph is thus the union of the two permutations; it is one eight-cycle precisely under the four-cycle condition.

Independent coordinate permutations fixing the omitted matchings normalize \(P_{12}=P_{13}=1\). There are \(24\cdot6^3=5184\) named tuples: \(P_{23}\) arbitrary and three relative four-cycles. The checker partitions this entire set by reordering the cubes, globally reversing signs, renormalizing the first two positive matchings, and simultaneously permuting the four coordinates. This gives 36 classes. At \(q=4\), a maximum independent set in a union of cycles must alternate on every component, hence all components must be even. The checker enumerates both color choices on every even component and checks the count per cube. Six frame classes allow these colors, eight choices each, and every such choice puts two majority sites of each intrinsic sign on every cube. If \(e_i\) is the number of physical edges among its four majority sites, the exhaustive necessary spectrum, sorted within a word, is
\[
 (2,3,3):8,\quad (2,3,4):8,\quad (3,3,3):24,\quad (3,3,4):8 .
\]
In particular **at least two** cubes per saturated triangle have \(e_i=2\) or 3; it would be false to infer that at least two always have \(e_i=3\). These are necessary colors, not graphs.

## Each payable cube emits genuine unit 028

For source \(i\), set \(z=u_j+u_k-u_i\). Its square is 42. Its four doubles are precisely the majority sites of \(C_i\), value \(-2\sigma\); on the minority sites of \(C_i\) it is \(-\sigma\). On either other cube \(z\) has value \(\sigma\) at minority sites and zero at majority sites. On \(X\) it has the common sign. For \(e_i=2,3\), choose a nonadjacent opposite double pair \(a,b\) with \(z(a)=+2,z(b)=-2\). There are \(4-e_i\) such choices. In cube coordinates they have equal indices. Write \(c,d\) for the remaining positive and negative double respectively.

With \(d_x=(3I-\mathcal A)e_x\), put \(W=z-d_a+d_b\). The two marks have neutral difference of square 42 at this nonedge and \(z\cdot(d_a-d_b)=28\), so \(W\) is neutral of square 28. At \(a,b,c,d\) its respective values are \(-1,+1,+1,-1\). It is **signed-unit everywhere**:

* Every remaining nonterminal site of \(C_i\) is adjacent to the oppositely signed terminal and not the other; its old value moves toward zero. A site of the other two cubes touching \(a\) or \(b\) is the same-intrinsic-sign matching partner, necessarily a minority vertex. Its old value also moves toward zero.
* In \(X\), neighbors of \(a\) must have sign \(-1\), neighbors of \(b\) sign \(+1\), since both other sources contain the corresponding majority sites and have independent shores. The translation moves their entries toward zero. At the other exterior sites the initial entry is zero and the change is \(0,\pm1\).

On the negative shore of \(W\) the edge \(ad\) is an isolated component, and on the positive shore \(bc\) is an isolated component. For the terminal \(a\), its incident sites in its own cube contribute only \(d\) of its new negative sign. In the other cubes the two matching partners are cleared; its old negative neighbors in \(X\) are cleared and an originally unoccupied exterior neighbor cannot become negative. The same argument applies to \(b\). For the nonterminal positive \(c\), only \(b\) among its neighbors in its own cube is now positive. Its new neighbors of the same sign cannot come from the other cubes (its two partners retain the opposite sign), nor \(X\) (its old neighbors there were negative, and can increase by at most one). A positive at an originally unoccupied exterior neighbor would require an exterior common neighbor of \(a,c\); these two same-intrinsic-sign sites have already used both common neighbors inside their cube. Thus \(c\) has only \(b\), and \(d\) similarly has only \(a\).

Between the two isolated edges the only possible cross edge is \(cd\); \(ab\) is missing and the pairs \(ac,bd\) have the same intrinsic sign. It is present exactly when \(e_i=3\).

## Inverse counting on one physical 028

Choose one orientation of each unoriented genuine unit \(W\), reversing the entire original diagram if necessary. Let \(I_s(W)\) count pairs consisting of one isolated edge in each shore, with exactly \(s\) inter-edge links. Only \(s=0,1\) are used, and each edge pair is counted just once.

A signed cube that occurs in a real three-016 frame determines the entire physical frame. To see this, fix one existing extension \(C,D,E\). For any other extension sharing \(C\), normalize its field \(g=C-D'\) to have the same signs on \(C\) (using signed indicators). Every shared private site of \(D,D'\) has its sign forced by its adjacency to \(C\). Hence either \(g=C-D\) or the maximum product eight forces \(D,D'\) disjoint and \(g\cdot(C-D)=8\). The [016 partner theorem](../2026-12-24-rank38-016-joint-axis-and-frame.md) gives exactly the two possibilities \(C-E,E-D\) for such a signed partner; the latter vanishes on \(C\). Applying this to each private cube proves uniqueness.

For \(s=1\) the cross edge identifies \(c,d\), so the two leaves determine \(a,b\), recovering \(z=W+d_a-d_b\). For either \(e_i=2,3\), **the four doubles of \(z\) with their bipartition determine the cube**. Its positive double pair has its two common neighbors in the cube. Together with the negative double pair these give respectively four (at \(e_i=2\)) or three (at \(e_i=3\)) distinct negative sites. Any known three same-shore sites in a cube determine all four opposite sites by their three pairwise common-neighbor sets; once those four are found the same argument recovers the whole first shore. These intersections are actual exclusive common-neighbor slots, not assumed cube completions. The intrinsic signs on this cube are the negatives of the double signs. The frame is now unique, and \(u_i=z+2w_i-w_j-w_k\) recovers the whole triangle, with the other two sources interchangeable.

For \(s=0\), each of the two isolated edges still connects one original positive double to one negative double. There are only two possible bipartitions of the four vertices **up to simultaneous reversal**, choosing which pair of vertices on different edges were alike. For each bipartition the preceding common-neighbor argument fixes the unoriented cube and the entire unoriented three-cube frame. In either other cube, look at the four respective matching partners of the four original doubles. They are four distinct minority sites, hence all four are nonzero in \(z\). Only the partners of the two translated terminals can change, and exactly their two \(W\)-values are zero. Thus the frame and \(W\) determine the *unordered* pair of terminals, regardless of the putative overall sign of the bipartition. Their actual \(W\)-signs specify the negative-shore terminal \(a\) and positive-shore terminal \(b\). Therefore even for \(s=0\) the inverse multiplicity is at most two, one receipt per possible bipartition. Each \(e_i=2\) input emits two receipts, distinguished even as input incidences by their two terminal choices. Counting them against this multiplicity bounds the number of \(e_i=2\) inputs by \(\sum I_0(W)\). At \(e_i=3\) the single receipt is injective into \(\sum I_1(W)\). The cube reconstruction identifies the source index as well as the triangle, so this is one account across all frames and roots.

## Physical budget and a previously spent inventory

If \(l_+(W),l_-(W)\) count isolated edge-components on each shore, then
\[
 2T_4\ \le\sum_{[W]}(I_0(W)+I_1(W))
 \ \le\sum_{[W]}l_+(W)l_-(W)
 \ \le\sum_{[W]}e(W)^2 .
\]
Here \(e(W)\) is the number of induced edges per shore, the two counts agreeing by the eigen-equation; every sum counts actual **unoriented signed-unit 028s once**. In particular no such 028 excludes this entire \(q=4\) layer. For completeness \(e(W)\le5\): the 71 exterior heights on either shore total \(140-4e\) and consume at least \(69-4e\) pair slots. Opposite vertices have opposite-shore degree \(4+a\) for own-shore degree \(a\), consuming at least \(84+8e\) slots. The 14 same-shore sites have total \(182-e\) common-neighbor capacity. Thus \(5e\le29\).

The [all-flat J7 triple](https://github.com/mxym/math/commit/2aca7311af7896ab9b6eb519dab436d8e128d117) has an unoriented unit 028 invoice with a whole isolated \(P_3\) in each shore and multiplicity at most one per \(W\). Its two edges cannot be isolated \(K_2\) components. For every such *distinct already-spent axis* \(W\), \(l_+l_-\le(e-2)^2\), so the same account gives
\[
 2T_4+\sum_{\text{all-flat J7 triples}}(4e(W)-4)
 \ \le\sum_{[W]}e(W)^2.
\]
This is an upper budget on one triangle layer and a shared physical inventory, not a contradiction for rank 38 or all 026 switches.

Run `python3 -I verify.py` to reproduce the exact frame and coloring census.
