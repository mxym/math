# Centering the width prior removes a logarithmic loss in the PRSD spherical comparison

[Peikert–Regev–Stephens-Davidowitz, Corollary 7.3](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) replaces the random elliptical error of their main theorem by fixed spherical error for a bounded number of target samples. As written, that substitution includes a factor \(\omega(\sqrt{\log n})\) in addition to the fourth-root sample factor. We show that the extra logarithmic factor is not needed when the source is **their specified random prior**. The common compensation law can be centered at the known mean of the squared widths and compared via their total squared fluctuation, not via the largest uncentered width.

This is a mathematical refinement of a worst-case-to-decision **hardness reduction**, conditional on its stipulated oracle. It supplies neither that oracle nor a search or decision algorithm without it. It makes no claim about a deployed scheme or actual parameters.

## 1. Prior and exact Gaussian comparison

Use the paper's width convention \(D_r(x)\propto\exp(-\pi\|x\|^2/r^2)\). Let \(n\) be the field degree, \(\ell\) a positive polynomially bounded target sample count, and \(N=n\ell\). Index real places and conjugate pairs by \(j\), with associated real block dimension \(h_j=1\) or 2, so \(\sum_jh_j=n\); write \(m\) for the number of places. Their Definition 6.1 specifies one squared-width parameter per place
\[
 r_j^2=\alpha^2(f(n)^2+W_j)/2,\qquad
 W_j\sim \chi_{h_j}^2/(2\pi h_j)
\]
independently across places, shared over the whole batch. In particular
\(\mu=\mathbb EW_j=1/(2\pi)\) and \(h_j\operatorname{Var}W_j=1/(2\pi^2)\).
The \(1/h_j\) factor uses the real and imaginary components of \(D_1/\sqrt2\) at a complex place, not two independent copies of \(D_1\). Square widths, not standard deviations, add when convolving Gaussians.

Fix a constant \(\kappa>0\), use \(f(n)=\log n\) for all sufficiently large \(n\), and set
\[
 B=\kappa \alpha^2 \sqrt{N/\log N},\qquad
 \xi^2=B+\alpha^2(f(n)^2+\mu)/2.                              \tag{1}
\]
Take the single common proposal \(Q=D_{\sqrt B}^{\otimes\ell}\) on the **auxiliary** noise draws, independent of the realized widths. For a fixed vector \(r\) with every \(r_j<\xi\), the ideal proposal \(P_r\) is the Gaussian batch with compensation widths \((\xi^2-r_j^2)^{1/2}\). Relative to the common Gaussian it has place variance ratios \(1+w_j\), where
\[
                 w_j=-\frac{W_j-\mu}{2\kappa\sqrt{N/\log N}}.
\]
Let a prior realization be good when \(\max_j W_j\le(\log n)^2\) and
\[
       \left|\sum_jh_j(W_j-\mu)^2-\frac{m}{2\pi^2}\right|\le n^{7/8}.
                                                               \tag{2}
\]
These conditions hold except with negligible probability in \(n\). The first follows by the exponential chi-square tails and a union bound. For the second, clip each \(W_j\) at \((\log n)^2\) (they remain independent); the expectation changes by \(o(1)\) after summation, by the same tails with polynomial weights. The summands have bounded variances and bound \(O((\log n)^4)\), so Bernstein at deviation \(n^{7/8}-o(1)\) gives negligible probability. This argument is uniform over the field's signature.

For all good \(r\), \(\max_j |w_j|=o(1)\) (use \(N\ge n\)), so the compensation variance is positive. If \(\mathcal L_r=dP_r/dQ\), a scalar Gaussian integration gives
\[
       \log{\mathbb E}_Q\mathcal L_r^2
             =-\frac{\ell}{2}\sum_jh_j\log(1-w_j^2)
             =O_\kappa(\log N).                                    \tag{3}
\]
Indeed the scalar squared likelihood has integral \((1-w^2)^{-1/2}\) for \(|w|<1\). Therefore, on every good realization and for every Borel event \(A\),
\[
                   Q(A)\ge e^{-O_\kappa(\log N)}P_r(A)^2.             \tag{4}
\]
This is Cauchy–Schwarz; after wrapping it still holds by applying (4) to the preimage. We never compare the likelihood of the **uncapped mixture** with a Gaussian, where a chi-square integral could be infinite. We also do not replace a signed distinguishing advantage by positive TV closeness. The comparison is conditional on the prior draw.

