# When a dyadic Gaussian image can be replaced by one fixed sphere

For a supplied random Gaussian matrix, the ordinary Gaussian image lemma gives a matched ellipse whose width matrix depends on that matrix. A different question is whether one can leave the experiment unchanged and replace its output by a single law independent of the matrix label. We give the exact total-variation cost for a dyadic **integer** Gaussian matrix, including at a fixed coefficient width. This is not a comparison with an almost-spherical covariance only in operator norm, nor an argument about a distribution after forgetting the label.

The matrix, source distribution and every comparison law below are declared forward objects. There is no unknown label, target, secret, solver or deployment in the experiment.

## 1. Statement for the actual linear image

Let \(d\ge2\) be a power of two, \(p=d/2\), \(R_d=\mathbb Z[Y]/(Y^d+1)\), \(r\ge1\), \(D=dr\), and \(N=dm\). Choose \(X\in R_d^{r\times m}\) with independent coefficients of mass proportional to \(e^{-z^2/(2s^2)}\) on \(\mathbb Z\). Use actual coefficient variance
\[
                       \nu_s=\mathbb E[Z_{\rm coeff}^2].
\]
Let \(A\in\mathbb Z^{D\times N}\) be the coefficient matrix of multiplication by \(X\). Independently draw \(V\) from the centered spherical discrete Gaussian on \(\mathbb Z^N\) with mass proportional to \(e^{-\pi\|v\|^2/\lambda^2}\). Consider \((X,AV)\), keeping the whole matrix as a label, and define
\[
 L=pr^2,\qquad v=L/m,\qquad
 \mathcal E=\inf_Q d_{\rm TV}\bigl(\mathcal L(X,AV),\mathcal L(X)\otimes Q\bigr).
\]
The infimum is over all probability laws \(Q\) on \(\mathbb Z^D\), not just discrete Gaussians. Put \(Q_*\) equal to the spherical discrete Gaussian on \(\mathbb Z^D\) of width \(\lambda\sqrt{N\nu_s}\) (width squared is not probability variance). All norms here are in coefficient space; the canonical width on \(R_d^r\) is \(\sqrt d\) times its coefficient value.

Assume \(pr\to\infty\), \(1\le s\le N^{C_0}\) for a fixed \(C_0\), and
\[
 \frac{m}{(D+\log N)\log N}\longrightarrow\infty,\qquad
                         \pi\lambda^2\ge2\log N+3 .              \tag{1}
\]
There is no requirement that \(s\to\infty\). Write \(g(a)=2\Phi(\sqrt a/2)-1\), where \(\Phi\) is the standard real normal distribution function. Then
\[
\begin{array}{ll}
 v\to a\in(0,\infty): &
 \mathcal E\to g(a),\quad
 d_{\rm TV}(\mathcal L(X,AV),\mathcal L(X)\otimes Q_*)\to g(a);
 \\[1mm]
 v\to0: &
 \mathcal E\sim d_{\rm TV}(\mathcal L(X,AV),\mathcal L(X)\otimes Q_*)
                            \sim\sqrt{v/(2\pi)};
 \\[1mm]
 v\to\infty: & \mathcal E\to1 .
\end{array}                                                        \tag{2}
\]
In the first two regimes the conditional distance for a typical fixed \(X\) to \(Q_*\) has the same limit or the same equivalent in probability. The independent-law infima in (2) are joint comparisons, not pointwise infima allowing \(Q\) to depend on \(X\).

The extension beyond [the previous labeled Gaussian comparison](labeled-gaussian-spherical-tv.md) is the unaltered **discrete** seed and the **actual** image at (1). The previous transfer of the independent complex Gaussian calculation through seed rounding required width much larger than the input dimension; it cannot establish these statements for a fixed \(s\). Below we never approximate the seed by a continuous law. The width constant \(\nu_s\), rather than \(s^2\), exactly centers the Gram fluctuation. The present result concerns plain independent replacement; it does not cover adjusting the source law or adding output noise.

