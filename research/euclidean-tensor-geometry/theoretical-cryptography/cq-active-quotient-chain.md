# Only the active quotient chain governs the joint quantum hashing window

For a finite module with a non-chain submodule lattice, it is not enough to replace its random linear hashing family with a two-universal family: different differences still collide at different rates. Nonetheless the exact joint second-order limit with quantum side information holds whenever the **entropy-active** quotients form a chain. Incomparable inactive quotients impose no additional second-order error. This extends the [chain-module theorem](cq-chain-quotient-window.md) to nonsplit and nonproduct sources on general finite modules, subject to a condition only on the minimizing quotients. Singular conditional states are allowed.

## 1. Statement

Let \(S\) be a finite unital ring, \(C\) a fixed finite nonzero left \(S\)-module, and \(\mathcal J\) its lattice of submodules. For a proper \(J\in\mathcal J\) put \(q_J=|C/J|\) and write \(\pi_J\) for the quotient. Take an arbitrary fixed finite-dimensional classical–quantum source \(\rho=\bigoplus_{x\in C}R_x\), \(R=\sum_xR_x\), \(\operatorname{Tr}R=1\); all side operators are on the support of \(R\). Define
$$
R_{J,a}=\sum_{\pi_Jx=a}R_x,\qquad
H_J(x)=\log R-\log R_{J,\pi_Jx},\qquad
h_J=\operatorname{Tr}\rho H_J .
$$
Logarithms of subnormalized blocks are extended by zero on null spaces. As usual \(h_J=H(\pi_J X\mid E)_\rho\). Let
$$
r_*=\min_{J\ne C}\frac{h_J}{\log q_J},
\qquad
\mathcal A=\{J\ne C:h_J=r_*\log q_J\}.
$$
Assume \(\mathcal A\) is a chain under inclusion; \(\mathcal J\) need not be. For \(n\) iid copies and integer \(k=k_n\ge0\), let \(A\) be a uniform \(k\times n\) matrix over \(S\), acting by left module combinations. This is an additive map even when \(S\) is noncommutative. Let \(D_n(A)\) be half the trace norm between its actual output–side state and the uniform output on \(C^k\) independent of the same side marginal.

**Theorem.** If \(k_n=nr_*+\sqrt n\,b+o(\sqrt n)\), let \(\Sigma_{IJ}=\frac12\operatorname{Tr}\rho\{H_I-h_I,H_J-h_J\}\) on the active set, \(G\sim N(0,\Sigma)\) (possibly singular), and
$$
\theta=\Pr\{\exists J\in\mathcal A:G_J<b\log q_J\}.
$$
At continuity thresholds, i.e. when replacing \(<\) by \(\le\) does not change this probability,
$$
\mathbb E_A|D_n(A)-\theta|\longrightarrow0,\qquad
\inf_A D_n(A)\longrightarrow\theta .
\tag{1}
$$
The lower bound in fact holds for every deterministic output function that descends to each active quotient. The infimum over all such functions also tends to \(\theta\). The upper bound uses uniform independent matrix entries. The result does not cover incomparable active quotients or non-iid input.

Two ingredients beyond the earlier chain-module theorem are needed. The first is an exact Fourier-sector decomposition with norm-bounded projections even when \(\mathcal J\) is not a chain. The second shows that an inactive sector is negligible after the active coherent filters, without having to commute an inactive projection through those filters.

## 2. Positive collision sectors for every finite module

Use operator-valued input blocks \(Z=(Z_x)_{x\in C^n}\), not necessarily Hermitian, and put \(D_A^{\rm lin}(Z)\) for aggregation by \(A\) minus uniform allocation of the total to \(C^k\). Let \(K=|C|^k\), \(K_J=q_J^k\). For any submodule \(J\), let \(E_J\) average a block family on \(C^k\) over translations by \(J^k\). It is a contraction for the sum of block trace norms. If \(\chi=(\chi_1,\ldots,\chi_k)\) is a character of the additive group \(C^k\), let \(J_\chi\) be the largest \(S\)-submodule of \(C\) contained in the common kernels of the \(\chi_i\). It exists because the sum of all such submodules is still contained in the common kernels. The Fourier multiplier of \(E_J\) is \(\mathbf1_{\{J\subseteq J_\chi\}}\).

