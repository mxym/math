# Two four-vertex positive components of a native 137

Zhang, Yongxian

Keep the rank-38 face \(\{016,020,125,127,226,337\}\) and the definitions of the native raw137 inventory. Use the [established positive-component bounds](2026-12-21-native137-positive-components-double-stock.md): the positive-single components are isolates, edges, three-paths, isolated triangles, four-paths or four-claws; with any four-component there is no positive double, no triple, and at most two negative doubles. The formulas below are necessary conditions, not a claim that the surviving shapes can occur.

**Four-component packing.** A four-claw excludes every other four-component. Two distinct four-components are possible only as two four-paths with precisely two negative doubles in the original raw137. For this remaining case there are at most two four-components.

Indeed let \(S,T\) be two distinct four-components of \(g\). They are anticomplete, and \(b_S=D_S-g,\ b_T=D_T-g\) are raw339s. Their squared difference is \(74+74-2\cdot32=84\), so \(b_S\cdot b_T=-3\). Every old positive single outside \(S\cup T\) is a shared negative, at least \(5-m_2\) sites. Each claw center provides a further shared negative. Each claw flag outputs a unit339 (its three leaves are all positive). Each path flag has its two leaves positive and either one additional positive or a single negative double. The leaves of either tree are negative singles in the opposite output; any cross product from a remaining extra positive costs at most one, except a unit versus a double-bearing output, where the unique extra positive can cost two. If both outputs are double-bearing there are only the four leaf contributions. Thus the total magnitude of all negative products is at most six; all shared negatives from the old outside positive sites and claw centers contribute at least one each. Therefore \(m_2\le1\), or even one claw, contradicts the required product \(-3\). If \(m_2=2\) and both trees are paths, there are just eleven positive singles in \(g\), so a third four-component is impossible. Both outputs cannot be double-bearing because their opposite-sign cost would then be at most four. Each old negative double must touch each four-path, since if it missed one, that path's image would have a positive double in addition to the two positive leaves, violating the charge-three norm-39 defect budget.

## Two-path residual: an exact three-field fold

Suppose the two paths are \(S,T\), put \(W=S\cup T\), and let \(R=P_1(g)\setminus W\) be the remaining three positive sites. Put
\[
 w_0=D_W-2g=b_S+b_T,\qquad c=-w_0-\mathbf1 .
\]
The first field has charge six and norm 72. Its values on \(R\) are all \(-2\), exhausting \(\sum_i w_{0,i}(w_{0,i}+1)=6\). Elsewhere it is \(0\) or \(-1\). In particular every old \(g\)-zero sees at most one site of \(W\); each of the eighteen old negative singles sees two or three; the two old negative doubles each see four or five. Consequently \(c\) is a true unit native339 with positive set \(R\). The three original charge-three fields \(b_S,b_T,c\) sum to \(-\mathbf1\) and have pairwise ordinary product \(-3\), since each has cost39 and \(b_S\cdot b_T=-3\). After adding \(\mathbf1/3\) each, they are in the same charge-three centered coset of \(Y_{28}\) and form an equilateral triple of norm 28 and mutual product \(-14\).

Consider the neutral native field
\[
 u=D_{P_1(g)}-2g+\mathbf1=D_R-c.
\]
Its norm is \(42-14e(R)\), by \(e(P_1)=6+e(R)\), and on the old positive sites it is \(2-d_{P_1}(v)\). The case \(e(R)=2\) gives a forbidden native-zero norm-14 field; \(e(R)=3\) would be an old positive triangle in a nonunit \(137\), already forbidden. Thus:
* If \(e(R)=0\), \(c\) is an independent-positive true native339, and \(u\) is its known native042 companion with a positive double at each of the three sites in \(R\).
* If \(e(R)=1\), let \(x\) be the isolate in \(R\). The native \(u\) has norm28 and \(u_x=2\); its unique positive double is \(x\). For uniqueness: at old zeros \(u=1-d_P\le1\); at old negative singles \(u=3-d_P\le1\) since the eigen-row gives \(d_P\ge2\); and at old negative doubles \(u=5-d_P\le-1\) since \(d_P\ge6\). Thus \(h=d_x-u\) is genuine native unit123 (at \(x\) it equals \(+1\), so it is not a literal station), containing the two endpoints of the edge of \(R\) and all four path leaves as negatives.

