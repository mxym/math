# Finite conditional-covariance modes in Gaussian-ended matrix products

A finite-dimensional covariance fluctuation can survive an otherwise high-dimensional Gaussian approximation. We identify the entire limiting experiment for a finite family of fully specified forward laws. It splits into an ordinary normal mean shift and independent, continuously smoothed finite-dimensional covariance modes. The law of a mode, not merely its variance, can matter. No latent parameter is inferred as part of the theorem.

## 1. Model and statement

Write \(\mathcal S_p\) for the real symmetric \(p\times p\) matrices, with Frobenius inner product. Let \(p,q\to\infty\), \(p=O(q)\); in each of a fixed finite number of models \(i=1,\ldots,m\) let \(d_i\) satisfy \(\gamma_i=pq/d_i=O(1)\). Given a vector of latent labels \(\mathcal L_i\), let the columns \(a_{i,l}\in\mathbb R^p\) of \(A_i\) be independent, with conditional second moments \(\Sigma_{i,l}\) of bounded operator norm. The labels themselves may be dependent. The conditional centered outer products \(Z_{i,l}=a_{i,l}a_{i,l}^{\mathsf T}-\Sigma_{i,l}\) satisfy, uniformly in all labels and columns,
\[
 \|\langle B,Z_{i,l}\rangle\|_{\psi_1\mid\mathcal L_i}\le K\|B\|_{\rm F}.
                                                                         \tag{1}
\]
The output is \(Y_i=d_i^{-1/2}A_iG_i\), where \(G_i\) is an independent \(d_i\times q\) matrix of iid standard normals. Its law is \(P_i\); \(P_0\) denotes standard Gaussian output of shape \(p\times q\).

For some fixed \(h\), let \(H_1,\ldots,H_h\in\mathcal S_p\) be common deterministic directions (allowed to vary with the dimensions), with \(\langle H_a,H_b\rangle=p\,\mathbf1_{a=b}\). Assume that
\[
 \frac1{d_i}\sum_l\Sigma_{i,l}=I+\frac{H(\Theta_i)}{\sqrt{d_i}},
 \qquad H(\theta)=\sum_{a=1}^h\theta_aH_a,\qquad
 \Theta_i\Rightarrow\nu_i
                                                                         \tag{2}
\]
for probability laws \(\nu_i\) on \(\mathbb R^h\). In particular this assumes only a finite-dimensional **average** fluctuation, not that the individual column covariances lie in an affine subspace. With \(C_i^{\mathcal L}=d_i^{-1}\sum_l\operatorname{Cov}(Z_{i,l}\mid\mathcal L_i)\), assume there are deterministic positive semidefinite, uniformly operator-bounded operators \(B_i\) on \(\mathcal S_p\) such that
\[
 \|C_i^{\mathcal L}-B_i\|_{\rm HS}=o_{\mathbb P}(p).
                                                                         \tag{3}
\]
Write \(v_{ij}=q^2\operatorname{tr}(B_iB_j)/(8d_id_j)\). Along any subsequence with \(\gamma_i\to g_i\) and \(v_{ij}\to V_{ij}\), the entire finite family \((P_i)_{i=0}^m\) is equivalent in asymptotically vanishing two-way total variation to the family
\[
 Q_i=\mathcal L\bigl(R+\sqrt{g_i/2}\,\Theta_i^\infty\bigr)
                \otimes N(V e_i,V),\qquad
 Q_0=N(0,I_h)\otimes N(0,V),                                         \tag{4}
\]
with independent \(R\sim N(0,I_h)\) and \(\Theta_i^\infty\sim\nu_i\). Here equivalence means there are Markov kernels in both directions, each common to the models, whose image distributions differ from the indicated distributions by \(o(1)\) in total variation. It does not assert computational efficiency. In particular
\(\operatorname{TV}(P_i,P_j)\to\operatorname{TV}(Q_i,Q_j)\) for all \(i,j\).
Singular \(V\) is allowed.

## 2. Conditioning and mixed likelihoods