## 2. The fourth-cumulant correction is a rank-\(r\) projector

Choose one root \(\zeta_j\) of \(Y^d+1\) from each conjugate pair. For column \(i\) and module row \(a\), let \(x_{ia,k}\), \(0\le k<d\), be the input coefficients divided by \(\sqrt{\nu_s}\). They are independent, real, centered and have variance 1. Define columns \(g_{ij}\in\mathbb C^r\) by
\[
             (g_{ij})_a=d^{-1/2}\sum_k x_{ia,k}\zeta_j^k,\qquad
     W_j=\frac1m\sum_{i=1}^m g_{ij}g_{ij}^*,\qquad E_j=W_j-I_r .
\]
The real coefficient operator \(AA^{\mathsf T}/(N\nu_s)\) is unitarily equivalent over the reals to the realifications of the \(W_j\). In fact the map taking real coefficients to \(\sqrt2\) times the real and imaginary parts of their \(d^{-1/2}\)-normalized evaluations is orthogonal, and multiplication by any ring element is diagonal by complex place. The evaluation of a column entry itself, as the multiplying scalar, is \(\sqrt{d\nu_s}\) times its normalized entry in \(g_{ij}\). This accounts for \(N=md\) in the normalization. In particular \(\mathbb E g_{ij}g_{ij}^*=I_r\). Independence across \(j\) is **not** assumed.

