# Literal native 042 lines: physical collisions and the exact 337 exchange marks

Zhang, Yongxian

Let \(G\) be an \(\operatorname{SRG}(99,14,1,2)\), and put \(D_U=(3I-A)1_U\). A **literal line** is the unoriented pair \(\{\pm f\}\), where \(f=D_T-D_S\) and \(T,S\) are graph triangles with no edges between them. A representation of a fixed orientation \(f\) is the ordered pair \((T,S)\); orienting the line the other way reverses every representation and preserves their number \(m_f\). Each \(f\) is an integral signed-unit neutral native vector of squared norm 42: each exterior site sees at most one vertex of each triangle, and the centered triangle stations have squared norms 28 and scalar product 7. Native here is the zero residue, as in [the native \(042\) triangle inventory](2026-12-21-native042-angles-and-337-no-triangle.md). The [eight-fiber cube exclusion](../rook-array-exclusion/cube-eight-fibers.md) shows \(m_f\le3\).

## The common zero layer

In a representation \((T_i,S_i)\), \(T_i\) is an entire induced positive component of \(f\), and \(S_i\) an entire induced negative component. Indeed a further \(f=+1\) vertex has one neighbor in \(S_i\) and none in \(T_i\), and the negative claim is symmetric. Also every negative vertex outside \(S_i\) sees exactly one vertex of \(T_i\). A triangle station vector identifies its triangle, since its value is \(+1\) precisely on that triangle. Thus different representations use distinct components on each side. Off the diagonal, \(T_i,S_j\) consequently form an induced triangular prism: the edges are a perfect matching, since every vertex of \(S_j\) sees exactly one in \(T_i\) and conversely.

If \(f(z)=0\), then \(d_{T_i}(z)=d_{S_i}(z)\) **for each index** \(i\), directly from the station difference. If it sees \(k\) of the pairs of triangles, then in its link it sees their \(2k\) corresponding root vertices. Any off-diagonal contacted roots of opposite signs must be joined by a matching edge of their prism: unmatched opposite roots already have their two common neighbors in the prism. Consequently the link of \(z\) contains the off-diagonal cross graph on those \(2k\) chosen roots. As every link is a matching, \(k\le2\).

For \(i\ne j\), there are exactly three zero sites seeing both index pairs. Across the nine root pairs in \(T_i\times T_j\), all nonedges, there are eighteen common-neighbor slots. There are fifteen common negative sites, since each \(T_i\) sees every negative except its matched triple \(S_i\); there is no common positive site since these triangles are entire positive components. The other three sites are zero, and each sees both matching \(S\) indices. Hence among the 57 zeros of \(f\), the counts seeing two, one and zero index pairs are respectively
\[
 3\binom{m_f}{2},\qquad
 18m_f-6\binom{m_f}{2},\qquad
 57-18m_f+3\binom{m_f}{2}.
\]
Here each triangle in its respective signed component has exactly 18 zero contacts: six per root by its signed-neutral row, and all distinct.

## Exact collision census

Write \(P\) for the number of induced triangular prisms. For a prism \(C\), its common station image is the positive-charge native \(339\)
\[
 h_C=-\mathbf1-D_C.
\]
Indeed \(D_C\) is zero on its six vertices; each exterior vertex meets at most one site in each face, and an exterior two-contact witness must be the cap on a matching edge. There are precisely three such caps and 60 one-contact sites (count the 66 edges leaving \(C\)). Thus \(h_C\) is genuine, its three positive sites are the caps, and its centered vector is minus the sum of the two native centered triangle stations. Since a vertex of \(C\) sees one of these positives, its negative degree in \(h_C\) is exactly three by the eigenvector row, saturated inside \(C\). Hence \(C\) is a whole induced negative component of \(h_C\); distinct prisms with the same \(h_C\) are disjoint and anticomplete.

