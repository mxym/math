# A large unavailable native 042 stock and a 57-pair reuse cap

Zhang, Yongxian

We separate two assertions. The first uses the rank-38 terminal palette \(\{016,020,125,127,226,337\}\), and counts actual unavailable norm-42 directions even before the all-\(\theta=0\) restriction. The second uses only absence of \(018\) and \(026\), and bounds reuse of any genuine unit direction at same-positive-pair exchange radius 21.

## From native unit 028 into nonunit 042 at least 82,688 times

Use signed oriented \(028\) fields in the original native-zero class. There are at least [790 such fields](2026-12-21-last-six-native28-unit/README.md) on this face. Each sign shore has [at most five edges, and only isolated sites, isolated edges, and whole \(P_3\) components](2026-12-21-last-six-native28-edge/README.md). For a fixed field \(f\) write \(e\) for the equal edge count of its two shores, and \(r_\pm\) for their respective \(P_3\) counts. The number of nonisolated sites on each shore is \(n_\pm=2e-r_\pm\).

Choose an ordered opposite-sign nonedge \(ij\), with \(i\) negative and \(j\) positive, and put
\[
 y=f+d_i-d_j .
\]
Since the opposite-shore edge count of \(f\) is \(56+2e\), there are \(140-2e\) such flags. Since \(d_i-d_j\) is native-zero, has norm 42, and has product \(-14\) with \(f\), the result is native-zero neutral of norm 42. The two selected sites have \(y_i=+2,\ y_j=-2\). Every other coordinate has magnitude at most two. Another \(+2\) must be positive in \(f\), adjacent to \(j\) and nonadjacent to \(i\); another \(-2\) must be negative in \(f\), adjacent to \(i\) and nonadjacent to \(j\).

For a fixed oriented \(y\), every inverse flag \((i,j)\) determines \(f\). Furthermore \(i\) must meet every negative double except \(j\), which it misses, and \(j\) must meet every positive double except \(i\), which it misses. Thus the inverse pairs form a matching between the two double-point sets. The number \(m=m(y)\) of inverse flags is at most three, since the rest of each double-point set comes from same-shore neighbors of a selected site, which has degree at most two. Give each flag weight \(1/m(y)\), so that weights sum to the number of distinct outputs.

Two bounds on a source's weight are useful:

1. If either selected site is isolated on its own original shore then \(m=1\). Let \(M\) bound the number of nonedges between the nonisolated sets. The cross degrees of those positive sites sum to \(4n_++2e\), and the capacity at all opposite isolated sites is \(4(14-n_-)\). Hence take
   \[
   M=n_+n_--\max(0,4(n_++n_-)+2e-56).
   \]
   A flag with \(m=3\) needs both selected sites to be \(P_3\) centers, so there are at most \(r_+r_-\) such flags. The weight is at least \(140-2e-M/2-r_+r_-/6\).
2. For an alternative inverse \((i',j')\ne(i,j)\) of the same \(y\), \(i'\) is a same-shore neighbor of \(j\) in \(f\) and \(j'\) is a same-shore neighbor of \(i\). The two edges \(\{i,j'\}\) and \(\{j,i'\}\) in the two shores are completely anticomplete: \(ij\) and \(i'j'\) are the two defining nonedges, while \(ii'\) and \(jj'\) are barred by the double-point rules. Given these two edges, picking one endpoint on each to be \(i,j\) gives at most four source flags with a named alternative. If \(D\) is the number of anticomplete pairs of same-shore edges, \(\sum_{\mathrm{source\ flags}}(m-1)\le4D\). Since \(1-1/m\le(m-1)/2\), the weight is also at least \(140-2e-2D\).

To bound \(D\), let \(W\) be the cross-edge sum of the product of the two endpoint same-shore degrees. This is the number of crossing edges counted with multiplicity over all pairs of one internal edge from each shore. A pair of internal edges permits at most two crossings: three would give a shared-edge double triangle on their four endpoints. Therefore \(D\le e^2-\lceil W/2\rceil\). At \(e=5\), the first bound on cross contacts gives a baseline \(W\ge4(n_++n_-)+10-56\); every positive \(P_3\) center contributes an additional at least \(2-r_-\), because six cross neighbors cannot all be among the \(4+r_-\) opposite isolated sites. The negative centers contribute analogously, and counting both increments is valid since \(d_+d_- \ge 1+(d_+-1)+(d_--1)\) on two nonisolated endpoints. Thus \(W\ge34-2(r_++r_-)-2r_+r_-\).

Up to exchanging signs, the exact worst-case source bounds are:
\[
\begin{array}{c|rrrrrr}
(r_+,r_-)&(0,0)&(0,1)&(0,2)&(1,1)&(1,2)&(2,2)\\\hline
M&66&60&54&55&50&46\\
W\text{ lower}&34&32&30&28&24&18\\
\text{larger weight bound}&114&112&110&108&314/3&319/3
\end{array}
\]
For \(e\le4\) the first bound alone is stronger: for \(e=4\), \(M\le48\) by the displayed expression (both \(n_\pm\in[6,8]\)); for \(e\le3\), use \(M\le36\). An exact six-entry replay can just evaluate the displayed formulas.

