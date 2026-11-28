# The total variation window for weakly anisotropic Gaussian mixtures

A mixture over many prescribed Gaussian covariance profiles need not be close to the spherical Gaussian merely because each individual coordinate variance is close to one. For nearly orthogonal profiles the relevant scale compares the anisotropy amplitude times the Frobenius norm with the square root of the logarithm of the number of profiles. We give the actual total variation limit at that scale, including a common covariance perturbation that is present in every component.

The model consists of two completely specified continuous probability laws. The result does not infer a chosen orientation from a sample, concern modular observations, or imply anything about a particular cryptographic scheme.

## 1. Model and theorem

For each \(n\) let \(M=M_n\to\infty\) and let \(A^{(1)},\ldots,A^{(M)}\) be supplied real symmetric \(n\times n\) matrices, not necessarily commuting. Assume a common Frobenius norm \(a_n>0\) and the two conditions
\[
\begin{gathered}
 \|A^{(j)}\|_F=a_n\quad\text{for every }j,\qquad
       (\log M)\frac{\max_j\|A^{(j)}\|_{\rm op}}{a_n}\to0,\\
 (\log M)\max_{j\ne k}|\rho_{jk}|\to0,\qquad
 \rho_{jk}=\frac{\operatorname{tr}(A^{(j)}A^{(k)})}{a_n^2}.
\end{gathered}                                                          \tag{1}
\]
The first condition uses stable rank, so there is no fixed aspect ratio or entrywise sparsity requirement. Let \(Q_n=N(0,I_n)\). For a nonnegative \(\delta=\delta_n\), write \(s=\delta a_n/\sqrt2\). In the main window assume
\[
                            s-\sqrt{2\log M}\to c\in\mathbb R.          \tag{2}
\]
For the common modulation let \(V_n\) be real symmetric, with \(\|V_n\|_{\rm op}\to0\), \(C_n=I+V_n>0\), and \(\|V_n\|_F/\sqrt2\to\tau\ge0\).
The case of no common modulation is \(V_n=0\). Denote by \(Q_n^0\) the Gaussian with covariance \(C_n\). Let \(P_{n,j}\) have covariance \(C_n^{1/2}(I+\delta A^{(j)})C_n^{1/2}\), and \(P_n=M^{-1}\sum_jP_{n,j}\). All covariances are positive definite for large \(n\) in the displayed window.

**Theorem.** With \(\alpha=\Phi(-c)\) and \(Z\) a standard real normal,
\[
                 d_{\rm TV}(P_n,Q_n)\ \longrightarrow\
                       \mathbb E\left(1-\alpha e^{\tau Z-\tau^2/2}\right)_+.
                                                                         \tag{3}
\]
For \(\tau=0\) this is exactly \(\Phi(c)\). For \(\tau>0\) it equals
\[
                 \Phi(z)-\alpha\Phi(z-\tau),
                   \qquad z=\frac{\tau}{2}-\frac{\log\alpha}{\tau}.
\]
For \(\tau>0\) and finite \(c\), the expression is strictly larger than either the common-modulation-only TV or \(\Phi(c)\), and strictly smaller than \(\Phi(c)+\alpha(2\Phi(\tau/2)-1)\). To see this, use \(\mathbb E B=1\) for \(B=e^{\tau Z-\tau^2/2}\) and compare \((\alpha B-1)_+\) with \(\alpha(B-1)_+\) on the positive-density lognormal support. The two effects do not simply add. If the left side of (2) tends instead to \(-\infty\), with \(\delta\ge0\), the TV distance has the common-modulation-only limit \(2\Phi(\tau/2)-1\); if it tends to \(+\infty\), it tends to 1, provided the variances remain positive.

The proof is through convergence under the spherical reference of a truncated likelihood and disappearance of a non-uniformly-integrable remainder in probability. It does not infer TV convergence from an untruncated second moment.

## 2. Exact matrix tilt, without commutativity