Let \(\mu\) be the incidence Möbius function of \(\mathcal J\) and define
$$
M_J=\sum_{L\supseteq J}\mu(J,L)E_L .
$$
Its multiplier is \(\mathbf1_{\{J_\chi=J\}}\), and its sum-of-blocks trace-norm operator bound is at most \(B_J=\sum_{L\supseteq J}|\mu(J,L)|\), independent of \(n,k\). \(M_C\) is the constant projection and \(D_A^{\rm lin}\) removes it. Put \(m_J=\#\{\chi:J_\chi=J\}\le K_J\), and \(Z_{J,a}=\sum_{\pi_Jx=a}Z_x\).

**Exact sector identity.** For every proper \(J\) and any full-support unit-trace reference \(R\) on the given side space,
$$
K\,\mathbb E_A\sum_y
   \|R^{-1/2}(M_J D_A^{\rm lin}(Z))_y\|_2^2
   =m_J\sum_a\|R^{-1/2}Z_{J,a}\|_2^2 .
\tag{2}
$$
Here and below a product side marginal is denoted again by \(R\) where harmless. To verify (2), take the additive Fourier transform with no normalization in the forward sum and use Parseval. In the \(\chi\)-sector each off-diagonal pair contributes \(\mathbb E_A\chi(A(x-x'))\). One row lands uniformly on \(\sum_i S(x_i-x_i')\), since it is the image of a uniform additive group homomorphism. Row independence therefore gives exactly \(\mathbf1_{\{x-x'\in J_\chi^n\}}\). At fixed sector \(J\), the surviving Hilbert–Schmidt terms collect into a squared norm per input fiber, giving (2). The square root of the left side also bounds \(\mathbb E_A\|M_JD_A^{\rm lin}(Z)\|_1\), by weighted Cauchy–Schwarz and Jensen. The uniform deterministic bound
$$
\|M_JD_A^{\rm lin}(Z)\|_1\le 2B_J\sum_x\|Z_x\|_1
\tag{3}
$$
follows by the triangle inequality. Thus one may approximate the input differently in different sectors without a dimension- or block-count loss. This is a sector-wise statement, not just an upper bound for the aggregate second moment.

## 3. Active filters and their vector approximants

In this section \(R_x,R_{J,a},R\) denote the length-\(n\) blocks and marginal, with products understood. Pinch by \(R\), and denote the number of its distinct eigenvalues by \(v_n\), polynomial in \(n\). For \(J\in\mathcal A\), use on a fiber the same good projector as in the [chain proof, §2](https://github.com/mxym/math/blob/baaa7af20fc239ff2ef771fc3b572a80a23d5c21/research/euclidean-tensor-geometry/theoretical-cryptography/cq-chain-quotient-window.md): the nonpositive part of \(\bar R_{J,a}-e^{-t_J}R\). Take the product \(T=\bigoplus_x T_x\), coarsest on the left and finest on the right, of the active projectors at upper thresholds \(t_J^+\ge\log K_J+\gamma_n\), \(\gamma_n=(\dim E+3)\log(n+1)\). Only the active filters enter this product.

At active marginal-continuity thresholds the chain proof's ordered pinched vector limit applies to this subset: neither its conditional aggregation lemma nor its phase replacement requires that unrelated quotients form a chain. In particular for active normalized limits \(b_J^+\),
$$
\operatorname{Tr}\rho^{\otimes n}T\ \longrightarrow\ p^+,\qquad
\|T\sqrt{\rho^{\otimes n}}\|_2^2\ \longrightarrow\ p^+,\qquad
p^+=\Pr\{G_J\ge b_J^+\ (\forall J\in\mathcal A)\}.
\tag{4}
$$
Exactly what else we use from [§3 of that proof](https://github.com/mxym/math/blob/baaa7af20fc239ff2ef771fc3b572a80a23d5c21/research/euclidean-tensor-geometry/theoretical-cryptography/cq-chain-quotient-window.md#3-the-ordered-joint-pinched-central-limit) is the following approximant statement: for each \(\eta>0\), there is a finite linear combination \(V_n\) of centered **unpinched tensor phase words** with
$$
\limsup_{n\to\infty}\|(T-V_n)\sqrt{\rho^{\otimes n}}\|_2\le\eta .
\tag{5}
$$
The number of summands, coefficient bounds, and angles before dividing by \(\sqrt n\) can depend on \(\eta,\rho\) but not on \(n\). To recall why, approximate the individual good steps by fixed bounded trigonometric polynomials, choosing from finest to coarsest so the right-tail coefficients are fixed. In each product of such phases move the common pinching reference phase to the far left. Replace the numerator phases in the vector norm, using that finer unpinched phases preserve the unpinched current-fiber state exactly. This controls a current error by its marginal squared error. The pinched versus unpinched logarithm pair has mean absolute difference at most \(\log v_n+2\) in its eigenbasis coupling. This yields (5) and (4) without a joint spectral measure or faithful conditional states. Each unpinched word on an input block is the product of \(n\) identical one-site rules applied to the different letters; up to its scalar centering phase, every local unitary is \(I+O_\eta(n^{-1/2})\) in operator norm. The one-site logarithm extensions are fixed and bounded.

The converse only uses the active subset of tests. Use the spans of bad projectors over the fixed output quotient bins as in the chain proof's converse; for each \(J\in\mathcal A\) that test's ideal mass is at most \(e^{-\gamma_n}\). The output span contains the actual bad ranges and its rejection probability is bounded above by the squared ordered good norm. Thus (4) for lower active thresholds gives \(\liminf_n D_n(f)\ge 1-p^-\), uniformly over all active-quotient-compatible output maps. No inactive test is needed for this direction.

## 4. Why all inactive sectors vanish

In the direct bound decompose the input, writing \(\rho_n=\rho^{\otimes n}\),
$$
\rho_n=(I-T)\rho_n(I-T)^\dagger+T\rho_n+
                     \rho_nT^\dagger-T\rho_nT^\dagger .
\tag{6}
$$
The first term is positive; its contribution to the full centered aggregation distance is at most its trace, which tends to \(1-p^+\) by (4). We must show each other term has vanishing expected centered output trace norm. Use the sum of sector norms. At an active sector \(J\), the row/column factorization, nested aggregation and good threshold of the chain proof's §2.3 apply without change to the family \(Z_x=T_xR_xU_x^\dagger\) with \(U_x=I\) or \(T_x\). This gives \(\sum_a\|R^{-1/2}Z_{J,a}\|_2^2\le v_n e^{-t_J^+}\); by (2) the sector norm is \(O(\sqrt{v_ne^{-\gamma_n}})=o(1)\). The adjoint family is identical for trace norms, since \(M_J\) is a real combination of translations.

Now fix an inactive \(J\). Replace the occurrences of \(T\) in \(Z\) by \(V_n\) from (5), obtaining \(Z'_x=V_{n,x}R_x U_{n,x}^\dagger\) with \(U_n=I\) or \(V_n\). The total trace-norm approximation cost has limsup \(O(\eta)\): for the two-leg replacement use
$$
\|(T-V_n)\sqrt{\rho_n}\|_2
   \big(\|T\sqrt{\rho_n}\|_2+\|V_n\sqrt{\rho_n}\|_2\big),
$$
and the two norms in parentheses are at most \(2+\eta+o(1)\). This is important because the operator norm of \(V_n\) need not stay bounded as \(\eta\downarrow0\). Equation (3) transfers this cost into the \(J\)-sector with a constant independent of \(n,\eta\).

For the family \(Z'\) we will apply **one** extra good projection on its left, depending only on the output-collision fiber \(J\). A fixed auxiliary regularization handles singular source blocks without changing the input. At one site let \(p_x=\operatorname{Tr}R_x\) and
$$
\widetilde R_x=\frac{R_x+\varepsilon p_x R}{1+\varepsilon},\qquad
\widetilde R_{J,a}=\sum_{\pi_Jx=a}\widetilde R_x .
$$
This is a genuine cq state with the same side marginal and classical probabilities; \(\widetilde R_x\) is positive definite whenever \(p_x>0\). For a fixed phase word, every one-site unitary \(W_x\) satisfies \(W_x\widetilde R_xW_x^\dagger\preceq (1+O_{\eta,\varepsilon}(n^{-1/2}))\widetilde R_x\), by full-rank comparison and \(W_x=I+O_\eta(n^{-1/2})\). Zero blocks cause no problem. Taking tensor products and using \(R_x\preceq(1+\varepsilon)\widetilde R_x\) at one site, then applying weighted Cauchy–Schwarz to the fixed finite sum of phase words, gives for the original product blocks
$$
\sum_{\pi_Jx=a} V_{n,x}R_xV_{n,x}^\dagger
       \preceq F_n\,\widetilde R_{J,a}^{(n)},
\qquad F_n=M_\eta^2(1+\varepsilon)^n
                    \exp(O_{\eta,\varepsilon}(\sqrt n)).
\tag{7}
$$
Here \(M_\eta\) bounds the sum of absolute coefficients of the approximant. The regularization parameter is a fixed small positive number, not a change to the source or a singular limiting input.

Let \(\Delta_J=h_J-r_*\log q_J>0\), fix \(0<\xi_J<\Delta_J/3\), and use the auxiliary good projector \(P_{J,a}\) for the pinched \(\widetilde R_{J,a}^{(n)}\) at \(t_J=\log K_J+n\xi_J\), so \(t_J/n\to r_*\log q_J+\xi_J<h_J\). Write \(Q_{J,a}=I-P_{J,a}\). The probability of this bad projector under the regularized law is exponentially small with a fixed exponent independent of sufficiently small \(\varepsilon\). Here is a direct bound. For \(1<\alpha<2\) diagonalize the pinched block and common reference in each fiber:
$$
\sum_a\operatorname{Tr}\widetilde R_{J,a}^{(n)}Q_{J,a}
 \le e^{(\alpha-1)t_J}
       \sum_a\operatorname{Tr}
        \big(\overline{\widetilde R}_{J,a}^{(n)}\big)^\alpha
                                  (R^{(n)})^{1-\alpha}
 \le \exp\Big((\alpha-1)(t_J+nD_\alpha
         (\widetilde\rho_{J}\|I_{C/J}\otimes R))\Big).
\tag{8}
$$
The first inequality is the scalar spectral threshold. The second is the compression Jensen inequality for the operator-convex \(s^\alpha\), applied to the pinching, followed by multiplicativity of the unpinched trace; \(D_\alpha\) here is the Petz log trace divided by \(\alpha-1\), and \(\widetilde\rho_J\) is the one-site regularized quotient state. At \(\varepsilon=0\) the limit as \(\alpha\downarrow1\) is \(-h_J\). For a fixed sufficiently small \(\alpha-1>0\), continuity at \(\varepsilon=0\) gives (8) at most \(e^{-c_J n}\) for a constant \(c_J>0\) and all sufficiently small \(\varepsilon\). This argument applies even if the original blocks have a null space, since the reference is positive on its fixed support.

Choose \(0<\varepsilon\) small with \(\log(1+\varepsilon)<\min(\xi_J,c_J)/2\), for all inactive \(J\) if desired. Equation (7) and (8) show
\(\sum_x\|Q_{J,\pi_Jx}V_{n,x}R_x^{1/2}\|_2^2\le F_n e^{-c_Jn}=o(1)\).
Multiplying on the other leg and using Cauchy–Schwarz across \(x\) gives
\(\sum_x\|Q_{J,\pi_Jx} Z'_x\|_1=o(1)\), since \(\|U_n\sqrt{\rho_n}\|_2\) stays bounded. Thus (3) permits replacing \(Z'\) by \(P_{J,\pi_Jx}Z'_x\) in this one sector. For the latter family, the same block row/column bound as above now uses (7) and the auxiliary pinching inequality. Its squared row norm is at most \(F_n v_n e^{-t_J}\) after weighting by \(R^{-1/2}\), and the squared column norms sum to a bounded quantity. By (2), \(m_J\le K_J\), and the choice of \(\varepsilon\), its expected sector trace norm is
$$
O\big(\sqrt{F_n v_n e^{-n\xi_J}}\big)=o(1).
$$
For each fixed \(\eta\), all these limits hold despite the dependence of constants on the chosen approximation. The sole remaining limsup cost is \(O(B_J\eta)\), which vanishes as \(\eta\downarrow0\). This proves the inactive-sector claim. In particular we did not make a noncommuting insertion of all inactive filters into the coherent product \(T\).

There are finitely many sectors. Equations (4) and (6) yield the matching expected upper bound. For degenerate active thresholds use different upper and lower tests with limits \(b\log q_J+\epsilon\) and \(b\log q_J-\epsilon\) through marginal continuity points, as in the chain proof. This brackets the operation, not the norm of a noncommuting product. The continuity assumption in (1) lets \(\epsilon\) tend to zero. The deterministic lower bound and averaged upper bound then give (1).

## 5. A non-chain, nonproduct source covered by the theorem

Take \(C=S=\mathbb Z/4\mathbb Z\times\mathbb F_3\) as its own module. Use the two-active-quotient, noncommuting qubit construction of the [chain-module theorem, §5](https://github.com/mxym/math/blob/baaa7af20fc239ff2ef771fc3b572a80a23d5c21/research/euclidean-tensor-geometry/theoretical-cryptography/cq-chain-quotient-window.md#5-nonsplit-noncommuting-example) for the first coordinate \(X\). Append \(Y\in\mathbb F_3\) initially independent uniform, with the same side system. Its normalized entropy rate is one, greater than \(r_*\) for \(X\), so quotients involving \(Y\) have strict slack. Now make the conditional probability \(p(Y=y\mid X=x)\) a nonconstant small perturbation of \(1/3\), leaving the \(X,E\) law unchanged. Finite-dimensional entropy continuity and the finite strict slack keep every quotient involving \(Y\) inactive. The active \(\mathbb Z/4\mathbb Z\) quotients are unchanged, but \(X,Y\) are not independent, even given a trivial flag. The whole module has incomparable submodules. Equation (1) still holds, with the same genuinely two-dimensional, positively correlated Gaussian law as for \(X\); no product-source argument is required.

## Sources, verification, and scope

* [Shen–Gao–Cheng, *Optimal Second-Order Rates for Quantum Soft Covering and Privacy Amplification*](https://arxiv.org/abs/2202.11590) is the scalar second-order result. [Colomer–Winter](https://doi.org/10.1007/s00220-024-05156-7) uses operator decompositions to bypass simultaneous smoothing in multipartite decoupling. The module collision sectors, active-chain limit, and inactive slack argument here are for a different conditioned linear-output ensemble.
* The [classical module information spectrum](module-information-spectrum.md) established the classical-side quotient window. The fixed [CQ chain proof](https://github.com/mxym/math/blob/baaa7af20fc239ff2ef771fc3b572a80a23d5c21/research/euclidean-tensor-geometry/theoretical-cryptography/cq-chain-quotient-window.md) is a dependency **only** for the active ordered limit and cutoff machinery; it supplies no claim about incomparable inactive quotients.
* Run `python3 verify_cq_active_quotient_chain.py` for exact sector and regularization identities on small abstract examples. These finite checks are not a substitute for the operational limit proof.

This is a mathematical positive guarantee for a supplied source and its prescribed random maps. It makes no claim about concrete systems, attacks, implementation, or computational hardness.
