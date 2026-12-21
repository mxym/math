# Low 020 configurations: mixed star angles and the nine-preimage price

Zhang, Yongxian

Work on the rank-38 final six-family face with missing-type conditions, no true \(018,024,026,121,228,230\), and physical closed-star seeds \((p,O)\), with \(O\) four distinct matched axes at \(p\). For the \(020\) fields the root \(p\) is positive and its four negative neighbors are \(O\). For \(337\) fields the same root is positive and its zero neighbors are \(O\). Let \(A\) be the four mates of \(O\), and \(B\) the other six seats. These are conditional results on actually occupied seeds; neither a shared seed nor a low quartet in it is asserted to exist. No common marked extension is assumed for the results.

## Four low \(020\)s and one \(337\) on the same seed

Suppose four \(020\) fields \(f_i\) at the seed have pairwise product six. Write \(H=\sum_{i=1}^{4}f_i+D_O\) for the true \(444\) field, and \(\mathcal H=H^{-1}(-1)\). The exact [four-low closed-star saturation](2026-12-21-low-four-020-star-saturation.md) says:
* On the closed star, \(H\) is negative precisely on \(O\cup A\), with \(H(p)=0\).
* Its far negatives comprise all twelve \(B\)–\(B\) labels, the twelve unselected \(O\)–\(B\) labels, and the twelve selected negative \(A\)–\(B\) labels of the four-\(020\) census. In particular every far negative of \(H\) has a \(B\)-parent and a far site with two \(B\)-parents is always negative in \(H\).

Let \(b\) be a \(337\) at that seed, \(q\) its other positive, \(N_{\rm far}\) its far negative sites, and put
\[
 D_{\rm mix}=\sum_{i=1}^4 f_i\cdot b,\qquad
 m=[q\in\mathcal H],\qquad
 U=\sum_{x\in N_{\rm far}}\bigl(d_B(x)-[x\in\mathcal H]\bigr).
\]
Here \(U\ge0\) by the cited saturation, and \(d_B(x)\) counts its \(B\)-parents. Each of the six \(B\)-seats has signed far incidence \(-2\) for \(b\): the positive root and its negative mate cancel, and the resulting eigenfield neighbor sum at that negative seat is \(-2\). Summing gives \(\sum_{x\in N_{\rm far}}d_B(x)=12+d_B(q)\). The closed-star contribution to \(H\cdot b\) is four, from the four common negatives on \(A\): the root and the \(B\)-seats are zero in \(H\), and the \(O\)-seats are zero in \(b\). Consequently \(H\cdot b=4+|N_{\rm far}\cap\mathcal H|-m\). In the normalized field identity \(b\cdot D_O=4(2\cdot3)=24\), so the precise relation is
\[
         D_{\rm mix}=-8+d_B(q)-m-U\le-7.
\]
Here \(d_B(q)-m\le1\) since every two-\(B\) label lies in \(\mathcal H\). At equality \(U=0\), no far old negative labels have two \(B\)-parents. Since the other positive \(q\) misses \(O\) by no \(026\), equality requires that it either has two \(B\)-parents or is an \(A\)–\(B\) label not in \(\mathcal H\). There is also a lower bound \(D_{\rm mix}\ge-21\): the charge-minus-two field \(H+b+\mathbf1\) has cost \(74+2D_{\rm mix}\); its star values are \(+2\) at \(p\) and \(-1\) at the four \(A\)-seats, requiring a contribution of ten to the budget \(\sum_x y(x)(y(x)-1)=\|y\|^2-22\). This is an exact mixed product constraint conditional on the low quartet, not an existence statement.

## At most nine equal-six triples to one \(444\) and seed

Now fix a physical \(020\) seed \((p,O)\) and a true \(444\) field \(F\). A triple of distinct \(020\)'s with all three products six contributes to this fiber when \(F=\sum_i f_i+D_O\). Such a sum is always a true \(444\): it has charge four and norm \(8+2(6+6+6)=44\), exactly its signed-sum floor. Let \(S=F-D_O\). We prove that there are at most nine triples with this common sum.