Whiten by \(C_n^{-1/2}\) to work first relative to \(Q_n^0\), where \(X\sim N(0,I_n)\). Set \(U_j=\delta A^{(j)}\), \(B_j=U_j(I+U_j)^{-1}\), \(L_j=dP_{n,j}/dQ_n^0\), and
\[
   \ell_j=\log L_j
       =-\tfrac12\log\det(I+U_j)+\tfrac12 X^\mathsf{T}B_jX,\qquad
   T_j=\frac{\ell_j+s^2/2}{s}.
\]
Write \(e_n=\max_j\|U_j\|_{\rm op}\) in this section. Conditions (1)–(2) imply \(s\to\infty,\ e_n\to0,\ s e_n\to0\), and \(\|U_j\|_F=\sqrt2\,s\). In the bounded-coordinate case these conditions permit \(\log M=o(\sqrt n)\), not just \(\log M=o(n^{1/3})\).

Under \(P_{n,j}\), after writing \(X=(I+U_j)^{1/2}Z\), \(Z\sim N(0,I)\), the quadratic matrix is exactly \(U_j\). Therefore
\[
  \mathbb E_{P_{n,j}}\ell_j
          =\tfrac12(\operatorname{tr}U_j-\log\det(I+U_j))
          =s^2/2+O(e_n s^2).
\]
The normalized centered variance is exactly one, since
\(\operatorname{Var}(Z^\mathsf{T}MZ)=2\operatorname{tr}(M^2)\) for symmetric \(M\). Diagonalize \(U_j\). The normalized largest summand coefficient is \(O(e_n/s)\) and the sum of its squared coefficients is bounded. Thus the sum of third absolute moments is \(O(e_n/s)\), and the triangular-array CLT gives \(T_j-s\Rightarrow N(0,1)\) uniformly over the component choice.

For \(j\ne k\), the normalized law tilted by \(L_jL_k\) is Gaussian with covariance \(D=(I-B_j-B_k)^{-1}\). Its normalizer is exactly
\[
                \mathbb E_{Q_n^0}L_jL_k=\det(I-U_jU_k)^{-1/2}.          \tag{4}
\]
Indeed
\[
       (I+U_j)(I-B_j-B_k)(I+U_k)=I-U_jU_k.
\]
This follows by expansion in that order and uses no commutativity between \(U_j\) and \(U_k\). The determinants on the left are positive and the Gaussian moment formula gives (4). Expanding the log determinant in \(U_jU_k\) gives
\[
            \log\mathbb E L_jL_k
                           =s^2\rho_{jk}+O(e_n^2 s^2)=o(1)           \tag{5}
\]
uniformly. To bound higher traces even though \(U_jU_k\) may fail to be symmetric, use
\(\left|\operatorname{tr}(M^h)\right|\le\|M\|_F^2\|M\|_{\rm op}^{h-2}\) for \(h\ge2\), by the trace Cauchy–Schwarz inequality applied to \(M\) and \(M^{h-1}\). Here \(\|M\|_F\le\sqrt2 e_n s\), \(\|M\|_{\rm op}\le e_n^2\). The absence of a cubic term in (5) is useful.

Under the doubly tilted law the mean of \(\ell_j\) is
\[
   -\tfrac12\log\det(I+U_j)+\tfrac12\operatorname{tr}(B_jD)
      =s^2/2+s^2\rho_{jk}+O(e_n s^2).
\]
In detail, \(\operatorname{tr}B_j=\operatorname{tr}U_j-\operatorname{tr}U_j^2+O(e_n s^2)\), and expanding the inverse in \(D\) contributes
\(\operatorname{tr}(B_j(B_j+B_k))=\operatorname{tr}U_j^2+\operatorname{tr}(U_jU_k)+O(e_n s^2)\).
The higher inverse terms are bounded by trace Cauchy–Schwarz with \(\|B_j\|_F=O(s)\), \(\|B_j+B_k\|_{\rm op}=O(e_n)\), and \(\|B_j+B_k\|_F=O(s)\). The log determinant similarly has error \(O(e_n s^2)\) after its quadratic terms. The corresponding estimates hold for \(\ell_k\).

