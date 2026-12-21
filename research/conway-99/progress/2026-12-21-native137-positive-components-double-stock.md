# Exact native 137 subpopulations and their positive-component switches

Zhang, Yongxian

Let \(g\) have charge one and squared norm 37 on a hypothetical SRG(99,14,1,2). In this note **native** means that its centered coordinate class at 7 is zero. Site additions preserve this class after centering. The native counts below use the rank-38 face \(\{016,020,125,127,226,337\}\), in particular its empty native-zero norm-14 shell, its standard native raw028/123 classifications, and true native unit123 positive edge bound \(e(P)\le1\). No absence of a negative triangle of a 337 is assumed.

## Coordinate caps

There is no native positive triple label \(+3\) in a \(137\): subtracting its site mark would give a native-zero neutral norm-14 field. A negative triple label at \(x\) is equivalent under \(g+d_x\) to a native \(222=-1_C\) marked at a zero site \(x\), where \(C\) is a Hoffman independent 22-set. This gives exactly \(77H\) such fields, \(H=C_{222}\). Its other entries are all unit or zero, and its positive graph is the matching induced by \(N(x)\setminus C\). No labels of greater magnitude can occur by the charge floors after the site shift.

Otherwise let \(p_2,m_2\) count its \(+2,-2\) labels. Then
\[
 p_2,m_2\le2,\qquad |P_1(g)|=13-3p_2-m_2,\qquad
 \text{positive mass}=13-p_2-m_2.
\]
For the first positive bound, fix \(g_x=+2\). The field \(f=d_x-g\) is neutral raw028, and any other positive double of \(g\) is a negative double of \(f\), since \(f\) cannot have a value below \(-2\). A neutral raw028 has at most one negative double: adding its mark gives a charge-one norm-23 field, which has no negative double because the next such site shift would give charge two and norm 22 with a positive entry. Reflection gives the corresponding positive bound for raw028.

Each \(g\)-negative double must see at least six positive weighted neighbors, by its eigen-equation. For a pair of such vertices the positive common-neighbor weighted sum is at most \(2+p_2\), since there are at most two common vertices. Comparing with the total positive mass gives \(m_2\le3\). If \(m_2=3\), every pair attains this maximum, each weighted positive degree is six, and every positive double is shared by every pair. Their three ordinary positive-neighbor sets each have size \(6-2p_2\), intersect pairwise in \(2-p_2\), and thus have union at least \(12-3p_2\). But the entire positive-single set has only \(10-3p_2\) sites. This proves the second bound. The coordinate counts themselves follow from \(\sum_i g_i(g_i+1)=26\).

## Exact double inventories

Let \(I\) be the oriented native true unit028 count and \(T=C_{123}-99\) the native true unit123 count; let \(E\) be the number of positive-edge flags in those \(T\) fields. The [previously classified neutral native raw028s](2026-12-21-last-six-native28-unit/README.md) have \(I\) unit members, \(12T-4E\) one-double members, and \(2E\) two-double members.

A positive double \(x\) of \(g\) corresponds exactly to a positive single \(x\) in \(f=d_x-g\). Therefore
\[
 F_{137,+2}=14I+144T-28E.
\]
If \(g\) has two positive doubles \(x,y\), they are nonadjacent (otherwise \(d_x-g\) has a \(-3\)). The field \(h=d_x+d_y-g\) is native123, with \(x,y\) both positive singles, hence it is a genuine unit123 rather than a literal site station. Conversely each unordered nonadjacent positive pair in such an \(h\) returns a \(g\) with those two doubles. Thus
\[
 N_{137}^{p_2=2}=15T-E,\qquad
 N_{137}^{p_2=1}=14I+114T-26E.
\]
In the first class, the **total negative-double flags** are
\[
 9T+2E-S_3+C_N.
\]
Here \(S_3\) counts negative degree-two vertices in the native true123s, and \(C_N\) counts their positive edges with a negative cap, a cap being the unique triangle mate on the edge. For the marked nonadjacent pair \(x,y\) in a fixed \(h\), the number of negative doubles in \(g\) is \(2-c_N(x,y)+\mathbf1_{\{\text{the positive edge of }h\text{ meets }\{x,y\}\}}\). The first term counts the zero common neighbors, and the second counts an additional surviving positive neighbor of one mark beyond the marked pair. Over all \(15-e(P_h)\) pairs the negative common-neighbor total is \(21+4e(P_h)+S_3(h)-C_N(h)\): each old negative has positive degree \(2+d_N\), and the negative edge count is \(1+e(P_h)\). An existing positive edge meets eight marked nonadjacent pairs. Substitution proves the asserted total.

