# A paid twelve-direction bound on every rank-38 marking face

Zhang, Yongxian

No shell is assumed empty. Use the actual 018 splits, their box supplies \(X,Y,T_0\), and \(L_{24},E_6\) as in [the two physical projector rows and twelve-direction theorem](https://github.com/mxym/math/commit/42f4245ad57878dc522c37d7c14b9fa7b661419b). Let \(P\) count unordered pairs of distinct physical unoriented raw 026 lines of absolute ordinary product 14. Choose signs with product \(-14\): the short sum is a raw 024. It is harmless to restrict \(P\) to those pairs generated below. This is a physical pair count, not the number of residues. Write \(C=X+Y+8P\). Then
\[
    (E_6-C)_+^2\ \le\ 12 L_{24}(E_6+2T_0),\qquad
    E_6\ \le\ 48L_{24}+C.                                     \tag{1}
\]
Also \(P\le\binom{L_{26}}2,\ Y+2P\le L_{24}L_{26}\) when the former \(P\) includes all raw pairs, and
\[
  X\le3L_{16}L_{24},\qquad
  Y\le\min\{L_{22}L_{24},L_{22}L_{26},L_{24}L_{26}\}.         \tag{2}
\]
These are compensating prices, not a claim that paid cases are impossible. In particular one does not add the same \(Y\) as new stock to the two projector prices.

### Deleting actual defects at a fixed 024

Fix a signed axis \(q\), and write its distinct actual splits as \(q/2\pm w\), with \(w^2=12,\ w\perp q\). By the full-domain angle table in the cited paper, a pair with \(|w\cdot w'|=1,4\) spends an actual \(Y,X\) respectively. Delete a vertex from each such pair, never counting more deletions than the number of those pairs. Sum over \(q\): each box is charged only at its one physical 024. In the remaining family every pair of distinct actual lifts has product \(0,\pm2\), even if their residue lines coincide.

A *bad five* is a set of five distinct remaining splits whose half-vectors can be signed with ordinary pairwise products \(-2\). Set \(V=\sum_{i=1}^5 w_i\). Then \(V^2=20,\ V\cdot w_i=4\), while \(g=q/2+V\) and \(h=q/2-V\) are integral neutral 026 fields: for example \(g=\sum(q/2+w_i)-2q\). We have \(g+h=q\), \(g\cdot h=-14\), so this is an unordered ticket counted by \(P\). Given the two unoriented lines there is a unique signed short sum up to its sign. At our fixed orientation of \(q\), the ticket fixes \(V\) up to sign and determines the physical \(q\) on which it may charge. We now prove **at most eight deletions per ticket suffice to hit all its bad fives**, not eight per single witness.

Fix a sign of \(V\). Keep as eligible the remaining splits with \(|V\cdot w|=4\), orienting them uniquely so \(V\cdot w=4\). All five participants of every charged witness are eligible, simultaneously in this orientation. In the rank-38 finite space let \(u=w-V/5\), with division in \(\mathbf F_7\). Then \(u\perp q,V,\ u^2=12-4/5=0\bmod 7\). The Gram of \(q,V\) is \(\mathrm{diag}(24,20)\) of nonzero square determinant in \(\mathbf F_7\); their perpendicular complement in the known square-determinant six-space is split of dimension four. This conclusion is unchanged by any common scaling of the physical form. Identify this zero cone with the \(2\times2\) determinant cone.

If \(u=0\) or two nonzero \(u\)'s have the same projective row or column ruling, then the residual product is zero, so \(w\cdot w'\equiv4/5\equiv-2\bmod7\). The only allowed ordinary lift is \(-2\). Thus each ruling, including all central \(u=0\) participants, is a real coherent family of some size \(m\). Since \(V^2=20\) and \(V\cdot w=4\),
\[
   (4m)^2\le20\,\bigl\|\sum w\bigr\|^2=20(14m-2m^2),
\]
so \(m\le5\). Conversely the five residuals of an actual charged witness are mutually perpendicular isotropic vectors, hence are all in one maximal isotropic plane: use its linear span and extend if necessary. In a split four-dimensional determinant space, these planes are exactly the row and column rulings. If there is at least one central participant, deleting all central participants (at most five) leaves all ruling sizes at most four. If there is none, make a bipartite multigraph on the eight projective rows and eight projective columns over \(\mathbf F_7\), recording one edge per actual participant with the given row/column. Multiplicities, including equal residues of different physical lifts, are retained. The maximum degree is at most five. It has a proper coloring with five edge colors: add parallel edges to balance all sixteen degrees to five (row/column deficiencies have equal sums), and remove five successive perfect matchings using Hall. Delete one color from the original edges, at most eight participants; all degree-five rulings have dropped below five. Hence all bad fives assigned to this ticket were hit.

Sequentially process the original tickets; previous deletions can only help. Total deletions at most \(C\). The remaining physical rows have neither forbidden angle nor any bad five. The proof of the twelve-direction theorem used exactly these two geometric facts, not graph-wide nonoccurrence of 016/026 elsewhere, so its finite enumeration still gives at most twelve distinct lines per \(q\). Inside one line orient the lifts to one residue; any two distinct lifts then have ordinary product \(-2\). There are at most four since no bad five remains. Thus the surviving counts \(n'_q\) are at most 48. Also \((n'_q)^2\le12\sum_i(m'_{qi})^2\), with \(m'_{qi}\) the surviving multiplicities. The latter sum is at most the original sum of squares over all lines even in the presence of defects. Over all \(q\) this original sum equals \(E_6+2T_0\), because same-line distinct splits always constitute an actual native 028 box. Ordinary Cauchy and \(\sum n'_q\ge(E_6-C)_+\) prove (1).

### Independent upper bounds for the physical charges

For \(Y\) use its axes \(22,24,26\). Two fixed physical axes of costs \(a,b\) with \(a+b>40\) give at most one box: for different third axes the four 018 representatives from each group have products centered at \(z\cdot z'\) with extremes \(z\cdot z'\pm(a+b)/4\), where \(z,z'\) are halves of the third axes. None are equal or opposite across the two families (project to the mutually orthogonal axes). These extremes cannot both fit in \([-10,10]\). Hence each corresponding perpendicular pair is charged at most once by \(Y\). The two 026 lines of a \(P\) ticket make product of absolute value 12 with its fixed 024; for given \(q,g\) with this absolute product the other is uniquely \(q-g\) after orienting for \(q\cdot g=12\). These two pairs cannot be used by \(Y\), which requires perpendicularity. This proves \(Y+2P\le L_{24}L_{26}\).

For \(X\) the costs \(16,24\) sum to exactly 40. The same extreme-product argument forces \(z\cdot z'=0\) for all distinct third axes of cost 32. There cannot be four of these mutually perpendicular physical axes: along with the fixed 016 and 024 they would give a six-dimensional finite Gram of determinant \(16\cdot24\cdot32^4\), a nonsquare mod 7. The nondegenerate physical six-space has square determinant (a scalar normalization has sixth power determinant factor); all six diagonal entries are nonzero. Thus at most three third axes are possible. Equations (2) follow.