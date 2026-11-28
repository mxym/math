# Half-rank rigidity across dyadic coefficient fibers

A nonconstant rational dyadic negacyclic operator cannot be made low-rank by changing its diagonal. The sharp universal lower bound is half the ambient dimension, even when the replacement diagonal is real. More generally, changing arbitrary full blocks on any prescribed dyadic coefficient fibers gives a dichotomy: the operator is already block diagonal on these fibers, or every such change leaves rank at least half. The proof identifies a single invertible cross block, not a count of small minors. Its arithmetic norm also gives a certificate for numerical rank.

This is elementary structure of completely supplied operators and block charts. It is not a statement about arbitrary sparse perturbations, lattice search, or any cryptographic system.

## 1. Exact and numerical statements

Let \(n=2^k\), \(k\ge1\), and let \(P_n\) be the signed shift on the ordered coefficient basis \(1,X,\ldots,X^{n-1}\) with \(X^n=-1\). Give a matrix \(Q\in\mathbb Q^{n\times n}\) commuting with \(P_n\). Equivalently \(Q\) represents multiplication by a supplied
\(\alpha=\sum_{j=0}^{n-1}a_j\zeta^j\) in \(K=\mathbb Q(\zeta)\), \(\zeta\) of order \(2n\), since 1 is a cyclic vector for \(P_n\).

For a dyadic divisor \(G\mid n\), partition the coefficient axes into their residues modulo \(G\). A \(G\)-fiber matrix is any real matrix \(D\) with
\(D_{ij}=0\) for \(i\not\equiv j\pmod G\); there is no constraint inside its blocks. In particular \(G=n\) means arbitrary real diagonal matrices. The notation \(D\) here is a replacement matrix, not a width parameter.

**Theorem A.**
- If \(\alpha\in\mathbb Q(\zeta^G)\), then \(Q\) is itself a \(G\)-fiber matrix, so the minimum of \(\operatorname{rank}(Q-D)\) is zero.
- Otherwise \(\operatorname{rank}(Q-D)\ge n/2\) for every \(G\)-fiber matrix \(D\). The bound is sharp as a universal constant, even when both \(Q,D\) are rational symmetric positive definite and \(Q-D\) is positive semidefinite, for every \(n\ge4\) and \(2\le G\le n\).

