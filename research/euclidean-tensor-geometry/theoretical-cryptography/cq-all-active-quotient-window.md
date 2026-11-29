# Joint second-order linear hashing with quantum side information on any finite module

The simultaneous Shannon thresholds of public random linear hashing give an exact multivariate Gaussian trace-distance profile for **every fixed finite module**, with arbitrary fixed finite-dimensional iid cq input. In particular the active submodules may be incomparable and their conditional information operators may fail to commute even in operator norm. This removes the active-chain hypothesis of the [earlier result](cq-active-quotient-chain.md). The proof does not replace the original input by a state satisfying all marginal operator inequalities at once.

## 1. Model and statement

Let \(S\) be a finite unital ring and \(C\) a nonzero finite left \(S\)-module. A single input symbol \(X\in C\) and a quantum system \(E\) have a cq state \(\rho=\bigoplus_{x\in C}R_x\), \(R=\sum_x R_x\), \(\operatorname{Tr}R=1\). Restrict \(E\) to \(\operatorname{supp}R\). For a submodule \(J\), write \(q_J=|C/J|\), \(a_J(x)=x+J\), \(R_{J,a}=\sum_{x:a_J(x)=a}R_x\), and set
$$
  L_J(x)=\log R-\log R_{J,a_J(x)},\qquad
  h_J=\operatorname{Tr}\rho L_J=H(X+J\mid E).
$$
Take all logarithms of subnormalized blocks to be zero on their own kernels; one-site operators are bounded even when some blocks are singular. For \(J=C\), \(L_C=0\), \(h_C=0\), \(q_C=1\). Set
$$
 r_*=\min_{J<C}\frac{h_J}{\log q_J},\qquad
 \mathcal A=\{J<C:h_J=r_*\log q_J\},\qquad
 \Sigma_{IJ}=\tfrac12\operatorname{Tr}\rho\{L_I-h_I,L_J-h_J\}
 \quad(I,J\in\mathcal A).
$$
All sums and products over the active set below are finite. For \(n\) iid copies, let \(A\) be a \(k_n\times n\) matrix of independently uniform entries of \(S\), independent of the source and revealed publicly. It acts additively on \(C^n\) by left combinations (an \(S\)-module homomorphism is not needed). For a deterministic map \(f:C^n\longrightarrow C^{k_n}\), let \(D_n(f)\) be half the trace norm of the difference between its output–side state and uniform output independent of the original side marginal.

**Theorem.** Suppose \(k_n=nr_*+\sqrt n\,b+o(\sqrt n)\) with \(k_n\ge0\). Let \(G\sim N(0,\Sigma)\), allowing singular covariance, and assume the two union probabilities with \(<\) and \(\le\) below agree. Then
$$
 \theta=\Pr\{\exists J\in\mathcal A:G_J<b\log q_J\},\qquad
 \mathbb E_A|D_n(A)-\theta|\longrightarrow0,\qquad
 \inf_f D_n(f)\longrightarrow\theta .
\tag{1}
$$
In the infimum, \(f\) ranges over all deterministic maps descending to each active quotient separately: \(a_J(f(x))\) depends only on \(a_J(x)\). The same limiting infimum holds when restricted to matrices. The lower bound is uniform over all such maps; only the direct bound needs independent matrix entries. No constraint of faithfulness, chain structure, or classical side information is imposed. This concerns iid inputs over a fixed module and dimension, not an arbitrary changing source or the discontinuous zero-dispersion thresholds.

**Main step.** A fixed word of microscopic phases, when viewed for one active fiber \(J\), can be refactored into a rotation determined by that fiber and a residual rotation. Quantum Markov equality on the active meet/join lattice makes the fiber's residual rotation leave its aggregate unchanged to *first* order. On singular blocks the discarded amplitude outside the support is second order. Consequently, after \(n\) copies, the residual covariance costs only a constant factor while the discarded state-norm mass vanishes. The fiber rotation may depend on the phase word: pinching the resulting rotated numerator blocks nevertheless implements the *same* limiting Gaussian threshold. The direct proof uses those different cutoffs only inside a single Fourier sector at a time. The converse takes spans of finitely many of the corresponding bad spaces, with bounded ideal probability.

## 2. Active lattice identities and Gaussian words

Include \(C\) in the active set for identities. For two submodules \(J,F\) let \(a=a_J(X)\), \(u=a_F(X)\), and \(w=a_{J+F}(X)\). The pair \((a,u)\) is equivalent to the finer label \(a_{J\cap F}(X)\), and \(w\) is a function of each. The entropy combination
\(h_J+h_F-h_{J\cap F}-h_{J+F}\) is \(I(a:u\mid wE)\), and the same combination of \(\log q\) vanishes by \(|J||F|=|J\cap F||J+F|\). Feasibility of \(r_*\) and strong subadditivity imply that the meet and join of two active submodules are active and this conditional mutual information is zero. For those pairs,
$$
 [L_J+L_F-L_{J\cap F}-L_{J+F}]\sqrt\rho=0,\qquad
 \operatorname{Tr}\rho[L_J,L_F]=0 .
