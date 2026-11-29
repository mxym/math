# Sparse word-phase compensation and rigidity of commuting dilations

Two quantitative limitations on the ordered-word model of [commuting Pauli dilations](FactorOrderedPauliCommutingDilation.md). Write \(G\) for the strictly lower-triangular commutation matrix in written algebraic gate order, \(r=\operatorname{rank}_{\mathbb F_2}G\), \(R=\operatorname{row}(G)\), and \(D=2^r\). Let \(Q_j\) be arbitrary ancillary Hermitian involutions with the required commutation signs, \(W(a)=Q_1^{a_1}\cdots Q_m^{a_m}\), and \(h(a)=\langle\phi|W(a)|\psi\rangle\) for unit vectors \(\phi,\psi\).

1. A correction by a phase function with a small ordinary Walsh support cannot both remove exponentially small normalization and keep that support polynomial. If \(h=\lambda f\), where \(f\) has uniform \(L^2\) norm one and Walsh support \(S\), then
   \[
   |\lambda|^2\le \max_{\beta}|S\cap(\beta+R)|/D\le |S|/D .
   \]
   A robust form is given below. For a quadratic sign phase \(f=(-1)^q\) this tradeoff has an explicit sharp formula, achieved by a Pauli ancillary realization.
2. For the unchanged constant case \(h=\lambda\ne0\), every such realization contains the same \(D\)-dimensional canonical acting subspace, even when the normalization is suboptimal. If \(\alpha=\sqrt D\,|\lambda|\), one can align the canonical input and terminal vectors with the actual ones to within Euclidean distance \(\sqrt{2(1-\alpha)}\) each. At optimum, the two vectors lie exactly in this subspace and the word dynamics they use is canonical up to isometry and overall phase.

All bounds are for **wordwise** amplitude compensation. The count here is not a lower bound on the Fourier support of the final probability after different selector words have combined. A reference normalization for a nonconstant \(f\) is not itself a Born probability of executing the desired source circuit. Neither assertion precludes output-specific recompilation or deterministic simulation by other means.

## 1. Sparse compensation and a sharp quadratic formula

Use uniform Fourier normalization, \(\widehat h(b)=\mathbb E_a(-1)^{b\cdot a}h(a)\). Write \(F_b=\mathbb E_a(-1)^{b\cdot a}W(a)\psi\) for the vector coefficients, so \(\widehat h(b)=\langle\phi|F_b\rangle\). As shown in [the correction-space note](FactorCommutingOutcomeCorrections.md), the cocycle identity
\[
 W(a)W(t)=(-1)^{a^TGt}W(a+t)
\]
gives
\[
 \|F_b\|^2=2^{-m}\sum_{t\in\ker G}(-1)^{b\cdot t}\langle\psi|W(t)|\psi\rangle
          =D^{-1}\langle\psi|\Pi_{b+R}|\psi\rangle ,
\]
where the \(\Pi\)'s are the orthogonal character projectors of the ordinary representation restricted to \(\ker G\). Thus the mass on any \(S\) is at most its largest within-coset fraction. Bessel's inequality then bounds the \(L^2\) norm squared of the scalar projection of \(h\) onto \(S\) by this same fraction.

More generally suppose \(\|h-\lambda f\|_2\le\epsilon|\lambda|\), and \(f\) has at most \(\delta^2\) of its squared Fourier norm off \(S\), with \(\|f\|_2=1\). The projection of \(h\) onto \(S\) has norm at least \((\sqrt{1-\delta^2}-\epsilon)|\lambda|\). When this coefficient is positive, the upper bound on \(|\lambda|^2\) is the largest coset fraction divided by \((\sqrt{1-\delta^2}-\epsilon)^2\). In particular, for a given word presentation with superlogarithmic \(r\), inverse-polynomial reference squared scale and polynomially many exactly compensating characters cannot both hold. This is a separate condition from the cost of the final observable's character retrieval.

Now let \(q:\mathbb F_2^m\to\mathbb F_2\) have degree at most two, with \(q(0)=0\) (a constant sign is absorbed into \(\lambda\)). Define its polarization \(A\) by
\[
 q(a+t)+q(a)+q(t)=a^T A t .
\]
Then \(A\) is symmetric alternating. The rephased projective representation \(W_q(a)=(-1)^{q(a)}W(a)\) has cocycle \((-1)^{a^T Ht}\), \(H=G+A\). Apply the same vector Fourier formula to this projective family, which is valid directly by the cocycle and does not require \(W_q\) itself to be in the originally stated ordered-word normal form. The constant matrix element of \(W_q(a)\) is bounded by \(2^{-\operatorname{rank}H/2}\).

This is achievable. Factor \(H=Z^T X\) in rank dimension, and take \(Q_i=(-1)^{q(e_i)}X^{x_i}Z^{z_i}\). There is no diagonal conflict because \(H_{ii}=0\), and the commutator symmetries match because \(H+H^T=G+G^T\). The normal-order sign of an ordered word in these \(Q_i\) is
\[
 (-1)^{\,\sum_i q(e_i)a_i+\sum_{i<j}H_{ij}a_i a_j}
 =(-1)^{q(a)},
\]
as \(G_{ij}=0\) in the upper triangle. A matrix element from all zero to all plus attains exactly \(2^{-\operatorname{rank}H/2}(-1)^{q(a)}\).

