# Real and complex archimedean blocks: the exact generic rank

This note determines the generic rank of simultaneous symmetric and Hermitian metric restrictions for every number-field signature. Combined with primitive integral approximation, it gives the exact universal primitive isometric embedding threshold for variable archimedean metrics over *every* number field. The low-degree exceptions are genuine: a two-place parameter count need not be sufficient when the field has real places.

## 1. Rank formula and embedding statement

Let \((a,b)\) consist of the number of real places and the number of complex places (one for each conjugate pair of embeddings), with \(N=a+2b\ge1\). Fix \(r,d\ge1\) and set
\[
  D=d(d+1)/2,\qquad P=a\,r(r+1)/2+b\,r^2 .
\]
Given \(a\) real matrices \(X_i\in\mathbb R^{r\times d}\) and \(b\) complex matrices \(Y_j\in\mathbb C^{r\times d}\), take the real linear map into \(\operatorname{Sym}_d(\mathbb R)\) defined by
\[
 (A_i,H_j)\longmapsto
       \sum_i X_i^{\mathsf T} A_i X_i+
       \sum_j\operatorname{Re}(Y_j^*H_jY_j),
 \quad A_i\in\operatorname{Sym}_r(\mathbb R),\quad H_j\in\operatorname{Herm}_r(\mathbb C).
\tag{1}
\]
“Generic” means off the zero set of a nonzero real polynomial in these frame entries.

**Theorem 1.** For \(N\ge4\) the generic rank of (1) is \(\min(D,P)\). For \(N\le3\), the rank is \(D\) if \(d\le r\) and \(P\) if \(d\ge2r\), and the following table gives the generic **deficiency from \(D\)** when \(r<d<2r\). Write \(k=d-r\) and \(\ell=\max(0,2k-r)\).
\[
\begin{array}{c|r}
(a,b)& D-\text{generic rank}\\\hline
(1,0)&D-P\\
(2,0)&k^2\\
(0,1)&k(k+1)\\
(3,0)&\ell(\ell-1)/2\\
(1,1)&\ell(\ell+1)/2
\end{array}
\tag{2}
\]
These statements also hold for the indicated signature when only real/complex vector spaces, not a number field, are specified.

Let \(K\) be a number field of signature \((a,b)\), and let \(M=\mathcal O_K^r\). Equip its archimedean real vector space with the sum of independent positive real symmetric inner products at real places and real parts of independent positive Hermitian inner products at complex places. The metrics may depend on the source lattice. A primitive sublattice means primitive as a subgroup of the underlying free abelian group.

**Corollary.** Every real Euclidean \(d\)-lattice has a primitive isometric embedding into \(M\) with some such metric if and only if
\[
\begin{array}{c|l}
N=1,2 & r\ge d\\
N=3,\ (a,b)=(3,0)&2d\le3r+1\\
N=3,\ (a,b)=(1,1)&2d\le3r\\
N\ge4&D\le P .
\end{array}
\tag{3}
\]
In the positive cases with \(Nr>d\), the metrics can be taken arbitrarily close to a common scalar times the standard metrics in relative operator norm, with the common scalar unrestricted. In the negative cases the set of realizable input Grams has measure zero even if the embedding need not be primitive and the ambient module need not be free. This is an embedding theorem for a variable metric; it does not construct an orthogonal split or a cryptographic reduction.

## 2. Incidence calculation for \(N\ge4\)

For a symmetric \(Q\), annihilation of the image (1) under the trace pairing is given by \(X_i Q X_i^{\mathsf T}=0\) and \(Y_jQY_j^*=0\). After complexifying, \(Y_j\) and \(\overline{Y_j}\) become independent \(E_j,F_j\), so the latter equations are \(E_jQF_j^{\mathsf T}=0\). There is no complex conjugacy constraint in this dimension argument. A nonzero polynomial rank certificate over the complexified parameter coordinates gives a nonzero real polynomial in the original coordinates, and hence a generic rank statement over \(\mathbb R\).

Fix a complex symmetric \(Q\) of rank \(s\). For a single complex pair, the incidence codimension is
\[
 c_s=
 \begin{cases}
 rs-\lfloor s^2/4\rfloor,&s\le2r,\\
 r^2,&s\ge2r .
 \end{cases}
\]
This follows by putting \(Q=\operatorname{diag}(I_s,0)\), stratifying the first \(s\) coordinates of \(E\) by their rank \(u\), and summing \((r-u)(s-u)+ru\), minimized over \(0\le u\le\min(r,s)\). The first term is the determinantal codimension, and the second is the number of independent row conditions on \(F\).

