# Noise-law universality for log-depth negacyclic Gaussian-ended products

In the [Gaussian log-depth comparison](https://github.com/mxym/math/blob/29eb6cc383be7a853b8a783433e55973fb5bc245/research/euclidean-tensor-geometry/theoretical-cryptography/logdepth-negacyclic-gaussian.md), both the first-order Gaussian-window density and the stable-window law use independent Fourier powers. Those powers generally are not independent for non-Gaussian coefficients. We show that the conclusions nevertheless survive a broad replacement of the first layers, including polynomially sparse standardized laws. The last layer remains continuous Gaussian. This is a specified forward probability model, not a statement about a completely discrete output or a cryptographic scheme.

## 1. Statement

Use even degree \(d=2N\), a fixed number \(k\) of distinct prescribed output coefficients, and \(L\to\infty\), \(L=O(\log d)\). Normalize the product of \(L+1\) polynomials in \(\mathbb R[x]/(x^d+1)\) by \(d^{L/2}\), as in the Gaussian comparison. The final polynomial has independent standard real Gaussian coefficients. The first \(L\) coefficient vectors have independent entries (jointly across all vectors), each centered with variance one, not necessarily identically distributed. Suppose that there are \(c_0,C_0,\gamma>0\) and \(0<\nu_d\le1\) such that \(d\nu_d\ge d^\gamma\) and every such coefficient \(T\) satisfies
\[
 \mathbb E[|T|^4e^{c_0\sqrt{\nu_d}|T|}]\le C_0/\nu_d.              \tag{1}
\]
For example bounded or uniformly subgaussian entries permit \(\nu_d=1\). Centered independent standardized \(\delta\)-sparse signs (zero with probability \(1-\delta\), \(\pm\delta^{-1/2}\) each with probability \(\delta/2\)) permit \(\nu_d=\delta\).

Let \(X_d\) be the selected output, \(X_d^{G}\) the wholly Gaussian forward output with the same depth and pattern, and keep the notation \(x_d,\tau_d,\epsilon_d,\xi_d,\alpha,b_d\) from the Gaussian comparison. Then:

1. In the finite Gaussian transition window \(x_d\to x\in\mathbb R\),
   \[
                       d_{\rm TV}(X_d,X_d^{G})=o(\epsilon_d).    \tag{2}
   \]
   Thus the same first-order signed-density limit holds in the variation norm of measures (finite-\(d\) singular mass is allowed), with the same optimal centered-covariance retuning constant. If \(x_d\to+\infty\) the selected output still converges to \(N(0,I)\) in TV. If \(x_d\to-\infty\) it still tends to zero in probability; no universality in TV to a shrinking reference is asserted in that last case.
2. If \(\log N/L\to c\in(0,1-\gamma_{\rm E})\), with \(\gamma_{\rm E}\) Euler's constant, then
   \[
                          d_{\rm TV}(X_d,X_d^{G})\to0.          \tag{3}
   \]
   In particular the Gaussian reference normalization \(b_d\), with no non-Gaussian adjustment, gives the same stable multivariate TV limit on each subsequence with a converging mark law.

Here the quantitative \(\gamma\) in (1) is unrelated to Euler's constant. No coefficient symmetry, coefficient lattice restriction, or uniform lower bound on an individual coefficient's atom is required.

## 2. A relative comparison for a fixed set of frequency weights

Let \(Z_{\ell j}=d^{-1/2}\sum_i T_{\ell i}e^{i i\theta_j}\) be the normalized Fourier coefficient of layer \(\ell\) in place \(j\). Set \(U_{\ell j}=|Z_{\ell j}|^2\) and \(W_j=\prod_{\ell=1}^L U_{\ell j}\). Each \(U_{\ell j}\) has mean one by independence, and the layers are independent, so \(\mathbb E W_j=1\). Conditional on these layers, the selected output is Gaussian with the exact covariance \(\sum_j(W_j/N)P_j\) of the Gaussian comparison, including if a Fourier coefficient vanishes.

Independently at all places and layers take standard circular complex Gaussians \(G'_{\ell j}\) and put
\[
   Z'_{\ell j}=(Z_{\ell j}+hG'_{\ell j})/\sqrt{1+h^2},
   \quad h=d^{-\gamma/4},\qquad U'_{\ell j}=|Z'_{\ell j}|^2,\quad
   W'_j=\prod_\ell U'_{\ell j}.
\]
Call the resulting selected Gaussian mixture \(X'_d\); this is just a comparison law. In particular \(\mathbb E U'_{\ell j}=1\). For any fixed number \(r\) of distinct places, every bounded nonnegative measurable test \(f\) of the \(r\) corresponding \(W'_j\)'s satisfies
\[
   |\mathbb E f-\mathbb E_G f|
       \le \rho_d\,\mathbb E_G f + C_{r,B} d^{-B}\|f\|_\infty
                          \quad(B>0),                        \tag{4}
\]
where \(\rho_d=O_{r,B}(d^{-\gamma/3})\). In \(\mathbb E_G\) the \(r\) weights are independent products of \(L\) mean-one exponentials. For a signed bounded test the right side uses \(\mathbb E_G|f|\).

Here is the local input for (4). For one layer and \(r\) sites, use real coordinates \((\sqrt2\operatorname{Re},\sqrt2\operatorname{Im})\), so the vector is \(\sum_i a_iT_{\ell i}\), with \(\|a_i\|^2=2r/d\) and \(\sum_i a_i a_i^{\mathsf T}=I\) by the odd-root Fourier orthogonality. This is the fixed-block calculation in [the dyadic relative spectral comparison, §1](dyadic-growing-spectral-extremes.md), which only uses these orthogonality identities and (1). For clarity with the present Gaussian smoothing, let \(V=d\nu_d\). The one-variable analytic log moment expansion is \(z^2/2+O(|z|^3/\sqrt{\nu_d})\) for \(|z|\le c\sqrt{\nu_d}\); this uses the weighted third moment \(O(1/\sqrt{\nu_d})\) from (1), Cauchy–Schwarz, and \(e^u-1\le ue^u\). Summing gives \(z\cdot z/2+O(\|z\|^3/\sqrt V)\) for \(\|z\|\le c_r\sqrt V\). The small Gaussian smoothing and variance normalization preserve this form with the same reference quadratic. Under a real tilt of size \(O(\sqrt{\log d})\), each scalar tilted variance is bounded below and its fourth moment is \(O(1/\nu_d)\), by (1) and the local bound. The modulus of its tilted characteristic function for input \(w\) of size at most \(c\sqrt{\nu_d}\) is bounded by \(e^{-c'|w|^2}\): square the modulus, use the difference of two independent tilted copies and the fourth-order cosine bound. Multiplying gives \(e^{-c''\|u\|^2}\) for the fixed-block Fourier variable \(\|u\|\le c_r\sqrt V\).

To obtain a density bound at \(\|z\|\le C\sqrt{\log d}\), use real tilt \(z\) and Fourier invert. In \(\|u\|\le C'\sqrt{\log d}\), the normalized tilted exponent after subtracting \(i u\cdot z\) is \(-\|u\|^2/2+O((\log d)^{3/2}/\sqrt V)\) by the analytic expansion. The intervening annulus up to \(c_r\sqrt V\) costs \(O(d^{-B'})\) for arbitrarily large prescribed \(B'\) by increasing \(C'\). Beyond that, the Gaussian smoothing factor itself is \(e^{-h^2\|u\|^2/(2(1+h^2))}\), even after tilt, so its integral is superpolynomially small since \(h\sqrt V\ge d^{\gamma/4}\). Undoing the tilt at \(z\) gives the relative density error \(O_r((\log d)^{3/2}/\sqrt V+d^{-B'})\) throughout the stated spatial ball. Finally both laws leave this ball with probability \(O(d^{-B'})\) by Chernoff at tilts of order \(\sqrt{\log d}\) when \(C\) is large enough, using the same real expansion. These estimates are uniform in the site tuple and layer. Multiplying the density ratios over the \(L=O(\log d)\) independent layers, taking a union bound on their bad balls, and then mapping to the weights proves (4).

## 3. Applying the comparison in the Gaussian window

In this section put \(Y_j=W'_j/N\), \(Y^G=W^G/N\). For fixed \(x_d\to x\) finite and cutoff \(\eta\in(0,1)\), write
\[
 B'=\sum_j P_jY_j{\bf1}_{Y_j\le\eta},\qquad
 M=\tau_d(\eta)I,\quad \tau_d(\eta)=\mathbb P_1(S_L\le\log(\eta N)).
\]
The Gaussian reference has \(N\mathbb P_G(Y^G>\eta)=O(\epsilon_d/\eta)\),
\(N\mathbb E_G[(Y^G)^2{\bf1}_{Y^G\le\eta}]=O(\epsilon_d\eta)\), and mean \(M\) for its truncated covariance. All are in §3 of the Gaussian comparison. We transfer the needed estimates without assuming independence of \(Y_j\) across places.

First, (4) for one site bounds the mean difference \(\|\mathbb E B'-M\|=O(\rho_d)+O(N d^{-B}\eta)=o(\epsilon_d)\). Compare the expected squared Frobenius deviation \(\|B'-M\|_F^2\) by expanding into quadratic, linear and constant terms, using (4) on one or two sites for each term. The total of the absolute Gaussian expected terms is bounded: \(\|P_j\|_F\le k\), \(\sum_j\mathbb E_G[Y^G{\bf1}_{Y^G\le\eta}]\le1\), and the total diagonal second moment is \(O(\epsilon_d\eta)\). The sum of absolute addends \(O(d^{-B})\) is at most a fixed constant times \(N^2 d^{-B}\) for fixed \(\eta\). Hence
\[
             \mathbb E\|B'-M\|_F^2\le C_k\epsilon_d\eta+o(\epsilon_d).       \tag{5}
\]
The Taylor argument of the Gaussian comparison now yields
\(\|\mathbb EF(B')-F(M)\|_{\rm var}\le C\epsilon_d\eta+o_\eta(\epsilon_d)\)
for \(F(C)=N(0,C)\); the nonzero first derivative term is \(o(\epsilon_d)\) from the mean bound. The constant multiplying \(\epsilon_d\eta\) can be chosen independent of \(\eta\), in the limit where \(\eta\) is held fixed and then tends to zero.

Double large jumps are negligible: (4) for two sites gives
\[
 \sum_{j\ne l}\mathbb P(Y_j>\eta,Y_l>\eta)
 \le (1+\rho_d)N(N-1)\mathbb P_G(Y^G>\eta)^2+O(N^2d^{-B})
 =o_\eta(\epsilon_d).
\]
To replace the small covariance on the event \(E_j=\{Y_j>\eta\}\), expand
\(\mathbb E[{\bf1}_{E_j}\|B'_{-j}-M\|_F^2]\) where \(B'_{-j}\) omits index \(j\). There are now up to three distinct sites per term. In the Gaussian comparison \(E_j\) is independent of the leave-one-out matrix, its second moment around \(M\) is \(O(\epsilon_d\eta+N^{-2})\), and the absolute sum of expected terms is \(O(p_G)\), where \(p_G=\mathbb P_G(Y^G>\eta)\). Applying (4) therefore costs \(O(\rho_dp_G+N^2d^{-B})\). Since \(p_G\sim\epsilon_d/(N\eta)\) and \(\mathbb P(E_j)=(1+o(1))p_G\) uniformly, this proves concentration of \(B'_{-j}\) about \(M\) in conditional probability on \(E_j\). For the Gaussian probability kernels the mean TV difference conditional on \(E_j\) consequently tends to zero uniformly in \(j\). Adding the particular \(Y_jP_j\) to both kernels contracts their difference by convolution, with no conditional independence required.

Thus the same one-large-jump decomposition as in the Gaussian comparison applies to \(X'_d\), with error \(O_{\rm var}(\epsilon_d\eta)+o_{{\rm var},\eta}(\epsilon_d)\). By (4) for one site, the rare-jump signed correction may be replaced by the Gaussian-reference one, still within \(o_\eta(\epsilon_d)\) in variation: test against a function bounded by one, apply (4) to the bounded correction supported on \(E_j\), and sum over \(j\). Equivalently this bound is uniform over all such tests. Their truncated deterministic baselines are the same \(F(M)\). Comparing both decompositions and letting \(\eta\downarrow0\) gives \(d_{\rm TV}(X'_d,X_d^G)=o(\epsilon_d)\), even before taking a mark limit.

To remove the smoothing, the basic one-layer coupling has \(\mathbb E|U_{\ell j}-U'_{\ell j}|=O(h)\) uniformly, by Cauchy–Schwarz and the unit second moments of the complex variables. Telescoping the product using independence between layers and their mean-one powers gives
\[
                    \mathbb E\|C_d-C'_d\|_F\le C_k Lh=o(\epsilon_d),       \tag{6}
\]
where \(C_d,C'_d\) are the selected covariances before and after smoothing. Equation (5) and \(C'_d\succeq B'\) imply
\(\Pr[\lambda_{\min}(C'_d)<\tau/2]\le C\epsilon_d\eta+o_\eta(\epsilon_d)\),
where \(\tau=\Phi(x)>0\). Off this event, if the norm in (6) is at most \(\tau/4\), the Gaussian kernel is Lipschitz in variation with constant depending only on \(k,\tau\) along the covariance segment; the derivative formula after whitening gives this bound without an upper spectral bound. The probability of norm larger than \(\tau/4\) is \(o(\epsilon_d)\) by (6). Thus the mixture difference is \(O(\epsilon_d\eta)+o_\eta(\epsilon_d)\) and (2) follows by taking \(\eta\downarrow0\). This justifies using the signed-measure expansion even if some unsmoothed outputs have a singular component.

For the two infinite endpoints of \(x_d\), use the original weak-law truncation at \(Y=e^{-\omega_L}\) and \(Y=e^{\omega_L}\), with \(\omega_L=L^{1/4}\). Equation (4) for the one/two site mean and second moment gives the same weak-law covariance concentration for \(C'_d\); the middle expected trace tends to zero by Gaussian comparison, and the upper event has probability at most \(e^{-\omega_L}\) by mean one. The polynomial absolute errors remain negligible even when multiplied by \(e^{2\omega_L}=d^{o(1)}\) and \(N^2\). Equation (6) now tends to zero even without dividing by \(\epsilon_d\). The Gaussian kernel argument gives the two endpoint statements.

## 4. The stable regime and fractional-moment removal of smoothing

Take \(c\in(0,1-\gamma_{\rm E})\) and the quantile \(b_d\) of the all-Gaussian reference. Put \(V'_j=W'_j/e^{b_d}\), and denote \(t_d\) the reference tilt with \(\lambda'(t_d)=b_d/L\); then \(t_d\to\alpha\in(0,1)\). The reference one-site tail satisfies \(N\Pr(V^G>y)\to y^{-\alpha}\), with uniform upper \(Cy^{-t_d}\) for every \(y>0\), as in its §5. For fixed \(r\) distinct sites, (4) implies that joint rare events in any fixed positive weight intervals have the same product asymptotic, with absolute error \(o(N^{-r})\) by taking \(B>r\). Consequently the joint factorial moments of marked counts in disjoint bounded rectangles separated from zero converge to those of the reference Poisson point process. Here mark sets may be restricted to continuity sets of \(\xi\), and excluding duplicate sites from the products changes the factorial sums by \(O(1/N)\). The count laws are tight by first moments; higher moments pass by the bounds on the next moments, and mixed Poisson moments determine those count laws by their moment generating function near zero. Refining rectangles gives the point process convergence. This uses finite-dimensional comparisons at each fixed factorial order, not full joint independence.

Large weights can be discarded at probability \(O(M^{-t_*})\) by (4), the union bound and the reference tail, where \(t_*<\alpha\) is fixed positive. Bounded small weights have expected total at most \(C\eta^{1-t^*}+o(1)\) from (4) for \(f(v)=v{\bf1}_{v\le\eta}\), with any fixed \(\alpha<t^*<1\). Thus \(e^{-b_d}N C'_d\) converges in law to the same positive definite stable covariance as the Gaussian reference along any subsequence where the marks converge.

An ordinary first absolute moment like (6) need not suffice after this rescaling. Use instead \(p=t_d\) in a compact subinterval of \((0,1)\). For each one-layer factor,
\[
       \mathbb E|U_{\ell j}-U'_{\ell j}|^p\le C h^p,\qquad
       \mathbb E(U_{\ell j}')^p=\Gamma(1+p)(1+O(d^{-\zeta})),
       \qquad
       \mathbb E(U_{\ell j})^p=\Gamma(1+p)(1+O(d^{-\zeta}))               \tag{7}
\]
for some \(\zeta>0\) independent of the layer and site. The first estimate uses Jensen on the same coupling as (6). For the smoothed fractional moment, use the one-layer relative density bound inside the moderate ball. On its complement, Hölder bounds the contribution by \((\mathbb E U'_{\ell j})^p \Pr({\rm outside})^{1-p}\), which is arbitrarily polynomially small uniformly on the compact \(p\)-interval; the Gaussian has the same bound. For the unsmoothed moment, \(|a^p-b^p|\le|a-b|^p\) supplies the remaining difference. This proves (7).

Subadditivity of the \(p\)-power and a telescoping product, taking independent expectations across layers, give
\[
 \mathbb E\left\|e^{-b_d}N(C_d-C'_d)\right\|_F^p
 \le C_k Lh^p\,N e^{-p b_d+L\lambda(p)} (1+O(d^{-\zeta}))^L.
\]
The exact quantile equation and its tilted density evaluation give \(N e^{-p b_d+L\lambda(p)}=\Theta(\sqrt L)\): the remaining tail integral at \(p=t_d\) is \(\Theta(L^{-1/2})\), with constants uniform since \(p\) stays away from zero. The displayed bound tends to zero. Thus the two rescaled covariances have the same weak limit, and their positive definite-limit Gaussian mixtures converge in TV as in the Gaussian reference. Along any subsequence, further subsequences with a converging mark law exist by compactness; the resulting common limit proves (3) without an extra mark convergence hypothesis. It also proves the claimed stable law under the reference rescaling if the marks converge.

## Relation to earlier work and replay

[Davis–Mikosch, 1999](https://doi.org/10.1214/aop/1022677270) prove a Poisson extreme-value theorem for one periodogram of a non-Gaussian sequence. [Kabluchko](https://arxiv.org/abs/0904.4127) treats scalar sums of independent products. Here the inputs are products across a logarithmic number of layers, with dependent modes inside each layer, and the conclusion compares the *selected Gaussian-ended outputs* in TV and preserves a first-order signed measure. The local Fourier comparison itself comes from the [fixed-block spectral lemma](dyadic-growing-spectral-extremes.md); the dependent conditional estimate (5) and fractional-moment transfer through the normalization are the additional ingredients. This note does not remove the final Gaussian or imply any statement about a supplied discrete scheme.

Run `python3 verify_logdepth_negacyclic_universality.py` for finite checks of the odd-root frame, exact product coupling and the rare-event comparison bookkeeping. These checks supplement, not replace, the asymptotic proof.
