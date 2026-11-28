# Heteroscedastic third-order profiles of fixed-type sum fibres

The \(m^2/n\) correction in a sparse sum fibre is not determined by the dimension of the active space alone. It is one quarter of the average squared normalized conditional covariance. The formula applies separately to all active spaces, including proper spaces with different and possibly singular class covariances, and permits ties of the offsets.

## 1. Model and theorem

Let \(S\subset\mathbb Z^d\) be finite, with empirical types \(p_n\to p\) that are positive on all of \(S\) in the limit. The planted word \(x\in S^n\) has type \(p_n\). The \(m\)-row observation consists of \(Ax\) for independent Bernoulli entries of mean \(\tau_n\), and the coordinatewise image of \(x\) in \(\mathbb R^d/U\) for a fixed subspace \(U\). All competitors have the same empirical type. Write \(Z_U(m)\) for the cardinality of the resulting fibre. Let \(\mathcal L\) be the finite collection of spans of subsets of \((S-S)\cap U\). For \(V\in\mathcal L\), write \(\mathcal C_V\) for the partition of \(S\) by \(V\)-cosets, \(r_V=\dim V\), and \(h_{p}(V)\) for the conditional entropy of a letter given its class. Suppose that
\[
 c_*=\max_{V\in\mathcal L,\ r_V>0}\frac{2h_p(V)}{r_V}>0,\quad
 R=n\tau_n\longrightarrow\infty,\qquad
 \frac{\log n\,\log R}{R}\longrightarrow c_*.
\]
Call the spaces attaining the maximum **active**, and denote their collection by \(\mathcal A\). Put \(m_t=\lfloor(\log n+t)/\tau_n\rfloor\), \(a_0=m_0/n\), \(b_0=m_0^2/n\). All logs are natural.

For each active \(V\) take intrinsic integer coordinates in a basis of
\(\Lambda_V=\operatorname{span}_{\mathbb Z}((S-S)\cap V)\), and subtract one representative per \(V\)-class to express its letters intrinsically. Let \(\Sigma_{C,n}\) be the covariance in class \(C\) with type \(p_n(\cdot\mid C)\), \(P_C=p_n(C)\), and put
\[
 \Sigma_n=\sum_C P_C\Sigma_{C,n},\qquad
 W_C=\Sigma_n^{-1/2}\Sigma_{C,n}\Sigma_n^{-1/2},\qquad
 D_{V,n}=\sum_C P_C\operatorname{tr}(W_C^2).
\]
Then \(\Sigma_n\) is positive definite, uniformly in \(n\), because the combined differences generate \(\Lambda_V\). Its determinant is taken in the stated integral coordinates. The traces defining \(D_{V,n}\) are independent of the choice of real coordinates: equivalently they are \(\operatorname{tr}((\Sigma_n^{-1}\Sigma_{C,n})^2)\). Define
\[
 e_{V,n}=\frac{r_V}{2}\log(2\pi {\rm e}R)+\frac12\log\det\Sigma_n,\qquad
 \kappa_{V,n}=\frac{e_{V,n}-nh_{p_n}(V)/m_0}{a_0}.
\]

**Theorem.** For each fixed \(T>0\), uniformly over the ordering of the planted word,
\[
 \sup_{|t|\le T}\left|\frac{\log Z_U(m_t)}{b_0}
          -\max\left(0,\max_{V\in\mathcal A}
                          [\,D_{V,n}/4-\kappa_{V,n}\,]\right)\right|
                \ \longrightarrow_{\Pr}\ 0.                         \tag{1}
\]
If \(\limsup_n\max_{V\in\mathcal A}(D_{V,n}/4-\kappa_{V,n})<0\), with high probability every fibre throughout the window consists exactly of rearrangements of the unseen columns within their \(U\)-classes. The compact-window marked Poisson process and centred uniqueness hitting law are then those of the pinned unseen-colour clock. If the inner maximum has positive lower limit, the log-fibre grows at least as a positive multiple of \(b_0\). No finer boundary law is asserted.

For a single class one has \(D_{V,n}=r_V\). More generally \(D_{V,n}-r_V=\sum_C P_C\|W_C-I\|_F^2\), so heteroscedasticity strictly increases the coefficient whenever the conditional covariances are unequal. For example \(S=\{(0,0),(1,0),(0,1),(2,1)\}\) with masses \(3/8,3/8,1/8,1/8\) and \(U=\mathbb R^2\) has a unique active space, the horizontal line. For any other line each class has at most two letters, and a two-letter class has unequal weights; its conditional entropy is strictly below \(\log 2\). The full-space conditional entropy is \(\log 2+h_2(1/4)<2\log2\). On the active line the two covariances are \(1/4,1\), the average is \(7/16\), and \(D=76/49>1\).

Throughout the proof fix one \(t\) and write \(m=m_t\), \(a=m/n\), \(b=m^2/n\), \(\tau=\tau_n\). Thus \(a\asymp(\log R)^{-1}\) and \(R\asymp\log n\log\log n\). Constants can depend on the limiting positive type and the fixed alphabet. Uniform small errors below may be made deterministic by choosing slowly vanishing tolerances on events of probability \(1-o(1)\). We suppress \(V,n\) in class quantities when the active space is fixed.

## 2. Reduction and sparse exceptional exposure

Let \(J_n=\lfloor n/(\log R)^6\rfloor\). For a candidate take \(V\) to be the span of nonzero differences occurring at least \(J_n\) times. The exceptional set \(E=\{j:y_j-x_j\notin V\}\) has size at most \(s_n=|S-S|J_n\). The number of choices of \(E\) and its assigned letters is \(\exp(O(s_n\log(n/s_n)))=\exp(o(ma^2))\). Once a choice is fixed, residual class counts must match. The conditional entropy count and the repeated-binomial atom bound of the first and second clocks remain valid at the new cutoff: \(J_n\tau\asymp R/(\log R)^6\), so the probability over \(m\) rows is at most \(\exp[-(mr_V/2)\log R+O(m\log\log R)]\). A nonactive \(V\ne0\) loses a fixed linear-in-\(n\) entropy gap, and \(V=0\) is exactly the stopping-support regime of the first clock (whose argument does not require an entropy margin). Thus only active \(V\) matter on the \(b\)-scale. For each active \(V\), outside \(E\) define the residual masses \(\alpha_a,\beta_b\) of planted and assigned letters after division by \(n\). Within each class both sum to \(P'_C\). If a joint table \(\pi_{ab}\) is not within \(\epsilon_n=(\log R)^{-1/4}\) in sup-norm of the conditional product \(\pi^0_{ab}=\alpha_a\beta_b/P'_C\), it loses at least \(c n\epsilon_n^2\) in the conditional entropy count by Pinsker, which dominates \(m\log\log R\). Including the polynomial number of tables and all exceptions, far competitors of this \(V\) have expected count at most
\[
 \exp\big[n h_{p_n}(V)-m e_{V,n}-\omega(b)\big].
\]
These statements use only the \(O(s_n)\) change in residual entropies by deletion and the cited frequent-atom argument. The rank-zero conclusion means all its colliding differences are on unseen columns with probability tending to one.