For precision, in the unwrapped comparison the worst-event exponent of this particular proposal is known exactly on good priors. If \(m/n\to\nu\in[1/2,1]\), put \(\lambda=\nu/(8\pi^2\kappa^2)\). For every fixed \(a>0\), uniformly in good priors,
\[
 \inf_{A:\ P_r(A)\ge N^{-a}} Q(A)
            =N^{-a-\lambda/4-\sqrt{a\lambda}+o(1)}.                 \tag{5}
\]
Indeed \(\ell\sum_j h_jw_j^2/\log N\to\lambda\) by (2). Under \(P_r\) the log likelihood has mean \((\lambda/4+o(1))\log N\), and its centered log moment at fixed real \(t\) is
\[
 \frac{\ell}{2}\sum_j h_j[-tw_j-\log(1-tw_j)]
                          =(\lambda t^2/4+o(1))\log N.
\]
The Chernoff and exponential-tilting argument of the [general unwrapped comparison, §2](https://github.com/mxym/math/blob/9b0d55bca895f101926c9da11f787baad95652a5/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-common-compensation-exponent.md) gives the upper-tail exponent, uniformly because the maximum \(|w_j|\) tends to zero. The lower bound on every \(Q(A)\) cuts off an upper tail of \(P_r\)-mass \(o(N^{-a})\). The matching upper bound picks a tail with \(P_r\)-mass \(N^{-a'+o(1)}\), \(a'<a\), and integrates its inverse likelihood before sending \(a'\uparrow a\). This sharpening is not needed for (4) or the consequence below.

## 2. Consequence for the spherical hardness corollary

Read the official PDF's Definition 2.15, Definition 6.1, Theorem 6.2 and Lemma 7.2 in their stated order. The average-case decision source chooses **one** uniform label and **one** width profile, both shared across rows. Theorem 6.2 applies to the prescribed prior for every \(f(n)=\omega(\sqrt{\log n})\), so \(f(n)=\log n\) is admissible. Its modulus and worst-case approximation factors have no separate multiplicative \(f\) in the statement. Corollary 7.3 as written first upper-bounds every \(r_j\) by a common width and invokes the worst-box Lemma 7.2. We instead use (4) on a negligible-loss set of profiles; this does not improve Lemma 7.2 for arbitrary worst-box errors.

Here are the quantifiers needed to substitute the comparison. For any good profile \(r\), averaging the fixed-translation experiment of Lemma 7.2 over \(P_r\) gives **exactly** its stipulated spherical target (Gaussian convolution, followed by wrapping). In particular the target oracle's signed average advantage over its uniform input is the same for every such \(r\), where the average is over a uniform label and the ideal translations. Orient the oracle bit or take absolute gap as in the original proof. If the advantage is at least \(\varepsilon=n^{-O(1)}\), boundedness of this conditional gap in \([-1,1]\) gives an \(\Omega(\varepsilon)\) fraction of labels whose good translation event (gap at least \(\varepsilon/2\)) has \(P_r\)-mass \(\Omega(\varepsilon)\). More explicitly, the joint probability of gap at least \(\varepsilon/2\) is at least \(\varepsilon/(2-\varepsilon)\); averaging over labels then gives the asserted two inverse-polynomial lower bounds. By (4) that event still has inverse-polynomial proposal mass, uniformly in every good profile and every such label. The repetition and accuracy argument already in Lemma 7.2 applies with the common proposal \(D_{\sqrt B}\). In the uniform-input case, fixing any translations preserves the input's uniform law, exactly the original null argument. The negligible profile failure probability does not erase the resulting average inverse-polynomial advantage.

Thus, for the same bounded-\(\ell\) **average-case spherical decision** oracle, put
\[
  F_N=
       \left[\kappa\sqrt{N/\log N}
                       +((\log n)^2+\mu)/2\right]^{1/2}
             \asymp (N/\log N)^{1/4},\qquad \alpha=\xi/F_N .
\]
Under the hypotheses of Theorem 6.2 with this \(\alpha\) (in particular \(0<\alpha<1\) and \(\alpha q\ge \omega(1)\)), its conclusion composes with the centered comparison above: the worst-case ideal DGS bound is
\[
     \max\left\{\eta(I)(\sqrt2/\xi) F_N\cdot\omega(1),
                         \sqrt{2n}/\lambda_1(I^\vee)\right\}.
\]
The sufficient modulus-width condition is \(\xi q\ge F_N\cdot\omega(1)\), in the same asymptotic sense as Theorem 6.2. The extra multiplicative \(\omega(\sqrt{\log n})\) in the published spherical corollary is replaced by \(\omega(1)\) in the argument, not eliminated from any different worst-case reduction. The underlying DGS reduction is still **quantum**, with the same ideal-lattice and oracle conventions as the source theorem. No assumption on splitting of \(q\) or Galois symmetry is added.

The earlier [marginalized-prior Gaussian approximation](https://github.com/mxym/math/blob/e4e4d632cb994029e9b9c755232d2e779cfc2363/research/euclidean-tensor-geometry/theoretical-cryptography/prs-width-prior-gaussian-approximation.md) compares a whole noise mixture without compensating. It takes a different order of conditioning and has a different threshold. The [optimal worst-box compensation](https://github.com/mxym/math/blob/9b0d55bca895f101926c9da11f787baad95652a5/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-common-compensation-exponent.md) does not permit excluding rare profiles. The gain here is specifically from the shared, known shifted-chi-square prior, not from obtaining a fourth-root-free spherical comparison or establishing any unconditional hardness.
