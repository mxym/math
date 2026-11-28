# The joint Gaussian window for split-module hashing with quantum side information

Componentwise hashing of a supplied source over a product of finite fields need not have the second-order behavior predicted by multiplying its **unconditional** marginal success probabilities. A classical flag shared by the quantum side systems can correlate the entropy fluctuations. This note proves the exact joint operational trace-distance limit when the source is conditionally product across the split components given the flag. Equivalently it covers the exact zero-conditional-total-correlation face. No conclusions are drawn about non-product quantum sources, implementations, or computational assumptions.

## 1. Statement

Fix a finite number \(r\) of components, fields \(\mathbb F_{q_i}\), finite quantum dimensions and a finite flag alphabet. Let
\[
 \rho_{X_1\cdots X_r E}
   =\bigoplus_z p_z\bigotimes_{i=1}^r \rho_{X_i E_{i,z}}^z,
 \qquad X_i\in\mathbb F_{q_i},                                  \tag{1}
\]
where each \(\rho_i^z\) is a normalized classical-quantum state and \(E=\bigoplus_z\bigotimes_i E_{i,z}\). The direct-sum flag is part of \(E\); it need not be supplied to the hashing parties. Take \(n\) independent copies. Draw a public seed \(A=(A_i)_i\), independent of the source, whose \(i\)-th marginal is uniform on all \(k_i\times n\) matrices over \(\mathbb F_{q_i}\). Send \(X_i^n\) by \(A_i\) to \(\mathbb F_{q_i}^{k_i}\). The matrices need not be independent across components: any coupling of the uniform marginals is allowed. Let \(K_i=q_i^{k_i}\). For fixed \(A=(A_i)_i\), let \(\delta_n(A)\) denote half the trace norm between the actual output/side state and the fully uniform output independent of the same side marginal. The averaged \(\mathbb E_A\delta_n(A)\) is the distance when this seed is public. If all \(k_i\) are equal, the independent coupling gives exactly the CRT coordinates of one uniformly drawn matrix over the product ring.

For each flag \(z\), write \(h_i(z)=H(X_i\mid E_{i,z})_{\rho_i^z}\), using natural logarithms. Let \(v_i(z)\) be its conditional information variance, in the precise relative-density convention of §4. Set
\[
 h_i=\mathbb E_z h_i(z),\qquad
 \Sigma_{ij}=\operatorname{Cov}_z(h_i(z),h_j(z))
                    +\mathbf1_{\{i=j\}}\mathbb E_z v_i(z).      \tag{2}
\]
Let \(G\) be centered Gaussian with covariance \(\Sigma\), possibly supported on a proper linear subspace. For \(b=(b_i)_i\), let
\[
                   \theta(b)=\Pr\{\text{some }G_i<b_i\}.
\]
If \(\log K_i=n h_i+\sqrt n b_i+o(\sqrt n)\) for every \(i\), and the corresponding open and closed threshold events have equal probability, then
\[
 \mathbb E_A|\delta_n(A)-\theta(b)|\longrightarrow0,
 \qquad \inf_A\delta_n(A)\longrightarrow\theta(b).               \tag{3}
\]
If all \(\Sigma_{ii}>0\), with \(b_{i,n}=(\log K_i-nh_i)/\sqrt n\), both errors with \(\theta(b_n)\) are \(O(\log(n+1)/\sqrt n)\) uniformly in the \(k_i\). In that assertion the covariance may still be singular. The same rate holds for zero-variance coordinates whose \(b_{i,n}\) stay a fixed positive distance from zero.

When the flag is absent, \(\Sigma\) is diagonal and the limit is the union of independent Gaussian tail events. With a shared flag the covariance can be nonzero or even perfectly correlated. The statement is about fixed supplied states and fixed dimensions, not growing numbers of components.

## 2. A one-shot pinched window

Fix an arbitrary flag word, and write \(\rho_i=\bigoplus_x R_{i,x}\) for its normalized input/side state in component \(i\), where \(x\in\mathbb F_{q_i}^n\), and \(R_i=\sum_x R_{i,x}\). All inverse powers are on the support of \(R_i\). Pinch by the distinct positive eigenspaces of \(R_i\), obtaining \(\bar R_{i,x}\). Let \(v_i^*\) be the number of these eigenspaces. The pinching inequality gives \(R_{i,x}\preceq v_i^*\bar R_{i,x}\). For completeness, if \(P_1,\ldots,P_v\) are the spectral resolutions on the support, the quadratic form of \(R_{i,x}\) on a sum of their ranges is at most \(v\) times the sum of the separate quadratic forms, by Cauchy–Schwarz. The flag word may vary; the same argument holds for each.