For a real-place block, now over the complexified parameter space, the rows projected to the nondegenerate \(s\)-space span a totally isotropic \(u\)-space, so \(u\le\min(r,\lfloor s/2\rfloor)\). The dimension of the variety of these \(u\)-spaces is \(u(s-u)-u(u+1)/2\). One can see this by using a full-rank \(s\times u\) column frame \(T\) with \(T^{\mathsf T}QT=0\): the derivative of that Gram map is onto \(\operatorname{Sym}_u\) because \(T^{\mathsf T}Q\) is surjective on the \(s\)-space. Then pass from frames to spaces by subtracting \(u^2\). For a fixed isotropic \(u\)-space, the \(r\) rows spanning it have dimension \(ru\). The kernel coordinates of \(Q\) impose no equations. Thus the minimum incidence codimension is
\[
 \gamma_s=rs-\max_{0\le u\le\min(r,\lfloor s/2\rfloor)}
       \{u(s-u)-u(u+1)/2+ru\}.
\]
The expression maximized is increasing up to the indicated endpoint: its difference from \(u-1\) to \(u\) is \(r+s-3u+1>0\) there. It follows that
\[
 \gamma_{2t-1}=\gamma_{2t}=rt-t(t-1)/2\quad(1\le t\le r),
 \qquad \gamma_s=r(r+1)/2\quad(s\ge2r).
\]
This is a calculation for the *complex incidence variety*, not for real sums of squares with a fixed positive \(Q\).

The projective rank-\(s\) locus of \(Q\) has dimension \(s(2d-s+1)/2-1\): choose its radical and then the nondegenerate form on the quotient, up to scale. The excess of joint incidence dimension over parameter dimension is at most \(\Delta_s-1\), where
\[
 \Delta_s=\frac{s(2d-s+1)}2-a\gamma_s-bc_s .
\tag{4}
\]
Thus if all \(\Delta_s\le0\) there can be no nonzero generic projective kernel. If all \(\Delta_s\le D-P\) and \(D>P\), the dimension of the generic projective kernel is at most \(D-P-1\): strata with no dominant components do not contribute generically, and dominant components have this fiber dimension bound. The dimension bound on rank gives the reverse inequality.

Suppose \(d\ge2r\). For \(s\ge2r\), \(\Delta_s\le D-P\). For \(s\le2r\) the even and odd expressions in \(t\) are
\[
\begin{aligned}
 \Delta_{2t}
   &=t\big[2d+1-Nr-a/2+(N/2-2)t\big],\\
 \Delta_{2t-1}
   &=\Delta_{2t}-(d-2t+1)+b(r-t).
\end{aligned}
\]
They are convex quadratics since \(N\ge4\). For the even expression it suffices to check \(t=0,r\) (the value at zero is zero); for the odd expression check \(t=1,r\). At \(t=r\) the odd value is below the even value, and the even value is at most \(D-P\). At \(t=1\) the odd value is \(d-r(a+b)\). If \(D\le P\), then \(d\le r(a+b)\), since \(P\le(a+b)r^2\) and \(a+b\ge2\). If \(D\ge P\), the needed comparison is equivalent to \(d(d-1)\ge Nr(r-1)\). This follows from \(d(d+1)\ge Nr^2+ar\) when \(2d\le(N+a)r\); otherwise \(d>(N/2)r\), and
\[
 (Nr/2)(Nr/2-1)-Nr(r-1)=Nr^2(N/4-1)+Nr/2\ge0 .
\]
Thus all the required incidence bounds hold. This proves the exact generic rank for \(d\ge2r\).

For \(d<2r\) the parameter dimension already exceeds \(D\), and we give full-rank templates. When \(b\ge2\), use the two-complex-place case of the [CM rank theorem](primitive-hermitian-module-embedding.md), or its explicit overlapping signed pairings in §4. If \(b=1\), \(a\ge2\). In the complexified space, choose the two independent row spaces of that complex pair to be \(I\oplus U\) and \(I\oplus W\), where \(\dim U=\dim W=k=d-r\) and \(\mathbb C^d=I\oplus U\oplus W\); it is enough to discuss \(r<d\). The remaining \(Q\)'s then have only symmetric diagonal blocks \(Q_U,Q_W\). At two real places, restrict to the two \(k\)-blocks side by side, identifying both with the first \(k\) real output axes; at the second place scale the \(W\)-block by two. This gives the equations \(Q_U+Q_W=0\) and \(Q_U+4Q_W=0\), so both blocks vanish. If \(b=0,a\ge4\), it is enough to construct at \(d=2r\) and restrict to \(d\) columns, embedding \(Q\) by zero extension. On the two \(r\)-coordinate blocks \(U,W\), take two row spaces \(U,W\), then the graph of the identity and the graph of a diagonal matrix of distinct entries. The first two force \(Q\) to have only its off-diagonal \(r\times r\) block; the third makes that block skew-symmetric, and the fourth forces it to commute with the diagonal matrix. This forces zero. In all cases extra places may be ignored for the rank lower bound. If \(r\ge d\) a single place with a full-rank real restriction suffices. This completes Theorem 1 for \(N\ge4\).

## 3. Low-degree exceptional signatures

