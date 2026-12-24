# Physical split-cell projectors at 022 and 024, and a twelve-direction theorem

Zhang, Yongxian

These statements concern the real 018 fields of a hypothetical rank-38 graph. The projector inequalities (1) and (2) have **no missing-shell assumptions**. The twelve-direction and tangent-degree conclusions assume only that the raw 016 and 026 shells are absent, not absence of 337. They are necessary conditions, not an exclusion of rank 38.

## Normalizations

An 018 is the oriented integral neutral field of squared norm 18, together with its actual rank-38 discriminant residue. At a fixed physical unoriented axis of squared norm \(s\), fix its sign \(q\). Each decomposition into actual 018 fields is written \(q/2+w,q/2-w\), with \(w\) identified up to sign, \(w\perp q,\ w^2=18-s/4\). Let \(n_q\) be the number of such splits; \(L_s\) counts the unoriented axes in the shell. One can use the whole raw count \(G_{0s}/2\) including unused axes. Write \(E_6=\sum_{s=24} n_q,\ E_7=\sum_{s=22}n_q\): these are unoriented pairs of distinct 018 lines at absolute real angle 6 and 7. [The rank-38 tangent sphere](https://github.com/mxym/math/commit/292587759263c1c576d2dec6deaf5550798bca54) for \(s=24\), [the 022 sphere](https://github.com/mxym/math/commit/db4daa3ef36e3a2ef2b99200aafed2302cb584b3), and [the all-rank absence of physical absolute angle 9](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d) are used here. Distinct, nonopposite 018 fields have absolute product at most 10. The normalized finite form on \(q^\perp\) is the physical product divided by \(18-s/4\) in \(\mathbf F_7\); it is isometric to the standard five-space on the norm-one representatives modulo sign. In particular each actual split has a nonzero residue line.

For two distinct splits at \(q\), the three orthogonal axes \(q,w+w',w-w'\), without ordering or signs, give one actual four-field box. Conversely at any one of the three physical axes this unordered box determines the two splits (four corners are the signed half-sums with even/odd signs, modulo simultaneous negation). No multiplicities are taken from merely formal sums or candidate residues. Let \(T_0,T_1\) count boxes with squared norms \((20,24,28)\), \(U_0,U_1\) those with \((22,22,28)\), split by the 028 axis having zero (0) or nonzero (1) residue. Write \(X,Y\) for the numbers of actual unordered boxes \((16,24,32),(22,24,26)\). The latter is the **same** physical supply for both inequalities.

At an axis 024 the absolute real product \(t=|w\cdot w'|\) is integral, and taking cross products of the 018 corners gives \(6\pm t\). Therefore \(t\in\{0,1,2,4\}\). The four cases have unsigned normalized finite product \(0,3,1,2\), respectively. At \(t=2\) the 028 is zero modulo the discriminant exactly when the two lines coincide. At 022, put \(s'=2|w\cdot w'|\): the corner products are \((11\pm s')/2\). Thus \(s'\in\{1,3,5,9\}\) and the finite absolute products are \(2,1,3,3\), respectively. The normalizing factor is \(25\) for \(s'\). At \(s'=3\) the 028 is zero exactly when the lines coincide. These assertions use \(2(18-s/4)\pm2w\cdot w'\) for the two other ordinary squared norms; for the native subcase choose the signs so their 028 sum or difference is zero in the finite space. All corners from different splits are distinct as unoriented lines: a repeat with the same sign would determine the same split, and an opposition would give a field having scalar products \(s/2\) and \(-s/2\) with \(q\). In particular none of the forbidden corner angles is accidentally diagonal.

## Two full-domain prices

Writing \(k=2+2\sqrt2,\ b=2\sqrt2\), one has
\[
 k E_6^2\ \le L_{24}\left[(48+k)(E_6+2T_0)+2(k-1)T_1
             +2(k+2-\sqrt2)X+2(k+2\sqrt2)Y\right].                 \tag{1}
\]
\[
 b E_7^2\ \le L_{22}\left[(48+b)(E_7+4U_0)+4(b-1)U_1
             +2(b+2+\sqrt2)Y\right].                               \tag{2}
\]
Let the relation classes be absolute finite products \(0,1,2,3\) for unequal lines and a fifth class for equality. The two symmetric matrices with entries
\[
  (-2\pm2\sqrt2,\ -1,\ 2\pm\sqrt2,\ \mp2\sqrt2,\ 48)
\]
on these classes each satisfy \(K^2=196K\), hence are positive semidefinite. The script checks all five convolution coefficients in \(\mathbf Z[\sqrt2]\). A fixed point and each relation representative suffice by Witt extension: the equal line is separate; unequal pairs span an isometric two-dimensional bilinear space, including the tangent degenerate Gram, and their injection extends in the nondegenerate ambient space. Norm-one sign orientation is immaterial.