Under this law the quadratic matrices acting on a single standard Gaussian are \(D^{1/2}B_jD^{1/2}\) and \(D^{1/2}B_kD^{1/2}\). These differ from \(U_j,U_k\) in Frobenius norm by \(O(e_n s)\), since \(D^{1/2}-I=O(e_n)\) in operator norm. Their operator norms are \(O(e_n)\). It follows by polarization of the variance formula that the centered normalized pair \(T_j,T_k\) has diagonal variances \(1+O(e_n)\) and off-diagonal covariance \(\rho_{jk}+O(e_n)\). For any fixed linear combination of the two matrices, diagonalize that symmetric combination; the normalized coefficients again have maximum \(O(e_n/s)\) and bounded squared sum. Lyapunov's condition and Cramér–Wold apply. As \(s e_n\to0\) and \(s^2\rho_{jk}=o(1)\), the means of \(T_j,T_k\) are \(s+o(1)\), and hence \((T_j-s,T_k-s)\) converges to a pair of independent standard normals, uniformly over distinct pairs. The uniformity is obtained by applying the estimates along any sequence of selected pairs.

## 3. Two truncation thresholds give the typical likelihood

Let \(a=\sqrt{2\log M}\), choose \(d_n\to\infty\) with \(d_n/a\to0\), and write \(u_-=a-d_n/a\), \(u_+=a+d_n/a\). Let
\[
                       L^-=\frac1M\sum_j L_j{\bf 1}_{T_j\le u_-}.
\]
Change of measure to each \(P_{n,j}\) and the first central limit result give \(\mathbb E_{Q_n^0}L^-\to\Phi(-c)=\alpha\). For its second moment, the cross terms with \(j\ne k\) give \(\alpha^2+o(1)\) uniformly by (5) and the two-dimensional central limit result. The diagonal total is at most
\[
      M^{-1}e^{s u_--s^2/2}
           =\exp\big(-(s-a)^2/2-s d_n/a\big)\to0.
\]
Here \(L_j^2{\bf1}_{T_j\le u_-}\le e^{s u_--s^2/2}L_j\) is an exact inequality, independent of any pointwise Gaussian approximation. Therefore \(L^-\to\alpha\) in \(L^2(Q_n^0)\).

The likelihood mass between the thresholds has expectation
\[
        \mathbb E_{Q_n^0}\left[\frac1M\sum_j
                               L_j{\bf1}_{u_-<T_j\le u_+}\right]
            =\frac1M\sum_j P_{n,j}(u_-<T_j\le u_+)\to0,
\]
because the interval has width \(o(1)\) and the limit law is continuous. Above \(u_+\), the union of the events \(T_j>u_+\) has \(Q_n^0\)-probability at most
\[
       M e^{-s u_++s^2/2}
          =\exp\big((s-a)^2/2-s d_n/a\big)\to0,
\]
using \(\mathbb E_{Q_n^0}L_j=1\). Thus the exceedance contribution vanishes in probability even though its expectation need not vanish. Combining the three pieces,
\[
                      \frac{dP_n}{dQ_n^0}=\frac1M\sum_j L_j
                                     \ \longrightarrow\ \alpha
                                  \quad\text{in }Q_n^0\text{-probability}. \tag{6}
\]
In particular a Gaussian approximation for all \(M\) scores at once was not needed.

## 4. The shared modulation and the distance limit