Let \(\mathcal H=\bigoplus_{j=1}^p\mathrm{Herm}(r)\) as a real Hilbert space with inner product \(\sum_j\operatorname{tr}(B_jB'_j)\) and dimension \(L\). Let \(Z_i=(g_{ij}g_{ij}^*-I)_j\). The \(Z_i\) are independent across \(i\). Write \(\kappa=\mathbb E x_{ia,k}^4-3\), which is uniformly bounded for \(s\ge1\): the unnormalized scalar is \(s\)-sub-Gaussian by square completion and Poisson, and \(c s^2\le\nu_s\le s^2\) by the elementary tail and variance bounds used for the [kernel theorem](dyadic-kernel-logarithmic-oversampling.md). Let \(\Pi\) be orthogonal projection in \(\mathcal H\) onto the \(r\)-dimensional space of real diagonal matrices which are the same in every block. Then the covariance operator of \(Z_i\) is exactly
\[
                             \Gamma=I+(\kappa/2)\Pi.            \tag{3}
\]

To verify this, the scalar \(\langle Z_i,B\rangle\) is \(x_i^{\mathsf T}C_B x_i-\operatorname{tr}C_B\) for \(C_B=O^{\mathsf T}\mathcal R(B)O/2\), where \(O\) is the real orthogonal evaluation map, and \(\mathcal R\) is block realification. Thus \(2\operatorname{tr} C_B C_{B'}=\langle B,B'\rangle\). Each diagonal entry in the power coordinates of row \(a\) is \(d^{-1}\sum_j (B_j)_{aa}\), because every evaluation coefficient has squared complex magnitude \(1/d\); it is independent of the power coordinate. For independent standardized real coordinates, expansion of the two quadratic forms gives
\[
 \operatorname{Cov}(x^{\mathsf T}C_B x,x^{\mathsf T} C_{B'}x)
      =2\operatorname{tr} C_B C_{B'}+
                     \kappa\sum_l (C_B)_{ll}(C_{B'})_{ll}.
\]
The last sum is \(d^{-1}\sum_a(\sum_j B_{j,aa})(\sum_j B'_{j,aa})\), equal to \(\frac12\langle\Pi B,\Pi B'\rangle\). This proves (3), including the finite-\(d,r\) coefficient \(1/2\).

Set \(F=\sum_j\operatorname{tr} E_j^2=\|\frac1m\sum_i Z_i\|^2\) and \(\omega=\max_j\|E_j\|_{\rm op}\). Directly,
\[
 \mathbb E F=(L+\kappa r/2)/m,\qquad
 \operatorname{Var}F=
   \frac{\operatorname{Var}\|Z_i\|^2}{m^3}
        +\frac{2(m-1)}{m^3}\operatorname{tr}\Gamma^2,\qquad
                           F/v\longrightarrow1                 \tag{4}
\]
in probability. Indeed all distinct cross terms \(\langle Z_i,Z_{i'}\rangle\) have zero covariance unless the unordered pair is the same; their own second moment is \(\operatorname{tr}\Gamma^2\). Each complex coordinate of \(g_{ij}\) has uniformly bounded eighth moment by sub-Gaussianity, so \(\mathbb E\|g_{ij}\|^8\le C r^4\) by the convexity bound on the sum of squared coordinates. Using \((\sum_j u_j)^2\le p\sum_j u_j^2\) on the block terms \(\|g_{ij}g_{ij}^*-I\|_F^2\) gives \(\mathbb E\|Z_i\|^4\le C L^2\). Also \(\operatorname{tr}\Gamma^2=O(L)\). The relative variance in (4) is \(O(m^{-1}+L^{-1})\), and \(r/L=(pr)^{-1}\to0\).

For \(v=O(1)\) the usual fixed-vector quadratic concentration and an operator net yield
\[
        \omega=O_{\mathbb P}\!\left(\sqrt{(r+\log(p+1))/m}\right)
                =o_{\mathbb P}(\sqrt v),\qquad \omega=o_{\mathbb P}(1). \tag{5}
\]
Indeed, for a unit complex vector each quadratic form \(u^*W_j u\) is the average over independently sampled \(i\) of squared complex linear forms in uniformly sub-Gaussian real coefficients, with mean 1 and uniformly bounded subexponential norm. The exponential Markov argument for the centered squares has tails \(2e^{-cmt^2}\) for deviations \(t\le1\). A fixed-radius net of size \(e^{O(r)}\) in each sphere and a union over \(p\) suffice; there is no assumption of independent failure events at the places. In the stated windows \(r+\log(p+1)=o(m)\) and \((r+\log(p+1))/L\to0\). For possibly unbounded \(v\), (1) still implies \(\omega=o_{\mathbb P}(1)\) by the same estimate whenever used on a bounded-window restriction of the family.

## 3. Continuous output comparison with a discrete label

This section only replaces the **output** by a continuous comparison law; the label is the exact integer matrix throughout. Given \(X\), take the product of centered complex continuous normals with covariances \(W_j\), and use \(Y_j\) independent standard complex normal as the spherical reference. A standard complex normal means density \(\pi^{-r} e^{-\|y\|^2}\), so its ordinary complex covariance is \(I_r\). Where \(\omega>1/2\), temporarily use the reference law for the covariance-model output. This changes the average TV by at most \(\Pr(\omega>1/2)\), which is \(o(1)\) in the positive bounded window and \(O(v)=o(\sqrt v)\) in the small window by (4).

Under the joint reference draw the true label \(X\) and independently \(Y=(Y_j)\). Let \(R\) be the likelihood ratio of the covariance-model output to the reference. For \(B_j=Y_jY_j^*-I\) and \(\omega\le1/2\), expansion of the inverse and log determinant gives
\[
 \log R=A_0-\tfrac12 F-(T-F)+\mathsf{rem},\qquad
 A_0=m^{-1}\sum_i\langle Z_i,B\rangle,\quad T=\sum_jY_j^*E_j^2Y_j,
 \quad |\mathsf{rem}|\le C\omega(F+T).                           \tag{6}
\]
For example the determinant contributes \(-\operatorname{tr}E_j+\frac12\operatorname{tr}E_j^2\) plus an error bounded by \(C\omega\operatorname{tr}E_j^2\); the inverse contributes \(Y_j^*E_jY_j-Y_j^*E_j^2Y_j\) plus the corresponding quadratic remainder bound. Given \(X\), the mean of \(T\) is \(F\) and the variance is \(\sum_j\operatorname{tr}E_j^4\le\omega^2F\). Thus \(T-F=o_{\mathbb P}(1)\) and the remainder is \(o_{\mathbb P}(1)\) in the positive bounded window. In the small window \(T,F=O_{\mathbb P}(v)\), so these errors and the drift are \(o_{\mathbb P}(\sqrt v)\).

Now condition on \(Y\) instead of on the label. The terms in \(A_0\) are independent with total variance \(m^{-1}\langle B,\Gamma B\rangle\). For independent reference complex normals, the ordinary complex-Gaussian quadratic variance identity gives unit covariance on \(\mathcal H\) for \(B\). In particular \(\mathbb E\|\Pi B\|^2=r\). Also \(\|B\|^2/L\to1\) in probability: each block squared Hilbert norm is \(S_j^2-2S_j+r\) for \(S_j\) a gamma variable of shape \(r\), with mean \(r^2\) and variance \(4r^3+2r^2+2r\); the blocks are independent. Therefore \(\langle B,\Gamma B\rangle/L\to1\) in probability by (3).

The third absolute moment of \(\langle Z_i,B\rangle\) for fixed \(B\) is at most \(C\|B\|^3\). Apply the [Hanson–Wright inequality of Rudelson–Vershynin, Theorem 1.1](https://arxiv.org/abs/1306.2872), to the independent sub-Gaussian real coordinates and \(C_B\), then integrate its tail using \(\|C_B\|_{\rm op}\le\|C_B\|_F=\|B\|/\sqrt2\). On the event that the conditional variance above is comparable to \(v\), the normalized third-moment sum is at most
\[
       Cm\,\|B\|^3/m^3\,\big(m^{-1}\langle B,\Gamma B\rangle\big)^{-3/2}
                         =O_{\mathbb P}(m^{-1/2}).
\]
Thus the conditional law of \(A_0/\sqrt v\), given \(Y\), tends to standard normal in probability over \(Y\). Joint \(o_{\mathbb P}\) errors in (6) imply the same conditional errors in probability over \(Y\), since the expectation of the conditional probability of exceeding a fixed tolerance tends to zero. It follows conditionally in probability, for bounded continuous test functions, that
\[
 \begin{cases}
 R\Rightarrow S_a:=\exp(\sqrt a\,Z-a/2),&v\to a>0,\\
 (R-1)/\sqrt v\Rightarrow Z,&v\to0,
 \end{cases}                                                      \tag{7}
\]
where \(Z\) is standard real normal. The fallback event \(\omega>1/2\) tends to zero and is independent of \(Y\) under the reference. The use of a discrete label does not change the likelihood or this conditioning argument.

### Optimizing every independent law

For any fixed candidate \(Q\), write \(q(Y)\) for its density part with respect to the reference; a singular part contributes zero to the overlap and has \(\mathbb E q(Y)\le1\). In the positive bounded window the likelihoods \(R\) are uniformly integrable: they are nonnegative, have expectation 1 and converge in distribution to \(S_a\), also of mean 1. Thus the functions \(z\mapsto\mathbb E[\min(R,z)\mid Y]\) converge in mean, uniformly over \(z\ge0\), to \(b(z)=\mathbb E\min(S_a,z)\). To prove uniformity, clip \(R,S_a\) at a fixed large threshold, use (7) on a finite mesh and the uniform Lipschitz bound in \(z\), and then remove the clipping by uniform integrability. Concavity and monotonicity of \(b\) now give
\(\mathbb E b(q(Y))\le b(1)\) with error \(o(1)\) for the overlap uniformly over \(Q\). The reference itself attains \(b(1)+o(1)\). Integrating the lognormal overlap at the crossing \(Z=\sqrt a/2\) gives \(1-b(1)=g(a)\).

For \(v\to0\), put \(U=(R-1)/\sqrt v\). On \(F\le1/4\), all eigenvalues \(e\) of the \(E_j\) satisfy \(|e|\le1/2\) and direct scalar Gaussian integration gives \(\mathbb E[R^2\mid X]=\prod_e (1-e^2)^{-1}\), so \(\mathbb E[(R-1)^2\mid X]\le C F\). With (4) this bounds the joint second moment of \(U\) on that event. Its complement has probability \(O(v)\), and the conditional expectation of \(|R-1|\) is at most 2 even there. Thus \(U\) is uniformly integrable. For any candidate, twice its TV cost divided by \(\sqrt v\) is at least \(\mathbb E|U-c(Y)|\), where \(c(Y)=(q(Y)-1)/\sqrt v\). The functions of the integration variable \(u\mapsto |u-c|-|c|\) are all 1-Lipschitz and bounded by \(|u|\); on a compact \(u\)-interval they have a finite uniform net. Using (7), truncation, and uniform integrability shows that the conditional integrals differ in mean, uniformly in \(c\), from the corresponding expectations for standard \(Z\) by \(o(1)\). The expectation of \(|Z-c|\) is minimized at \(c=0\), where it is \(\sqrt{2/\pi}\). Thus the optimum and the reference both have TV \(\sqrt{v/(2\pi)}(1+o(1))\).

For the typical fixed-label assertion condition on \(X\) in (6) and diagonalize each \(E_j\). The first-order sum is then a weighted sum of independent centered unit exponentials with variance \(F\). Equations (4)–(5) imply the largest coefficient is \(o_{\mathbb P}(\sqrt F)\), so a triangular-array normal limit applies on typical labels. The same quadratic term estimates give the stated lognormal or normalized normal limit under the fixed reference. In the positive window \(\min(1,R)\) is bounded for overlap; in the small window the conditional second moment bound on \(F\le1/4\) permits the same first absolute moment limit. This proves the two quenched assertions for the continuous output comparison.

## 4. Transfers with no seed rounding

Take \(\ell=K\log N\) with a fixed sufficiently large \(K\) in the [logarithmic-oversampling kernel theorem](dyadic-kernel-logarithmic-oversampling.md). Its hypotheses follow from (1), and its exceptional probability is \(O(N^{-2})\) by choosing \(K\). With \(\epsilon=N^{-1}\), its threshold is \(\pi\eta_\epsilon^2=2\log N+\log 2+o(1)\); its uniformity condition holds as \(M\log N/N=o(1)\). Thus for (1) the comparison of the actual conditional distribution of \(AV\) with the centered discrete ellipse on \(\mathbb Z^D\) of width-square matrix \(\lambda^2AA^{\mathsf T}\) has TV \(O(N^{-1})\) on the good event. The same bound holds jointly, including the exceptional labels, and is \(o(\min(1,\sqrt v))\), since \(v=L/m\ge 1/N\). No new discrete kernel condition is inferred from the covariance calculation.

Next rescale the coefficient output by \(\sqrt{2\pi}/(\lambda\sqrt{N\nu_s})\) to make the continuous spherical counterpart a real standard normal. The discrete output lies in the cubic mesh with spacing \(h=\sqrt{2\pi}/(\lambda\sqrt{N\nu_s})\). Apply uniform jitter inside each cube after this scaling; jitter has rounding as a left inverse and hence preserves TV when applied to both discrete laws. On an ellipse whose covariance has all eigenvalues in \([1/2,3/2]\), its jittered density is within \(O(D h)\) of the continuous law with the same covariance. Here is a direct estimate. If \(f\) is the continuous Gaussian density and \(x_h\) is the center of the cube of \(x\), then
\[
  |\log f(x_h)-\log f(x)|\le C(h\sqrt D\,\|x\|+h^2D).
\]
When \(hD=o(1)\), integrating \(|e^u-1|\le |u|e^{|u|}\) under \(f\) gives \(O(hD)\): use Cauchy–Schwarz and the standard Gaussian squared-norm moment bound to control \(\mathbb E\|X_0\|\exp(C h\sqrt D\,\|X_0\|)\) by \(O(\sqrt D)\). The normalization of the step density changes it by at most the same integral error. The argument also holds for the spherical candidate. Orthogonal evaluation followed by division by \(\sqrt2\) on each real pair sends the continuous comparison exactly to the complex product law of §3. Crucially, the mesh is tied to the actual image width, so
\[
                 D h=O\!\left(\sqrt v/(\lambda\sqrt{\nu_s})\right)
                           =o(\sqrt v)
\]
in both bounded windows, as \(\lambda\to\infty\) and \(\nu_s\ge c\). Bad covariance labels are \(o(1)\), or \(O(v)\) in the small window as in §3. An independent \(Q\) jitters to an independent continuous law; its jitter need not be Gaussian. The continuous optima thus give the discrete lower bounds, while jittering \(Q_*\) gives matching upper bounds. The same estimates on typical labels, plus the conditional bound from the kernel theorem, give convergence in probability for the conditional distances.

For \(v\to\infty\), fix any \(a>0\) and keep only the first \(r'=\lfloor\sqrt{a m/p}\rfloor\) module rows of both the label and the output. From (1), \(m/p\to\infty\); hence \(r'\to\infty\), eventually \(r'\le r\) and \(p(r')^2/m\to a\). The resulting experiment is literally the corresponding linear image with \(r'\) rows, the same source \(V\), and the same independent seed law on the retained rows. The hypotheses of the positive bounded window still hold. Projection preserves independence of every candidate under the reference, so data processing gives \(\liminf\mathcal E\ge g(a)\). Letting \(a\to\infty\) proves the final line of (2). This argument avoids any global mesh approximation at unbounded \(v\).

The spherical reference width can be evaluated from the stipulated \(s\), without the realized matrix. Poisson summation for the scalar partition function gives
\(\nu_s=s^2[1-4\pi^2s^2(\sum_{k} k^2e^{-2\pi^2s^2k^2})/(\sum_{k}e^{-2\pi^2s^2k^2})]\).
For \(s\ge1\) these two rapidly convergent sums give polynomial-bit relative precision with ordinary range reduction; \(\nu_s\gtrsim s^2\) precludes cancellation of the leading term. The theorem itself is a comparison to the exact known width.

## 5. Exact scope relative to existing results

[AFLLW, Theorem 6.4 and Remark 6.5 in the linked author version](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) give a Rényi comparison to a sphere and discuss small statistical distance for the unadjusted output. [Okada–Fukushima–Kiyomoto–Takagi, Theorems 4.2 and 5.4](https://eprint.iacr.org/2023/479.pdf) already give Rényi bounds in the unstructured weak spherical setting and identify the output-dimension over square-root-column scale for real matrices. The [earlier labeled comparison](labeled-gaussian-spherical-tv.md) gives the same limiting functional in an independent complex Wishart model and under a much larger seed-width requirement. The present contribution is a direct, constant-width integer input result and its link to the actual forward linear image in the range (1). Its exact new covariance mechanism is (3); the Gaussian likelihood method and the comparison with general independent targets build on the earlier argument.

Consequently, in this model (without adjusting the source or postprocessing the output) fixed unlabelled replacement is asymptotically accurate exactly in the \(v\to0\) range, at the stated inverse-square-root-column scale. In particular polynomially many columns in the growing dimension \(D\) cannot achieve error smaller than every inverse polynomial in \(D\) through independent replacement of the unchanged experiment. More precisely, the small-\(v\) expression distinguishes superpolynomial column growth for negligibility from exponential growth for errors \(e^{-\Theta(D)}\); for example \(m=\lceil e^{\sqrt D}\rceil\) permits a negligible error in the stated range when (1) is maintained. This does not preclude covariance-adapted sampling, noise addition, Rényi event transfer, or any mechanism that changes the forward experiment. It does not address an unknown Ring-LWE instance, decision or search, general number fields, or real systems.

The finite checker tests (3), both Frobenius identities, and the width-scale conversion on supplied toy matrices and bounded exact scalar distributions. It is not a numerical estimate of the asymptotic error.