## A short inverse through the old doubles

More generally let a native raw137 have exactly two negative doubles \(a,b\) and no positive double or triple. Then both double sites have precisely six positive neighbors and no negative neighbors. Indeed their positive degrees are at least six in the eleven-site positive shore and their common-neighbor quota is at most two. If one has positive degree seven and the other six, they share two positives and see all eleven. The second has no old negative neighbors, and the first has exactly one old negative single neighbor \(v\), by the eigen-row at a negative double. Then \(h'=g+D_{\{a,b\}}\) has two positives \(a,b\), and \(v\) becomes a negative double seeing only \(a\), impossible: a negative double of a raw339 must see both its two positives. A pair of degrees seven is excluded by codegrees. Thus both positive degrees are six, and neither double has any negative neighbor.

There are now two exact inverse cases:
* If \(a,b\) share two old positives, these are negative common neighbors in \(h'\); the unique old positive missing both becomes the third positive. Then \(h'\) is a true unit339 with independent triple. Conversely subtract the marks of any nonadjacent positive pair in such a field with both common neighbors negative.
* If \(a,b\) share one old positive, their other common neighbor was an old zero. It becomes the unique negative double of \(h'\), and there is no third positive. The other common neighbor of the two positives in \(h'\) is the old shared positive, now negative. Conversely subtract the two positive marks in a raw339 with one negative double, nonadjacent positives, and their other common neighbor negative.

The two cases are disjoint and exhaustive, and the inverse is unique once the marked pair is fixed (there are at most three choices in a unit source and at most one in a double-bearing source). In particular every two-path residual admits one of these two representations; it need not lie in the unit339 class.

## Binary collision in the alternative inverse

If two sources share the same alternate \(c\) above, \(g=(D_W+\mathbf1+c)/2\) shows that the indicator of \(U=W\triangle W'\) is in the kernel of \(D\bmod2\). Unless the sources are equal, every vertex inside \(U\) has odd \(U\)-degree and every exterior vertex has even \(U\)-degree. Write \(m=|U|\). The pair quota and the exterior inequality \(\binom d2\ge d/2\) for even \(d\) give
\[
 \sum_{v\in U}\binom{d_U(v)}2\le m(m-8).
\]
Indeed the total exterior pair quota is \(m(m-1)-e(U)-\sum_{v\in U}\binom{d_U(v)}2\), while exterior first incidences contribute a lower bound \(7m-e(U)\). Thus \(m\ge8\), and at equality \(U\) induces four disjoint edges and every exterior site has zero or two contacts. Equivalently distinct \(W\)'s in this fiber meet in at most four sites.

When the four old path leaves have been fixed, the alternative middle sets (four sites each, inducing two edges) are pairwise disjoint and anticomplete: the symmetric difference for two of them has eight points, and its four matching edges are precisely their four middle edges. If there are \(k\ge3\) middle sets, every vertex outside their union has either one contact to each, exactly two contacts to one of them, or none, by applying the even-set criterion to each pair of middle sets. Between two middle sets the sixteen nonadjacent pairs need 32 exterior common-neighbor incidences; each exterior one-in-each site supplies exactly one. Thus exactly 32 vertices have one in each. The 52 exterior incidences out of each middle set leave exactly ten vertices with two contacts only to that set. This uses \(32+10k\) sites outside the \(4k\) middle sites, so \(k\le4\). The four leaves are negative sites of \(c\) missing all three positives of \(c\). There are at most twelve such sites, because the positives send at least thirty negative incidences and their three pairs share at most six slots, so at least 24 of the 36 negatives are seen. This gives the optional crude inverse count \(4\binom{12}{4}=1980\) per \(c\); the distinct binary overlap conclusion is valid independently of whether that bound is useful.