Let \(B_n=dQ_n^0/dQ_n\). Diagonalizing \(V_n\) and expanding the Gaussian log likelihood under \(Q_n\) gives mean \(-\tau^2/2+o(1)\) and variance \(\tau^2+o(1)\); the largest centered coefficient is \(o(1)\). Apply the same scalar central limit theorem (or Chebyshev when \(\tau=0\)) to obtain
\[
                              B_n\ \Rightarrow\ e^{\tau Z-\tau^2/2}.
\]
Also \(Q_n\) is contiguous with respect to \(Q_n^0\) in the direction needed here: \(\mathbb E_{Q_n^0}(dQ_n/dQ_n^0)^2\) is bounded. In fact in standardized coordinates the inverse perturbation matrix is \(C_n^{-1}-I\), with operator norm \(o(1)\) and bounded Frobenius norm; apply the same exact second-moment product as in (5) to the self-pair. Cauchy–Schwarz then transfers any \(Q_n^0\)-negligible event to a \(Q_n\)-negligible event, including the exceptional events in (6).

Under \(Q_n\) the full likelihood is \(B_n(dP_n/dQ_n^0)\), so it converges in distribution to \(\alpha e^{\tau Z-\tau^2/2}\) by (6) and Slutsky. No asymptotic independence is required. TV is the expectation of the bounded continuous function \((1-L)_+\) on nonnegative likelihoods, proving (3) and its closed form by a scalar Gaussian integration.

For completeness, TV relative to \(Q_n^0\) is nondecreasing in \(\delta\): given \(0\le \delta_1\le\delta_2\), in coordinates standardized to \(Q_n^0\) the Gaussian map \(X_i\mapsto\sqrt{\delta_1/\delta_2}X_i+\sqrt{1-\delta_1/\delta_2}Z_i\) preserves the reference and sends all component covariances at \(\delta_2\) to those at \(\delta_1\). Use data processing and comparisons to the main window with arbitrarily positive or negative fixed \(c\). Below the window the mixture tends to \(Q_n^0\) in TV, so the triangle inequality gives the shared modulation limit. Above it one has events of \(P_n\)-mass \(1-o(1)\) and \(Q_n^0\)-mass \(o(1)\); these are also \(Q_n\)-negligible by the same contiguity. This proves the two endpoints.

## 5. Unequal known weights and strengths

The two-threshold argument also has a weight-sensitive version. Let the mixture have supplied positive weights \(w_j\) summing to one and whitened perturbations \(U_j\) with potentially different strengths \(s_j=\|U_j\|_F/\sqrt2\). Sufficient assumptions are
\[
  \min_j s_j\to\infty,\qquad
  e_n\max_j s_j\to0,\quad e_n=\max_j\|U_j\|_{\rm op},\qquad
                  \max_{j\ne k}|\operatorname{tr}(U_jU_k)|\to0 .
\]
If the following finite averages converge to \(\alpha\), the conclusion (3) holds with that \(\alpha\) (including 0 or 1):
\[
                \alpha_n=\sum_j w_j\,
                       \Phi\left(\frac{\log(1/w_j)-s_j^2/2}{s_j}\right).
                                                                    \tag{7}
\]
The common covariance assumptions are unchanged.

To check this extension, normalize each score by its own strength in Section 2. The singly tilted mean error on that scale is \(O(e_n s_j)\). For a double tilt, the trace remainder in \(\operatorname{tr}(B_jD)\) is \(O(e_n s_j\max_k s_k)\) by the same trace bound, so after division by \(s_j\) it still vanishes. The covariance after dividing the two coordinates by \(s_j,s_k\) is
\(\operatorname{tr}(U_jU_k)/(2s_js_k)+O(e_n)\), and the normalizer tends to one uniformly by (4). Thus the singly and doubly tilted central limit statements hold uniformly at the shifted means. They give uniform distribution function approximations at all thresholds, since the one- and two-dimensional limiting distribution functions are continuous, and a finite grid with monotonicity and tail bounds converts weak convergence into uniform comparisons on all rectangular lower tails.