The physical input is the [seed product set \(5,6,9,10,12,13\) and at most one edge of product 13](2026-12-21-020-single-reflection-per-seed/README.md), and the [exclusion of an all-12 triangle in a physical seed](2026-12-21-020-rooted-product-twelve-triples-excluded/README.md).

**Cross matchings.** Distinct preimage triples are disjoint. If they shared two points, their common sum would also identify the third. If they shared precisely one point, a new point from one triple would have product sum 32 with the other, and would have product six with their shared point. The remaining two products would then both have to be 13, impossible. For two disjoint preimages every cross row and column sums to \(\langle f,S\rangle=20+6+6=32\). The only triples of allowed labels with sum 32 are \((6,13,13),(9,10,13),(10,10,12)\). The first is impossible by the single-13 bound. If the second occurred, the unique 13 would force a unique 9 in both its row and its column, impossible. Thus cross products are ten or twelve, and the twelves form a perfect matching.

Fix one reference triple and label every remaining triple so its product-12 matching to the reference is the identity. Between two remaining triples a product-12 matching cannot have a fixed point (that would form a product-12 triangle through the reference). Its permutation is therefore one of the two 3-cycles. Fix the orientation of the three indices and orient each pair of remaining triples in the direction in which the matching is the positive 3-cycle. A directed triangle would compose three identical 3-cycles, returning to the original index and giving an actual product-12 triangle. Thus this tournament has no directed triangle and is transitive: if \(i\to j\to k\), the relation \(k\to i\) would be forbidden. Order the remaining triples so every such matching uses the same 3-cycle in forward order.

**Exact real Gram witness.** In each indexed triple write
\[
 U_i=\frac{f_{i,1}-f_{i,2}}{\sqrt{28}},\qquad
 V_i=\frac{f_{i,1}+f_{i,2}-2f_{i,3}}{\sqrt{84}} .
\]
The two vectors are orthonormal. A cross matching matrix is \(10J+2P\), where \(P\) is its permutation matrix. Hence the reference cross block is \(I/7\), while for an ordered pair of remaining triples the two same-coordinate products are \(-1/14\) and the two mixed products are opposites \(\pm\sqrt3/14\), with the same sign convention for every forward pair. These numbers follow by applying \(P\) to the contrasts \((1,-1,0)\) and \((1,1,-2)\); their same-contrast cross dot products are \(-1,-3\), and their mixed dot products are \(\pm3\).

If there are at least nine nonreference triples, retain the first \(m=9\). Consider \(X=\sum_{i=1}^m(U_i+y_iV_i)\) with \(y_i=(\sqrt3/15)(2i-m-1)\), taking its overall sign to make the mixed contribution negative (reverse the sign of every \(y_i\) if the 3-cycle convention requires it). Then \(\sum_i y_i=0\), the reference-plane projection of \(X\) has squared norm \(m^2/49\), and calculating the remainder gives
\[
 \|X-\mathrm{proj}_{\rm ref}X\|^2
   =\frac{m(15-m)}{14}-\frac{m(m^2-1)}{210}-\frac{m^2}{49}
   =-\frac{60}{49}\quad(m=9).
\]
For the calculation, use \(\sum(2i-m-1)^2=m(m^2-1)/3\) and
\(\sum_{i<j}(y_j-y_i)=(\sqrt3/15)m(m^2-1)/3\) for the chosen linear progression before the optional sign flip. This contradicts nonnegativity. Thus there are at most eight nonreference preimages.

A fixed \(F\) and its marked root \(p\) determine the seed: \(p\) is negative in \(F\), its four negative neighbors are exactly \(A\), and their mates are \(O\). Thus at most 396 such rooted triples in total can map to one \(F\) (nine for each of its at most 44 possible negative roots). A root incident to a negative triangle of \(F\) cannot contribute, since the four neighbors of a contributing root are on four different link axes. No assumption that the population is dominated by these triples is made.