The one-real-place map has generic rank \(\min(D,r(r+1)/2)\), and the one-complex-place case is the [one-place CM calculation](primitive-hermitian-module-embedding.md). When \(r<d\le2r\), a generic independent pair of \(r\)-row spaces (two real places, or one complex place with its two row spaces after complexification) can be written
\[
 I\oplus U,\quad I\oplus W,\qquad \dim I=2r-d,\quad
 \dim U=\dim W=k .
\]
Vanishing on the two real restrictions leaves precisely the freely chosen cross-bilinear block \(U\times W\); vanishing on the one complex pair leaves only the two diagonal symmetric blocks on \(U,W\). These have dimensions \(k^2\) and \(k(k+1)\), respectively. This also agrees with the one-complex-place formula at \(d=2r\).

**Three real places.** The projection of the third row space onto \(U\oplus W\) is generic of dimension \(\min(r,2k)\). Restriction of the \(U\)- and \(W\)-covectors gives two \(k\)-dimensional subspaces of its dual, meeting in dimension \(\ell=\max(0,2k-r)\). The kernel of multiplication of linear forms on these two subspaces is the alternating tensors in their intersection. To see this, choose a basis of their intersection and extend it separately to the two subspaces. All pure products then correspond to distinct quadratic monomials except for the two orders of intersection pairs. It follows that precisely \(\ell(\ell-1)/2\) dimensions remain in the annihilator.

**One complex, one real.** For the remaining \(Q_U,Q_W\), the real block maps them by two injective congruences onto all symmetric tensors supported on two generic \(k\)-planes in \(\mathbb C^r\). Their intersection is exactly the symmetric tensors on the intersection of these \(k\)-planes (choose a basis adapted to the two spaces). That common support has dimension \(\ell\). Hence \(\ell(\ell+1)/2\) dimensions remain in the annihilator, giving the other low-degree cubic row in (2).

All these formulas give rank \(P\) at \(d=2r\) (including the one-place cases). Pad such a witness with zero columns to obtain the same rank for \(d>2r\); the metric-space dimension supplies the upper bound. When \(d\le r\), a single place with a real full-rank column frame supplies rank \(D\). This completes the low-field-degree claims.

## 4. Arithmetic transfer and scope

For (3), full generic rank is not only formally necessary. If it fails, choose any rational \(K\)-basis of the ambient module and any ordered \(d\)-frame of embedded lattice vectors. Its entries in \(K\) belong to a countable set; after fixing the frame the Gram lies in the proper real image (1). This proves the measure-zero assertion even over all module structures of the specified field and rank.

If (1) is onto for a template \(X_i,Y_j\), the identity-metric Gram is positive definite, or else the frame has a common real kernel vector contradicting surjectivity. By changing the columns by one invertible real matrix, make that Gram exactly the desired \(G\succ0\), retaining the full-rank metric map. A fixed nonsingular minor of the map stays nonsingular under small frame perturbations. A correction supported on those metric coordinates then recovers \(G\) exactly and tends to zero with the perturbation.

The real archimedean embedding is a linear isomorphism from real coefficient space in any integral basis of \(\mathcal O_K^r\). Use the explicit integer approximation from the [CM note, §3](primitive-hermitian-module-embedding.md): round a real frame to a rational matrix, take Smith normal coordinates, scale the integral diagonal by an integer \(h\), put ones on its superdiagonal and put \(e_1^{\mathsf T}\) in the extra row. The selected rows have unit determinant, giving a primitive integral frame whose divided version approaches the rational frame. The construction only needs \(Nr>d\), which holds in every positive case except \(N=1,r=d\), where the integral identity frame with metric \(G\) already suffices. In that equal-dimension exception, the near-scalar property is possible at every relative tolerance only for a lattice isometric to a scalar multiple of \(\mathbb Z^d\): the primitive frame is unimodular, so its determinant fixes the metric determinant. A sequence of near-scalar forms would then have bounded spectrum above and below, hence only finitely many integral frame choices are possible for the same target \(G\). Taking a constant subsequence forces exactly a scalar form. This proves the stated scope of the near-scalar assertion. For all other cases, use the nearby-metric correction above, then absorb the square of the common frame division factor into the metric. This permits all blocks arbitrarily close to a single common scalar times the identity as stated.

The pure real restriction dimension is related to [Carlini–Catalisano–Geramita, *Subspace arrangements, configurations of linear spaces and the quadrics containing them*](https://arxiv.org/abs/0909.3802), which computes the quadratic Hilbert function of generic linear-subspace arrangements. The all-real cases here are instances of that problem, not novelty claims about its solution. The mixed restrictions require complex cross-bilinear equations in the same incidence and have different cubic-field exceptional counts. For the Euclidean module model see [de Boer–Page–Toma–Wesolowski, §2.3](https://www.normalesup.org/~page/Recherche/Documents/articles/wcac.pdf). The conclusions concern variable Euclidean metrics at archimedean places, not fixed canonical rational embeddings, a uniform scale bound, an algorithm on unknown samples, or the complexity of Ring-LWE.

The finite checker tests exact modular witnesses on all low signatures and both sides of the \(N\ge4\) parameter threshold, the rank-stratum inequalities, and the two low-signature excesses. The finite data do not substitute for the general incidence proof.