For real \(a\), let \(Q_{i,x}(a)\) project onto the positive part of \(\bar R_{i,x}-e^{-a}R_i\), and put
\[
           p_i(a)=\sum_x\operatorname{Tr} R_{i,x}Q_{i,x}(a).
                                                                    \tag{4}
\]
These projectors commute with \(R_i\); (4) is the probability of pinched conditional surprise \(<a\). Let \(v^*=\max_i v_i^*\). For any \(\gamma>0\) the following bounds hold conditionally on the flag word:
\[
\begin{split}
 1-\prod_i\big(1-p_i(\log K_i-\gamma)\big)-r e^{-\gamma}
       &\ \le\ \delta_n(A\mid z^n) \quad\text{for every }A,\\
 \mathbb E_A\delta_n(A\mid z^n)
       &\ \le\ 1-\prod_i\big(1-p_i(\log K_i+\gamma)\big)
                       +C_r\sqrt{v^*e^{-\gamma}} .               \tag{5}
\end{split}
\]
The first line is valid for any deterministic separate functions with those output alphabets; the second uses the exact collision probabilities of the chosen hash family. Importantly the leading term is a **conditional union**, not a sum of tail probabilities or a square-root smoothing error.

### 2.1 Lower bound

For each component and output bin \(y\), take the projector \(F_{i,y}\) onto the span of \(Q_{i,x}(\log K_i-\gamma)\) for \(x\) in the bin. This projector commutes with \(R_i\). In each eigenblock of \(R_i\), its rank is at most the sum of ranks of the contributing projectors. Thus its ideal probability averaged over the uniform bin satisfies
\[
  K_i^{-1}\sum_y\operatorname{Tr}R_i F_{i,y}
  \le K_i^{-1}\sum_x\operatorname{Tr}R_i Q_{i,x}
  \le e^{-\gamma}\sum_x\operatorname{Tr}\bar R_{i,x}Q_{i,x}
  \le e^{-\gamma}.                                               \tag{6}
\]
In the second inequality, use the defining threshold on \(Q_{i,x}\). Its actual acceptance probability is at least \(p_i(\log K_i-\gamma)\), since the input projector for each \(x\) is contained in its output-bin span. Given the flag and the fixed matrix, the actual and ideal states each factor across components. The operator accepting at least one component is \(I-\bigotimes_i (I-F_i)\), with \(F_i=\bigoplus_yF_{i,y}\). Its actual probability is at least the union term in the first line of (5), while the ideal probability is at most \(r e^{-\gamma}\). The trace-distance variational bound proves the line.

### 2.2 Exact-collision control with one good leg

For one component and a family of operator blocks \(Z_x\) (not necessarily Hermitian), let \(T_A\) aggregate them into bins and \(U\) put their sum with weight \(1/K\) at each bin. Let \(D_A=T_A-U\). With a unit-trace reference \(R\) supporting all their rows and columns, a trace-norm Cauchy–Schwarz bound followed by the exact collision identity gives
\[
 \mathbb E_A\|D_A(Z)\|_1
       \le\left((K-1)\sum_x
                   \|R^{-1/2}Z_x\|_2^2\right)^{1/2}.             \tag{7}
\]
Indeed \(\|D_y\|_1\le\|R^{1/2}\|_2\|R^{-1/2}D_y\|_2\). Sum in \(y\), use Cauchy–Schwarz and then Jensen. In the weighted squared-norm expansion the coefficient of a pair \(x,x'\) is \(\mathbf1_{\{Ax=Ax'\}}-1/K\). Its mean is zero for different strings and \(1-1/K\) otherwise. This is exact for a uniform matrix, since the image of a nonzero difference under each independent row is uniform. It includes maps with zero rows. We do not replace the equality by an inequality on off-diagonal terms of arbitrary non-Hermitian blocks.