The ordinary Walsh support of \((-1)^q\) has exactly \(2^{\operatorname{rank}A}\) terms. Indeed its autocorrelation in translation \(t\) vanishes off \(\ker A\) and is \((-1)^{q(t)}\) on the kernel; there \(q\) is linear, so the squared Fourier coefficients are uniform on one coset of the annihilator of the kernel. Therefore the product of the character count and the inverse reference squared scale is at least
\[
 2^{\operatorname{rank}A+\operatorname{rank}(G+A)}
       \ \ge\ 2^{\operatorname{rank}G}.
\]
For a sharp family let \(m=2k\) and use alternating \(X,Z\) axes in written order. Then \(r=m-1\) since every strict subdiagonal entry equals one. Choose \(H_{ij}=1\) whenever row \(i\) is a \(Z\) slot and column \(j\) an \(X\) slot (and zero otherwise), so \(\operatorname{rank}H=1\) and \(A=G+H\) is alternating. After sorting the slot types, its off-diagonal block is a \(k\)-by-\(k\) strict upper staircase of ones, of rank \(k-1\); hence \(\operatorname{rank}A=m-2\). This attains the product bound. The original alternating one-qubit circuit itself is easy by other methods.

## 2. Canonical invariant block of any nonzero constant-amplitude realization

Assume \(h(a)=\lambda\ne0\) for all \(a\), and absorb one phase of \(\phi\) so \(\lambda>0\). The vector \(F_0\) has overlap \(\lambda\) with \(\phi\), and \(\phi\) annihilates all \(F_b\) with \(b\ne0\). On the Hilbert space with orthonormal basis \(\{|b\rangle:b\in R\}\), define
\[
 K_i|b\rangle=(-1)^{b_i}|b+g_i\rangle,
 \qquad g_i=G_{i,*}.
\]
This is exactly the action of the canonical Pauli realization in its ancillary X-outcome basis, labeling outcome \(v\) by \(b=X^Tv\) when \(G=Z^TX\). Let \(J\) have the columns \(J|b\rangle=\sqrt{D}F_b\) for \(b\in R\). The ordered cocycle gives \(Q_iF_b=(-1)^{b_i}F_{b+g_i}\), so \(Q_iJ=JK_i\).

The rows \(g_i\) generate \(R\). Acting on \(\phi\) by products of \(Q_i\) and readjusting the resulting signs gives unit vectors \(\phi_b\) with
\[
  \langle\phi_b,J|c\rangle\rangle=\alpha\,\mathbf{1}_{b=c},
          \qquad \alpha=\sqrt{D}\lambda>0 .
\]
Thus \(J\) is injective. Let \(J=L M\) be its polar decomposition, with \(L\) an isometry and \(M=(J^\dagger J)^{1/2}\) positive definite. Since each \(Q_i\) is unitary, \(J^\dagger J\) commutes with every \(K_i\); so does \(M\), giving \(Q_i L = L K_i\). The range of \(L\) is invariant, and the canonical \(D\)-dimensional action is present for any nonzero scale, independently of the ancillary dimension. This proof uses no irreducibility assertion.

Let \(s_1,\ldots,s_D>0\) be the eigenvalues of \(M\) and \(\bar s\) their mean. Parseval gives \(D^{-1}\|J\|_{\rm HS}^2=\sum_{b\in R}\|F_b\|^2\le1\). If \(\Phi\) has columns \(\phi_b\), then \(J^\dagger\Phi=\alpha I\) and \(L^\dagger\Phi=\alpha M^{-1}\). As the \(\phi_b\) are unit, \(D^{-1}\sum_i s_i^{-2}\le\alpha^{-2}\). Jensen's inequality and the upper bound on the mean squares show
\[
 \alpha\le\bar s\le1 .
\]
The canonical input vector is \(\psi_0=D^{-1/2}\sum_{b\in R}|b\rangle\). By Parseval the average squared distance of the two word orbits is
\[
 \mathbb E_a\|W(a)\psi-L K(a)\psi_0\|^2
 = 2-\frac{2}{D}\operatorname{Tr}M
 =2(1-\bar s)\le2(1-\alpha),
\]
where \(K(a)\) is the analogous ordered word of the \(K_i\). Each summand equals \(\|\psi-L\psi_0\|^2\) by the intertwining. To bound the terminal vectors, \(\langle\phi|J=\alpha\langle0|\) yields \(\langle\phi|L|0\rangle=\alpha\langle0|M^{-1}|0\rangle\). Transitive signed permutations \(K_i\) show all diagonal entries of \(M^{-1}\) are equal; their common value is \(D^{-1}\sum_i s_i^{-1}\ge1/\bar s\ge1\). Hence \(\|\phi-L|0\rangle\|^2\le2(1-\alpha)\). At \(\alpha=1\) the two approximations are exact and the occupied word orbit equals the canonical one up to an isometric embedding.

On prior context, cocycle-twisted unitary representations and their central extensions are classical (see e.g. Prasad and Vemuri, [arXiv:0803.2921](https://arxiv.org/abs/0803.2921)); here the normalization and rigidity refer to a specific ordered circuit and its one matrix coefficient, not an irreducibility claim or a new Stone–von Neumann theorem.

Finite replay: run python3 verify_factor_commuting_gauge_rigidity.py (normal mode, with the original dilation checker in the same directory). It checks arbitrary lower-triangular binary cocycles with random quadratic rephasings, explicit sharp alternating families, and nonoptimal coherent states whose Fourier orbit columns need not be orthogonal before taking their polar factor.