Let \(p_h\) count the prism components with this image \(h\), and \(L\) count the distinct literal lines. Then
\[
 A_0:=\sum_fm_f=3696-P,\qquad
 \sum_f\binom{m_f}{2}=2D_{\rm pr},\qquad
 D_{\rm pr}:=\sum_h\binom{p_h}{2},
\]
where \(f\) is counted up to sign and \(h\) is counted at charge \(+3\). The first formula is the [anticomplete-pair census](../rook-array-exclusion/bad-prisms.md#rectangles-of-good-prism-mates).

For the second formula, two representations \((T_1,S_1),(T_2,S_2)\) of one orientation give the two induced prisms \(T_1\cup S_2\), \(T_2\cup S_1\), by the off-diagonal matching above. All four triangles are distinct and disjoint. Equality \(D_{T_1}-D_{S_1}=D_{T_2}-D_{S_2}\) gives equality of the two prism station sums. Simultaneous reversal of the two representations or interchange of their order leaves the unordered prism pair unchanged. Conversely, from two equal-image prisms \(C_1,C_2\), choose one face \(A_i\) in each and denote the other by \(B_i\). The pairs \((A_1,B_2),(A_2,B_1)\) are anticomplete and give the same oriented difference from \(D_{A_1}+D_{B_1}=D_{A_2}+D_{B_2}\). The four choices of the two faces give exactly two marked collisions modulo simultaneous reversal: an unoriented marked collision determines which face of each prism is positive up to flipping both. This is the inverse even after forgetting prism order, and counts collisions, not directions with unmarked representatives.

In particular, \(3L\ge2A_0-2D_{\rm pr}\) since \(3\ge2m-\binom m2\) for \(m=1,2,3\). The old [prism tradeoff](../rook-array-exclusion/rectangle-class-forest.md#integer-consequences), with \(g\) grids and \(B_{\rm pr}=P-6g\) bad prisms, gives
\[
 D_{\rm pr}\le B_{\rm pr}+\min(15g,A_0/4+B_{\rm pr}/3).
\]
Here the bad-class collision count is at most \(B_{\rm pr}\); good-class collisions are bounded by \(15g\) or by \(\bigl(A_0+2R\bigr)/4\) with the rectangle bound \(R\le2B_{\rm pr}/3\). Combining the two bounds with weights \(8/17,9/17\) gives \(D_{\rm pr}\le(71P+33264)/68\). If \(P\le849\), this implies \(D_{\rm pr}\le1375\) and \(A_0\ge2847\). For \(850\le P\le851\), split \(g\le58\) (use \(D_{\rm pr}\le P+9g\le1373\)) or \(g\ge59\) (use \(D_{\rm pr}\le A_0/4+4(P-354)/3<1374\)). Thus using the published absolute \(P\le851\), in all cases
\[
 L\ge982.
\]
These are physical line counts, not the number of markings in a particular maximal extension.

## Exact marked 337 endpoint inverse

Assume the terminal absences of unit \(026\) and unit \(228\); the forward and reverse correspondence itself only needs that every negative triangle of a true \(337\) meets both positive roots, as in the [blind-path result](2026-12-22-337-raw351-blind-path-stock.md). For a true \(337\) field \(b\), choose an old negative triangle \(S\) and an old zero triangle \(T\) anticomplete to it. Then
\[
 b'=b+D_S-D_T
\]
is true \(337\). Its raw charge is three and its squared norm is \(37+42-2\cdot21=37\), since \(b\cdot(D_T-D_S)=7(b(T)-b(S))=21\). Such a field is necessarily unit: defect \(\sum x(x+1)=4\) bars \(+2\) and \(-3\); at a \(-2\) the required neighbor sum is \(2\), but its contribution to the defect leaves at most one positive single. For either old positive root \(p\), the old triangle \(S\) has exactly one contact with \(p\) (existence by the cited theorem, uniqueness by the triangle/exterior rule). Thus \(b'(p)=d_T(p)\); the pair of positives is preserved precisely when \(T\) sees both old positive roots. Conversely, if \(b,b'\) have the same positive pair and \(b-b'=D_T-D_S\), at the three \(T\) sites the change is \(0\to-1\) (not \(1\to0\)), and at the three \(S\) sites it is \(-1\to0\) (not \(0\to1\)). This recovers exactly an initial marked choice of \(S,T\). Under reversal, \(T\) becomes the negative triangle and \(S\) the zero triangle. Exchange radius is \(\|b-b'\|^2/2=21\). There is no claim about a radius-21 edge with a nonliteral direction.

At each \(b\) the possible \(T\)'s are at most the number \(\gamma\) of edges between its two four-zero wings: the wings are independent and disjoint under no \(026\), and the two wing contacts in \(T\) determine \(T\) by the unique cap of their edge. The [companion forest](2026-12-20-conway-337-colored-paths/README.md) has at most six edges. If \(\gamma=6\), its two common-negative vertices are isolated, forbidden by [the no-\(228\) six-edge cut](2026-12-21-conway-no228-six-edge-companion.md). Thus \(\gamma\le5\). If \(\theta(b)\) counts its old negative triangles and \(\Theta=\sum_b\theta(b)\), there are at most \(5\Theta\) directed, or \(5\Theta/2\) undirected, radius-21 exchanges **marked with a literal representation**. Unmarked exchanges are bounded by the same quantity since each such exchange has at least one mark. Both endpoints of every such edge have a negative triangle. In particular under all \(\theta=0\) the 982 literal lines are unavailable for true same-positive exchanges. Neither the census nor the availability restriction gives a lower demand for radius 21.