For an active \(V\), take full intrinsic coordinates \(u_a\) as in §1 and use class-centred, whitened vectors \(z_a=\Sigma_n^{-1/2}(u_a-\mu_C)\), where \(\mu_C\) is the intrinsic class mean. Thus
\(\sum_{a\in C}p_n(a)z_a=0\), \(\operatorname{Cov}(z\mid C)=W_C\), and \(\sum_C P_CW_C=I_r\). All \(z_a\) are uniformly bounded. Write \(K_{ia}\) for the planted counts, \(D_{ia}=K_{ia}-Rp_n(a)\), and \(w_i=\sum_a D_{ia}z_a\). The planted count events used below are
\[
 \begin{split}
 &K_i=\sum_aK_{ia}\le 2R\ \text{for every }i,\qquad
 \#\{i:\max_a|D_{ia}|>R^{7/12}\}=o(ma^2 R^{-1/6}),\\
 &\frac1{mR}\sum_i D_{ia}D_{ib}=(1-\tau)p_n(a)1_{a=b}+o(a)
                                      \quad\text{for all }a,b .
 \end{split}                                                         \tag{2}
\]
The binomial tails give respectively a union bound \(m e^{-cR}=o(1)\) and per-row \(O(e^{-cR^{1/6}})\); for the last claim use independence between rows and bounded fourth moments after division by \(\sqrt R\), with \(m^{-1/2}=o(a)\). Restricting the sums to full-count ordinary rows costs \(o(maR)\), by the fourth moments and the exponential tail, or by imposing the corresponding high-probability estimate for the discarded sum.

