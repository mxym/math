# The fourth-covariance signature of a Gaussian-ended matrix product

We give an exact total-variation comparison of several completely specified forward laws with a Gaussian final factor. The first factor may be discrete, may have dependent entries within each independent column, and its columns need not be identically distributed. The statistic determining the comparison is an operator on symmetric matrices, rather than a scalar kurtosis.

## 1. Model and result

Let \(\mathcal S_p\) denote the real symmetric \(p\times p\) matrices with Frobenius inner product. In model \(i\), form a \(p\times d_i\) matrix with independent columns \(a_{i,l}\), each of second moment \(\mathbb E a_{i,l}a_{i,l}^{\mathsf T}=I_p\). Let
\[
 Z_{i,l}=a_{i,l}a_{i,l}^{\mathsf T}-I_p,\qquad
 X_i=d_i^{-1}\sum_l Z_{i,l},\qquad
 C_i=d_i^{-1}\sum_l \operatorname{Cov}_{\mathcal S_p}(Z_{i,l}).
\]
An independent \(d_i\times q\) matrix has iid standard Gaussian entries. Multiply the two matrices and divide by \(\sqrt{d_i}\); the output law \(P_i\) has, conditionally on \(X_i\), \(q\) independent \(N(0,I_p+X_i)\) columns. Write \(P_0\) for the law of \(p\times q\) iid standard Gaussian entries, interpreting \(C_0/d_0=0\).