Conditional on the labels, set \(U_i=d_i^{-1}\sum_lZ_{i,l}\),
\(A_i^*=H(\Theta_i)/\sqrt{d_i}\), and \(X_i=A_i^*+U_i\); the output columns conditional on the scatter are iid \(N(0,I+X_i)\). We reserve \(A_i\) without a star for the rectangular first factor. Fix \(M\) sufficiently large that all \(\nu_i(\{\|\theta\|\le M\})>0\) and no \(\nu_i\) charges the sphere of radius \(M\). Let \(P_i^M\) be the mixture trimmed to \(\|\Theta_i\|\le M\) and \(\|U_i\|_{\rm op}\le K_1\sqrt{p/d_i}\). The second event has conditional probability \(1-e^{-\Omega(p)}\) uniformly in labels by (1), scalar Bernstein and a \(1/4\)-net. On the trim,
\[
 \|U_i\|_{\rm F}=O(p/\sqrt{d_i}),\qquad
 \|A_i^*\|_{\rm op}\le\|A_i^*\|_{\rm F}\le M\sqrt{p/d_i},
 \qquad \|X_i\|_{\rm op}=O_M(q^{-1/2}).
\]
Conditioning on good operator norm thus changes the truncated label law by \(o(1)\) in TV; its limit is \(\nu_i^M\), the truncation of \(\nu_i\) to the ball.

All bounds below may first be proved for independent labels conditioned only on their radius event, and the good operator events may then be inserted. For any self-adjoint operator \(D\) on \(\mathcal S_p\), conditional independence gives
\[
 \begin{split}
 \mathbb E[\langle U_i,DU_i\rangle\mid\mathcal L_i]
     &=d_i^{-1}\operatorname{tr}(D C_i^{\mathcal L}),\\
 \operatorname{Var}[\langle U_i,DU_i\rangle\mid\mathcal L_i]
     &\le C\left(p^4\|D\|_{\rm op}^2/d_i^3+\|D\|_{\rm HS}^2/d_i^2\right).
 \end{split}                                                         \tag{5}
\]
Indeed the singleton part uses \(\mathbb E\|Z_{i,l}\|_{\rm F}^4=O(p^4)\) by (1) at \(I\) and \(\operatorname{tr}(\Sigma_{i,l})=O(p)\); distinct centered pairs contribute only their diagonal variances bounded by \(O(\|D\|_{\rm HS}^2)\). The conditional mean in any test \(J\in\mathcal S_p\) is zero and \(\mathbb E[\langle J,U_i\rangle^2\mid\mathcal L_i]\le C\|J\|_{\rm F}^2/d_i\).

Let \(L_i^M=dP_i^M/dP_0\). With independent clipped copies \(X=X_i,Y=X_j\) (also for \(i=j\)), Gaussian integration gives
\[
 \mathbb E_{P_0} L_i^M L_j^M=
 \mathbb E\det(I-XY)^{-q/2}.
\]
In fact the combined precision is \((I+X)^{-1}+(I+Y)^{-1}-I\); multiplying on the two sides by \(I+X,I+Y\) gives \(I-XY\). It is positive definite for all large dimensions on the good events. On those events the log determinant is
\[
 q\langle X,Y\rangle/2+q\operatorname{tr}(XYXY)/4+O_M(p/q^2).
\]
Its quartic term is bounded, and is \(o_{\mathbb P}(1)\). To see this, replace \(X,Y\) by \(U_i,U_j\): each difference term has at least one \(A^*\) factor with Frobenius norm \(O_M(q^{-1/2})\), another factor with Frobenius norm \(O_M(\sqrt{p/q})\), and two factors with operator norms \(O_M(q^{-1/2})\). The difference multiplied by \(q\) is \(O_M(\sqrt p/q)=o(1)\). For the centered scatters, if \(Z=aa^{\mathsf T}-\Sigma\) is a column outer product of model \(j\), the conditional identity is
\[
 \mathbb E[\operatorname{tr}(U_i Z U_i Z)\mid U_i,\mathcal L_j]
   =\operatorname{Var}(a^{\mathsf T}U_i a\mid U_i,\mathcal L_j)
       +(\operatorname{tr}(U_i\Sigma))^2-\operatorname{tr}(U_i\Sigma U_i\Sigma).
\]
Uniformly in both labels its mean absolute size over \(U_i\) is \(O(p^2/d_i)\), by the trace-test bound after (5) and \(\|\Sigma\|_{\rm F}=O(\sqrt p)\). Summing and dividing by \(d_j^2\) gives \(O(p^2/(d_id_j))\). Apply (5) to \(D(T)=U_i T U_i\) under model \(j\) for the centered part. On the \(i\)-th good event the variance of \(q\operatorname{tr}(U_iU_jU_iU_j)\) conditional on \(U_i\) and both labels is
\[
 O\left(q^2[p^6/(d_i^2d_j^3)+p^4/(d_i^2d_j^2)]\right)
     =O(p/q^3+q^{-2})=o(1).
\]
Discarding the second bad event preserves the probability convergence.

