# A dimension-minimal qutrit operator system that self-activates on two uses

This note concerns **one-shot zero-error quantum capacity**. It does not assert superactivation of the regularized capacity or of one-shot zero-error classical capacity.

For a complex operator system \(S\subseteq M_d\) (a complex linear self-adjoint space containing \(I_d\)), let
\[
 \alpha_q(S)=\max\{\operatorname{rank}P:\ P\text{ is an orthogonal
 projection and }PSP=\mathbb C P\}.
\]
By [Knill–Laflamme](https://arxiv.org/abs/quant-ph/9604034), for a channel with Kraus operators \(L_i\), the graph \(S=\operatorname{span}_{\mathbb C}\{L_i^*L_j\}\) has one-shot zero-error quantum capacity \(\log_2\alpha_q(S)\). Graphs of tensor products are tensor products of graphs.

[Shcherbakov, arXiv:2611.34040v1](https://arxiv.org/abs/2611.34040v1) already proves that the minimal input dimension for one-shot quantum superactivation is three. His construction uses dimension-four operator systems in \(M_3\). Here the graph dimension is reduced to three on both sides, proved optimal, and the construction is given by **two uses of the same explicitly realized channel**. The self-product description of the dimension-four construction follows already by swapping its last two basis vectors on one factor; we do not count that observation by itself as a new construction.

## 1. The family and the sharp anchored criterion

Use zero-based indices \(0,1,2\) and put
\[
 J=E_{01}+E_{10},\qquad
 H_{a,b}=
 \begin{pmatrix}
 0&0&0\\[1pt]0&a&b\\0&b&-a
 \end{pmatrix},\qquad
 S_{a,b}=\operatorname{span}_{\mathbb C}\{I_3,J,H_{a,b}\},
 \quad a,b\in\mathbb R,\quad a\ne0.
\]
The real matrices defining \(S_{1,1}\) are obtained by replacing the two separate generators \(E_{01},E_{10}\) in Shcherbakov's first graph by their sum. The graph dimension is exactly three.

**Theorem.** For every \(a\ne0\), \(\alpha_q(S_{a,b})=1\). The tensor graph \(S_{a,b}^{\otimes2}\) admits a two-dimensional anticlique containing \(|00\rangle\) if and only if \(|b|\ge|a|\). At \(|b|=|a|\) the unique two-dimensional anticlique with this prescribed anchor is
\[
 \operatorname{span}\left\{|00\rangle,\frac{|12\rangle+|21\rangle}{\sqrt2}\right\}.
\]
For \(|b|>|a|\) one may replace the second vector by
\[
 \frac{|12\rangle+e^{i\theta}|21\rangle}{\sqrt2},
 \qquad \cos\theta=\frac{a^2}{b^2}.
\]
No claim is made that there cannot be unanchored codes if \(|b|<|a|\), or that the maximal code size of the tensor graph is two.

**Single factor.** A rank-two scalar compression of \(J\) necessarily has scalar zero: interlacing of the eigenvalues \(-1,0,1\) puts that scalar at the middle eigenvalue. A two-dimensional plane on which the Hermitian form of \(J\) vanishes must contain \(e_2\). Indeed if its projection to \(\operatorname{span}\{e_0,e_1\}\) had dimension two, that whole two-space would be isotropic for the nonsingular restriction of \(J\), which it is not. Take a unit vector \(z\) of the code orthogonal to \(e_2\), so that \(z\in\operatorname{span}\{e_0,e_1\}\). Its expectation of \(H_{a,b}\) is \(a|z_1|^2\), while the expectation on \(e_2\) is \(-a\). These cannot agree for \(a\ne0\). Thus there is no rank-two code or any larger code.

**Necessity in the anchored tensor problem.** Write an orthonormal basis of the proposed plane as \(|00\rangle,w\). The zero off-diagonal compressions for \(J\otimes I,I\otimes J,J\otimes J\), and orthogonality to \(|00\rangle\), force \(w_{10}=w_{01}=w_{11}=w_{00}=0\). In order of the remaining sites \(02,12,20,21,22\) denote its amplitudes by \(\xi,\eta,\zeta,\omega,\nu\). All diagonal expectations other than \(I\otimes I\) must agree with those on \(|00\rangle\), which are zero for each of the other eight basis products. Those for \(H\otimes I,I\otimes H\) sum to
\[
 2b\,\operatorname{Re}\big((\bar\eta+\bar\omega)\nu\big)
       =a\big(|\xi|^2+|\zeta|^2+2|\nu|^2\big).
\]
From the lower \(2\times 2\) block of \(H\), its tensor expectation is
\[
 \begin{split}
 \langle w,(H\otimes H)w\rangle={}&
 -a^2(|\eta|^2+|\omega|^2)+a^2|\nu|^2
 +2b^2\operatorname{Re}(\bar\eta\omega)
 -2ab\operatorname{Re}\big((\bar\eta+\bar\omega)\nu\big)\\
 ={}&-a^2+2b^2\operatorname{Re}(\bar\eta\omega),
 \end{split}
\]
where the last equality uses the summed equation and \(\|w\|=1\). Hence
\[
 a^2=2b^2\operatorname{Re}(\bar\eta\omega)
       \le b^2(|\eta|^2+|\omega|^2)\le b^2.
\]
At equality these inequalities force \(\xi=\zeta=\nu=0\) and \(\eta=\omega\), proving the uniqueness claim.

**Sufficiency.** The proposed second vector is supported on \(12,21\) and has equal moduli. The two \(H\)-local diagonal expectations vanish, and \(H\otimes H\) has expectation \(b^2\cos\theta-a^2=0\). A \(J\) in either factor either annihilates each contributing input term or places it into a basis cell with an index zero; thus the remaining diagonal expectations vanish. For an off-diagonal element against \(|00\rangle\), any \(H\) kills that bra, whereas \(I,J\) in both factors only select cells with both indices in \(\{0,1\}\). These vanish against the same second vector. This checks every basis product.

## 2. Lower bounds on resources

Any \(d\ge3\) operator system of complex dimension at most two has \(\alpha_q\ge2\). If it is not scalar, self-adjointness writes it as \(\operatorname{span}\{I,H\}\) for one Hermitian \(H\). Take three orthogonal eigenvectors of \(H\) with eigenvalues \(h_1\le h_2\le h_3\). A unit linear combination of the first and third attaining expectation \(h_2\), together with the second eigenvector, gives a rank-two scalar compression. The case of coincident eigenvalues is included, by choosing any unit combination with the required expectation. This is also the elementary Hermitian case of higher-rank numerical ranges; see [Li–Poon–Sze](https://arxiv.org/abs/0706.1540).

For clarity, the already known exclusion of a qubit input with an arbitrary partner follows from [Shirokov–Shulman, Proposition 4(A),(B)](https://arxiv.org/abs/1309.2610). Here is the required rank-one-slice argument. If \(D_d\subseteq S\) is the full diagonal algebra in some basis, a code \(V:\mathbb C^k\to\mathbb C^d\otimes\mathbb C^m\) for \(S\otimes T\) obeys
\[
 V_j^*V_j=p_j I,\qquad V_j=(\langle j|\otimes I)V,\qquad \sum_j p_j=1
\]
by testing \(E_{jj}\otimes I\). For an index with \(p_j>0\), \(V_j/\sqrt{p_j}\) is an isometry, and testing \(E_{jj}\otimes B\), \(B\in T\), makes its range a rank-\(k\) code for \(T\). Conversely a code for \(T\) tensored with any first-space unit vector is a code for \(S\otimes T\). Thus \(\alpha_q(S\otimes T)=\alpha_q(T)\). Every nonscalar qubit graph contains such a \(D_2\), since a nonscalar Hermitian element and the identity span its diagonal algebra; a scalar graph already has positive capacity, so is not eligible as a zero-capacity factor. A one-dimensional input is also trivial.

Consequently every one-shot quantum superactivation factor has input dimension at least three and graph dimension at least three. In fact a three-dimensional graph with no rank-two code cannot lie in \(M_d\) with \(d\ge4\): apply the cited Li–Poon–Sze theorem for the rank-two numerical range to \(X+iY\) when \(S=\operatorname{span}\{I,X,Y\}\) for Hermitian \(X,Y\). Thus every activating factor with a three-dimensional graph has qutrit input. An isometric (single-Kraus) channel on such an input has a scalar graph and positive capacity, so each factor needs Choi rank at least two. The next section realizes \(S_{1,1}\) simultaneously at all these minima.

## 3. An explicit two-Kraus realization and a sharp output dimension at minimal graph dimension

Let \(H=H_{1,1}\) and \(B=J+i(H-I/4)\). Direct multiplication gives
\[
 \frac{49}{16}I-B^*B=
       \tfrac12(2,i,i)^{\mathsf T}(2,-i,-i).
\]
Set \(U=(4/7)B\), and let \(d=(4/(7\sqrt2))(2,-i,-i)\) be a row vector, so \(I-U^*U=d^*d\). The two matrices
\[
 V_0=\begin{pmatrix}I_3\\0\end{pmatrix},\qquad
 V_1=\begin{pmatrix}U\\d\end{pmatrix}
  :\mathbb C^3\to\mathbb C^4
\]
are isometries with \(V_0^*V_1=U\). The channel with Kraus operators \(V_0/\sqrt2,V_1/\sqrt2\) is trace preserving and has graph \(\operatorname{span}\{I,U,U^*\}=S_{1,1}\). The two Kraus operators are independent because their last rows differ with one nonzero, so the Choi rank is two. The exact arithmetic in the displayed identity and the two-use code has a small [companion check](verify_factor_qutrit_self_activation.py).

There is a simple general form of the output constraint. For a three-dimensional operator system \(S\subseteq M_n\), the smallest output dimension of any Choi-rank-two channel with graph exactly \(S\) is
\[
 n+\min_U\operatorname{rank}(I-U^*U), \tag{1}
\]
where the minimum is over contractions \(U\in S\) with \(S=\operatorname{span}\{I,U,U^*\}\). This set is nonempty: choose independent traceless Hermitian directions of \(S\), combine them as real and imaginary parts, then rescale. Scaling to operator norm one shows that the minimum defect rank is at most \(n-1\).

To prove the lower bound, let \(\Gamma:M_2\to M_n\) be \(B\mapsto V^*(I\otimes B)V\) for a minimal two-Kraus Stinespring isometry \(V\); its range is \(S\), so its kernel has complex dimension one. It contains a nonzero Hermitian matrix because the kernel is invariant under adjoint. That matrix must be indefinite: a nonzero positive semidefinite kernel element would, by positivity and its spectral decomposition, put a rank-one positive projection in the kernel. The image of such a projection is \(L^*L\) for a nontrivial linear combination of the two Kraus operators, impossible by their linear independence. The same reasoning excludes a negative semidefinite matrix.

Diagonalize this indefinite kernel element by a change of Kraus basis. If its diagonal entries are \(\lambda,-\mu\), \(\lambda,\mu>0\), then \(\lambda L_0^*L_0=\mu L_1^*L_1\) and \(L_0^*L_0+L_1^*L_1=I\). So both Kraus operators are positive scalar multiples of isometries \(V_0,V_1:\mathbb C^n\to\mathbb C^m\). Their cross term \(U=V_0^*V_1\) generates \(S\) with its adjoint and the identity, and
\[
 I-U^*U=V_1^*(I_m-V_0V_0^*)V_1
\]
has rank at most \(m-n\). Conversely, given such a contraction, factor its positive defect as \(D^*D\) with exactly \(\operatorname{rank}(I-U^*U)\) rows. The pair \(V_0=(I,0)^{\mathsf T},V_1=(U,D)^{\mathsf T}\) gives the required channel at output dimension \(n+\operatorname{rank}(I-U^*U)\). Kraus rank is two because a one-Kraus channel would have scalar graph. This proves (1).

In particular, a two-Kraus qutrit channel with graph dimension three and output dimension three would have \(U\) unitary in (1). Its graph would then lie in the diagonal algebra in an eigenbasis of \(U\), and dimension three makes it the entire diagonal algebra. Section 2 excludes it as an activating factor, even with an arbitrary partner. Output dimension below three is already impossible for a Choi-rank-two dimension-three graph, by the scaled isometries argument. Our output dimension four therefore is exact **at graph dimension three and Choi rank two**. No lower bound on output dimension four is claimed if these two resource constraints are lifted.

## Scope and prior work

The new claims are the jointly minimal graph size of the qutrit activation construction, the sharp anchored family criterion and its boundary uniqueness, and the output dimension at the minimal graph and Choi ranks, with the more general defect-rank formula. Shcherbakov's recent dimension-four system and his minimal input result are explicitly prior. Earlier [Shirokov–Shulman](https://arxiv.org/abs/1309.2610) already obtain minimal-environment realizations of arbitrary operator systems (Proposition 2 and Corollary 1), which in the present dimensions give output at most six; the explicit construction and lower bound sharpen the output cost at graph dimension three for an activating factor. This note does not claim the product code is maximal. The self-activation example has **positive regularized** zero-error quantum capacity (at least half a qubit per use by grouping pairs); hence it is not an example with vanishing regularized capacities on both factors.