Thus at least \((314/3)\,790\) distinct oriented neutral native-zero \(042\) outputs are produced. The family is sign symmetric (reverse both \(f\) and the choice of sites), so its size is at least **82,688**. These physically present vectors all have doubles but no coordinates of magnitude three or greater. They cannot be differences of two \(337\) fields with the same positive pair (such differences are always signed unit). They are disjoint from both the [large-coordinate stock](2026-12-21-native042-angles-and-337-no-triangle.md#all-large-coordinate-neutral-native-zero-directions-at-norm-42) \(8316+152T_{\rm st}\) and the all-unit high-triangle stock of at least 1,898 in [the triangle-price note](2026-12-21-native042-angles-and-337-no-triangle.md). Thus under the all-\(\theta=0\) condition one may delete at least **\(92,902+152T_{\rm st}\)** oriented directions from any full neutral native-zero norm-42 inventory before it is used to price same-positive-pair radius-21 differences. Here \(T_{\rm st}\) is the genuine \(123\) count in the original station congruence. The stock of \(82,688\) itself does not require the all-\(\theta=0\) premise. No bound on the size of the final allowed inventory is asserted here.

## A fixed actual difference has at most 57 same-positive-pair realizations

Assume no \(018\) and no \(026\) anywhere. Let \(y=\mathbf1_S-\mathbf1_R\) be a fixed signed-unit \(042\), whether native-zero or not. Orient each radius-21 pair with difference \(y\). On a positive pair \(P=\{p,q\}\), its first endpoint has positives \(P\) and negatives \(R\cup T\), where the shared negative set \(T\) has size 14. For any fixed \(P\), there is at most one such actual unordered pair by [fixed-\(P\) uniqueness for long exchanges](2026-12-21-337-long-difference-packing/README.md); the short proof below is included to make the count independent of the link. Under no \(026\), both common neighbors of \(p,q\) are in \(T\), and each of the two private 12-decks contributes an 8-subset of negatives to each field. If \(h\) sites of each sign of \(y\) are in a deck, its choice for \(T\) has \(8-h\) sites in a pool of \(12-2h\). Two candidate \(T\)'s share at least four per deck plus both caps, so their endpoints with negatives \(R\cup T\) differ by neutral norm at most eight, below the minimum 14.

Fix a single \(p\) while allowing different second roots \(q_i\). At \(p\), the fixed \(y\) sees \(h\) of each sign, by its zero row at \(p\). Each \(T_i\) chooses \(10-h\) neighbors in the same \(14-2h\) sites, so any two share at least six there. For their first endpoints \(b_i,b_j\), write \(\epsilon\) for the number of cross positive-negative hits between \(q_i,q_j\) and the other's \(T\). Then
\[
 b_i\cdot b_j=22+|T_i\cap T_j|-\epsilon\ge26,
 \qquad \epsilon\le2.
\]
Their difference has norm at most 22, so is unit by the short neutral-shell classification. Hence \(\epsilon=0\). The product is at least 28, but \(28\) would yield an \(018\), and products above 30 violate the neutral norm-14 minimum. All products are thus \(29\) or \(30\).

The edges of product 30 form a matching. Two such edges incident to one vertex would give two different Fano differences; distinct non-antipodal Fanos have absolute product at most four, so their difference would have squared norm at least 20. Antipodal directions give squared norm 56 instead. Both contradict the fact that all pairwise differences here have norm 14 or 16. Moreover a product-30 edge cannot have a product-29 common neighbor, since then its norm-14 difference would be a difference of two norm-16 fields, barred by [the rank-free short-field geometry](2026-12-21-norm16-long-sum-and-unit028-marks.md). Thus if at least three fields share this root and this fixed signed difference, all their products are 29. The [physical angle-29 triangle theorem](2026-12-21-337-q29-shadow-triangles.md) now gives at most three fields, with a common cube shadow in the equality case.

In fact three fields are impossible here. By the monochromatic cube-shadow theorem they can be written \(b_i=c+z_i\), with the \(z_i\) the signed bipartite patterns of three pairwise disjoint matched 8-cubes, after reversing all three signs if necessary. The fixed support \(S\cup R\) and the common root \(p\) lie outside all three cubes, since every cube coordinate changes between some pair of the \(b_i\). The different second roots \(q_i\) imply that \(c\) has no positive entries on a cube: its two unchanged fields would otherwise share an extra positive. Moreover the second root of \(b_i\) must lie on its own cube, since any other position is unchanged from at least one other field. Thus \(q_i\) is on the positive side of \(z_i\), and the other three positive-side sites of that cube have \(c=-1\). On all four of its negative-side sites \(c=0\), since subtracting one there cannot produce a double. Therefore \(T_i\) takes four negatives on its own cube and three on each other cube. The common part outside the three cubes, after omitting the fixed \(R\), is consequently a set \(T_0\) of four sites.

An exterior vertex can meet at most one site of either sign on a cube: two distinct same-sign cube sites already have two common neighbors inside that cube. It follows for \(p\) that \(10-h=|N(p)\cap T_i|\le|N(p)\cap T_0|+3\le7\), so \(h\ge3\). On the other hand put \(t=|N(p)\cap T_0|\) and let \(A,B\) be its total contacts with the positive and negative cube sides. The three \(T_i\)'s use each positive cube side twice and each negative cube side once, so
\[
 3(10-h)=3t+2A+B\le2(t+A+B)+t\le2(14-2h)+4.
\]
The last inequality uses the \(2h\) neighbors in the support of \(y\), disjoint from the cubes and \(T_0\). It forces \(h\le2\), a contradiction.

Thus each fixed zero site \(p\) has at most two real positive partners. Summing degrees over the \(99-42=57\) zero sites gives at most **57** unordered pairs, hence 57 unordered realizations of the fixed difference line. None of this proof uses a rank hypothesis, a common extension, or the absence of negative triangles.

There is also no triangle in the physical positive-pair reuse graph. If three pairs are \(pq,qr,rp\), their three oriented endpoints again have products \(29,30\) by the shared-root overlap computation applied separately. The same Fano and \(016\) argument precludes a 30-edge, hence the three fields again have the displayed three-cube representation. Each of the roots is positive in two fields and zero in the field missing it: zero, rather than negative, follows from the vanishing of the cross positive-negative hits in the same overlap argument. Thus it lies on the negative side of the cube of the field missing it, and the three roots are in three different cubes. In this case the field of a cube has three negatives in its own cube and four on each other cube, so the common outside negative set \(T_0\) has size three. Take a root \(p\), positive in the two fields other than its own cube. It has three positive-cube-side neighbors in its own cube and a same-sign matched neighbor in each other cube. No matched neighbor can be either other root, because each of the three positive pairs is a nonedge in the original graph. Thus in either field having \(p\) positive, exactly four of these five neighbors belong to the cube part of its \(T\). Consequently \(10-h\le4+3\), while the disjoint contacts to both \(y\) shores, the five cube neighbors, and at least \(6-h\) sites of \(T_0\) give \(14\ge 2h+5+(6-h)\). Hence \(h=3\) and \(p\) sees every vertex of \(T_0\). The same holds for both other roots, contradicting the two-common-neighbor bound on a nonadjacent pair.

## The same reuse method at radii 22 through 25

Here only absence of \(026\) is required. Given an oriented genuine signed-unit difference \(y=\mathbf1_S-\mathbf1_R\) with \(|S|=|R|=r\), define its positive-pair reuse graph on the \(99-2r\) zero sites, with one edge for every actual same-positive-pair realization. For \(r\ge19\), at most one unordered realization occurs at each pair by the two-private-deck argument above: intersection of two putative shared negative sets would be at least ten, and the difference of their aligned endpoints would have norm at most \(2(25-r)<14\).

As before, two fields with the same root \(p\) choose \(10-h\) members of their shared negative sets in the same \(14-2h\) neighbors of \(p\), so their dot product is at least \(r+1+6-2=r+5\). The difference has norm at most 24 for \(r\ge20\), hence is signed unit: shifting a station against a coordinate of magnitude at least two would give absolute charge one with cost at most 19, below the [charge-one floor 21](2026-12-21-neutral-034-no-disjoint-triple.md). There are therefore no cross positive-negative hits at the two different second roots. Therefore the dot product is actually at least \(r+7\).

* If \(r=24,25\), the lower bound exceeds 30, impossible for distinct \(337\) fields. The reuse graph is a matching and its respective edge caps are \(25\) and \(24\).
* If \(r=23\), all products for fields sharing a root are 30, and the rank-free Fano difference bound above gives degree at most two. There is no triangle of positive pairs: its three first fields would be an equilateral Fano-difference triple, again forbidden by the same norm bound. The edge cap is 53.
* If \(r=22\), those products can only be 29 or 30. In a three-field family the 30-edge matching and the fact that no true \(014\) is a difference of two \(016\) fields again force a single shadow triangle of three matched cubes. For the same-root case there are \(25-r=3\) common negatives outside both the cubes and \(R\). Put \(t\le3\) for their contacts to the common root and \(A,B\) for the two cube-side contact counts as above. Each field has at most three cube contacts in its shared negative set, so \(10-h\le3+3\); summing the three fields gives \(3(10-h)=3t+2A+B\le2(14-2h)+3\), which is incompatible with \(h\ge4\). The reuse graph therefore has degree at most two. It is triangle-free as well: in the proof of the radius-21 triangle exclusion the common residual set \(T_0\) has now just \(24-r=2\) points, so \(10-h\le4+2\) conflicts with \(14\ge11+h\). The edge cap is 55.

In summary the rank-free edge caps at \(r=21,22,23,24,25\) are respectively \(57,55,53,25,24\), with absence of \(018\) used only at \(r=21\). They bound reuse of a fixed difference line and do not assert that any of the exchanges are forced to occur.