Assume a uniform centered quadratic-form bound
\[
 \|\langle D,Z_{i,l}\rangle\|_{\psi_1}\le K\|D\|_{\rm F}
                 \quad(D\in\mathcal S_p),                              \tag{1}
\]
where \(\|W\|_{\psi_1}=\inf\{t>0:\mathbb E e^{|W|/t}\le2\}\). The number of models is fixed. Condition (1) holds for independent mean-zero variance-one coordinates with uniform sub-Gaussian norms, by the [Hanson–Wright inequality](https://arxiv.org/abs/1306.2872). No independence among coordinates is otherwise required.

**Theorem.** If \(p,q\to\infty\), \(p=O(q)\), and \(pq/d_i=O(1)\) for every model, then
\[
 \operatorname{TV}(P_i,P_j)
   = 2\Phi\left(\frac{q}{4\sqrt 2}
       \left\|\frac{C_i}{d_i}-\frac{C_j}{d_j}\right\|_{\rm HS}\right)-1+o(1).
                                                                         \tag{2}
\]
Here the Hilbert–Schmidt norm is for operators on \(\mathcal S_p\), and \(\Phi\) is the standard normal CDF. Thus within these hypotheses the signature \(C_i/d_i\) determines the exact pairwise TV profile. Along a subsequence on which the covariance matrix (5) converges to \(V\), the entire fixed finite family is asymptotically equivalent to the Gaussian shift family \(N(Ve_i,V)\), with the reference \(N(0,V)\): there are Markov kernels in both directions whose maximum modelwise TV error tends to zero. In particular, for independent iid centered variance-one coordinates with bounded sub-Gaussian norm and \(\gamma=\lim pq/d_i<\infty\),
\[
                  \operatorname{TV}(P_i,P_0)\to 2\Phi(\gamma/4)-1.
\]
For iid coordinates the endpoint \(pq/d_i\to\infty\) also has TV tending to one, in the same range \(p=O(q)\). This need not be a symmetric statement with respect to reversing the two factors: the last factor is Gaussian.

When \(p\) is fixed instead, \(q\to\infty\) and \(q/d_i=O(1)\), the exact counterpart is
\[
  \operatorname{TV}(P_i,P_j)=
     \operatorname{TV}\left(N\!\left(0,2I_{\mathcal S_p}+\frac q{d_i}C_i\right),
                            N\!\left(0,2I_{\mathcal S_p}+\frac q{d_j}C_j\right)\right)+o(1).
                                                                         \tag{3}
\]
For iid coordinates of fourth moment \(\mu_4\), the whitened diagonal variance in this limit is \(1+(q/d_i)(\mu_4-1)/2\), whereas the whitened off-diagonal variance is \(1+q/d_i\). For example a Rademacher first row (\(p=1\)) gives exactly the iid Gaussian output at every width, not the nontrivial fixed-\(p\) Gaussian-first-factor profile.

[Li–Woodruff](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX/RANDOM.2021.35) consider products whose factors have iid Gaussian entries. The [deep Gaussian result](deep-gaussian-matrix-products.md) gives the scalar critical constant in that Gaussian model, using a rectangle statistic. Here the independent-column assumption (1) permits a different fourth-moment operator, and the ordinary rectangle is replaced by an operator-weighted quadratic statistic of the output columns. The theorem is a comparison of generated probability laws, not an inference algorithm from an unknown matrix.

## 2. Preliminary moment identities

The covariance convention is \(\langle D,C D'\rangle=\mathbb E\langle D,Z\rangle\langle D',Z\rangle\). By (1), \(\|C_i\|_{\rm op}=O_K(1)\) and \(\|C_i\|_{\rm HS}=O_K(p)\). Also \(\mathbb E\|Z_{i,l}\|_{\rm F}^4=O_K(p^4)\): use \(\|Z\|_{\rm F}\le\|a\|^2+\sqrt p\) and (1) at \(D=I\), which bounds the centered fourth moment of \(\|a\|^2\) by \(O_K(p^2)\). Below the constants are uniform in the columns. For a self-adjoint operator \(D\) on \(\mathcal S_p\), independence gives
\[
\begin{split}
 \mathbb E\langle X_i,D X_i\rangle&=d_i^{-1}\operatorname{tr}(D C_i),\\
 \operatorname{Var}\langle X_i,D X_i\rangle
 &\le O_K\!\left(\frac{p^4\|D\|_{\rm op}^2}{d_i^3}
                   +\frac{\|D\|_{\rm HS}^2}{d_i^2}\right).               \tag{4}
\end{split}
\]
Indeed expand the quadratic form into single-column terms and unordered pairs, whose mixed covariances vanish because a centered variable occurs only once in each mixed term. Use the fourth-moment bound for singletons and
\(\mathbb E\langle Z_l,D Z_k\rangle^2=\operatorname{tr}(D C_l D C_k)\le O_K(\|D\|_{\rm HS}^2)\) for \(l\ne k\), where \(C_l,C_k\) are the individual covariances. In particular \(\mathbb E\|X_i\|_{\rm F}^2=O(p^2/d_i)\) and \(\mathbb E(\operatorname{tr}X_i)^2=O(p/d_i)\).

For \(p,q\to\infty\) use a good event \(\mathcal A_i=\{\|X_i\|_{\rm op}\le K_1\sqrt{p/d_i}\}\), of probability \(1-e^{-\Omega_K(p)}\) for one sufficiently large fixed \(K_1\). In fact for fixed unit \(v\) the summands of \(v^{\mathsf T}X_iv\) have uniform \(\psi_1\) norm by (1) at \(D=vv^{\mathsf T}\); the scalar Bernstein bound followed by a fixed \(1/4\)-net gives the estimate, since \(d_i\gg p\). On this event \(\|X_i\|_{\rm F}\le K_1 p/\sqrt{d_i}\). Write \(P_i'\) for the mixture conditional on \(\mathcal A_i\), which differs from \(P_i\) in TV by \(o(1)\) even if the latter puts some probability on singular scatters. Put \(P_0'=P_0\).

## 3. Mixed likelihood overlaps

Define deterministic numbers
\[
                 v_{ij}=\frac{q^2}{8d_i d_j}\operatorname{tr}(C_i C_j)
                                                                         \tag{5}
\]
with zeros for the reference model. They are uniformly bounded and form a positive semidefinite matrix. For \(L_i=dP_i'/dP_0\) we claim
\[
                        \mathbb E_{P_0} L_i L_j = e^{v_{ij}}+o(1).        \tag{6}
\]

Let \(X=X_i\), \(Y=X_j\) be independent, including when \(i=j\). Integrating the product of conditional Gaussian likelihoods gives \(\det(I-XY)^{-q/2}\) on the good events. To see this, multiply the combined precision
\((I+X)^{-1}+(I+Y)^{-1}-I\) on the left by \(I+X\) and on the right by \(I+Y\); the result is \(I-XY\). The precision is positive definite on the good events. The convergent log determinant expansion is
\[
      \log\det(I-XY)^{-q/2}
          =\frac q2\operatorname{tr}(XY)+R,\qquad
      R=\frac q4\operatorname{tr}(XYXY)+O(p/q^2).
                                                                         \tag{7}
\]
Uniformly \(R=O(1)\) there because \(p=O(q)\), and we next show \(R=o_{\mathbb P}(1)\).

Condition on \(X\). For a single \(Z=aa^{\mathsf T}-I\) of the second model,
\[
 \mathbb E\operatorname{tr}(XZXZ)
   = \mathbb E(a^{\mathsf T}Xa)^2-\operatorname{tr}X^2 .
\]
This expansion uses isotropy and does not require independent coordinates. Consequently
\[
   \mathbb E_Y\operatorname{tr}(XYXY)
     =\frac{1}{d_j}
       \big(\langle X,C_j X\rangle+(\operatorname{tr}X)^2-\|X\|_{\rm F}^2\big).
\]
Its mean absolute size multiplied by \(q\) is \(O(q p^2/(d_i d_j))=o(1)\). For the centered part apply (4) in the \(Y\) model to \(D(M)=XMX\). This operator has \(\|D\|_{\rm op}\le\|X\|_{\rm op}^2\), \(\|D\|_{\rm HS}\le\|X\|_{\rm F}^2\). On \(\mathcal A_i\), the conditional variance multiplied by \(q^2\) is
\[
 O\!\left(q^2\left[\frac{p^6}{d_i^2 d_j^3}
                         +\frac{p^4}{d_i^2d_j^2}\right]\right)
          = O(p/q^3+q^{-2})=o(1).
\]
Conditioning on the good \(Y\) event in (7) does not affect the resulting probability convergence.

For the leading term, (1) implies for each centered single-column quadratic form
\(\log\mathbb E e^{u\langle X,Z\rangle}
=\tfrac12u^2\mathbb E\langle X,Z\rangle^2+O_K(|u|^3\|X\|_{\rm F}^3)\) when \(|u|\|X\|_{\rm F}\) is sufficiently small. This is the Taylor expansion bounded by its uniform exponential moment. Independently summing the columns gives for each fixed real \(t\), uniformly on \(\mathcal A_i\),
\[
 \log\mathbb E_Y e^{t q\operatorname{tr}(XY)/2}
   = \frac{t^2 q^2}{8d_j}\langle X,C_j X\rangle
         +O_{K,t}\left(\frac{q^3p^3}{d_j^2 d_i^{3/2}}\right).
\]
The error is \(O(d_j^{-1/2})\). The leading term is bounded on the good event and by (4) differs in probability from \(t^2 v_{ij}\) by \(o(1)\). Taking \(t=2\) yields a uniform second exponential moment; Cauchy–Schwarz removes the bad \(Y\)-event at \(o(1)\) cost. Then (7) and bounded \(R\to0\) in probability allow insertion of \(e^R\) with \(o(1)\) error. This proves (6). No moment claim is made for the untrimmed mixture's likelihood, which can be singular.

## 4. The asymptotically sufficient covariance scores

For the output columns \(y_1,\ldots,y_q\) put \(T_l=y_l y_l^{\mathsf T}-I_p\). Define one real score for each model:
\[
                   S_i=\frac1{4d_i}\sum_{l<k}\langle T_l,C_i T_k\rangle.
                                                                         \tag{8}
\]
Under the reference law the \(T_l\)'s are centered and their covariance is \(2I_{\mathcal S_p}\). Thus the covariance of the scores is \((1-1/q)(v_{ij})\). Along any subsequence on which \(v_{ij}\to V_{ij}\), the scores converge jointly to \(G\sim N(0,V)\).

Here is a fourth-moment proof of this last step. For any sequence of self-adjoint \(D\) on \(\mathcal S_p\) with \(\|D\|_{\rm op}=O(1)\), consider \(F_D=\sum_{l<k}\langle T_l,D T_k\rangle\), of variance \(4\binom q2\|D\|_{\rm HS}^2\). Each pair term is in the fourth Gaussian chaos and its fourth moment is \(O(\|D\|_{\rm HS}^4)\) by Gaussian hypercontractivity. In the fourth moment of \(F_D\), any column label occurring only once gives zero. Configurations with at most three distinct labels number \(O(q^3)\) and are negligible relative to the squared variance. Configurations with four distinct labels have a 2-regular multigraph on these labels. Two disjoint doubled edges yield the Gaussian main term \(3\operatorname{Var}(F_D)^2(1+O(q^{-1}))\). A four-cycle has expectation \(\operatorname{tr}((2D)^4)\) by independence and the covariance \(2I\); it is negligible relative to \(\|D\|_{\rm HS}^4\) if \(\|D\|_{\rm HS}\) is of order \(p\). There are no configurations of more than four labels. Apply the [fourth moment theorem](https://arxiv.org/abs/math/0503598) to each linear combination of (8), writing its matrix as a bounded-op-norm linear combination of \(pq C_i/(4d_i)\), with common normalization \(1/(pq)\). A positive limiting variance implies Hilbert–Schmidt norm of order \(p\) for this combination; if the variance tends to zero, the combination converges to zero. This proves joint normal convergence even if \(V\) is singular.

Under \(P_h'\) the same scores converge to \(G+V e_h\). To see this, couple \(y_l=(I+X_h)^{1/2}g_l\) to independent standard Gaussian columns \(g_l\), independent of the scatter. Then \(T_l=X_h+\mathcal T(T_l^0)\) where \(T_l^0=g_lg_l^{\mathsf T}-I\), \(\mathcal T(M)=(I+X_h)^{1/2}M(I+X_h)^{1/2}\), and \(\|\mathcal T-I\|_{\rm op}=O(\|X_h\|_{\rm op})\) on \(\mathcal A_h\). Expand (8). The deterministic conditional mean term is
\(\binom q2\langle X_h,C_i X_h\rangle/(4d_i)=v_{ih}+o_{\mathbb P}(1)\) by (4). The term linear in \(T_l^0\) has mean-zero variance bounded by \(O(q^3\mathbb E\|X_h\|_{\rm F}^2/d_i^2)=O(p^{-1})\) under the clipping. Finally, for the degenerate pair term compare its operator \(\mathcal T C_i\mathcal T\) to \(C_i\): the normalized variance of the difference is at most
\(O(q^2 \|X_h\|_{\rm op}^2\|C_i\|_{\rm HS}^2/d_i^2)=O(q^{-1})\) there, using the same covariance calculation as under the reference. Thus the score limits are shifted by column \(h\) of \(V\).

## 5. From likelihoods to the TV formula

For finite truncation \(A>0\) use \(g_{i,A}(s)=\min(e^{s-V_{ii}/2},A)\) on the \(i\)-th score along a subsequence as above. From (6) and the respective reference and tilted score limits,
\[
 \mathbb E_{P_0}|L_i-g_{i,A}(S_i)|^2\longrightarrow
     e^{V_{ii}}-2\mathbb E_{N(V_{ii},V_{ii})}g_{i,A}
                        +\mathbb E_{N(0,V_{ii})}g_{i,A}^2 .
\]
The right side tends to zero as \(A\to\infty\), since the limiting normal density tilt is \(e^{s-V_{ii}/2}\), with the same interpretation for variance zero. Thus differences of likelihoods can be compared in \(L^1\) using the jointly Gaussian limiting scores and the exponential tilts. The tilted laws of \(G\) for models \(i,j\) are Gaussians of covariance \(V\) with means \(V e_i,V e_j\). On their common affine support the squared whitened mean distance is \(V_{ii}+V_{jj}-2V_{ij}\), so their TV is \(2\Phi(\tfrac12\sqrt{V_{ii}+V_{jj}-2V_{ij}})-1\) by the one-dimensional midpoint test. The reference tilt is the identity. Substituting (5), and using compactness of the bounded sequence of covariance matrices (every subsequence has a further convergent one), yields the claimed formula without requiring that (5) have limits. Removing clipping costs \(o(1)\) in TV.

This argument also gives the stated finite-family equivalence. Under the reference, couple the score vector to \(G\sim N(0,V)\) with their difference tending to zero in probability; such couplings exist by weak convergence in finite dimension. Use the regular conditional law under \(P_0\) given its score to lift this to a joint reference law on the full output and \(G\). Under that coupling the \(i\)-th clipped likelihood and the Gaussian tilt \(e^{G_i-V_{ii}/2}\) differ in \(L^1\) by \(o(1)\): first use the finite bounded continuous truncations on both sides, then let their bound grow. The two conditional kernels of this common reference coupling give the two directions, and the errors are uniform over the fixed finite family.

For iid centered variance-one coordinates with fourth moment \(\mu_4\), in the orthonormal Frobenius basis the operator \(C_i\) is diagonal, with diagonal-subspace variance \(\mu_4-1\) and off-diagonal-subspace variance \(2\). Thus \(\|C_i\|_{\rm HS}/p\to\sqrt2\), and the higher moment contributes only \(O(p)\) to the squared Hilbert–Schmidt norm. For the infinite endpoint \(pq/d_i\to\infty\), if \(d_i\) is bounded the output eventually has deficient rank. Otherwise extract a \(p'\times q'\) block with \(p',q'\to\infty,\ p'\le q'\), and \(p'q'/d_i\to u\) for any fixed \(u>0\): take \(p'=\min(p,\lfloor\sqrt{u d_i}\rfloor)\), \(q'=\lceil u d_i/p'\rceil\). The assumptions assure \(q'\le q\) eventually. This block has the same iid-product model and its TV lower bounds the full TV; send \(u\to\infty\).

For fixed \(p\), after ignoring the event of nonpositive-definite \(I+X_i\) of probability \(o(1)\), the sample scatter is exactly sufficient for all likelihoods relative to \(P_0\), by the conditional Gaussian likelihood formula. With \(W_q=\sqrt q(q^{-1}\sum_l g_lg_l^{\mathsf T}-I_p)\) independent of \(X_i\), the normalized scatter under \(P_i\) equals
\(\sqrt q X_i+\mathcal T(W_q)\). [Bubeck–Ding–Eldan–Rácz, Theorem 7](https://racz.statistics.northwestern.edu/BDER16RSA.pdf) gives \(W_q\to N(0,2I_{\mathcal S_p})\) in TV at fixed \(p\). Since \(\mathcal T\to I\) in probability, \(\mathcal T(W_q)\) can be replaced by independent \(N(0,2I_{\mathcal S_p})\) with \(o(1)\) TV error, by conditioning on \(X_i\) and continuity of the nonsingular Gaussian covariance. Along any subsequence where \((q/d_i)C_i\) has a limit, the triangular-array central limit theorem gives a Gaussian weak limit of \(\sqrt q X_i\) with that covariance; (1) supplies uniform moments and \(q/d_i=O(1)\). Convolution with the fixed nonsingular Gaussian upgrades weak convergence of this shift to TV convergence: the convolved densities converge pointwise and are normalized, so Scheffé applies. The same subsequence argument yields (3) for possibly varying covariances.

This comparison does not apply when \(p/q\to\infty\) in the growing-row regime, or when the uniform bound (1) fails. For example a common fluctuating radial multiplier on all coordinates can give a quadratic-form norm growing with \(p\) for \(D=I/\sqrt p\). There is no assertion for a non-Gaussian final factor, observed-secret inference, an implemented cryptographic primitive, or security reduction.
