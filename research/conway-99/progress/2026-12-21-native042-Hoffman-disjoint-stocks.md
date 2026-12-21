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