Apply the minus-sign matrix to the physical multiplicity vector on the 024 sphere. The least row value \(-k\) is at perpendicular pairs. The ordered diagonal/equal-residue population is \(E_6+2T_0\) on summing over axes, and the unequal \(h=1,2,3\) populations are \(2T_1,2X,2Y\). Subtract the constant \(-k\), sum and use \(\sum n_q^2\ge E_6^2/L_{24}\); the empty axis case is automatic. At 022 use the plus-sign matrix: there are no perpendicular pairs; the baseline on \(h=3\) is \(-b\). Ordered equal lines, \(h=1,2\) give \(E_7+4U_0,4U_1,2Y\). The extra factor two on \(U\) comes from the two distinct physical 022 axes of each box; they are perpendicular and nonzero. This proves (2). In particular (2) has no \(Y\)-term as soon as raw 026 is absent, even with 016 or 337 present.

## Up to twelve distinct split directions

Suppose raw 016 and 026 are absent. In the 024 chart every pair now has \(t=0\) or \(2\). Distinct residue directions have finite products 0 or \(\pm1\); after two vectors are signed for finite product 1 their actual product is necessarily \(-2\) since \(12\equiv5\bmod7\). Five mutually positive-tangent classes are impossible: choosing one representative split at each gives \(v=\sum_{i=1}^5 w_i\) of norm \(5\cdot12-2\cdot2\binom52=20\); \(q/2+v=\sum(q/2+w_i)-2q\) is an actual integral neutral field of cost \(26\). This is why raw 026 must be absent, not only a particular type of unit 026. Even when multiplicities exceed one, the restriction applies to any choice of one split per line.

Root at any class \(x\). Its perpendicular four-space is split since the ambient normalized form has square determinant and \(x^2=1\). Identify it with \(2\times2\) matrices with polarized determinant \(P(u,v)=u_{11}v_{22}+u_{22}v_{11}-u_{12}v_{21}-u_{21}v_{12}\); a change of one row absorbs any scalar in the split form. A tangent neighbor uniquely signed to meet \(x\) with product 1 is \(x+e\), with \(e\ne0\) rank one. The 384 choices of \(e\) are oriented, not modulo sign. Two chosen \(e,f\) require \(P(e,f)\in\{0,5,6\}\). If they have one row-projective or column-projective direction in common, \(P(e,f)=0\). Thus no row or column ruling can contain four chosen \(e\)'s, since together with \(x\) they would give the forbidden five. A neighbor perpendicular to \(x\) is an unsigned \(z\) with \(P(z,z)=1\), with 168 possibilities. Require \(P(e,z),P(z,z')\in\{0,\pm1\}\).

The independent standard-library program roots a nonempty tangent star at one nonzero rank-one matrix; left/right determinant-preserving transformations are transitive on these matrices (send the two nonzero rank-one factors separately by \(\mathrm{SL}_2\)). It enumerates increasing further tangent subsets subject to the actual row/column caps, retaining compatible orthogonal candidates. Proper greedy colorings are used only as upper bounds in exact maximum-clique searches on the orthogonal candidates. Complete rooted star counts for sizes \(1,\ldots,8\):
\[
 1,\ 187,\ 8767,\ 116473,\ 535570,\ 836577,\ 388962,\ 64092.
\]
There is no larger star. With \(t=0,\ldots,8\) tangent neighbors, the maximum common orthogonal clique size is respectively \(7,7,7,7,7,7,7,4,4\). These are bounds on actual split configurations; no realization is inferred.

Any putative thirteen lines must have, at each vertex, tangent degree \(5,6\) or \(8\) by the preceding table (\(12-t\) others are perpendicular). Degree 5 at every vertex is ruled out by the handshaking identity. Therefore root at a vertex of highest degree \(t=6\) or \(8\), choose its tangent star, then any \(12-t\) mutually compatible orthogonal neighbors. The script exhausts **51,450** and **1,176** complete thirteen-line choices respectively. None has all its vertex degrees in \(\{5,6,8\}\) with the prescribed maximum. Thus thirteen actual classes are impossible; by heredity this also rules out every larger number. The bound is on **distinct residue directions**, not the count \(n_q\) of actual splits.

For weights \(m_i\) on the directions of one physical \(q\), Cauchy yields \(n_q^2\le12\sum m_i^2\). The tangent graph on distinct directions has maximum degree eight, so \(\sum_{i\ne j,\ \mathrm{tangent}}m_i m_j\le8\sum m_i^2\) by \(2ab\le a^2+b^2\). Summing over 024 axes gives the simultaneous genuine prices
\[
 E_6^2\le12L_{24}(E_6+2T_0),\qquad 2T_1\le8(E_6+2T_0).
\]
These do not assert vanishing of \(T_0\), nor do they settle the no-016/no-026 face. Run \`python -I verify.py\`. The verifier uses no network, floating point or third-party packages.

Independent cold replay reproduced both exact 196 projectors, all eight star-level counts, orthogonal caps, and the complete 51,450 + 1,176 thirteen-line rejections; exit 0.