Thus every rational nonscalar negacyclic operator is at diagonal rank distance at least \(n/2\). This sharpens the elementary \(n/3\) bound of [the earlier theta frontier, §4](https://github.com/mxym/math/blob/153d8c289ae9d8b52c67a9bcbae3e8d17b1429c2/research/euclidean-tensor-geometry/theoretical-cryptography/low-rank-shifted-theta-frontier.md), which assumes the diagonal rational and does not give numerical rank.

To specify the quantitative certificate in the nontrivial case, let \(g=\gcd(n,\{j>0:a_j\ne0\})\), a dyadic divisor of \(n\). Set \(d=n/g\), \(\eta=\zeta^g\), and
\[
 L=\mathbb Q(\omega),\quad \omega=\eta^2,\quad h=d/2,
 \qquad \alpha=A+\eta B,\qquad
 B=\sum_{\ell=0}^{h-1} b_\ell\omega^\ell\ne0 .
\tag{1}
\]
Thus \(g<G\); the \(b_\ell\) are the odd-index coefficients in the \(\eta\)-power basis of \(\alpha\). Let \(\sigma_1,\ldots,\sigma_h\) be the embeddings of \(L\) into \(\mathbb C\), let \(M\) be any upper bound on \(\max_i|\sigma_i B|\) (for example \(\sum_\ell|b_\ell|\)), and put
\[
          V=\sum_\ell b_\ell^2,\qquad
          \mu=|N_{L/\mathbb Q}(B)|^{1/h}.
\tag{2}
\]
Write \(\operatorname{rank}_\epsilon(T)=\#\{i:s_i(T)>\epsilon\}\), with singular values in the Euclidean coefficient norm; equivalently the least achievable rank at operator-norm error at most \(\epsilon\).

**Theorem B.** For all real \(G\)-fiber \(D\) and \(\epsilon\ge0\),
\[
   \operatorname{rank}_\epsilon(Q-D)\ge
                     g\,\#\{i:|\sigma_i B|>\epsilon\}.        \tag{3}
\]
At the first crossing cut \(G=2g\), equality is achievable in (3) for every \(\epsilon\). If \(Q\) is symmetric positive definite, an achiever \(D\) can also be positive definite. At finer cuts the bound remains valid, but equality need not follow from this construction.

In particular for \(0<\epsilon<M\),
\[
 \frac{2}{n}\operatorname{rank}_\epsilon(Q-D)\ \ge\
   \max\left\{0,\ \frac{V-\epsilon^2}{M^2-\epsilon^2},
                    \ \frac{\log(\mu/\epsilon)}{\log(M/\epsilon)}\right\}.
\tag{4}
\]
If \(B_0\) is any positive common denominator of the \(b_\ell\), one may replace \(\mu\) by \(1/B_0\). For example if \(MB_0\le n^C\) and \(\epsilon=B_0^{-1}n^{-c}\) with \(c>0\), the lower bound is at least \(nc/[2(c+C)]\). In (3) the entire \(n/2\) is retained whenever \(\epsilon\) is below the smallest absolute conjugate of \(B\); a purely arithmetic sufficient cutoff is \(\epsilon<\mu^h/M^{h-1}\).

The same conclusions persist under a separately certified spectral perturbation: if \(\|Q-\widetilde Q\|_{\mathrm{op}}\le u\), the right sides at tolerance \(\epsilon+u\) apply to \(\operatorname{rank}_\epsilon(\widetilde Q-D)\). This statement needs a certificate and does not claim that an arbitrary near-commuting real operator is close to such a bounded-height rational one.

## 2. One cross block explains all the bounds

The degree of \(K\) is \(n\), and \(\mathbb Q(\zeta^G)\) is spanned over \(\mathbb Q\) by the powers with exponents multiples of \(G\) smaller than \(n\). Consequently \(\alpha\) is in this subfield exactly when every active positive exponent is a multiple of \(G\), by uniqueness of coefficient coordinates. In that case multiplication preserves each fiber \(\zeta^i\mathbb Q(\zeta^G)\) as asserted. The scalar case is included.

Otherwise \(g<G\), and the first active quadratic step is
\(\mathbb Q(\eta)=L\oplus\eta L\). The original coefficient basis first splits, by residues modulo \(g\), as the disjoint sum of \(g\) copies of the \(\eta\)-power basis on \(\zeta^i\mathbb Q(\eta)\). Multiplication by \(\alpha\in\mathbb Q(\eta)\) preserves these copies and is the same multiplier in each copy. Within each copy split the powers of \(\eta\) into even columns \(L\) and odd rows \(\eta L\). The cross block of \(Q\) from these even columns to odd rows is **multiplication by \(B\) on \(L\)**, because \(\alpha z=Az+\eta Bz\) for \(z\in L\).

Now collect all the selected even columns and odd rows across the \(g\) copies. These are \(n/2\) columns and \(n/2\) rows. The cross block of \(D\) is zero on all of them: because \(2g\mid G\), an even exponent quotient at one residue modulo \(g\) cannot be congruent modulo \(G\) to an odd exponent quotient at any residue. More explicitly, each selected column index is in \([0,g-1]\) modulo \(2g\), and each selected row index is in \([g,2g-1]\) modulo \(2g\). With compatible row/column reorderings, the resulting submatrix of \(Q-D\) is
\[
       \underbrace{T_B\oplus\cdots\oplus T_B}_{g\ {\rm copies}},
       \qquad T_B z=Bz\text{ on }L.
\tag{5}
\]
Since \(L\) is a field and \(B\ne0\) (there is an odd active coefficient), \(T_B\) is invertible. This proves Theorem A's lower bound, over the reals as well as over the rationals.

In the ordered basis \(1,\omega,\ldots,\omega^{h-1}\), the matrix \(T_B\) is the polynomial in the signed shift with coefficients \(b_\ell\), because \(\omega^h=-1\). That shift is unitary over \(\mathbb C\), with distinct eigenvalues \(e^{(2j+1)\pi i/h}\), \(0\le j<h\). Thus \(T_B\) is normal with singular values exactly \(|\sigma_i B|\). Equation (3) follows from singular-value monotonicity under restriction to rows and columns: truncating a rank-\(r\) approximation gives an approximation of rank at most \(r\) at no larger operator error, so no cross-block singular values are lost from the certificate.

The product of the \(h\) singular values is \(\mu^h\), and their mean square is \(V\). The latter is Parseval on the odd-root grid (the modulation of the ordinary Fourier matrix by the fixed \(e^{\pi i\ell/h}\) does not change orthogonality). If a fraction \(\tau\) of those singular values exceeds \(\epsilon\), these two quantities are at most \((\epsilon^{1-\tau}M^\tau)^h\) and \((1-\tau)\epsilon^2+\tau M^2\), respectively. Rearranging proves (4). As \(B_0B\) is a nonzero algebraic integer the absolute value of its norm is an integer at least one, which gives the advertised denominator-only substitute for \(\mu\). Bounding all but a minimum singular value by \(M\) also gives the cutoff \(\mu^h/M^{h-1}\). The perturbation statement is the triangle inequality applied to any rank-\(r\) approximation of \(\widetilde Q-D\).

The certificate is explicit in the coefficients, not an existence test using unknown spectral data. In particular \(g,b_\ell,V,B_0\) have polynomial bit computation in the explicit list; the norm is the determinant of the fixed \(h\)-dimensional multiplication matrix (or a polynomial resultant). To use the logarithm bound with rational-only finite numbers, a putative rank-\(r\) approximation at error \(\epsilon\) must satisfy the equivalent necessary product inequality \(\mu^{n/2}\le\epsilon^{n/2-r}M^r\) whenever \(r<n/2\) and \(0<\epsilon<M\).

## 3. An exact numerical formula at the first crossing cut

Suppose \(G=2g\). In each copy, the two fibers are exactly its even and odd subspaces, and the two crossed blocks of \(Q\) are \(T=T_B\) from even to odd and \(P_h T\) from odd to even (multiplication by \(\omega B\)). Let \(\Pi\) be the real orthogonal spectral projection of \(T^{\mathsf T}T\) onto eigenvalues \(>\epsilon^2\). It commutes with \(T\) and \(P_h\), since \(T\) is normal and \(P_h\) commutes with both \(T,T^{\mathsf T}\). Write \(T_0=T\Pi\). Its rank equals \(\operatorname{rank}\Pi\). There is a real rank-\(\operatorname{rank}\Pi\) completion of the two truncated crossed blocks, for instance
\[
 L=\begin{pmatrix}\Pi\\ T_0\end{pmatrix}
                      \begin{pmatrix}\Pi & P_hT_0\end{pmatrix}.
\]
Its lower-left block is \(T_0\) and its upper-right is \(P_hT_0\). Take \(D\) so that each diagonal block of \(Q-D\) agrees with that of \(L\), allowed because the chart cuts at exactly \(2g\). The residual \(Q-D-L\) then has zero diagonal blocks and its two crossed blocks \(T-T_0\) and \(P_h(T-T_0)\) have norm at most \(\epsilon\). The whole residual has norm at most \(\epsilon\) because it maps the two orthogonal input subspaces into opposite orthogonal output subspaces. Taking direct sums over the copies attains (3).

For symmetric positive definite \(Q\), use a symmetric completion: write a thin singular value decomposition \(T_0=U\Sigma V^{\mathsf T}\) with \(\Sigma>0\) in the retained coordinates, and use
\[
         L=-\begin{pmatrix}V\\-U\end{pmatrix}
                  \Sigma\begin{pmatrix}V^{\mathsf T}&-U^{\mathsf T}\end{pmatrix}.
\]
Its two crossed blocks are \(T_0,T_0^{\mathsf T}\), and each diagonal block is negative semidefinite; thus \(D\) is positive definite since these blocks are subtracted from the positive principal blocks of \(Q\). The residual has the same cutoff \(\epsilon\). In particular for \(G=2g\), the exact minimum rank at \(\epsilon=0\) equals half for every crossing multiplier, not merely for a worst case.

## 4. Positive definite sharp examples at every cut

Take first \(2\le G\le n/2\), and set \(g=G/2\), \(d=n/g\ge4\), \(\eta=\zeta^g\). Choose \(Q\) as multiplication by \(c+\eta+\eta^{-1}\), with any rational \(c>2\). It is real symmetric since the signed shift is orthogonal, and positive definite because the norm of its nonconstant part is at most 2. In each copy at residues modulo \(g\), the nonconstant part is supported across the even/odd split: \(\eta^{-1}=-\eta^{d-1}\) and both exponents are odd. Its block form is
\[
          Q=\begin{pmatrix} cI&T^{\mathsf T}\\T&cI\end{pmatrix}
\]
within each copy, with \(T=T_B\) invertible by (5). Choose \(D\) with even block \((c+1)I\) and odd block \(cI+TT^{\mathsf T}\) in each copy. These are exactly legitimate separate fibers modulo \(G=2g\). They are rational symmetric positive definite. Then
\[
          Q-D=\begin{pmatrix}-I&T^{\mathsf T}\\T&-TT^{\mathsf T}\end{pmatrix}
\]
has a zero Schur complement at its upper-left block, and rank exactly half within the copy. Summing the copies gives \(n/2\).

For \(G=n\), take \(g=n/4\), \(d=4\), so \(B=1-\omega\) with \(\omega^2=-1\). Multiplication by \(B\) in the ordered basis \(1,\omega\) satisfies \(TT^{\mathsf T}=2I\). The same construction therefore has \(D\) diagonal, and the same exact rank. When \(n=2\), there is no rational nonscalar symmetric matrix commuting with \(P_2\); without symmetry the rational multiplier \(\alpha=\zeta\) attains half-rank with \(D=\operatorname{diag}(1,-1)\).

One can prescribe the sign of the rank-half correction as well. The displayed correction has negative-semidefinite sign. With \(c>4\), instead take \(D\) with blocks \((c-1)I\) and \(cI-TT^{\mathsf T}\). Both are positive definite since \(\|T\|_{\mathrm{op}}\le2\). The difference is now \(\begin{pmatrix}I\\T\end{pmatrix}\begin{pmatrix}I&T^{\mathsf T}\end{pmatrix}\), positive semidefinite of the same rank; in the special \(G=n\) construction these replacement blocks are still diagonal.

The rational-field hypothesis cannot simply be omitted. Over \(\mathbb R\), commuting with \(P_n\) permits the real orthogonal projector onto a single conjugate pair of modes. It is a symmetric rank-two matrix; adding \(cI\) with \(c>0\) makes it positive definite and subtracting the diagonal \(cI\) restores rank two. The cross block in the proof relies on the multiplier lying in a field over the base of its coefficients, not just on real shift symmetry.

## 5. The algebraic mechanism beyond dyadic cyclotomy

The exact part only needs a power-basis extension \(K=F(\eta)\) whose monic minimal polynomial is \(X^n-a\) with \(n\) a power of two. For each dyadic divisor \(g\mid n\), independence of the power basis gives \([F(\eta^g):F]=n/g\); at the first active quadratic step group even columns and odd rows exactly as in (5). The same zero-or-half-rank conclusion holds for fiber matrices with coefficients in any extension field of \(F\): the determinant in (5) is nonzero in \(F\), so remains nonzero. This formulation does not assert normality, a unit-circle singular spectrum, or a positive definite example over general \(F\).

There is also a direct module version. For a supplied matrix of multipliers on \(K^t\), take the first active level \(g\) over all entries, and use block charts that do not mix coefficient residues modulo \(G\), even if copies mix freely within each residue. If the off-parity multiplier matrix \(B\in M_t(L)\) in (1) has rank \(\rho\) over \(L\), its cross-block rank over \(F\) is \(g[L:F]\rho=n\rho/2\). This is the resulting certificate; one must not replace \(\rho\) by \(t\) without a nonsingularity hypothesis. The proof is simply (5) interpreted as multiplication of \(L^t\), and dimension multiplication under restriction of scalars.

## Prior scope

- [Dvir–Liu, Fourier and Circulant Matrices are Not Rigid](https://theoryofcomputing.org/articles/v016a020/) treats rigidity under arbitrary sparse entry changes, a different question. The cross fiber here has to remain untouched. The present result says nothing about the cost of general sparse changes.
- [Deaett–Meyer, The minimum rank problem for circulants](https://arxiv.org/abs/1511.07920) varies the nonzero off-diagonal weights of a graph with a fixed zero pattern. Here all off-fiber entries are fixed by one rational multiplication operator.
- This note improves the exact bound of the earlier theta frontier to the sharp constant, extends it to real fiber replacements, and provides numerical obstructions and an exact first-cut numerical-rank formula. It is a criterion for the applicability of a forward decomposition chart, not a computational-hardness claim about a distribution or cryptographic system.

The companion finite checker verifies the extracted cross submatrix, determinant denominator bound, Parseval identity, numerical crossing counts at small degrees, and the sharp positive-definite examples by exact rational arithmetic. These are finite audits, not replacements for the field proof.