Decompose the leading term:
\[
 \frac q2\langle X,Y\rangle
   =\frac{\sqrt{\gamma_i\gamma_j}}2\,\Theta_i\cdot\Theta_j
    +\frac q2\langle U_i,A_j^*\rangle +\frac q2\langle X,U_j\rangle.
                                                                         \tag{6}
\]
The first term is bounded for fixed \(M\). Given both labels, the middle term has second moment \(O_M(q^2p/(d_id_j))=O_M(1/p)\) and uniformly bounded exponential moments at every fixed real argument, by (1) and the independent-column Taylor expansion. For the last term, given \(X\) and both labels, the same expansion gives
\[
 \log \mathbb E\exp(t q\langle X,U_j\rangle/2)
    =\frac{t^2q^2}{8d_j}\langle X,C_j^{\mathcal L}X\rangle
       +O_{M,t}\big(q^3p^3/(d_j^2 d_i^{3/2})\big).                    \tag{7}
\]
This expansion is uniform on the first good event: each centered summand tested with \(X\) has subexponential norm \(O(\|X\|_{\rm F})\), so the third-order remainder summed over columns has the stated bound, \(O(d_j^{-1/2})\). The leading term in (7) is bounded on that event. Replacing \(X\) there by \(U_i\) costs \(O_M(p^{-1/2})\), using (2) and the good-event Frobenius norm. Then (5) controls the variation around \(t^2q^2\operatorname{tr}(C_i^{\mathcal L} C_j^{\mathcal L})/(8d_id_j)\) by a variance \(O(p^4q^4/(d_i^3d_j^2)+p^2q^4/(d_i^2d_j^2))=o(1)\). The latter deterministic-given-labels term differs in probability from \(t^2v_{ij}\) by \(o(1)\) by (3), since all the Hilbert–Schmidt norms involved are \(O(p)\). The initial label truncation has asymptotically positive probability and so does not disturb (3).

Use (7) at fixed multiples of \(t=1\) to get uniform exponential integrability on the first good event. Cauchy–Schwarz permits inserting the second good event there; the negligible middle term of (6) can be discarded by Hölder, using its own exponential-moment bounds, and the bounded quartic term can likewise be discarded. Taking the limit, with independent \(\Theta_i^M\sim\nu_i^M,\Theta_j^M\sim\nu_j^M\), gives
\[
 \mathbb E_{P_0} L_i^M L_j^M\ \longrightarrow\
       e^{V_{ij}}\mathbb E\exp\bigl(\sqrt{g_ig_j}\,
                                 \Theta_i^M\cdot\Theta_j^M/2\bigr).   \tag{8}
\]
The normalization probabilities for the good events tend to one under the truncated label laws. No untrimmed second moment assumption is needed.

## 3. Observable coordinates