\tag{2}
$$
The first is the support-restricted modular identity in quantum Markov equality for \(a\mid wE\mid u\), pulled back to \(X\). More explicitly, apply the [Hayden–Jozsa–Petz–Winter equality structure](https://arxiv.org/abs/quant-ph/0304007) at each positive-probability \(w\). The conditional \(a,u,E\) state is a direct sum of products across \(aE_L\) and \(uE_R\). In each block the joint numerator, the two marginals and the common numerator are respectively proportional to \(M_a\otimes N_u,\ M_a\otimes \sum_u N_u,\ (\sum_a M_a)\otimes N_u,\ (\sum_a M_a)\otimes(\sum_u N_u)\) with the same prefactor. The log sum of the middle two agrees with that of the first and last on the first's support. The common \(w\) is determined by either outer label, and the aggregate of \(R_x\) over compatible labels is the joint numerator. Thus the first identity holds on each \(\operatorname{supp}R_x\), not just in expectation. This also follows from [Yang, Theorem 2.1](https://arxiv.org/html/2609.09019v1). For the second identity, commute \(L_J\) in expectation against the first identity, using it on both sides of \(\rho\). The two remaining commutators pair \(J\) with a nested submodule. For nested pairs, terms involving \(\log R\) have zero expectation by summing each marginal, and the finer quotient determines the coarser one, so summing the finer state kills the remaining numerator commutator. See also [the fixed entropy-face proof](cq-quotient-shannon-face.md), §§2–3.

Use \(\rho_n=\rho^{\otimes n}\), \(R^{(n)}=R^{\otimes n}\), and write
\(Z_{J,n}=n^{-1/2}\sum_{i=1}^n(L_J^{(i)}-h_J)\). For a fixed word of active indices \(F_l\) and angles \(\tau_l\), write \(V_n=\prod_l e^{i\tau_lZ_{F_l,n}}\). Its block at a word \(x\) is, up to the scalar centering phase, a product tensor of the one-site word \(V_x(\delta)=\prod_l e^{i\delta\tau_l L_{F_l}(x)}\), with \(\delta=n^{-1/2}\).

Here and below the following elementary vector central limit applies. A phase word is represented by the vector \(V_n\sqrt{\rho_n}\) in Hilbert–Schmidt space. Inner products between two such vectors converge to the inner products of the corresponding classical phase words of \(G\). Indeed, expand the one-site overlap to second order; all ordering terms are state expectations of commutators and vanish by (2), leaving \(1-\frac12 n^{-1}(\tau-\tau')^T\Sigma(\tau-\tau')+O(n^{-3/2})\), where repeated indices' angles are added. Taking its \(n\)-th power gives the assertion. In particular for a fixed word \(V_n\) the spectral law of \(Z_{J,n}\) on \(V_n\sqrt{\rho_n}\) converges to \(G_J\), by adding the one phase \(e^{isZ_{J,n}}\) in the middle.

This statement extends to inner products of fixed ordered words of spectral half-line indicators with thresholds \(c_{J,n}\to c_J\) at each marginal continuity point. To see this, first approximate a step on a fixed large interval off a small boundary strip by a continuous bounded periodic extension, then by bounded trigonometric polynomials (periodic Fejér approximation suffices). At a fixed phase tail the limiting spectral measure controls the squared approximation error, with tails and the strip arbitrarily small. In a product of steps make replacements from right to left, in vector norm: the right tail is a fixed finite combination of phases, and left factors are contractions or fixed norm-bounded polynomials. The classical limit has the same approximations. Equivalently, for every desired vector approximation error the resulting finite sum of phase words is chosen before \(n\to\infty\). In particular, if
$$
 P_{J,n}=\mathbf1_{\{Z_{J,n}\ge c_{J,n}\}},\qquad
 T_n=\prod_{J\in\mathcal A}P_{J,n},
$$
the order is arbitrary and fixed, and
$$
 \langle\sqrt{\rho_n},T_n\sqrt{\rho_n}\rangle\to p,\quad
 \|T_n\sqrt{\rho_n}\|_2^2\to p,\quad
 \|(I-P_{J,n})T_n\sqrt{\rho_n}\|_2\to0,\quad
 p=\Pr\{G_J\ge c_J\ (\forall J\in\mathcal A)\}.
\tag{3}
$$
These are vector statements; a simultaneous finite-\(n\) projection-valued measure is not assumed.

## 3. Fiber refactoring and relative thresholds

Fix an active \(J\) and a phase word \(V_n\) as above. On one symbol, write \(a=a_J(x)\) and split the sum of generators into
$$
 B_a=\sum_l\tau_l L_{J+F_l}(x),\qquad
 D_x=\sum_l\tau_l\big[L_{F_l}(x)-L_{J+F_l}(x)\big].
$$
The first only depends on \(a\). Denote \(U_a=e^{i\delta B_a}\), \(W_x=e^{i\delta D_x}\). The original local word and \(U_aW_x\) have the same first-order term. The difference of their second-order coefficients is a linear combination of commutators of active \(L\)'s, so its \(\rho\)-expectation vanishes by (2). Thus their one-site overlap is \(1+O(\delta^3)\); multiplying \(n\) overlaps shows that replacing the local word by \(U_aW_x\) changes its action on \(\sqrt{\rho_n}\) by \(o(1)\). Scalar centering phases are retained throughout.

There are two distinct consequences of Markov equality for the residual. Write \(\Pi_a\) for the support projection of \(R_{J,a}\).
* By (2), \(D_x\) acts on \(\operatorname{supp}R_x\) as \(\sum_l\tau_l(L_{J\cap F_l}(x)-L_J(a))\); this is a sum of differences of numerator logs both mapping \(\operatorname{supp}R_x\) into \(\operatorname{supp}R_{J,a}\). Thus \((I-\Pi_a)W_x\sqrt{R_x}=O(\delta^2)\) in norm, with constant depending only on the fixed word and source.
* On the \(a\)-fiber,
$$
 \sum_{x:a_J(x)=a}[D_x,R_x]=0 .
\tag{4}
$$
Indeed both operator sides of the supported equality can be multiplied by \(R_x\), using self-adjointness for right multiplication. For a fixed \(F_l\) the sum of the commutators with \(L_{J\cap F_l}(x)\) is \([\log R,R_{J,a}]\), by grouping finer blocks, and the same is true with \(L_J(a)\). The terms therefore cancel.

After support compression, (4) and Taylor expansion imply
$$
 \sum_{x:a_J(x)=a}\Pi_a W_xR_xW_x^\dagger\Pi_a
 \preceq (1+O(\delta^2))R_{J,a}.
\tag{5}
$$
The operator error is \(O(\delta^2)\) on this support, and its comparison to \(R_{J,a}\) uses the fixed smallest positive eigenvalue of each nonzero one-site fiber. A zero marginal contributes no terms. For length \(n\) words \(x,a\), use \(U_a^{[n]}=\bigotimes_i U_{a_i}\) and form the block operator \(\widehat V_{J,x}\) as the tensor of \(U_{a_i}\Pi_{a_i}W_{x_i}\) with the original scalar phase. In comparing to the uncompressed tensor of \(U_{a_i}W_{x_i}\), the discarded squared vector norm is at most the sum of the \(n\) one-site bad probabilities \(O(\delta^4)\); this follows from the union bound for tensor-factor support projections, or the product survival probability. Thus
$$
 \|(\widehat V_J-V_n)\sqrt{\rho_n}\|_2=o(1),\qquad
 \sum_{x:a_J(x)=a}\widehat V_{J,x}R_x^{(n)}\widehat V_{J,x}^\dagger
 \preceq M\,\widehat R_{J,a},
 \quad
 \widehat R_{J,a}=U_a^{[n]}R_{J,a}^{(n)}(U_a^{[n]})^\dagger .
\tag{6}
$$
Here \(a_J\) is coordinatewise for words, \(R_x^{(n)}=\bigotimes_i R_{x_i}\) and likewise for \(R_{J,a}^{(n)}\). The domination has a constant \(M\) independent of \(n,a\) because \((1+O(1/n))^n=O(1)\). In particular the sum over \(a\) of \(\operatorname{Tr}\widehat R_{J,a}\) equals one. Neither \(\widehat V\) nor \(\widehat R\) is required to be the same for different words or sectors.

Pinch \(\widehat R_{J,a}\) by the spectral projectors of the *fixed* \(R^{(n)}\), writing \(\overline{\widehat R}_{J,a}\). Define the normalized pinched log comparison
$$
 \widehat Z_{J,n}(a)
  =\frac{\log R^{(n)}-\log\overline{\widehat R}_{J,a}-nh_J}{\sqrt n}
$$
on the support of the pinched numerator; give its uncentered log difference value \(n^2\) on the orthogonal complement. If \(c_{J,n}\to c_J\) is a marginal continuity sequence, put
\(\widehat P_{J,n}(a)=\mathbf1_{\{\widehat Z_{J,n}(a)\ge c_{J,n}\}}\). For large \(n\), the null space is included. The key claim is
$$
 \|(\widehat P_{J,n}\widehat V_J-P_{J,n} V_n)\sqrt{\rho_n}\|_2=o(1).
\tag{7}
$$
Both pinching and rotation are part of this claim; simply replacing unrotated pinched operators in an unordered word would not be justified.

**Pinching step in (7).** The number \(v_n\) of distinct eigenvalues of \(R^{(n)}\) is at most \((n+1)^{\dim E}\) by the eigenvalue types. For any positive marginal family \(D_a\) with total trace one, pinching \(D_a\mapsto\bar D_a\) by \(R^{(n)}\) yields
$$
 \sum_a\|(\bar D_a^{\,is/\sqrt n}-D_a^{\,is/\sqrt n})\sqrt{D_a}\|_2^2
    \le 2|s|(\log v_n+2)/\sqrt n.
\tag{8}
$$
To see this, couple the positive eigenvalues \(\lambda,\bar\lambda\) of the two families with weights \(\lambda\) times their eigenbasis squared overlaps. The coupling has total mass one since \(\operatorname{supp}D_a\subseteq\operatorname{supp}\bar D_a\). For \(Y=\log\lambda-\log\bar\lambda\), its mean is \(\sum_a D(D_a\|\bar D_a)\le\log v_n\) by \(D_a\preceq v_n\bar D_a\) and logarithm monotonicity on the support, and \(\mathbb E e^{-Y}\le1\) by summing overlaps over supported original eigenvectors. Hence \(\mathbb E|Y|\le\log v_n+2\). The phase inequality \(|e^{iu}-1|^2\le2|u|\) proves (8); extensions off the supports make no contribution. Since the rotated covariance on the \(\widehat V_J\)-leg is dominated as in (6), (8) applies to that leg with the constant \(M\). Pull the reference phase \(\exp(is\log R^{(n)}/\sqrt n)\) to the left (the pinched logs commute with it), then replace the numerator phase by \(\exp(-is\log\widehat R_{J,a}/\sqrt n)\). The difference tends to zero in vector norm, including for singular blocks.

**Rotation step in (7).** Remove the support compression after this replacement, using (6) and a unitary extension of the unpinched numerator phase. For the unpinched phase choose the extension of the logarithm conjugate by \(U_a^{[n]}\) to the sum of the local zero-extended logs, which agrees on the support. Now all factors are tensor words. Write \(A=\log R\) and \(H_a=\log R_{J,a}\) locally. The newly inserted phase at a site is
$$
 e^{is\delta A}e^{-is\delta\,U_aH_aU_a^\dagger}.
$$
Through first order it equals \(e^{is\delta(A-H_a)}\). Through second order the difference from this target is a linear combination of \([A,H_a]\) and \([B_a,H_a]\); the latter comes from \(U_aH_aU_a^\dagger=H_a+i\delta[B_a,H_a]+O(\delta^2)\). Both have zero expectation after conditioning on \(a\), because \(H_a\) commutes with \(R_{J,a}\) and \(A,B_a\) are constant on that fiber. The remaining word \(U_aW_x\) differs from \(V_x(\delta)\) to second order only by the active commutators already treated above. Cross terms of first orders agree. As before the one-copy overlap is \(1+O(n^{-3/2})\) after taking the expectation in \(\rho\), and tensorization gives
$$
 \|(e^{is\widehat Z_{J,n}}\widehat V_J-e^{isZ_{J,n}}V_n)\sqrt{\rho_n}\|_2=o(1)
 \quad(s\in\mathbb R\text{ fixed}).
\tag{9}
$$
The scalar centering factors for \(V_n\) and the two inserted comparisons agree. On the pinched null spaces \(\widehat V_J\sqrt{\rho_n}\) has zero mass, so the convention in the definition of \(\widehat Z\) does not affect this argument. The one-dimensional spectral laws on the two vectors converge to the same \(G_J\) by (9), (6) and the phase central limit. Approximating the half-line in both spectral measures by a fixed bounded trigonometric polynomial, as in §2, gives (7).

## 4. Direct bound via separate phase-word cutoffs

Here \(k=k_n\), \(K=|C|^k\), \(K_J=q_J^k\), and \(R_n=R^{(n)}\). For arbitrary operator-valued input blocks \(Y_x\), let \(D_A^{\rm lin}(Y)_y=\sum_{x:Ax=y}Y_x-K^{-1}\sum_xY_x\). For a nontrivial additive character \(\chi=(\chi_1,\ldots,\chi_k)\) of \(C^k\), let \(J_\chi\) be the largest submodule contained in the common kernels of its coordinates (the sum of all such submodules). The output Fourier projection \(M_J\) takes precisely the characters with \(J_\chi=J\). Write \(m_J\) for their count. If \(Y_{J,a}=\sum_{x:a_J(x)=a}Y_x\), then
$$
 K\mathbb E_A\sum_y\|R_n^{-1/2}M_J D_A^{\rm lin}(Y)_y\|_2^2
       =m_J\sum_a\|R_n^{-1/2}Y_{J,a}\|_2^2,\qquad
 m_J\le K_J.
\tag{10}
$$
Indeed, each uniform row sends \(x-x'\) uniformly into the submodule generated by its coordinates. Therefore the character average is one exactly if all these coordinates belong to \(J_\chi\), and zero otherwise. Expanding each Fourier energy and collecting the surviving fibers proves (10) by Parseval. If \(k=0\), all centered terms vanish and the same formula has \(m_J=0\). The square root of (10)'s left side bounds the expected sum of output block trace norms by weighted Cauchy–Schwarz and Jensen.

There is also a uniform bound for arbitrary approximation errors:
$$
 \|M_J D_A^{\rm lin}(Y)\|_1\le 2B_J\sum_x\|Y_x\|_1,\qquad
 B_J=\sum_{L\supseteq J}|\mu(J,L)|.
\tag{11}
$$
Here \(\mu\) is the Möbius function of the fixed submodule lattice, and \(\|\cdot\|_1\) on a family sums the block trace norms. The characters with \(J_\chi\supseteq L\) are selected by averaging over translations by \(L^k\), a contraction on this norm; Möbius inversion selects the exact sector. These projections preserve adjoints because the selection is invariant under inversion of characters. Equations (10)–(11) are the sector identities from [the active-chain proof, §2](cq-active-quotient-chain.md#2-positive-collision-sectors-for-every-finite-module); they require no assumption on the active lattice.

Fix \(\zeta>0\) small enough, avoiding finitely many marginal atoms, and use the upper thresholds
\(t_{J,n}=\log K_J+\zeta\sqrt n\), \(c_{J,n}=(t_{J,n}-nh_J)/\sqrt n\) for active \(J\). Put \(T=T_n\) of (3) at these thresholds. Its good mass tends to \(p^+=\Pr\{G_J\ge b\log q_J+\zeta\ \forall J\}\). The exact identity
$$
 \rho_n=(I-T)\rho_n(I-T)^\dagger+T\rho_n+\rho_nT^\dagger-T\rho_nT^\dagger
\tag{12}
$$
has a positive first term of mass tending to \(1-p^+\) by (3). Its contribution to half the centered output trace norm is at most that mass, since actual and uniform allocations of a positive family have equal mass. It remains to show that the three other terms have vanishing expected centered trace norm.

For a left-good term write \(Y_x=T_xR_x^{(n)}L_x^\dagger\), where \(L=I\) or \(T\) is a contraction; the other term follows by adjoints. Fix an approximation error \(\eta>0\) and select a fixed finite phase combination \(V=\sum_w d_w V_w\) with \(\limsup_n\|(T-V)\sqrt{\rho_n}\|_2\le\eta\), as in §2. Its coefficients and angles stay fixed in the rest of the \(n\)-limit.

**Active sector \(J\).** Replace the left leg by the sum of the rotated good legs \(\sum_w d_w\widehat P_{J,w}\widehat V_{J,w}\) from §3. By (7) this agrees with \(P_{J,n}V\) in vector norm up to \(o(1)\). Equation (3) and the phase approximation show that its vector distance from \(T\sqrt{\rho_n}\) has limsup at most \(\eta\). This makes the corresponding left-good input families differ by at most \(\eta+o(1)\) in limsup trace norm (Cauchy–Schwarz on the two Hilbert–Schmidt legs); (11) bounds the sector cost independently of \(n\).

For one summand, factor its \(J\)-fiber sum as a block row times a block column, with row blocks
\(R_n^{-1/2}\widehat P_{J,w}(a)\widehat V_{J,w,x}\sqrt{R_x^{(n)}}\) and column blocks \(\sqrt{R_x^{(n)}}L_x^\dagger\). The sign of the threshold gives
\(\widehat P_{J,w}(a)\overline{\widehat R}_{J,a}\widehat P_{J,w}(a)\preceq e^{-t_{J,n}}R_n\); it also holds on the included null spaces. With (6) and \(\widehat R_{J,a}\preceq v_n\overline{\widehat R}_{J,a}\), the squared row operator norm is at most \(M_wv_n e^{-t_{J,n}}\). The sum of the squared column Hilbert–Schmidt norms over \(a\) is at most one. Consequently (10) bounds this expected sector trace norm by \(\sqrt{M_w v_n e^{-\zeta\sqrt n}}\to0\). A finite sum preserves the bound's vanishing. The sole remaining limsup cost is \(2B_J\eta\), which tends to zero as \(\eta\downarrow0\).

**Inactive sector \(J\).** We recall the separate argument, since rotating a slack quotient using Markov equality is not available. Replace \(T\) by \(V\) only on the left, with the error from (11). For \(p_x=\operatorname{Tr}R_x\), use auxiliary one-site blocks \(\widetilde R_x=(R_x+\varepsilon p_xR)/(1+\varepsilon)\), which are positive definite for \(p_x>0\) and have original total \(R\). At each site a phase word has unitary \(I+O(n^{-1/2})\) up to a scalar, so conjugation increases each positive \(\widetilde R_x\) in Löwner comparison by at most a \(1+O_\varepsilon(n^{-1/2})\) factor. Since \(R_x\preceq(1+\varepsilon)\widetilde R_x\), tensorization and summing on a \(J\)-fiber give a covariance bound
\(\sum_{x:a_J(x)=a} V_{w,x}R_x^{(n)}V_{w,x}^\dagger\preceq F_n\widetilde R_{J,a}^{(n)}\) for a fixed summand, with \(F_n=(1+\varepsilon)^n e^{O_{\varepsilon,w}(\sqrt n)}\). Choose \(\xi>0\) with \(r_*\log q_J+\xi<h_J\), and use good projections \(P_a\) for the pinched auxiliary blocks at log threshold \(t_n=\log K_J+n\xi\).

Their bad probability under the auxiliary state is exponentially small: the bound
$$
 \sum_a\operatorname{Tr}\widetilde R_{J,a}^{(n)}(I-P_a)
 \le \exp\{(\alpha-1)[t_n+nD_\alpha(\widetilde\rho_J\|I_{C/J}\otimes R)]\}
\tag{13}
$$
holds for \(1<\alpha\le2\), with Petz Rényi divergence. Inside reference eigenspaces compare the bad eigenvalues to \(e^{-t_n}R_n\); operator-convex compression Jensen for \(s^\alpha\) and multiplicativity then give (13). At \(\varepsilon=0\), the limit of the divergence as \(\alpha\downarrow1\) is \(-h_J\). Choose \(\alpha>1\) close enough and then small \(\varepsilon>0\) to get an exponent at most \(-cn\), uniformly for all small enough \(\varepsilon\), by continuity. Take \(\log(1+\varepsilon)<\min(c,\xi)/2\). Removing the bad leg from each fixed phase costs \(o(1)\) vector norm because \(F_ne^{-cn}=o(1)\). On its good leg (10) and the same row/column factorization give \(\sqrt{F_n v_n e^{-n\xi}}=o(1)\). This uses the actual input on the right leg and the auxiliary state only for comparison. Again letting \(\eta\downarrow0\) closes (11).

There are finitely many sectors, summing to the nontrivial output frequencies; this proves \(\limsup_n\mathbb E_A D_n(A)\le 1-p^+\).

## 5. Converse by spanning rotated bad spaces

Choose the lower thresholds \(t_{J,n}=\log K_J-\zeta\sqrt n\) with \(c_{J,n}=(t_{J,n}-nh_J)/\sqrt n\) at marginal continuity limits. Let \(P_{J,n},T\) use those thresholds in (3), and put \(p^-=\Pr\{G_J\ge b\log q_J-\zeta\ \forall J\}\). Define the bad vector \(B_n=(I-T)\sqrt{\rho_n}\). Its squared norm and its inner product with \(\sqrt{\rho_n}\) both tend to \(1-p^-\), by (3).

Order the active indices \(J_1,\ldots,J_l\). By telescoping,
$$
 B_n=\sum_{j=1}^l (I-P_{J_j,n})P_{J_{j+1},n}\cdots P_{J_l,n}\sqrt{\rho_n}.
\tag{14}
$$
Approximate each tail in vector norm by a fixed finite phase combination, with the sum of the errors in limsup at most \(\eta>0\). For each phase word \(w\) in the tail of \(J_j\), replace \((I-P_{J_j,n})V_w\sqrt{\rho_n}\) by \((I-\widehat P_{J_j,w})\widehat V_{J_j,w}\sqrt{\rho_n}\) using (6)–(7). Every block at \(x\) of the latter vector lies in the range of the rotated bad projection \(I-\widehat P_{J_j,w}(a_{J_j}(x))\).

Let \(f\) be any map descending to all active quotients (uniformity in \(f\) is important). For each output \(y\), use the projection \(F_y\) onto the span of all these rotated bad subspaces from all \(J_j,w\) and input quotient labels \(a\) sent to output quotient label \(a_{J_j}(y)\) by the induced \(f_{J_j}\). Each individual subspace is invariant under the eigenblock decomposition of \(R_n\), hence so is the span; the weighted rank of the span is at most the sum of those of its constituent subspaces. For a fixed pair \(J,w\), its contribution to ideal probability is at most
$$
 K_J^{-1}\sum_a \operatorname{Tr}R_n(I-\widehat P_{J,w}(a))
 \le K_J^{-1}e^{t_{J,n}}\sum_a\operatorname{Tr}\widehat R_{J,a}
 =e^{-\zeta\sqrt n}.
\tag{15}
$$
The first factor is the proportion of uniform outputs with a given quotient label. The second bound uses the bad spectral threshold and the trace comparison under pinching. All rotations preserve the traces of their numerator blocks. There are finitely many phase words, fixed with \(\eta\), so the sum of (15) tends to zero.

Lift \(F_y\) to \(F=\bigoplus_x F_{f(x)}\); actual probability of the output test is \(\|F\sqrt{\rho_n}\|_2^2\). The rotated replacement of (14) is fixed by \(F\), so \(\limsup_n\|(I-F)B_n\|_2\le\eta\), uniformly in \(f\). Hence
$$
 \operatorname{Re}\langle F\sqrt{\rho_n},B_n\rangle
 \ge \operatorname{Re}\langle\sqrt{\rho_n},B_n\rangle-\|(I-F)B_n\|_2
 =1-p^- - \eta - o(1)
$$
in the liminf sense. If \(1-p^->0\), Cauchy–Schwarz and \(\|B_n\|_2^2\to1-p^-\) give actual probability with uniform liminf at least \(\big((1-p^--\eta)_+\big)^2/(1-p^-)\), which tends to \(1-p^-\) as \(\eta\downarrow0\). If \(1-p^-=0\) the bound is trivial. Subtract the ideal probability from (15) in the trace-distance variational formula. This proves the desired uniform \(\liminf_n D_n(f)\ge1-p^-\); it does not assume that the different bad projections commute. The span is on the output register's fibers; the squared norm argument is an input vector witness, not a putative finite-\(n\) joint spectral projector.

As \(\zeta\downarrow0\) through marginal continuity points the upper and lower bounds converge to \(\theta\) by the stated joint continuity. The uniform lower bound and averaged upper bound give \(\mathbb E_A|D_n(A)-\theta|\to0\): the negative part is uniformly \(o(1)\), and the mean has the limit \(\theta\). The infimum in (1) follows from the same lower bound and existence of a matrix no worse than the mean.

## 6. A non-product example with four active, nonredundant tests

Take \(C=S=\mathbb F_2^3\) with componentwise ring multiplication, and label its independent uniform input bits \(X,Y,Z\). A quotient will be named by the subset of bits retained. Write \(P_x,P_y,P_z\) for Pauli matrices (these subscripts denote axes, not bit values). Let \(a=1/2\), \(h(v)\) be the binary entropy in nats of \((1+v)/2\), and choose \(s\in(0,a)\) so that, with \(r=\sqrt{a^2+s^2}\),
$$
                    \log2+h(r)=2h(a).
\tag{16}
$$
Existence and uniqueness follow by monotonicity in \(s\), and strict concavity of \(u\mapsto h(\sqrt u)\), from its series \(h(\sqrt u)=\log2-\sum_{j\ge1}u^j/[(2j)(2j-1)]\). Put \(Q_0=P_x\), \(Q_1=P_y\). Given bits \(x,y,z\), make the two-qubit side density the product
$$
 \rho^1_{xy}=\tfrac12(I+a(-1)^xP_z+s(-1)^yP_x),\qquad
 \rho^2_{xz}=\tfrac12(I+aP_z+s(-1)^z Q_x).
\tag{17}
$$
The average state is \(R=(I/2)\otimes (I+aP_z)/2\), which is not scalar. Both conditional states are faithful. This source does not factor across \((X,Y)\) and \(Z\) with their indicated side systems because the second qubit's conditional axis depends on \(X\).

The first qubit gives \(H(X\mid E)=h(a)\) and \(H(Y\mid XE)=\log2+h(r)-h(a)=h(a)\). The second qubit gives the same \(H(Z\mid XE)=h(a)\), and \(I(Y:Z\mid XE)=0\) by the product in each \(X\)-fiber. Thus the four nontrivial labels \(X,XY,XZ,XYZ\) have conditional entropy equal to their bit count times \(h(a)\). For \(Y\) alone the entropy is \(h(s)>h(a)\). For \(Z\) alone it is also strictly larger than \(h(a)\): otherwise \(I(X:Z\mid E)=0\), so Markov equality on the full supports would make \(L_{XZ}-L_X=L_Z\) at each \((x,z)\). But the left side is the second-qubit comparison \(\log((I+aP_z)/2)-\log(\rho^2_{xz}/2)\), changing its Pauli axis with \(x\) at fixed \(z\), while the right side depends only on \(z\). Finally \(H(YZ\mid E)>2h(a)\) because \(I(X:YZ\mid E)\ge I(X:Y\mid E)>0\). These exhaust the proper submodules' retained labels: any submodule of the rank-one product-ring module is a sum of its coordinate simples, by applying the three idempotents.

In each input block, \(L_{XY}=L^1_{XY}\otimes I\) and \(L_{XZ}=L^1_X\otimes I+I\otimes D_{xz}\), where \(D_{xz}=\log((I+aP_z)/2)-\log(\rho^2_{xz}/2)\). The incomparable \(L_{XY},L_{XZ}\) do not commute because \(L^1_{XY}\) has a nonzero \(P_x\) component and \(L^1_X\) a nonzero \(P_z\) component. Also \(L_{XYZ}=L_{XY}+I\otimes D_{xz}\). The mean of \(D_{xz}\) conditioned on the full classical label is \(h(a)\) by (16), independent of \(x,z\). Consequently its centered covariance with the first-qubit surprises is zero. Its own variance is positive since the states are faithful and \(D_{xz}\) has a nonzero \(Q_x\) component. The first-qubit covariance of \((L^1_X,L^1_{XY})\) is positive definite and correlated: with \(\alpha=\operatorname{atanh}(a)\), \(\gamma=\operatorname{atanh}(r)\), its entries are \(\alpha^2(1-a^2)\), \(\gamma^2(1-r^2)\), and \(\alpha\gamma a(1-r^2)/r>0\), and its determinant is \(\alpha^2\gamma^2(1-r^2)s^2/r^2>0\).

In (1) the limiting good event therefore has the form
$$
 g\ge b\log2,\quad h\ge 2b\log2,\quad
 g+\ell\ge 2b\log2,\quad h+\ell\ge3b\log2,
\tag{18}
$$
where \((g,h)\) is a nondegenerate correlated normal pair and \(\ell\) is an independent nondegenerate normal. At \(b=0\) all four displayed half-spaces are necessary: each can fail strictly with the other three strictly satisfied, and each such region has positive probability under the nondegenerate three-dimensional law. So replacing the collection by a single chain of retained labels really changes the profile in this example.

## 7. Comparisons and scope

* [Shen–Gao–Cheng](https://arxiv.org/abs/2202.11590) and [Regula–Tomamichel](https://arxiv.org/abs/2603.04493v4) give the sharp ordinary single-constraint quantum privacy-amplification dispersion and stronger one-shot formulations in that setting. When there is only one active coordinate the formula here has that scalar Gaussian form. The new issue is retaining the joint event, with incomparable entropy-active quotient thresholds, for one fixed linear-matrix ensemble rather than independently optimal extractors for each constraint.
* [Chou, §V-A, Lemmas 1 and 3](https://arxiv.org/pdf/2201.11899#page=4) gives nonasymptotic distributed leftover hashing for separate two-universal hashes, and a product-input bound with explicit finite-block slack. This includes a related coordinate-subset collision mechanism, not a matching joint Gaussian limit or the general module's submodule sectors.
* [Drescher–Fawzi](https://arxiv.org/abs/1312.7642) study simultaneous smoothing of multipartite marginal min-entropies. [Sen's joint typicality](https://arxiv.org/abs/1806.07278v3) and [multipartite soft covering](https://arxiv.org/abs/2410.17908v2) use tilting, smoothing and related constructions in different one-shot network tasks. Our argument uses only equality on the active cq entropy face and compares a different rotation in each sector and phase word. It neither constructs a single positive state satisfying all smoothed inequalities at these thresholds nor proves general simultaneous smoothing or a general multiuser one-shot result.
* [The input-side entropy face](cq-quotient-shannon-face.md) already supplies the Markov identities and unpinched Gaussian vector; [the active-chain theorem](cq-active-quotient-chain.md) already gives the operational profile with that ordering condition. Here the substantive extension is from chains to all feasible active lattices; (4)–(9) and the converse's rotated-span witness replace exact nested aggregation.
* The result is a positive statistical guarantee under a specified iid state and random matrix law. It does not assert a security reduction, attack, efficiency characterization, or an implementation claim.

The companion `verify_cq_all_active_quotient_window.py` (Python 3 with NumPy) replays the example's entropy/covariance and finite support/phase identities on faithful and singular test states. This is a numerical consistency check; the asymptotic proof is in §§2–5.