For every fixed exceptional choice expose \(\mathcal K=(K_{ia})\) and \(A_E\). Write \(D^E_{ia}=\sum_{j\in E:x_j=a}(A_{ij}-\tau)\), \(D'_{ia}=D_{ia}-D^E_{ia}\). Choose a linear map extending intrinsic whitened coordinates on \(V\) and let \(L^E_i\) be the image under this map of \(\sum_{j\in E}(A_{ij}-\tau)(y_j-x_j)\). The extension is fixed for this \(V,n\), uniformly bounded, and the difference letters on \(E\) are fixed in this exposure. Uniformly over all exceptional choices,
\[
       \frac1{mR}\sum_i(\|D^E_i\|^2+\|L^E_i\|^2)=o_{\Pr}(a^2).       \tag{3}
\]
Here is the stronger estimate needed relative to second order. Put \(\delta=s_n/n\) and truncate one normalized row norm \(u_i=\|D^E_i\|/\sqrt R\) or \(\|L^E_i\|/\sqrt R\) to zero when \(K_i>2R\). Then \(0\le u_i\le C\sqrt R\). Bernstein gives
\(\Pr(u_i>u)\le C_1\exp[-c_1u^2/(\delta+u/\sqrt R)]\). Integrating the tail of \(\exp(c_2u_i^2)\), split at \(u=\delta\sqrt R\). Up to this split the exponent is bounded by \(-c u^2/\delta\) after including \(c_2u^2\), and its integrated contribution is \(O(\delta)\). Above the split it is \(\le-c u\sqrt R\) by taking \(c_2\) small relative to \(C,c_1\); that contribution is \(O((1+\delta R)e^{-c'\delta R})=o(\delta)\), since \(\delta\asymp(\log R)^{-6}\). Thus the per-row exponential moment is \(1+O(\delta)\). Use independence across rows for each choice; a tolerance \(\eta a^2\) with deterministic \(\eta\to0\) slowly enough has \(m\eta a^2\gg m\delta+s_n\log(n/s_n)\). The union over choices proves (3), removing the truncation on (2). Each local event for (3) is measurable using only that particular exposure.

A row is retained for that exposure if the full count is ordinary and \(\|D^E_i\|,\|L^E_i\|\le R^{7/12}\). The additional discarded fraction is \(o(a^2 R^{-1/6})\) by (3). On ordinary full rows the quadratic functions of \(D_i/\sqrt R\) are \(O(R^{1/6})\), and so deleting these rows costs \(o(ma)\) in the sum of normalized quadratic terms and in the \(m\log R\) prefactor. This applies uniformly across exposures. Hence the last estimate of (2) holds over the exposure's retained rows with the same \(o(a)\) errors.

## 3. Conditional rate and the within-class anchors

Fix one active \(V\), one exceptional choice and a near residual joint table. All estimates are uniform on the local exposed events of §2. On a retained row put \(K'_{ia}=K_{ia}-\sum_{j\in E:x_j=a}A_{ij}=\tau n\alpha_a+D'_{ia}\). The row outside \(E\) is a sample without replacement within each planted colour, independently across colours and rows. Its residual candidate proportions are \(\nu_a(b)=\pi_{ab}/\alpha_a\). Let \(z_a^x,z_b^y\) be the class-centred whitened vectors under the respective residual marginals, using the original whitening matrix \(\Sigma_n^{-1/2}\). They differ from the full \(z\)'s by \(O(\delta)\). Set \(M_a=\sum_b\nu_a(b)z_b^y\) and \(q_{ab}=(\pi_{ab}-\pi^0_{ab})/\pi^0_{ab}\) within each class; set \(\gamma^2=\sum\pi^0_{ab}q_{ab}^2\). In particular \(\gamma=O(\epsilon_n)\) and \(\|M_a\|=O(\gamma)\). All displayed sums indexed by \((a,b)\) below run over matching classes.

Compare, on a retained row, the joint selected counts with the model of \(K'_{ia}\) independent draws from \(\nu_a\) in each colour. The pointwise factor for their laws lies in \(\exp[\pm O(R^2/n)]\) by expanding the normalized falling factorials; it also bounds all image probabilities and nonnegative expectations. Since \(mR^2/n=o(b)\), products across rows cost \(e^{o(b)}\), and this also holds for ratios after conditioning on row collisions (with a changed constant). The categorical mean of the residual candidate sum is \(\sum_a D'_{ia}M_a\), because \(\sum_{a\in C}\alpha_aM_a=0\). If a fixed target is off the appropriate lattice the collision is impossible. Otherwise its value, denoted \(T_i\), for the sum of the \(z^y\)'s is
\[
 T_i=\sum_a D'_{ia}z_a^x-L^E_i+
             \sum_C\left(\sum_{a\in C}D'_{ia}\right)(\mu_C^x-\mu_C^y),
\]
where the last means are in whitened coordinates before centering. Indeed the uncentered \(E\) shift equals \(L^E_i+\tau\sum_{j\in E}\phi(y_j-x_j)\) for the linear extension \(\phi\) used in §2, and equal types give
\(\sum_C nP'_C(\mu_C^x-\mu_C^y)=\sum_{j\in E}\phi(y_j-x_j)\). Hence \(T_i=w_i+u_i\), where \(\sum_{\rm ret}\|u_i\|^2/(mR)=o(a^2)\), by (2), (3), and the \(O(\delta)\) change of class means. Both \(w_i\) and \(u_i\) are \(O(R^{7/12})\) on retained rows.

In the categorical comparison let \(\Gamma_i\) be the covariance of the whitened residual candidate sum. Because the marginal is \(\beta\), its normalized covariance is
\[
 \Gamma_i/R=I_r-\sum_a \alpha_a M_aM_a^{\mathsf T}
                              +O(\delta+R^{-5/12}).                  \tag{4}
\]
The first term comes from the centred second moments, and is \(I_r+O(\delta)\) before the change in row counts. There is no linear term in the coupling error. All available letters in a class have proportions bounded below; the union of class differences in the categorical supports generates \(\Lambda_V\). Each colour contributes \(\asymp R\) draws. The uniform exponentially tilted lattice estimate in §2 of the pinned second-order clock applies in intrinsic integer coordinates. For deviations \(O(R^{7/12})\) its log error can be taken \(O(R^{-1/5})\): the cubic saddlepoint cost is \(O(R^{-1/4})\), Taylor expansion on Fourier radius \(R^{-2/5}\) has error \(O(R^{-1/5})\), and the remaining Gaussian tails and uniform aperiodicity give \(O(\exp(-cR^{1/5}))\) relative error. Uniformly bounded changes by the fixed real whitening and support-size constants do not affect these estimates. In whitened coordinates a lattice density factor \((\det\Sigma_n)^{-1/2}\) must accompany the Gaussian point mass.

Expanding its quadratic exponent using (4), the collision probability has log upper bound
\[
            -m e_{V,n}+m L+O(m\gamma^2)+o(b),\qquad
 L=\sum_{a,b}(\pi_{ab}-\pi^0_{ab})(z_a^x)^{\mathsf T}z_b^y .        \tag{5}
\]
To check the orders, the leading sum of \(\|w_i\|^2/(2R)\) is \(mr/2+o(b)\) by (2). The rare-target error \(u_i\) is \(o(a)\) in empirical root mean square after division by \(\sqrt R\); Cauchy–Schwarz makes its quadratic-expansion cost \(o(b)\). The expectation part of \(\sum_i w_i^{\mathsf T}\sum_a D'_{ia}M_a/R\) is \(m(1-\tau)\sum_a p_n(a)z_a^{\mathsf T}M_a\) by (2); its residual error is \(o(b)\) by (2)–(3). Replacing \(p_n(a),z_a\) by \(\alpha_a,z_a^x\) costs \(O(m\delta\gamma)\); the product-table term is zero, and the coefficient is \(mL+o(b)\). The squared means cost \(O(m\gamma^2)\). The normalized covariance errors give \(O(m(\gamma^2+\delta+R^{-5/12}))\) times a bounded normalized quadratic average, plus a log-determinant error of the same order. Discarded rows cost \(o(b)\) by §2 and use collision probability at most one. On any retained row the same local calculation gives the lower collision atom \(\exp[-O(R^{1/6}+\log R)]\).

The conditional table entropy loss is
\(I=\sum_{a,b}\pi_{ab}\log(\pi_{ab}/\pi^0_{ab})\ge(1-O(\epsilon_n))\gamma^2/2\)
by Taylor expansion with \(\sum_{a,b}\pi^0_{ab}q_{ab}=0\). The statistic \((z_a^x)^{\mathsf T}z_b^y\) has squared norm \(D_{V,n}+O(\delta)\) under \(\pi^0\), by conditional independence in each class and the trace-of-product covariance identity. Thus \(L\le\sqrt{D_{V,n}+O(\delta)}\,\gamma\). Consequently
\[
      \sup_{\rm near}\{mL+O(m\gamma^2)-nI\}
                              \le bD_{V,n}/2+o(b).                  \tag{6}
\]

### 3.1. Classwise concentration under a total collision

We need a finer event than just (5). Fix a retained row in the categorical model. Let \(S_{iC}\) be its sum of \(z_b^y\) samples inside class \(C\). Total collision means \(\sum_C S_{iC}=T_i\). Tilt all the draws by a vector \(\lambda_i\) so that the total mean is \(T_i\). The saddlepoint bounds used above give
\[
 \lambda_i=\Gamma_i^{-1}(T_i-\textstyle\sum_a D'_{ia}M_a)
                                         +O(R^{-5/6}),
 \qquad \|\lambda_i\|=O(R^{-5/12}).
\]
Let \(\widetilde\mu_{iC}\) be the class mean under this tilt. The covariance for the single class before tilting is
\(R[P_CW_C+O(\gamma^2+\delta+R^{-5/12})]\), by the same marginal expansion as (4) for that class. Its un-tilted mean is \(\sum_{a\in C}D'_{ia}M_a\). Taylor expansion of the class mean therefore gives
\[
      \frac1{mR}\sum_{\rm ret}
             \left\|\widetilde\mu_{iC}-P_CW_C w_i\right\|^2=o(1).    \tag{7}
\]
Indeed (2)–(3) give bounded empirical moments of \(D'_i,w_i\) and \(o(a^2)\) for \(u_i\) after division by \(\sqrt R\). All linear errors from \(\gamma,\delta,R^{-5/12}\) tend to zero, and the per-row Taylor remainder \(O(R^{1/6})\) is \(o(\sqrt R)\). This estimate concerns the class mean under the total **tilt**, not an assumed exact allocation conditional on the hit.

For weights \(\vartheta_i\in\mathbb R^r\) measurable from the exposure, zero off retained rows, satisfying \(\sum_i\|\vartheta_i\|^2\le r\), \(\max_i\|\vartheta_i\|=O(L_n/\sqrt m)\) with \(L_n=(\log R)^{1/4}\), the following stronger conditional concentration holds:
\[
     \sum_{\rm ret}(S_{iC}-\widetilde\mu_{iC})\vartheta_i^{\mathsf T}
                    =o(\sqrt{mR}) \quad\text{for every }C           \tag{8}
\]
except with conditional probability \(\exp[-\omega(b)]\), uniformly over the exposed data and the near table. To prove it, conditioning the categorical row model on a collision is unchanged by the total tilt. Tilt again with a vector \(h\) only on one class. The conditional moment of \(\exp[\langle h,S_{iC}-\widetilde\mu_{iC}\rangle]\) is exactly the corresponding unconditioned tilted moment multiplied by the ratio of the two total hit atoms, before and after this second tilt. The numerator's new mean differs from the target by \(O(R\|h\|)\). For \(\|h\|=O(\eta L_n/\sqrt R)\), with \(\eta=a^{1/8}\), the local estimate just used bounds this ratio above by \(\exp[O(\|h\|+R^{-1/5})]\): both covariance determinants differ relatively by \(O(\|h\|)\), the original target is exactly at the mean, and the new quadratic exponent is nonpositive. The unconditioned centred moment is at most \(\exp[O(R\|h\|^2)]\) by a bounded-summand Taylor bound. This proves the conditional estimate without an independence claim between different class sums in the same row.

For any fixed matrix entry of (8), use the tilt \(h_i=\pm s(\vartheta_i)_j e_k\), where \(e_k\) is a coordinate vector and \(s=c\eta\sqrt{m/R}\) for small fixed \(c>0\). By the independent conditional row laws, the conditional log moment is \(O(Rs^2+s\sqrt m+mR^{-1/5})\). Exponential Markov at deviation \(\eta\sqrt{mR}\) gives \(\exp(-c'\eta^2 m)\), because the last two terms are \(o(\eta^2 m)\). Since \(\eta^2\gg a\), union over the finitely many entries and classes and the relative hypergeometric comparison gives (8) in the original conditional model as well. This relative comparison needs to be made only on retained rows, since the event uses only those rows and exact conditional rows are independent.

## 4. The class-weighted stopped score

Let \(L_n=(\log R)^{1/4}\). To define original scores, keep only full-count ordinary rows with \(\|w_i\|\le L_n\sqrt R\); call them clipped rows retained for scoring. Set
\[
   H=\sum_{\rm clipped\ retained}w_i w_i^{\mathsf T},\qquad
   \theta_i=H^{-1/2} w_i\ \text{there},\quad \theta_i=0\ \text{elsewhere},
   \qquad S_i=\sum_{j\le i}\theta_j\theta_j^{\mathsf T}.
\]
By (2) and the fourth-moment tail, on a further planted count event \(H=(1+o(1))mR I_r\) in relative operator norm and, for every colour \(a\),
\[
     \frac1{\sqrt{mR}}\sum_i D_{ia}\theta_i
                                 =p_n(a)z_a+o(1).                  \tag{9}
\]
Indeed the covariance \(\sum D_{ia}w_i/(mR)\) tends to \(p_n(a)z_a\), and omitting the clipped part has \(o(1)\) cost by bounded fourth moments, Cauchy–Schwarz and Markov. Thus \(S_m=I_r\) and \(\max_i\|\theta_i\|=O(L_n/\sqrt m)\). All these events are functions only of the planted counts.

Write \(B_{iC}\) for row \(i\) restricted to the full planted class \(C\), centred by its class average, as a column vector on those sites. The prefix score matrix on those sites is \(V_{iC}=\sum_{j\le i}B_{jC}\theta_j^{\mathsf T}\). At any matrix \(V\) on that class, write \(\|V\|_{W_C}^2=\operatorname{tr}(W_C V^{\mathsf T}V)\). With high probability in the planted matrix, for a deterministic \(\xi_n\to0\) we have
\[
 \begin{split}
 &V_{iC}^{\mathsf T}V_{iC}\preceq R P_C(S_i+\xi_n I_r)
                                   \quad\text{for all }i,C,\\
 &\sum_C\|V_{mC}\|_{W_C}^2\le D_x+(D_{V,n}+\xi_n)Ra,\qquad
   D_x=\sum_{i,C} \theta_i^{\mathsf T}W_C\theta_i
                    \left(K_{iC}-\sum_{a\in C}\frac{K_{ia}^2}{np_n(a)}\right).
 \end{split}                                                       \tag{10}
\]
Conditional on the counts decompose \(B_{iC}\) orthogonally into its planted-colour-constant mean and residual. The squared norm of each residual is the term in parentheses; covariance operator norm is \(O(R/n)\) by uniform sampling within colours. For each entry of the residual prefix Gram its diagonal terms are deterministic and its cross-row part is a martingale of terminal variance \(O(R^2/n)\): independent zero-mean residuals make different unordered row pairs orthogonal, the expected squared inner product of a pair is \(O(R^2/n)\), and the squared coefficient sum is \(O(1)\) since \(\sum\theta_i\theta_i^{\mathsf T}=I_r\). Doob over all prefixes and fixed coordinates makes its maximal norm \(o_{\Pr}(Ra)\). On nonzero-weight rows the residual norm is at most \(R[P_C+O(R^{-5/12})]\). The planted mean piece's prefix Gram has operator norm \(O(Ra)\) uniformly: the sum of its row squared norms is \(O(mR/n)\) by (2), and the score weight matrix has operator norm at most one. At the terminal time its score matrix equals
\[
             \frac{\sqrt{mR}}n Z_{x,C}+o_F(\sqrt{Ra}),               \tag{11}
\]
where \(Z_{x,C}\) has rows \(z_{x_j}^{\mathsf T}\); \(o_F\) denotes an error in Frobenius norm. This follows by (9): its value at a site of colour \(a\) is \(\sum_i\theta_i^{\mathsf T}(K_{ia}/(np_n(a))-K_{iC}/(nP_C))\); the \(C\)-average planted anchor is zero. Since \(Z_{x,C}^{\mathsf T}Z_{x,C}=n P_C W_C\), the mean piece contributes \((D_{V,n}+o(1))Ra\) to the weighted statistic. These estimates prove (10).

Also impose the high-probability events that all column counts are at most \(C_0\log n\) for a sufficiently large fixed \(C_0\), and \(\|A-\tau{\bf J}\|_{\rm op}\le C_1\sqrt R\), where \({\bf J}\) is the all-ones rectangular matrix. The first follows by Chernoff. For the second, apply Bandeira–van Handel Corollary 3.12 and Remark 3.13 to the symmetric block dilation of the centred matrix. Its independent upper-triangular entries are centred and bounded by one, and maximum row variance at most \(R\), since \(m<n\). The tail at a sufficiently large fixed multiple of \(\sqrt R\) is \(O((m+n)e^{-cR})=o(1)\).

For any one exceptional exposure erase weights on rows not retained for it, obtaining \(\theta_i^E\) and \(S_i^E=\sum_{j\le i}\theta_j^E(\theta_j^E)^{\mathsf T}\). By (3) the lost squared weight is \(o(a^2R^{-1/6}L_n^2)=o(a^2)\). Uniformly over all these choices and prefixes, replacing the full weights by the masked ones changes the full \(V_{iC}\) by \(o_F(\sqrt R a)\): it is the product of the centred matrix (restricted/projected to this class) with the deleted weight block, whose Frobenius norm is \(o(a)\). Now restrict the sites to \(C\setminus E\) and centre there, calling the resulting score \(V^E_{iC}\). This is a contraction on the space of site vectors; in particular its Gram operator and nonnegative weighted norm cannot increase. Thus (10), with \(\xi_n\) slightly enlarged, implies the following local score conditions for **each** exceptional exposure:
\[
 \begin{split}
 &(V^E_{iC})^{\mathsf T} V^E_{iC}\preceq R P_C(S_i^E+\xi_n I_r)
                                     \quad \text{for all }i,C,\\
 &\sum_C \|V^E_{mC}\|_{W_C}^2\le D_x+(D_{V,n}+\xi_n)Ra .
 \end{split}                                                       \tag{12}
\]
For the endpoint use the \(O(\sqrt R)\) bound from (10) and the \(o_F(\sqrt R a)\) perturbation. When restricting sites, centering again cancels whatever full class average was subtracted. This makes (12) a condition only on the original counts, the exceptional data and the remaining row prefixes/endpoint. The global operator norm event is used to *imply* (12), not conditioned on in any collision probability.

Fix a near candidate, its collision and the exposed data, and then the table of selected counts \(K_{iab}\) in each residual joint cell of size \(N_{ab}=n\pi_{ab}\asymp n\). We can discard two exceptional kinds of tables of conditional total probability \(\exp[-\omega(b)]\).

First, for each nonzero-score retained row, before the row collision its joint cell count has hypergeometric mean \(K'_{ia}N_{ab}/(n\alpha_a)=\tau N_{ab}+O(R^{7/12})\). Sampling Chernoff bounds deviations more than \(R^{3/4}\) from \(\tau N_{ab}\) by \(C e^{-cR^{1/2}}\); this survives division by the retained row collision probability bounded below in §3. Independence of conditional rows and union over row subsets then allow rejection of tables with more than \(m/\log R\) such rows, at conditional cost \(\exp[-\omega(b)]\). Their total squared score weight is \(O(L_n^2/\log R)=o(1)\) on every remaining table, all other nonzero-score ratios \(K_{iab}/N_{ab}\) are at most \(\tau(1+O(R^{-1/4}))\), and in all rows the ratio is \(O(\tau)\).

Second, using matrices \(Z_{x,C},Z_{y,C}\) now restricted to the residual sites and with the appropriate residual-centred rows, we require the following terminal anchors:
\[
 Z_{x,C}^{\mathsf T}V^E_{mC}
           =\sqrt{mR}[P_C W_C+o(1)],\qquad
 Z_{y,C}^{\mathsf T}V^E_{mC}
           =\sqrt{mR}[P_C W_C+o(1)].                               \tag{13}
\]
The first is deterministic given the exposed counts and follows by (9): changes due to \(D^E\) and to residual-centred vectors are \(o(\sqrt{mR})\) by (2)–(3) and Cauchy–Schwarz, and the masked weights cost \(o(\sqrt{mR})\) by their vanishing squared weight and the count second moment. The second follows by (7)–(8) with \(\vartheta_i=\theta_i^E\). Specifically \(\sum_i w_i\theta_i^{\mathsf T}=H^{1/2}\), and the removed score terms are \(o(\sqrt{mR})\) by the same Cauchy–Schwarz comparison. Because the residual-centred \(Z_{y,C}\) sums to zero, its inner product with the score equals the sum of the class candidate sample values times \(\theta_i^E\). These anchors depend only on the joint count table. All errors and rejection bound are uniform.

On a remaining fixed table, write each row restricted and centred within its residual class as the orthogonal sum of its joint-cell-constant part and its residual \(r_{iC}\), independent across cells and rows, uniform at the prescribed counts, and conditionally mean zero. Put \(q_{i-1,C}=\sum_{j<i}r_{jC}(\theta_j^E)^{\mathsf T}\). The weighted terminal norm decomposes into a deterministic diagonal, a squared mean score, and the martingale
\[
       M_i=2\sum_{j\le i,C} r_{jC}^{\mathsf T}
                                      q_{j-1,C}W_C\theta_j^E .
\]
The diagonal differs from \(D_x\) by \(o(Ra)\). To see this, the full within-colour and residual joint-cell mean-square subtractions are each \(O(R^2/n)\) after weighting, since their cell sizes are \(\asymp n\). Erased rows lose \(O(R)\) times their total squared score weight \(o(a^2)\), which is \(o(Ra)\). For deleted columns, on the degree cap the loss is \(O(|E| L_n^2\log n/m)=O(R\delta L_n^2)=o(Ra)\), by summing over their selected entries, independent of any joint table. Therefore on the local event including the degree cap only such a small diagonal deviation can occur. The same deterministic bound follows by checking the observed degrees on \(E\) in the exposed data.

For the mean score of each class, sum the two anchors. Both \(Z\) matrices are in the joint-cell-constant space, with
\[
 (Z_{x,C}+Z_{y,C})^{\mathsf T}(Z_{x,C}+Z_{y,C})
                       =2n[P_CW_C+o(1)]
\]
by the marginal covariances and near-product centring of the cross term. The active range \(J_C=\operatorname{span}\{z_a-z_b:a,b\in C\}\) (for this \(n\)) can have dimension less than \(r\); on this range all nonzero eigenvalues of \(W_C\) are uniformly bounded below, and it is the actual range of each of the residual-centred \(Z\)'s. Given fixed full positive proportions and a fixed alphabet, the lower eigenvalue bound follows by their positive-definite covariance on the original fixed class difference space and uniform invertibility of the whitening. If \(J_C\) is zero the weighted contribution is zero. On the nonzero range let \(U_C=Z_{x,C}+Z_{y,C}\). Orthogonal projection of the class mean score onto \(\operatorname{col}(U_C)\) and (13) give its Gram lower bound
\[
         (U_C^{\mathsf T}V^E_{mC})^{\mathsf T}
         (U_C^{\mathsf T}U_C)^+
         (U_C^{\mathsf T}V^E_{mC})
                    = Ra[2P_CW_C+o(1)],
\]
where \(+\) is the inverse on \(J_C\) and zero on its perpendicular. Therefore the mean part contributes at least \((2D_{V,n}-o(1))Ra\) in the weighted statistic. Together with (12), it follows that on the designated local score and degree event
\[
                       M_m\le -(D_{V,n}-o(1))Ra .                  \tag{14}
\]

### 4.1. The leading martingale cost

Stop the martingale before the first increment for which the preceding local prefix violates its Gram bound in (12) or the partial degree cap. This decision is measurable in past rows (with the exposure and fixed count table). On the full local event all original increments are kept. Since \(q_{i-1,C}\) is the projection of \(V^E_{i-1,C}\) onto the joint-cell-centred space, for a retained step
\[
       q_{i-1,C}^{\mathsf T}q_{i-1,C}
                   \preceq R P_C(S_{i-1}^E+\xi_n I_r).
\]
Also each row of \(q_{i-1,C}\) as a site-by-coordinate matrix has Euclidean norm \(O(L_n\log n/\sqrt m)\). In fact each coordinate is the weighted sum of selected hits at that site minus the cell averages; the number of hits is at most the degree cap, all cell averages are \(O(\tau)\), and \(\sum_i\|\theta_i^E\|\le\sqrt{rm}\). The matrices \(W_C\) are uniformly bounded. Set \(s=m/(2R)\). Then all cell exponent arguments \(2s(q_{i-1,C}W_C\theta_i^E)_j\) are \(O(L_n^2\log n/R)=o(1)\).

For each joint cell the vector \(q_{i-1,C}W_C\theta_i^E\) has coordinate mean zero. Hoeffding's sampling comparison for its uniform subset, or the same elementary-symmetric mean argument as in the binary proof, followed by the small-exponent Taylor bound gives a conditional log moment upper bound
\[
  2(1+o(1))s^2\sum_{C,a,b:\ a,b\in C}
     \frac{K_{iab}}{N_{ab}}\|(q_{i-1,C}W_C\theta_i^E)_{ab}\|^2 .
\]
Here the norm inside a summand is restricted to that cell. The expression is for the negative increment multiplied by \(s\); the same deterministic next upper bound applies if stopped. With \(\alpha_i=1+O(R^{-1/4})\) on table-ordinary steps, \(O(1)\) elsewhere, the total predictable bound is
\[
 \begin{split}
 &2(1+o(1))s^2\frac{R^2}{n}
   \sum_{i,C}P_C \alpha_i(\theta_i^E)^{\mathsf T}
           W_C(S_{i-1}^E+\xi_n I_r)W_C\theta_i^E\\
 &\hspace{38mm}\le (D_{V,n}+o(1))s^2 R^2/n.
 \end{split}                                                        \tag{15}
\]
Indeed the exceptional steps carry \(o(1)\) of the squared score weights. For each \(C\),
\[
  \sum_i(\theta_i^E)^{\mathsf T}W_CS_{i-1}^E W_C\theta_i^E
    =\tfrac12\operatorname{tr}(W_CS_m^E W_CS_m^E)
      -\tfrac12\sum_i((\theta_i^E)^{\mathsf T}W_C\theta_i^E)^2
    \le \tfrac12\operatorname{tr}(W_C^2)+o(1),
\]
using \(S_m^E=I_r+o(1)\); (15) follows. The bounds after substituting the caps are deterministic for this fixed table so they iterate. By (14), exponential Markov gives
\[
  \Pr(\text{local score and degree event}\mid\mathcal K,A_E,Ay=Ax)
                 \le \exp[-D_{V,n} b/4+o(b)] .                     \tag{16}
\]
To pass from a table to this displayed conditional probability add the \(\exp[-\omega(b)]\) rejection bound. If the degree cap on the already exposed sites does not hold then the local degree event is empty. No unconditional matrix norm statement is used after conditioning.

## 5. The upper bound

On the full high-probability planted event, (2)–(3) and the local score / degree event hold for each relevant exceptional choice. For each near candidate localize to just its own event. Conditionally on its own count and exceptional exposure, multiply (5) by the conditional probability (16); when the collision is impossible the contribution is zero. The number with residual table \(\pi\) has log at most \(n h_{p_n}(V)-n I+O(s_n)\) by the residual class multinomial formula. There are only polynomially many tables and \(\exp(o(b))\) exceptional choices. By (6), their total truncated first moment is at most
\[
                   \exp[n h_{p_n}(V)-m e_{V,n}
                                           +D_{V,n}b/4+o(b)].      \tag{17}
\]
This conditioning is separate for each exceptional choice. It does not condition on the fact that every other exposure and score certificate succeeds. The probability of failure of the full planted event is \(o(1)\), by the finite number of spaces, the simultaneous estimate (3), and (10). For far, nonactive and rank-zero competitors use §2. The unseen set is \(O_{\Pr}(1)\), so rank-zero contributes no \(b\)-scale growth. Markov and the finite sum over active spaces prove the upper bound of (1) at this time, with \(\kappa\) computed using \(m\) and \(a\). If every corrected exponent in (17) is negative with a fixed \(b\)-scale margin then, with high probability, no frequent competitor at this time collides, giving the exact unseen fibre.

## 6. The covariance converse

Fix any active \(V\). Consider only words that match the planted \(V\)-class at every site and permute the given type independently within each class. Conditional on \(A\) take such a word uniformly. This set has size \(\exp[n h_{p_n}(V)+O(\log n)]\), and is contained in the allowed refinements of the \(U\)-observations. Subtract each fixed affine class shift from the integer-coordinate \(r\)-vector in each observed row. Its centered whitened output has covariance
\[
 \widetilde\Sigma_0=\sum_C\frac{N_C}{N_C-1}
                          B_C B_C^{\mathsf T}\otimes W_C,
 \quad N_C=n P_C,\quad
 B_C=A_C\big(I-{\bf1}{\bf1}^{\mathsf T}/N_C\big).
\]
This is the usual finite-population covariance: entries of the same permuted class have covariance \(W_C\) at one site and \(-W_C/(N_C-1)\) between distinct sites, and classes are independent. Use the regularization \(\widetilde\Sigma_\epsilon=\widetilde\Sigma_0+\epsilon R I_{mr}\) with \(\epsilon=(\log R)^{-3}\).

### 6.1. The covariance correction

Let \(c_j\in\mathbb R^m\) be column \(j\) of the entrywise centred matrix \(A-\tau{\bf J}\), and \(C_j\) its fixed planted class. Put
\[
       G=\frac1R\sum_{j=1}^n c_jc_j^{\mathsf T}\otimes W_{C_j}.
\]
This is positive semidefinite and \(\mathbb EG=(1-\tau)I_{mr}\). Since centering by the class projection decreases the corresponding Gram matrix and all \(W_C\) are positive semidefinite,
\(\widetilde\Sigma_\epsilon/R\preceq(1+O(1/n))(G+\epsilon I)\).
The following trace estimates extend the four-moment proof in the binary case:
\[
 \operatorname{tr}(G-I)=o_{\Pr}(b),\quad
 \operatorname{tr}((G-I)^2)=(D_{V,n}+o_{\Pr}(1))b,\quad
 \operatorname{tr}((G-I)^4)=o_{\Pr}(b).                              \tag{18}
\]
For the first two, view \(G\) in \(m\times m\) blocks of size \(r\). The first trace has variance \(O(m/R)\) and negligible bias. The total squared diagonal-block error has expectation \(O(m/R+m\tau^2)=o(b)\). For \(i\ne k\), independent centred entries give
\[
    \mathbb E\,\operatorname{tr}(G_{ik}^2)
       =\frac{\sigma^4}{R^2}\sum_j\operatorname{tr}(W_{C_j}^2)
       =\frac{(1-\tau)^2 D_{V,n}}{n},
       \quad \sigma^2=\tau(1-\tau).
\]
The variance for one block contribution is \(O(n^{-2}+1/(nR^2))\) by scalar fourth-moment bounds entry by entry, since \(r\) is fixed. Two distinct off-diagonal pairs with disjoint rows are independent. For pairs sharing row \(i\), their conditional mean squares equal the weighted sum
\(\sigma^2/R^2\sum_j c_{ij}^2\operatorname{tr}(W_{C_j}^2)\); its variance is \(O(1/(n^2 R))\). Thus the off-diagonal sum is concentrated at its stated mean, exactly as with scalar blocks.

For the fourth trace use the independent mean-zero symmetric matrices
\[
 Y_j=(c_jc_j^{\mathsf T}-\sigma^2 I_m)\otimes W_{C_j}/R .
\]
In the expected trace expansion of \((\sum_jY_j)^4\), any singleton column vanishes. Two repeated columns have term bounded by \(\operatorname{tr}((\mathbb E Y_j^2)(\mathbb E Y_k^2))\), including the alternating positions by Frobenius Cauchy–Schwarz. Here
\(\mathbb E Y_j^2\preceq O((\tau+m\tau^2)/R^2)I\) entrywise on the scalar column factor and hence in operator order after the bounded \(W\)-factor. Summing over such terms gives \(O(m/R^2+m^3/n^2)=o(b)\). A single repeated column contributes at most
\(O((\|c_j\|^8+m\sigma^8)/R^4)\). Its expected sum is \(O(m^4/n^3+m/R^3+m/n^3)=o(b)\), by the binomial fourth factorial-moment identity for the selected column count (whose mean is \(\asymp\log n\)). The scalar shift from \(1-\tau\) to \(1\) has no effect, since \(mr\tau^4=o(b)\). This proves the last assertion of (18) by Markov.

Adding \(\epsilon I\) to \(G\) changes none of the three orders because \(m\epsilon=o(b)\). For every eigenvalue \(u>-1\) of \(G+\epsilon I-I\) apply
\(\log(1+u)\le u-u^2/2+(u_+)^3/3\);
the sum of absolute cubic terms is bounded by the square root of the product of the second and fourth traces. Thus
\(\log\det(G+\epsilon I)\le -D_{V,n}b/2+o_{\Pr}(b)\).
The positive matrix comparison above and \(m/n=o(b)\) give the same upper bound for \(\log\det(\widetilde\Sigma_\epsilon/R)\). Passing back from whitened coordinates to intrinsic integer coordinates produces the covariance \(\Sigma_\epsilon^*=(I_m\otimes\Sigma_n^{1/2})\widetilde\Sigma_\epsilon(I_m\otimes\Sigma_n^{1/2})\), and hence
\[
  \tfrac12\log\det\Sigma_\epsilon^*
     \le \tfrac{mr}{2}\log R+\tfrac m2\log\det\Sigma_n
                                   -D_{V,n}b/4+o_{\Pr}(b).          \tag{19}
\]

### 6.2. Typical ellipsoid and counting

One also needs concentration of the squared ellipsoid norm, not just its expectation. Within class \(C\) replace every centred whitened vector \(z\) by
\((N_C-1)^{1/2}N_C^{-1/2}W_C^{-1/2}z\) on its actual difference range, using the inverse there, and use no coordinates for a singleton class. Denote the concatenated, randomly permuted site vector by \(u\). Its covariance is the orthogonal projector that subtracts each class mean on these local coordinates. The centred whitened output is \(Lu\) for the matrix \(L\) whose block from a site in class \(C\) is given by \(B_C\otimes[\sqrt{N_C/(N_C-1)}\,W_C^{1/2}]\), restricted to that range. Therefore \(LL^{\mathsf T}=\widetilde\Sigma_0\), and the squared regularized ellipsoid norm is \(u^{\mathsf T}Q u\), where
\[
          Q=L^{\mathsf T}(LL^{\mathsf T}+\epsilon R I)^{-1}L.
\]
It satisfies \(0\preceq Q\preceq I\), annihilates the class-constant subspaces and has rank at most \(mr\). Its expectation is at most \(mr\).

Uniformly in \(A\), \(\operatorname{Var}(u^{\mathsf T}Qu)=O(mr)\). Here are details allowing distinct or singular class covariances. The local normalized vectors remain uniformly bounded by positivity of the finite type and the lower nonzero eigenvalue bounds already used in §4. For the diagonal site blocks, distinct sites in the same class give covariances \(O(1/n)\) for any bounded quadratic functions of their sampled labels, by the two-draw finite-population formula; different classes are independent. This gives variance \(O(\sum_j\|Q_{jj}\|_F^2)\). For off-diagonal entries, two sites have coordinate-product expectation \(O(1/n)\) (zero if from different classes). A repeated unordered site pair has covariance \(O(1)\); a shared-index pair has covariance \(O(1/n)\). In the same class the latter follows by first fixing the repeated label: the centred coordinate sums in the remaining population are bounded, and the expectation of a fixed product at two distinct remaining positions is then \(O(1/n)\). In multiple classes, independence and a singleton class or the two-draw bound give the same result. For four distinct sites the covariance is \(O(1/n^2)\). In one class, sum the products over four distinct population labels by inclusion–exclusion over equality partitions; every remaining partition with a singleton factor vanishes because each coordinate sums to zero. At most two blocks remain, giving a numerator \(O(N_C^2)\) and a denominator \((N_C)_4\). With classes split, only the \(2+2\) case is nonzero and directly gives \(O(1/n^2)\). The product of the two pair expectations is also \(O(1/n^2)\).

Summing over all pairs with these covariance estimates and fixed within-site coordinate dimension, the variance bounds are constants times
\[
 \sum_{j,k}\|Q_{jk}\|_F^2,\qquad
 n^{-1}\sum_j\Big(\sum_k\|Q_{jk}\|_F\Big)^2,\qquad
 n^{-2}\Big(\sum_{j,k}\|Q_{jk}\|_F\Big)^2 .
\]
Each is \(O(\operatorname{tr}(Q^2))=O(mr)\) by Cauchy–Schwarz. The variance of the total including the diagonal is no more than twice the sum of the diagonal and off-diagonal variances. Hence Chebyshev gives squared radius at most \(mr+o(b)\) with probability \(1-o(1)\), with deterministic tolerance, since \(\sqrt m=o(b)\).

In intrinsic integer coordinates all outputs after the fixed class shift are lattice points in \(\mathbb Z^{mr}\) (the mean of the ellipsoid need not be integral). Its regularized covariance in those coordinates is \(\Sigma_\epsilon^*\), with minimum eigenvalue \(\gg\epsilon R\). Enlarge the ellipsoid radius by \(\sqrt{mr}/(2\sqrt{\lambda_{\min}(\Sigma_\epsilon^*)})\) to contain the disjoint unit cubes centred at all its integer outputs. The log-volume growth is \(O(m/\sqrt{\epsilon R})=o(b)\); the change from squared radius \(mr\) to \(mr+o(b)\) also costs \(o(b)\). By (19) and Stirling's formula for the volume of a ball of radius \(\sqrt{mr}\), the number of good outputs is at most
\[
                    \exp[m e_{V,n}-D_{V,n} b/4+o(b)].              \tag{20}
\]
For every fixed typical matrix, outputs with restricted fibre size less than
\(\exp[n h_{p_n}(V)-m e_{V,n}+D_{V,n} b/4-\zeta b]\), for any \(\zeta>0\), thus account for at most \(\exp[n h_{p_n}(V)-\zeta b+o(b)]\) words. This is a vanishing fraction of the given within-class type set; a random member also hits the ellipsoid with high probability. Averaging in \(A\) and using permutation symmetry within the fixed classes gives the lower bound for the planted member. The restricted fibre is contained in the full \(U\)-fibre. Combine over the finitely many active spaces and the unconditional trivial lower bound one.

## 7. Compact times and scope

For fixed \(T\), \(m_t/m_0=1+O_T(1/\log n)\) and the difference between \((e_{V,n}-nh_{p_n}(V)/m_t)/(m_t/n)\) and \(\kappa_{V,n}\) is \(O_T((\log R)^2/\log n)=o(1)\), since the type entropies are bounded and \(e_{V,n}=O(\log R)\). Each normalized offset is \(O((\log R)^2)\), so replacing the fixed-time denominator \(b\) by \(b_0\) changes the formula at the two endpoints by \(o(1)\). Fibre monotonicity between these endpoints proves (1).

On the strict positive-margin side for exact unseen fibres, test \(-T\) and propagate it across \([-T,T]\): the initial unseen set has tight size, and the probability that any subsequent row in the window hits two of those sites tends to zero. Each solitary hit forces a newly observed coordinate equal to the plant, giving the whole-window conclusion. At \(-T\), unseen counts of distinct letters are asymptotically independent Poisson with means \(p(a)e^T\) and each surviving column has an independent rescaled geometric lifetime tending to an exponential of mean one. The first clock derives compact-window convergence from these finite jump times; the number of possible rearrangements is the product of the corresponding multinomial coefficients per \(U\)-class. At least one such class has two positive-mass letters because \(c_*>0\). Its eventual colour uniqueness clock is tight on the rescaled axis by the independent counts at the two fixed endpoints and then \(T\to\infty\); therefore the actual uniqueness hitting time equals the colour hitting time with probability tending to one. This conclusion uses strict separation and says nothing about a finer law when a corrected offset converges to zero.

This is an information-theoretic random-fibre theorem, not a recovery procedure. The binary \(1/4\) from the pinned one-dimensional theorem is the case of one class and unit rank. The substantive extension is the conditional covariance coefficient and its simultaneous control across proper active spaces and arbitrary ties.