Write \(T_l=y_ly_l^{\mathsf T}-I\) for the output column outer products. Use the following two score vectors:
\[
 R_a(Y)=\frac1{\sqrt{2pq}}\sum_l\langle H_a,T_l\rangle,\quad
 S_i(Y)=\frac1{4d_i}\sum_{l<k}\langle T_l,B_iT_k\rangle .
                                                                         \tag{9}
\]
Under \(P_0\), \(R(Y)\Rightarrow N(0,I_h)\) by the central limit theorem: its column summands are independent, with covariance proportional to the \(H_a\) Gram matrix, and all normalized third moments are bounded by Gaussian hypercontractivity. The \(S\)-score marginal limits are normal of covariance \(V\), by the fourth-chaos calculation in [the bounded-covariance case](https://github.com/mxym/math/blob/a88f2c04d7098389f4f6769e62a68e4c0f8d3b17/research/euclidean-tensor-geometry/theoretical-cryptography/gaussian-ended-covariance-signature.md#4-the-asymptotically-sufficient-covariance-scores). Briefly, for a bounded-op operator \(D\), the fourth moment of the unscaled pair sum has a Gaussian main term from disjoint doubled edges. Terms on at most three column labels cost an extra \(1/q\) relative to its squared variance by hypercontractivity. The only four-label remainder is the four-cycle, whose contraction is \(\operatorname{tr}((2D)^4)\); for positive limiting variance it is \(o(\|D\|_{\rm HS}^4)\) since \(\|D\|_{\rm HS}\asymp p\). One applies the [fourth moment theorem](https://arxiv.org/abs/math/0503598); vanishing variances are immediate. The \(R\) and \(S\) scores lie in second and fourth Wiener chaos respectively, hence have zero cross covariance, and the [vector Gaussian limit theorem of Peccati and Tudor](https://publications.uni.lu/handle/10993/13547) gives joint convergence to independent \(R\sim N(0,I_h),S\sim N(0,V)\). If a version requiring a nonsingular limit is used, add to each coordinate a small independent normalized sum of independent products of two or four standard normals, as appropriate. Each such sum stays in the coordinate's own chaos, tends independently to a standard normal, and gives a positive definite limiting covariance after adding its positive variance. Let the magnitude of the added sums tend to zero after the dimension limit.

For \(P_j^M\), couple \(y_l=(I+X_j)^{1/2}g_l\) to standard columns \(g_l\) independent of the latent scatter. The conditional mean change of \(R_a\) equals
\[
 \frac q{\sqrt{2pq}}\langle H_a,X_j\rangle
   =\sqrt{\gamma_j/2}\,(\Theta_j)_a+o_{\mathbb P}(1).
\]
The centered-scatter contribution follows from (5)'s trace-test bound even after clipping: it has untrimmed second moment \(O(q/d_j)\) given the labels. The remaining Gaussian quadratic fluctuation difference has conditional variance at most \(C\|X_j\|_{\rm op}^2\), since \(T\mapsto(I+X_j)^{1/2}T(I+X_j)^{1/2}\) differs from the identity by \(O(\|X_j\|_{\rm op})\) in Frobenius-operator norm.

The conditional mean change of \(S_i\) equals \(\binom q2\langle X_j,B_iX_j\rangle/(4d_i)\), which converges to \(V_{ij}\) by the same (3),(5) estimates as in (7). The linear term in the reference outer products has conditional variance \(O(q^3\|X_j\|_{\rm F}^2/d_i^2)=O_M(p^{-1})\); the residual centered pair operator differs in Hilbert–Schmidt norm from \(B_i\) by at most \(C\|X_j\|_{\rm op}\|B_i\|_{\rm HS}\), giving conditional variance \(O_M(q^{-1})\) after normalization. Thus under \(P_j^M\) the joint limit of these scores is (4) with \(\nu_j^M\) in place of \(\nu_j\). Independence from the clipped \(\Theta_j\) follows from the independent Gaussian columns in the coupling.

## 4. Likelihood comparison, and what the extra channel detects

On the independent Gaussian reference \(R,S\) of (4), the limiting clipped tilt is
\[
 \Lambda_i^M(R,S)
   =e^{S_i-V_{ii}/2}\int
        e^{\sqrt{g_i/2}\,\theta\cdot R-g_i\|\theta\|^2/4}\,d\nu_i^M(\theta).
\]
Its second moments, including mixed ones, are exactly the right side of (8), by completing the square in \(R,S\). This holds also for singular \(V\). Under the actual reference, approximate \(L_i^M\) by the bounded continuous function \(\min(\Lambda_i^M,A)\) of the observed scores (9). The mean squared error is the overlap \(\mathbb E_0(L_i^M)^2\), plus the reference expectation of the bounded function squared, minus twice its expectation under \(P_i^M\). By (8) and Section 3, it converges to the squared \(L^2(Q_0)\) error of truncating \(\Lambda_i^M\), which tends to zero as \(A\to\infty\).

Jointly couple the actual reference scores and their weak limit so that their difference tends to zero in probability, and lift to the full actual output using its regular conditional law given the scores. This is a common reference coupling, independent of the model and of \(M\). The two conditional kernels of that coupling provide equivalence for the clipped models: the difference of their two likelihoods in \(L^1\) goes to zero by the preceding \(L^2\) approximation and bounded continuous truncations. Let \(M\to\infty\) through common continuity radii. Trimming costs at most the omitted latent probability in both experiments, which tends to zero; this establishes (4). The TV conclusion follows from contraction under each conditional kernel.

**Independent radial weights.** If \(a_{i,l}=\sqrt{W_{i,l}}\,b_{i,l}\), with independent bounded nonnegative iid weights of mean one and variance \(\kappa_i\), and independent isotropic base vectors \(b_{i,l}\) satisfying (1), take \(h=1,H_1=I\). The conditional quadratic covariance average concentrates in Hilbert–Schmidt norm around \(B_i=(1+\kappa_i)d_i^{-1}\sum_l\operatorname{Cov}(b_{i,l}b_{i,l}^{\mathsf T})\): the mean square discrepancy is \(O(p^2/d_i)\) by independence. The first factor in (4) is \(N(0,1+g_i\kappa_i/2)\). For standard Gaussian base columns \(V_{ij}=m_i m_j\) with \(m_i=g_i(1+\kappa_i)/2\). Thus one observes independent \(N(0,1+g_i\kappa_i/2)\) and \(N(m_i,1)\) up to the equivalence. The choices \((g_i,\kappa_i)=(1,0)\) and \((1/2,1)\) give identical ordinary mean shift but distinct limiting variances. The second weight distribution can be uniform on \(\{0,2\}\).

**Dependent finite modes with all second scatter moments equal.** For fixed \(g>0\), use \(d\sim pq/g\) in both models and conditional Gaussian columns of covariance \((1+Z/\sqrt d)I\). Let \(Z\) take symmetric values \(\pm1\) in the first model, and \(0,\pm2\) with probabilities \(3/4,1/8,1/8\) in the second. The mean and covariance of the full latent scatter match exactly at every \(d>4\). Indeed conditional scatter means are \((1+Z/\sqrt d)I\), conditional scatter covariances are \(2(1+Z/\sqrt d)^2 I_{\mathcal S_p}/d\), and both laws of \(Z\) have mean zero and variance one. The ordinary mean-shift factor is identical; the first factor is distinct because Gaussian convolution is injective and the laws of \(Z\) differ. More explicitly, the characteristic functions of the two laws of \(Z\) are \(-1\) and \(1\) at frequency \(\pi\). Testing the first limit coordinate with \(r\mapsto\cos(\pi r/\sqrt{g/2})\) gives limiting TV at least \(e^{-\pi^2/g}>0\). Retaining only two scatter moments cannot describe this family even when the underlying column laws are conditionally Gaussian.

**Scope and precedents.** [Li and Woodruff](https://arxiv.org/abs/2108.09887) establish scale bounds for TV approximation of products of independent iid Gaussian matrices. [Bourguin, Diez and Tudor](https://arxiv.org/abs/2008.02120) study normal approximation of correlated Wishart scatter for specified covariance structures, not the finite-family output experiment here. The bounded-covariance comparison cited above gives the ordinary shift without these finite conditional-covariance modes. The present result uses the Gaussian final factor, a fixed number of modes, conditional independence/concentration, and (3); it does not assert arbitrary covariance-spectrum universality, an endpoint for growing \(h\), or a conclusion about a cryptographic scheme. The accompanying exact finite checker verifies algebraic identities and the equal-scatter-moment examples; asymptotic convergence is established by the proof.