Truncate now below \(w_j L_j\le e^{-d_n}\), and discard exceedances above \(w_j L_j>e^{d_n}\), where \(d_n\to\infty\) and \(d_n/\min_j s_j\to0\). The shifted standardized thresholds are the arguments in (7), plus or minus the negligible \(d_n/s_j\). The total diagonal second moment of the lower truncation is at most \(e^{-d_n}\sum_j w_j=e^{-d_n}\), and the union bound for the upper exceedances gives the same bound. The intermediate mass vanishes in mean as before. For the off-diagonal second moment, put \(b_j=\Phi((\log(1/w_j)-s_j^2/2)/s_j)\). The sum is \((\sum_j w_j b_j)^2-\sum_j w_j^2 b_j^2+o(1)\). The omitted diagonal sum vanishes: weights \(w_j\) bounded below force \(b_j\to0\) since \(\min_j s_j\to\infty\), and arbitrarily small \(w_j\) give arbitrarily small \(w_j b_j\). Thus \(\sup_j w_j b_j\to0\). This proves convergence in probability of the residual likelihood to \(\alpha\), and the common-modulation argument carries over. Formula (7) records both the distribution of the supplied weights and that of the covariance strengths, not only the number of components.

## 6. A common covariance can be extracted from asymptotic overlap

There is also a version in which the shared perturbation is not given separately. Suppose the supplied covariance components are \(I+U_j\) and there are a fixed finite number of groups \(g\). In group \(g\), there are \(M_g\to\infty\) equally weighted terms with common strength \(s_g=\|U_j\|_F/\sqrt2\), satisfying \(s_g-\sqrt{2\log M_g}\to c_g\). Let the group weights converge to fixed \(\eta_g\), summing to one. Suppose \(e_n\max_g s_g\to0\) for \(e_n=\max_j\|U_j\|_{\rm op}\), and that within each group
\[
      \frac12\operatorname{tr}(U_jU_k)\ \longrightarrow\ b_{gg}
                    \quad\text{uniformly for distinct }j,k.
\]
With \(V_g=M_g^{-1}\sum_{j\in g}U_j\), also assume
\(\tfrac12\operatorname{tr}(V_gV_h)\to b_{gh}\). The latter assumption on \(g=h\) already follows from the within-group assumption. Then the full mixture relative to the spherical Gaussian has TV limit
\[
                 \mathbb E\left(1-\sum_g
                         \eta_g\Phi(-c_g)e^{Z_g-b_{gg}/2}\right)_+,
                                                            \tag{8}
\]
where \(Z\) is centered Gaussian with covariance \((b_{gh})\), a positive semidefinite limit of Gram matrices. For one group, this is (3), with \(\tau^2=b_{gg}\). In particular a common score of nonzero size can arise from the covariance profile geometry even if a prescribed common term was not part of the input.

Here are the reductions. The self-pair in the group average contributes \(s_g^2/M_g\to0\). Thus \(\|V_g\|_F^2\to2b_{gg}\), \(\operatorname{tr}(U_jV_g)\to2b_{gg}\) uniformly within its group, and \(\|V_g\|_{\rm op}\le e_n\). The centered \(W_j=U_j-V_g\) have uniformly vanishing distinct within-group trace products and \(\|W_j\|_F^2=2(s_g^2-b_{gg})+o(1)\). Relative to the group reference \(N(0,I+V_g)\), the residual perturbation is
\[
              (I+V_g)^{-1/2}W_j(I+V_g)^{-1/2}.
\]
This whitening preserves the stated trace products and squared norms up to \(o(1)\), not just up to a relative small error. Indeed \(E=(I+V_g)^{-1}-I\) has bounded Frobenius norm. The two first-order trace corrections are of form \(\operatorname{tr}(E W_j W_k)\) or its cyclic analogue; their absolute values are \(O(e_n s_g)=o(1)\) by \(\|E\|_F\|W_j W_k\|_F\). The term with two \(E\)'s is \(O(e_n^2)\) by \(\|EW_j\|_F\|EW_k\|_F\). These estimates apply to self-products too. Hence Section 5 applies within each group with \(w_j=1/M_g\), and its likelihood relative to its own reference tends in probability to \(\Phi(-c_g)\). The spherical law is contiguous with respect to the group reference in the direction needed, as in Section 4.