Take \(a=\log K+\gamma\) and \(P_x=I-Q_x(a)\), within the reference support. The pinching inequality and threshold give
\[
                   P_x R_x P_x\preceq v^*e^{-a}R .
\]
For \(Z_x=P_x R_x D_x'\), with \(D_x'\) equal to \(P_x\) or \(Q_x(a)\), factor \(R^{-1/2}Z_x=(R^{-1/2}P_x R_x^{1/2})(R_x^{1/2}D_x')\). The first factor has operator norm squared at most \(v^*e^{-a}\), and the sum over \(x\) of the second squared Hilbert–Schmidt norms is at most one. Therefore (7) is at most \(\sqrt{v^*e^{-\gamma}}\) for these pieces. The same trace bound for \(Q_x R_x P_x\) follows by adjointing. No positivity is claimed for a cross piece.

### 2.3 Upper bound for the product

Write \(P_i=\bigoplus_xP_{i,x}\), and use \(P=\bigotimes_i P_i\), \(Q=I-P\), and \(\rho=\bigotimes_i\rho_i\) for the conditional input. Decompose
\[
                    \rho=Q\rho Q+P\rho P+P\rho Q+Q\rho P .
\]
The first term is positive and has trace \(1-\prod_i(1-p_i(\log K_i+\gamma))\). Its contribution to half the norm of \((\bigotimes T_{A_i}-\bigotimes U_i)(\rho)\) is at most that trace. The other terms are a sum of at most \(2^{r+1}-1\) tensors: \(P\rho P\) is one tensor; expand \(P\rho Q=P\rho-P\rho P\) into tensors whose \(i\)-th factor is \(P_i\rho_iP_i\) or \(P_i\rho_iQ_i\), with at least one second choice, and take adjoints for \(Q\rho P\). Thus every local factor has a good leg, and its trace norm is at most one. Telescope \(\bigotimes T_{A_i}-\bigotimes U_i\) on each tensor into a sum with one \(D_{A_i}\) at a time. Both the aggregation and ideal map contract the trace norm even for a non-Hermitian block family, by the block triangle inequality. The trace norm of a tensor product is the product of its trace norms. Using (7) for the distinguished component in each summand gives an expected cost at most \(C_r\sqrt{v^*e^{-\gamma}}\), for example \(C_r=r(2^{r+1}-1)\). This proves the second line of (5). No independence among the matrices is needed: after contracting the other factors the estimate for each summand uses only the marginal seed law of its distinguished component.

In particular, the proof does not condition the actual state by measuring the good events and discarding the cross terms. It bounds those cross terms after the **centered** hash map. Replacing this step by gentle measurement would in general give the wrong constant error profile.

## 3. Pinching can be coupled to one classical information spectrum

The following elementary coupling works for any pair \(\rho,\sigma\) with unit-trace \(\rho\) supported on \(\sigma\); \(\sigma\) need not have unit trace. Let \(\bar\rho\) be the pinch of \(\rho\) by \(\sigma\), with \(v\) positive eigenblocks of \(\sigma\). Choose an eigenbasis \(\phi_a\) of \(\rho\), with eigenvalues \(r_a\), and a joint eigenbasis \(\psi_b\) of \(\bar\rho,\sigma\), with eigenvalues \(\bar r_b,s_b\). Put mass
\[
               r_a|\langle\phi_a,\psi_b\rangle|^2
\]
on \(a,b\), using only pairs of positive mass. The \(b\) marginal is \(\bar r_b\). The surprise \(L_{\rm pin}=\log s_b-\log\bar r_b\) has the pinched law; \(L_{\rm NS}=\log s_b-\log r_a\) has the Nussbaum–Szkoła law of the **unpinched** pair. The latter law as a distribution of eigenvalue pairs is independent of the bases used within degenerate eigenspaces. In particular it is a product-sum law for tensor pairs.

Set \(D=\log(r_a/\bar r_b)\), the difference \(L_{\rm pin}-L_{\rm NS}\). With kernels omitted,
\[
 \mathbb E e^{-D}
   =\sum_{a:r_a>0,b}\bar r_b|\langle\phi_a,\psi_b\rangle|^2\le1,
 \qquad
 \mathbb E e^D=\operatorname{Tr}\rho\,\bar\rho^{-1}\rho\le v .
\]
The last inequality uses \(\rho\preceq v\bar\rho\), so \(\rho^{1/2}\bar\rho^{-1}\rho^{1/2}\preceq vI\). This is valid on the support, including rank-deficient states: the norm bound follows from the equal nonzero singular values of the two product orders. Therefore
\[
             \Pr\{|L_{\rm pin}-L_{\rm NS}|>t\}
                            \le (1+v)e^{-t}\quad(t\ge0).          \tag{8}
\]
This couples the full scalar distribution; it is not an equality of spectral projectors for noncommuting states.

## 4. Classical joint limit and uniform rate

For fixed \(z^n\), the conditional pair in component \(i\) is \((\bigotimes_j\rho_i^{z_j}, I_{X_i^n}\otimes R_i)\). The number of distinct positive eigenvalues of \(R_i\) is at most polynomial in \(n+1\), uniformly in the flag word: its product eigenvalues are indexed by the counts of each of finitely many fixed flag/eigenvalue pairs. Apply (8) separately for each \(i\), using independent couplings conditional on \(z^n\). The joint vector of pinched variables then has conditional law equal to the independent product of those used in (5), while the coupled unpinched vector is a sum over the \(n\) positions of independent scalar Nussbaum–Szkoła variables per component conditional on the flags. After drawing the i.i.d. flags first, the vector summands are i.i.d. across positions. Within one summand, the variables are independent conditional on the flag, but not necessarily unconditionally independent.

On a flag \(z\), the scalar mean is \(h_i(z)\). Its variance \(v_i(z)\) is
\[
 \operatorname{Tr}\rho_i^z
     \big(\log\rho_i^z-\log(I_{X_i}\otimes R_{i,z})+h_i(z)I\big)^2 ,
 \qquad R_{i,z}=\operatorname{Tr}_{X_i}\rho_i^z.                 \tag{9}
\]
The numbers in (9) agree with the classical pair distribution by expanding the square in the two eigenbases; the two mixed products have the same real trace because \(\rho_i^z\) commutes with its own logarithm. Kernels may be assigned logarithm zero; the quadratic expression is evaluated on the state. All positive single-letter spectral values are from a fixed finite list, so all moments used are finite. The law of total covariance now gives (2).

Choose \(\gamma=C\log(n+1)\) with fixed \(C\) large compared to the uniform exponent in the positive spectral count. Use \(t=\gamma\) in (8), which shifts the thresholds in (5) by at most \(\gamma\) except on probability \(O(n^{-2})\), choosing \(C\) larger if necessary for both (5) errors. The classical multivariate central limit theorem then implies both averaged union terms in (5) tend to \(\theta(b)\) at all indicated continuity thresholds. Under positive marginal variances the convex-set Berry–Esseen bound gives uniform \(O(n^{-1/2})\) error for the upper orthants (the complements of the union events). If \(\Sigma\) is singular, work on its range: the centered summands lie there almost surely and intersections of orthants with it are convex. Moving the Gaussian thresholds by \(O(\log(n+1)/\sqrt n)\) then costs at most that order by the bounded one-dimensional marginal Gaussian densities and a union of strips. Zero-variance coordinates separated from their threshold cost nothing for sufficiently large \(n\); a zero-variance coordinate at \(b_i=0\) is not covered unless the joint continuity hypothesis already makes the limit unambiguous.

Average (5) over the flag word; the trace norm of a block-diagonal flag state is the weighted average of its conditional trace norms. The resulting lower bound \(L_n\) holds for **each fixed matrix**, while the upper \(U_n\) holds in mean. When both are within \(\varepsilon_n\) of the Gaussian target, \(\mathbb E_A|\delta_n(A)-\theta|\le |L_n-\theta|+(U_n-L_n)\le3\varepsilon_n\), and the deterministic infimum is also squeezed between \(L_n,U_n\), whether taken over all choices or just those in the chosen public-seed support. This proves (3) and the rate. No convergence for every possible matrix is asserted.

## 5. Exact entropy face and examples

The conditional product assumption (1) is equivalent to
\[
                  \sum_i H(X_i\mid E)=H(X_1\cdots X_r\mid E).
                                                                  \tag{10}
\]
For one implication use the product form conditioned on the direct-sum flag and the chain rule. For the other, the difference in (10) is a sum of nonnegative conditional mutual informations, by the chain rule in any coordinate order. Put \(X_1\) last to see \(I(X_1:X_2\cdots X_r\mid E)=0\). The Hayden–Jozsa–Petz–Winter equality theorem then decomposes \(E\) into direct sums of a factor for \(X_1\) and a factor for the remaining registers as in (1) with two factors. After tracing out \(X_1\), the remaining difference in (10) is the flag-weighted average of the residual differences on the second factors, because the first side factor is then independent and the flag is known. Nonnegativity forces each residual deficit to be zero. Repeat within each flag to obtain (1), without requiring full rank or an externally supplied flag.

For \(R=\prod_i\mathbb F_{q_i}\) acting on itself as a module, the quotient labels are precisely the coordinate subsets. On a feasible normalized entropy face where all singleton quotients are tight at a common rate, joint feasibility together with strong subadditivity forces (10). Indeed singleton tightness makes their sum equal to the rate times \(\sum_i\log q_i\); feasibility lower bounds the joint entropy by that same expression, and the subadditivity chain gives the opposite inequality. Thus the operational limit here applies in particular to the fully active singleton face of this split module. It does not address nonsplit modules or other active faces with no conditional product structure. In the language of the [quotient fluctuation note](cq-quotient-shannon-face.md), the singleton covariance agrees with (2): on a flagged product support the common reference factors cancel from each singleton log-likelihood leaving only the corresponding side component and its flag-dependent mean.

For a simple correlated example, take two binary components and a fair shared flag. At flag 0 each symbol is deterministic; at flag 1 both symbols are fair and independent. With no additional side information, the conditional entropies are 0 and \(\log 2\), all within-flag variances vanish, and \(G_1=G_2\) nondegenerate. At \(b_1=b_2=0\), the joint trace-distance limit is \(1/2\), not the independent-tail value \(3/4\).

A noncommuting version keeps flag 0 deterministic. At flag 1 a uniform bit in each component has conditional side states \(|0\rangle\) and \(|+\rangle\) on its own qubit. They do not commute. The conditional entropy \(h=\log 2-S((|0\rangle\langle0|+|+\rangle\langle+|)/2)\) is strictly positive, and its information variance \(v>0\) since the two positive eigenvalues of the average are unequal and both spectral weights occur. Then \(\Sigma_{11}=\Sigma_{22}=v/2+h^2/4\), and \(\Sigma_{12}=h^2/4\). At zero thresholds the joint limit is strictly below \(3/4\) and above \(1/2\): a bivariate standard Gaussian with correlation \(\rho\) gives the union probability \(3/4-\arcsin(\rho)/(2\pi)\).

## Sources and scope

* [Shen, Gao and Cheng, optimal second-order quantum privacy amplification](https://arxiv.org/abs/2202.11590) already give the one-source optimal second-order rate via a direct trace-distance analysis. [Regula and Tomamichel, *Rethinking quantum smooth entropies*](https://arxiv.org/abs/2603.04493) gives tighter one-shot results for the same one-source task, including non-positive smoothing formulations. We do not assert a new scalar optimum. The point here is the **joint** operational limit with a shared flag, including its covariance, a union bound that is tight to second order, and convergence in mean of the individual public-matrix distances. The proof explicitly handles the product-conditioned cross terms.
* [Colomer and Winter, decoupling without simultaneous smoothing](https://doi.org/10.1007/s00220-024-05156-7) give broader multiuser achievability bounds, not the conditional-product exact trace window above. Our proof does not assert general simultaneous quantum typicality or a joint spectrum for arbitrary overlapping submodules.
* [Hayden, Jozsa, Petz and Winter](https://arxiv.org/abs/quant-ph/0304007) supply the Markov structure used in §5. The eigenbasis-pair distribution is from [Nussbaum and Szkoła](https://arxiv.org/abs/quant-ph/0607216); (8) is the direct pinching comparison used here. The rate uses the [convex-set Berry–Esseen bound](https://doi.org/10.1016/S0378-3758(02)00094-0).
* All statements concern fixed mathematical input states and their forward hash output distributions. They are not statements about unknown-state inference, deployed protocols, or general Ring-LWE.
