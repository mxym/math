# Compatible native 339 directions for one true 337

Zhang, Yongxian

Work on the rank-38 face \(\{016,020,125,127,226,337\}\). Let \(x=b+\mathbf1/3\) be a centered true337. A direction in this note is a vector \(u=h+\mathbf1/3\in Y_{28}\), with charge-\(+3\) raw339 \(h\); its squared norm is 28 and it lies in the same charge-three coset \(+\lambda\) as \(x\). Say \(u\) is **used** by \(b\) if \(x\cdot u=-14\). The opposite angle \(+14\) is absent because it gives the empty original neutral norm-26 shell. Unless stated, these results do not assume that \(b\) has no negative triangles.

## Positive compatibility and actual disjoint source prices

If \(b\) uses two distinct directions \(u,v\), then
\[
 x+u+v\in K,\qquad \|x+u+v\|^2=26+2u\cdot v.
\]
Three copies of \(\lambda\) cancel and the vector belongs to the neutral integral lattice \(K\). Pairing any two vectors in \(Y_{28}\) is a multiple of seven, since one belongs to \(K'\) and the other to \(7K'^*\). A value \(u\cdot v\le-7\) makes \(26+2u\cdot v\le12\); it cannot be zero since the value is \(26\bmod 14\), so this is below the shortest neutral norm. The value zero for the product would give forbidden neutral norm26. A product at least 21 gives \(\|u-v\|^2\le14\), which is impossible since the difference lies in the native-zero shell and is nonzero. Thus
\[
 \boxed{u\cdot v\in\{7,14\}.}
\]
If both \(h\)'s are unit with the same three positive sites, the product must be 14. Indeed the product 7 would make the neutral field \(x+u+v\) norm40 with a positive double at each of those three sites, since both inverse 337 partners require that \(b\) be negative there. No neutral norm40 has three positive doubles: subtracting their three site marks gives charge \(-3\) and norm \(37-14e\), where \(e\) counts their internal edges. If \(e>0\) the norm is below the signed-sum floor, and if \(e=0\) it is a true signed unit of charge \(-3\) but negative at all three pivots, instead of its permitted two negatives.

Let \(T\) count genuine unit123s of original native residue, not all original 123s. Every native unit339 with exactly one positive edge \(pq\) comes from a unique \(v=h-D_{\{p,q\}}\), an original native unit123 whose negative shore contains the isolated edge \(pq\) with a positive cap. Here the cap is the unique triangle mate on \(pq\) and is negative in \(h\), since a zero cap would give native angle three against a triangle station and translate \(Y_{28}\) to empty \(Y_{14}\). The two edge endpoints turn negative and the cap turns positive. Other coordinates show that the cost-23 output is unit, and both endpoints have no remaining negative neighbors besides each other; this also follows from its negative eigen-row, since each has precisely three positive neighbors. Conversely on such an isolated negative edge of \(v\), each endpoint sees three positive sites, with the cap the sole common positive. Exactly one of the six positives misses both endpoints. Adding the two marks yields the original unit339 with its unique positive edge and that sixth positive. Thus the reverse source and marked edge are both recovered from \(h\).

Each original native unit123 has at most two eligible isolated negative edges: its negative shore has \(1+e(P)\) edges with \(e(P)\le1\). If there are two, the two edges are disjoint and anticomplete because each is a whole negative component. Their two native unit339 outputs differ by the difference of their two edge marks. Each edge mark has squared norm 36, their cross inner product is 8 (four nonadjacent site pairs), so the squared difference is 56; the centered vectors have inner product zero. At most one is used by the same \(b\), by the boxed rule. Since every output recovers its source, this gives the exact-scope individual bound
\[
 \#\{\text{used native unit339 directions with one positive edge}\}
 \le \min(U_{339,e=1},T).
\]
In particular the loss from this physical subpopulation is at least \(\max(0,U_{339,e=1}-T)\). This does not depend on there being any negative triangles in \(b\).

## Equilateral triples and overlap-safe packing

Call three distinct directions an equilateral triple if their pairwise products are \(-14\). Their sum then has norm zero. The boxed rule permits at most one to be used by any given \(b\). If one is used, the other two have \(x\)-products \(+7,+7\): pairings are multiples of seven, all absolute angles are at most 14 (absolute angle 21 makes a nonzero \(K'\)-vector of norm12), and \(+14\) is forbidden. Thus the only way the remaining products sum to 14 is \(+7,+7\).

For a collection of actual triples in a chosen available direction set, give each triple a nonnegative weight, with total incident weight at each direction at most one. Every \(b\) misses at least twice the sum of the weights, because each triple has at least two missed directions and the weights do not overcount any direction. This includes an ordinary disjoint matching as a special case. It does not double count already excluded directions: if a triple contains a direction removed earlier from the available set, the discount within the remainder is only the number of available vertices minus one, not automatically two.

Actual examples include the native two-four-path 137 fold (three centered norm-28 339s summing to zero), and triples built from native339 negative-triangle reflections with a literal triangle normal. In the latter, after discarding the literal direction under the all-negative-triangles-absent assumption, only a pairwise exclusion remains. Two incompatible counts with overlapping direction stock must not simply be added.

## A disjoint matching from twin neutral 042 lines

Let \(y\) be an actual original native neutral norm-42 vector with precisely three negative doubles \(R\) and three positive doubles \(S\). Each of \(R,S\) is independent: adding the three negative marks (or negating and adding at the positive marks) gives charge three and norm \(39-14e\), so any internal edge is below the charge floor. The output is unit339 since its three positive leaves are already fixed at \(R\); likewise for \(S\). Its two centered directions are \(u=y+e_R\) and \(v=-y+e_S\), with \(e_D=7P_E1_D\). Every site of either marked triple sees at least two of the other triple, because the opposite output has its full positive allotment on its own triple. The cross-edge count \(k\) is six or seven: at least six by this minimum degree, and eight or more would give two same-side sites with three common neighbors. Their product is \(49-7k\).

For \(k=7\) the products are zero and the pair is always incompatible. For \(k=6\) the two triples induce a chordless alternating six-cycle. If both directions are used by \(b\), then all six of its vertices are negative in \(b\), by the sign partition of the inverse. Moreover \(x+u+v=b+\mathbf1+D_{R\cup S}\) is exactly the existing hexagon norm-40 transfer. Thus on a 337 whose negative girth is at least seven both types of paired directions are incompatible. These pairs are disjoint across unoriented twin lines: from either unit339 direction its independent positive triple is read off, and subtracting its three marks recovers the neutral vector up to the prescribed sign. This supplies a loss of one per such pair when it is applicable, but no claim that a fixed negative six-cycle admits only one such \(y\), or that twin lines are forced to exist.