For the common reference likelihoods under the same spherical law, take a fixed linear combination of their log likelihoods. After centering it is a Gaussian quadratic form with operator norm tending to zero. The squared Frobenius norm determining its variance converges to the corresponding quadratic form in \((b_{gh})\). If that variance is positive, diagonalization and Lyapunov give its Gaussian limit; if zero, use Chebyshev. Thus their joint log likelihood limit has means \(-b_{gg}/2\) and covariance \((b_{gh})\), also in singular cases. Since there are finitely many groups, the residual likelihood limits hold jointly in probability under the spherical law; multiply the corresponding common factors and sum, then use \((1-L)_+\) as in Section 4. There is no independence assumption between groups.

## 7. Noncommuting and cyclic examples

For a genuinely noncommuting family, take \(n=2^k\) and all nonidentity tensor words of length \(k\) in the three real symmetric matrices
\[
             I_2,\qquad
             \begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
             \begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
They have operator norm one, Frobenius norm \(\sqrt n\), and pairwise zero trace products by multiplication of traces over tensor factors. Thus \(M=3^k-1\) satisfies (1). Some pairs do not commute, since the last two choices anticommute on a single factor. The comparison is not just an assertion about simultaneously diagonal profiles.

The hypotheses include cyclic shifts of a bounded mean-zero profile with maximum off-origin autocorrelation \(o(n/\log n)\), with \(M=n\). These profiles exist at all large lengths. Place such a profile in a diagonal matrix, or repeat each entry a fixed number of times as diagonal blocks. For example, draw independent uniform signs \(e_i\), then use \(a_i=e_i-\bar e\). For any nonzero cyclic shift \(\ell\), the uncentered sum \(\sum_i e_i e_{i+\ell}\) has mean zero and changes by at most four when one sign is changed. The bounded differences inequality and a union bound give magnitude \(O(\sqrt{n\log n})\) simultaneously over all shifts with probability tending to one. Likewise \(|\bar e|=O(\sqrt{\log n/n})\), so centering changes each autocorrelation by only \(O(\log n)\), and its squared vector norm is asymptotic to its length. Fixing such profiles gives a deterministic family of fully specified models.

For a dyadic cyclotomic field of conductor \(2^k\), \(k\ge3\), conjugate pairs of embeddings are cyclically permuted by the quotient \((\mathbb Z/2^k)^\times/\{\pm1\}\). Indeed \(5\) has order \(2^{k-2}\) by the elementary induction \(v_2(5^{2^j}-1)=j+2\), and its subgroup comprises the residues equal to 1 modulo 4, disjoint from its negative. Thus their quotient acts regularly on the \(n=2^{k-2}\) complex places. Repeat each entry twice in the real coordinates of a complex place, use a small specified archimedean variance profile, and average it over that cycle. With a scalar common modulation \(V_n=\kappa_n I\), (3) describes the resulting continuous canonical-space noise law relative to the spherical Gaussian. No passage to a discrete Gaussian, actual sample law, or security reduction is asserted.

## Prior and scope

The entropy scale \(\sqrt{2\log M}\) and truncated-likelihood reasoning are related to the classical sparse-mixture theory of [Donoho–Jin](https://arxiv.org/abs/math/0410072), [Cai–Wu](https://arxiv.org/abs/1211.2265), and [Cai–Jeng–Jin](https://www.stat.cmu.edu/~jiashun/Research/Year/DHH.pdf). Those works analyze rare mean or variance alternatives and motivate the comparison; the result here uses one supplied covariance orientation throughout a vector, with dependent scores coming from shared observations and \((1)\) replacing independence of scores. The Gaussian determinant identity makes the pairwise tilted limits possible even for noncommuting profiles, and the common covariance modification gives the explicit interaction in (3). This is not a claim of priority for sparse-mixture thresholds or truncation. The verifier checks rational noncommuting determinants, cyclic identities, a symmetric tensor family, and the scalar formula, not anything about implementations.
