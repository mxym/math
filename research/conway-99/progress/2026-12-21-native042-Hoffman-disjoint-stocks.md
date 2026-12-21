# Two further disjoint native 042 stocks from actual Hoffman blocks

Zhang, Yongxian

Let \(H=C222\) be the number of actual original-native Hoffman 22-cocliques in an SRG(99,14,1,2). Count neutral squared-norm-42 fields in the original native-zero class **with both signs**. The following two nonunit stocks have respective exact sizes \(770H\) and \(1540H\). Their construction and internal disjointness need neither \(L=0\) nor \(\theta=0\).

## An adjacent pair of positive doubles

Fix an actual native \(C\) and an edge \(ij\) with both ends outside \(C\). Set \(w=D_{\{i,j\}}+1_C\). Since \(\langle D_{\{i,j\}},1_C\rangle=-8\) and \(\|D_{\{i,j\}}\|^2=36\), this is neutral, native and has norm \(36+22-16=42\). Its positive doubles are exactly \(i,j\). Its only possible negative double is the cap of \(ij\), and occurs exactly when the cap is not in \(C\); this is the only exterior vertex seeing both ends. Conversely, any native 042 with adjacent positive doubles \(i,j\) gives \(w-D_{\{i,j\}}\) of charge \(-2\), cost \(42+36-2(14+14)=22\), hence the positive characteristic of an actual native Hoffman block. Both \(i,j\) become zero, so this is the exact inverse.

There are \(693-22\cdot14=385\) edges outside each \(C\), with \(22\cdot7=154\) capped in \(C\) and 231 capped outside \(C\). Thus the adjacent-positive-double side has exactly \(385H\) vectors. Its negative has at most one positive double, so the two signs are disjoint, giving \(770H\) in all.

## One isolated negative double and a positive triangle

Fix \(C\) and any actual triangle \(T\) avoiding \(C\) **as a set** (edges from \(T\) to \(C\) are allowed). There are exactly \(231-22\cdot7=77\) such triangles. Its three vertices each have four neighbors in \(C\), and no exterior vertex touches two triangle vertices, so ten vertices of \(C\) miss \(T\) completely. Put \(g=D_T+1_C\), a true native 137 of cost \(39+22-24=37\). Its positives are \(T\) and the ten \(C\)-vertices missing \(T\), so its unique positive triangle is \(T\).

For each of these ten vertices \(x\), \(w=g-d_x\) is neutral, native, and has cost \(37+23-2(7+2)=42\). It has precisely one negative double \(x\), which has no negative-single neighbor. There is no positive double because \(x\) has no positive neighbor in \(g\); the positive triangle \(T\) remains. The unique negative double recovers \(x\), the vector \(g=w+d_x\) recovers its unique positive triangle \(T\), and then \(1_C=g-D_T\). Thus there are \(770H\) distinct such vectors, and the negative sign gives another \(770H\) disjoint from them. Both signs are disjoint from the preceding adjacent-two-double stock.

## Disjointness in the preceding exact supply calculation

The [native 042 supply certificate](2026-12-21-native042-reuse-stock-upper/README.md) starts from the **whole** oriented native raw \(C042\) and removes the particular three literal stocks
\[
 (314/3)I,\qquad 8316+152T_{\rm st},\qquad 1898.
\]
Here \(I\) is its oriented native unit028 inventory and \(T_{\rm st}\) is its true station-congruence 123 count. These three excluded groups are, respectively, the constructed images of \(f+d_i-d_j\) from opposite-sign **nonedges** of unit028, the magnitude-three stock, and the actual unit high-triangle stock for the \(\theta=0\) branch. The first contains an opposite-sign **nonadjacent** double pair in every vector, by its defining flag. Neither new stock can meet it: the isolated-single-double type lacks an opposite double altogether, and in the adjacent-double type the only possible opposite double is the common **neighbor** of both doubles. Neither new stock has a triple coordinate or is unit. Hence the two new stocks are disjoint from each other and from all three previously subtracted physical families, including in their sign-reversed orientations. This uses the classes actually removed in the old exact certificate, not an assumption that that certificate removed every nonunit.

Under the same rank-38 last-six and global \(\theta=0\) hypotheses, the remaining admissible same-positive-pair radius-21 raw-native direction inventory is therefore at most
\[
 C042-152T_{\rm st}-\tfrac{314}{3}I-10214-2310H.
\]
Combining with the old exact upper \(116914372502/3002769\) for the expression before the \(H\)-deduction, and using sign symmetry, gives **\(38,934-2310H\)** oriented directions. When also \(L=0\), the published \(H\ge4\) gives **29,694 oriented directions**, or **14,847 unoriented lines**; the existing 57-pair reuse price gives at most **846,279** unordered same-positive-pair native radius-21 pairs. This is a stricter supply cap, not a pair-demand estimate and not a graph exclusion.