Two negative doubles \(a,b\) are also nonadjacent: if adjacent, adding \(D_{\{a,b\}}\) gives charge three and norm 25, impossible. The same transformation for a nonadjacent pair yields native raw339 with a marked nonadjacent pair of positive singles. Every such pair reverses to a raw137 with exactly those two negative doubles. A true unit native339 can have \(e(P)=0,1,3\): if \(e(P)=2\), subtracting the three-site positive mark gives a forbidden native-zero norm-14 field; if \(e(P)=3\), the subtraction gives zero and the field is exactly the triangle station. A nonunit raw339 in the image has one negative double and two positive singles. Those two positives are adjacent precisely in the subpopulation counted by \(J_0\), the negative edges with a zero cap in the true native123s: the double in the 339 must see its two positives, since shifting at the double produces a unit446 with exactly one positive, namely the pivot. Hence if those two positives are adjacent the double is their unique triangle mate. Subtract the two positive marks to obtain the stated marked native123; conversely adding the marks at a negative edge with zero cap makes that cap a negative double and returns the image field. Consequently, with \(U_{339,e}\) the corresponding true unit native339 populations and \(W_u\) the one-negative-double native339 count (equivalently the native unit446 count),
\[
 N_{137}^{m_2=2}=3U_{339,0}+2U_{339,1}+W_u-J_0.
\]

For the positive singleton station demand used in the [vertex-quartic relation](2026-12-21-fricke-vertex-fourth-native-one-site/README.md), these profiles in particular give
\[
 M_{137}=13C_{137}-3(14I+144T-28E)-F_{137,-2}-231H .
\]
Here \(F_{137,-2}\) is exactly the \(+1\)-site flag count in native raw236, by adding the mark at the negative double. This is a census, not an assertion that an atom absent from the previous chart has been added independently.

## Positive triangles and components

The component assertions in this section, except the native population formula, are also valid for an arbitrary raw137. If a positive-single triangle \(S\) occurs, \(g-D_S\) is charge \(-2\), norm 22, hence \(+1_C\) on a Hoffman independent 22-set. Thus every \(g\) with this flag is unit: it is \(+1_C+D_S\) with \(S\) disjoint from \(C\), and \(D_S\) equals \(-1\) on the exterior triangle wing. Each such unit137 has an isolated positive triangle and all its 24 negatives each see that triangle once. Two positive triangles would be disjoint and anticomplete, but their nine cross pairs permit at most eighteen common-neighbor incidences, whereas the 24 negatives would meet both. Thus at most one positive triangle occurs. Conversely each Hoffman \(C\) gives one field for each of the \(231-7\cdot22=77\) triangles disjoint from it. The number of native unit137s with a positive triangle is therefore exactly \(77H\), and this class is disjoint from the positive-double families.

The two populations of size \(77H\) are coupled by actual positive-edge flags, not just through their totals. For each fixed \(C\), the 77 exterior vertices and the 77 disjoint triangles have a 3-regular incidence graph: each exterior vertex has four neighbors in \(C\), in four different triangles through it, leaving three disjoint triangles. If \(x\in S\) in this incidence graph, the two 137s
\[
 g_x=-1_C-d_x,\qquad g_S=+1_C+D_S
\]
obey \(g_x+g_S=D_{S\setminus\{x\}}\). The remaining two triangle vertices form the marked positive edge in both. Thus each negative-triple field's three positive edges correspond exactly to the three positive-triangle edge flags in the reverse family.

No connected positive-single five-set \(S\) exists: \(D_S-g\) has charge four and cost \(46-14(e(S)-4)\), so \(e(S)\ge5\) gives cost below accounting floor 44. If \(e(S)=4\), \(S\) is a tree with at least two leaves, sending at least two positives into a raw446, impossible. On four sites, any connected positive set with at least four edges would give charge three and cost at most 25, similarly impossible. Hence the positive-single components are isolates, edges, three-paths, isolated triangles, four-paths or four-claws.

If \(g\) has a positive double at \(x\), no connected positive four-set \(S\) is possible. Its raw339 image \(b=D_S-g\) has \(b_x=-2-d_S(x)\), so \(x\) must miss \(S\), since raw339 has no coordinate at most \(-3\). Adding \(d_x\) gives raw446, with the new positive at \(x\) and the leaf positives of \(S\) still present, impossible. The negative-triple fields have only matching components as already shown. Thus four-paths and four-claws are confined to unit fields and fields with ordinary negative doubles only, in the native scope.

For any positive-single edge \(e\), \(g\mapsto D_e-g\) is a norm-37, charge-one involution preserving the marked positive edge. In the native case it gives two further restrictions:
* Any positive double misses every positive-single edge. A double seeing both ends would become \(-4\), forbidden. A double seeing one would become a negative triple, but in that class both endpoints of every positive edge are neighbors of the triple site, a contradiction.
* The middle edge of every positive four-path and all three edges of every positive four-claw have a negative cap. The two attached positive singles outside the edge each turn into a negative double. A zero cap would yield a third negative double, forbidden; a positive-single cap is ruled out by the isolated positive-triangle theorem, and a positive double misses the edge.

None of the inventory statements asserts that a positive four-site component or any particular 137 profile must occur in every graph.