## Pointwise height-two prices from both new stocks

For a fixed actual triangle \(T\) let \(g(T)\) be the number of grids containing \(T\), and \(H_T\) the number of actual native Hoffman blocks meeting \(T\). The adjacent-double stock contributes exactly \(42(H-H_T)\) vectors of absolute height two. To see this for a fixed \(C\), write \(w=D_e+1_C\). If \(T\) meets \(C\), no edge \(e\) gives height of absolute value two: the only allowable edge contained in \(T\) gives \(3\), an edge meeting \(T\) at one end gives \(1\), and a disjoint edge gives one minus its zero, one or two contacts. If \(T\) misses \(C\), all three edges of \(T\) give height \(2\). The height-\(-2\) disjoint edges are exactly those with both ends seeing \(T\). When their two ends see the same corner, each corner's twelve exterior neighbors are matched in six pairs, four hit \(C\), and hence two pairs per corner qualify. When the ends see distinct corners, their two private 12-neighbor decks are matched by the common-neighbor rule, and four eligible edges remain per corner pair after deleting eight distinct edges with a \(C\)-endpoint. This gives \(3+6+12=21\) positive-double vectors and 21 reversals.

For the single-negative-double stock, count just its prism flags: its source is \(w=D_U+1_C-d_x\) with \(U\cap C=\varnothing\) and \(x\in C\) missing \(U\). Suppose \(L=0\). A grid meets every actual Hoffman \(C\) in exactly two nonadjacent points, and every outside site sees exactly one grid site, by the [two-normal grid argument](2026-12-21-native-Hoffman-triangle-joint-12641/README.md) or the elementary pair count \(9\binom42=2\binom92-18\). If the fixed test triangle \(T\) misses \(C\), there is no prism mate \(U\) also missing \(C\). If \(T\) meets \(C\), each grid through \(T\) has exactly one parallel source triangle \(U\) missing \(C\); call the third face \(R\), which meets \(C\). Both \(C\)-points in the grid see a site in \(U\), so every eligible \(x\) is external. Exactly five external \(C\)-points see \(R\): \(R\) has eight total contacts to \(C\), of which three are internal to the grid (two from its \(C\)-point and one from the \(C\)-point on \(T\)). By uniqueness of the outside grid contact these five miss both \(T\) and \(U\), and then the height of \(w\) on \(T\) equals \(-3+1-0=-2\). The other eligible \(x\)'s reach \(T\) and give \(-1\). The source \(U\) and tested \(T\) determine the grid by unique prism closure. The vector \(w\) recovers \(x,U,C\) as above, including across different blocks, and the sign families are disjoint. Thus, for this fixed \(T\), the single-negative-double stock contributes exactly \(10g(T)H_T\) **prism** flags of absolute height two, before any non-prism flags.

Writing \(V_T\) for all absolute-height-two vectors in \(Y_{42}\), and \(U_T\) for the corresponding count in \(Y_{28}\), these results give
\[
 V_T\ge42(H-H_T)+10g(T)H_T,\qquad U_T=4g(T)\quad(L=0).
\]
Here \(U_T\) has only the \(\pm D_U\) centered literal prism contributions: all native raw028s are unit with opposite-sign edge caps on \(L=0\), hence no height-two triangles, and the centered Hoffman-positive-double 339 marks also have no height-two flags. A test triangle has two prism mates per grid. The fixed-single-\(C\) version can conservatively add \(10k g(T)\) to the \(42(H-H_T)\) term, with \(k=|C\cap T|\). It is linear in the joint count coordinates and does not substitute a product of averaged \(H_T\) and \(g(T)\).

For completeness every charge-\(a\) field sums to \(-a\) on a grid \(Q\): \(A1_Q=3\,1_Q+\mathbf1\), so pairing with the field gives \(3b(Q)-11a=-4b(Q)-18a\). On \(\theta=0\), for a true337 each parallel triple of physical triangles in \(Q\) has \(b(T)\)-values either \((-1,-1,-1)\) or a permutation of \((-2,-1,0)\). Consequently the two physical flag totals with \(b(T)=-2\) and \(b(T)=0\) agree when weighted by the actual grid frequency \(g(T)\), globally or over any chosen subpopulation of \(b\)'s. No unweighted analogue follows by replacing \(g(T)\) with an average.
