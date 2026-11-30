# Spectral-energy padding in the given Rank–Modulus Gaussian experiment

**Scope.** We analyze the fully specified Gaussian forward experiment in the rank–modulus step of Albrecht–Deo. We do not construct a solver. The lattice, widths, and entire coefficient-and-label generation law are given. The result improves the width certificate, not the running time or oracle model of the source reduction.

## 1. A width certificate based on embeddable energy

Let R be the ring of integers of a number field with Euclidean canonical space V of dimension n, and use the response torus V/R^vee. For positive r_i and a label vector s=(s_i) in (R^vee)^k, define the linear operator

    A_s : V^k -> V,      A_s h = sum_i r_i s_i h_i,
    L(s) = ||A_s A_s*||_op = max_{places j} sum_i r_i² |sigma_j(s_i)|².     (1)

Here a complex conjugate pair supplies one place and two real orthonormal coordinates. Multiplication there is a scaled real rotation, so (1) does not require omitting off-diagonal blocks of A_s*A_s.

Fix an independent padding width beta>0. Suppose the given forward experiment has the following properties:

* Its fresh rank-one target coefficient is uniform before the noise is recorded in the comparison law; its null comparison is independent full Haar on V/R^vee.
* In the pre-convolution reference, conditional on the target coefficient, h is a unit-width discrete Gaussian on a translate of H=direct sum_i (1/(q_i r_i))R. There is an independent spherical Gaussian E of width alpha.
* For given epsilon_i>0, sum_i epsilon_i=e≤1/16, the deterministic widths are q_i r_i/sqrt(2)≥eta_{epsilon_i}(R).

These are exactly the conditional reference and width assumptions of the [given mixed-radix forward chart](https://github.com/mxym/math/blob/cb411630e9950358c74c6cff703b8870d402658f/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-mixed-radix-forward-chart.md), before its convolution step. For the one-output-block equal-radix model, they come from the corresponding shifted Gaussian and coefficient reference in [Albrecht–Deo, Theorem 1 and Corollary 1](https://eprint.iacr.org/2017/612.pdf).

The earlier coordinatewise condition beta²≥sum_i r_i² B_i², with announced pointwise |sigma_j(s_i)|≤B_i, can be replaced by **L(s)≤beta²**. This follows without changing the draw of h or the padding distribution. Conditional on the label, complete the square in the density of A_s h+G_beta, where G_beta is independent. The conditional quadratic form in h is I+A_s*A_s/beta²≤2I. Poisson summation for H bounds all completed translated masses relative to their integrals by [exp(-2e),exp(e)]: use the dual envelope exp(-pi||w||²/2), whose nonconstant sum is at most prod_i(1+epsilon_i)-1. Apply the same bound to the unit-width normalizer. Thus the conditional density is within 4e TV of its continuous Gaussian reference, of width-square beta²I+A_s A_s*. Adding E, translating by the prescribed phase, and wrapping cannot increase TV. This proves the claim for every fixed s in the good event, with reference width-square at most (alpha²+2 beta²)I.

For the complete mixed-radix forward chart, the additional TV charge before this comparison is 8e+sum_i tau_i per row, where tau_i are the shifted-sampler errors. If the shared label violates the certificate with probability at most gamma, the whole m-row experiment has TV at most

    gamma + m(12e+sum_i tau_i)                                      (2)

to the corresponding bounded-width reference. To define a valid reference on the bad event, keep the label and coefficient prior and use any permitted fixed product-noise law there, for example the spherical law of width sqrt(alpha²+beta²). Condition on the single label draw; the good-label bound is uniform over every coefficient and noise row and combines by conditional coupling. Thus gamma is not paid m times. On the null side there is no bad-label cost: independent addition preserves full response Haar and only the pre-convolution coefficient error is charged. Taking exponentially small e, tau_i, gamma gives negligible loss for a polynomial row count, whenever the stipulated smoothing widths meet that precision.

Neither the actual independent padding nor the reference coefficient depends on testing L(s) on a response. The condition is a forward-law certificate, not an extra observation. The **reference ellipse can depend on the shared label** even though all its widths obey a single public upper bound. This does not replace a fixed-unknown-law oracle, a strictly spherical target, or an oracle with a preassigned independent ellipse prior.

## 2. Evaluating the public certificate for a centered discrete Gaussian prior

Write X for the full canonically embedded vector of declared labels in V^k. Suppose its specified law is a centered discrete Gaussian on a given full lattice J, with positive-definite width-square Theta. Equivalently the weight is proportional to exp(-pi x*Theta^{-1}x). Neither independence across ring components nor a lower bound on Theta is needed here. The bound also applies to any supplied prior satisfying the MGF envelope in (3).

For every real u, completing the square and comparing the translated mass to the centered mass by Poisson summation gives

    E exp(u*X) <= exp(u*Theta u/(4 pi)).                           (3)

Indeed all centered Poisson coefficients are nonnegative. A translated sum is real and is at most the centered sum by the triangle inequality, after the linear transformation by Theta^{-1/2}. This argument concerns a lattice Gaussian centered at zero, not a shift with an unaccounted mean.

For each archimedean place j let p_j be 1 at a real place and 2 at a complex place. Define F_j X by selecting that place in each of the k copies and multiplying block i by r_i/sqrt(p_j). This is a prescribed real-linear map into R^{k p_j}. Then ||F_j X||² is exactly the energy at place j in (1). Put C_j=F_j Theta F_j*/(2 pi). For any t>0 with 2t||C_j||<1, the elementary auxiliary Gaussian identity and (3) give

    E exp(t||F_j X||²) <= det(I-2t C_j)^{-1/2}.                    (4)

The identity is valid for singular C_j by continuity or by multiplying over its positive eigenvalues. Let U=log(v/gamma) where v is the number of archimedean places. A sufficient public choice is

    beta² >= max_j [tr C_j + 2 sqrt(U tr(C_j²)) + 2 U ||C_j||_op]. (5)

For completeness, subtract the nominal trace in (4), apply -log(1-x)-x≤x²/[2(1-x)] to the eigenvalues, and bound the centered log MGF by t² V/(1-2t M), with V=tr(C_j²) and M=||C_j||. Choosing t=sqrt(U)/(sqrt(V)+2M sqrt(U)) in Chernoff's inequality gives failure probability at most exp(-U). The all-zero case is deterministic. A union bound across places now gives Pr[L(X)>beta²]≤gamma. In particular, no independence between places is asserted. This is the standard [Hsu–Kakade–Zhang quadratic-form inequality](https://www.cs.columbia.edu/~djhsu/papers/quadratic-ecp.pdf) applied to the exact centered lattice-Gaussian envelope.

For independent spherical center-zero labels of widths t_i, C_j has each c_i/p_j as eigenvalue p_j times, where c_i=r_i²t_i²/(2 pi). The formula for a place of dimension p is

    sum_i c_i + 2 sqrt((U/p) sum_i c_i²) + (2U/p) max_i c_i.       (6)

Thus for a totally imaginary field and equal r_i t_i, the coefficient is exactly k+sqrt(2kU)+U times r_i²t_i²/(2 pi); for arbitrary signatures the universally sufficient coefficient is k+2sqrt(kU)+2U. Correlated or anisotropic joint inputs require (5), not the independent simplification (6). All entries in the certificate are from the prior: an upward bound on ||C_j||, even one computed from rational approximation with a declared margin, can be used. In the equal-width case (6) only needs scalar computations and integer upper rounding of logarithms and square roots; it involves no new lattice basis step or observation of the label.

## 3. What changes relative to the source, and what does not

Albrecht–Deo's Lemma 7 and Corollary 2 use a maximum bound separately for each label and embedding, then multiply the square of that bound by the number of labels. At a **matched** failure probability gamma, a direct per-label Gaussian envelope and union bound yields an energy budget of order k r²t² log(vk/gamma) in the equal-width case. Their displayed n^c tail cutoff is one convenient choice, not a lower bound. The whole-spectrum certificate above is instead order r²t² [k+log(v/gamma)], keeping the same conditional Gaussian argument and certified smoothing precision. In particular, for their stipulated normal-form prior t=q alpha, beta²/alpha² is of order (qr)²[k+log(v/gamma)]. In a power-of-two coefficient lattice and with their certified r, qr is of order sqrt(n) times its existing smoothing logarithm. Choosing gamma=n^{-log n} preserves a negligible bad-label probability and leaves the entire factor k outside that tail logarithm. Nothing improves the smoothing logarithm, reduces the output modulus q^k in the equal-radix single block, or makes the noise strictly spherical.

The source paper already computes the placewise sums of squared embeddings in the resulting covariance (Theorem 1 and Corollary 3). The increment here is to certify their **aggregate** directly under a centered law, rather than certifying each entry separately and using its maximum. [Wang–Wang, §3.4 and Theorem 1](https://eprint.iacr.org/2019/930.pdf) use a different sequence and per-label bounds for their normal-form problem; they are not claimed to be implied or replaced by this note. The earlier mixed-radix chart and the quadratic-form/Gaussian tools are not new here. We only claim the bounded-width forward statement with the stated declared prior and common-label batch accounting. A target decision oracle must still be justified for the chosen output law; §4 gives a finite-batch comparison with a fixed spherical reference and lists the additional conditions needed for a published decision interface. No classical worst-case or quantum step, decision oracle, search, or unknown recovery is supplied here.

The companion finite rational checker verifies the variance-proxy trace identities, simple place bounds and the Chernoff optimizer algebra. It is a check of constants and not evidence about schemes or actual parameters.

## 4. Finite-batch comparison with a fixed spherical law

The label-dependent reference in §1 admits a quantitative **approximate** spherical comparison. This is a statement about the entire batch, including its one shared label; the realized Gaussian remains ellipsoidal. Write (v=alpha^2+eta^2>0) for the width squared of the independent spherical part and (M_s=A_sA_s^*succeq0). Conditional on a fixed good label (s), suppose the continuous reference rows are independent Gaussians with width-squared matrix (vI+M_s). In the same canonical real coordinates, let the comparison rows have width-squared matrix (vI). The ordinary covariance matrices have the common factor (1/(2pi)), which cancels in the KL ratio. If (lambda_j) are the (n) real eigenvalues of (M_s), then

\[
 D_{\rm KL}(P_s^{\otimes m}\Vert Q^{\otimes m})
 =\frac m2\sum_{j=1}^n\left(\frac{\lambda_j}{v}-\log(1+\lambda_j/v)\right)
 \le\frac{m\|M_s\|_F^2}{4v^2}.
 \tag{7}
\]

The inequality follows from (x-log(1+x)\le x^2/2) for (x\ge0). Pinsker and (|M_s|_F^2\le nL(s)^2) give

\[
 \operatorname{TV}(P_s^{\otimes m},Q^{\otimes m})
 \le\frac{\sqrt m\|M_s\|_F}{2\sqrt2\,v}
 \le\frac{\sqrt{mn}\,L(s)}{2\sqrt2\,v}.
 \tag{8}
\]

Consequently a **public** bound (L(s)\le L_*) on the good-label event and
(v\ge\sqrt{mn}L_*/(2\sqrt2\,\delta_{\rm sph})) make the good-label continuous batch at most (delta_{\rm sph}) from the fixed sphere. This is a sufficient certificate, not an exact equality of noise laws. In particular, the displayed ratio (eta/\sqrt{L_*}=(mn)^{1/4}/(2^{3/4}\sqrt{\delta_{\rm sph}})) applies when (alpha=0) and equality is used in the certificate; with (alpha>0), (eta^2=v-alpha^2). For ((n,m,\delta_{\rm sph})=(64,1000,.01)) and ((1024,16384,.001)), the ratios are approximately (94.57) and (1203.39), respectively. The exact KL-based Pinsker value is slightly below the certificate in each case.

For a random shared label (S), compare the *joint* laws ((S,P_S^{\otimes m})) and ((S,Q^{\otimes m})). The chain rule and joint convexity give the useful prior-sensitive variant

\[
 \operatorname{TV}\bigl((S,P_S^{\otimes m}),(S,Q^{\otimes m})\bigr)
 \le \sqrt{\frac{m\,\mathbb E\|M_S\|_F^2}{8v^2}}.
 \tag{9}
\]

If only (\Pr[L(S)>L_*]\le\gamma) is known, condition on the good event and charge (gamma) once, before the (m)-row conditional comparison. With the chart/sampler charges of §1, the total certificate is (\gamma+m(12e+\sum_i\tau_i)+\delta_{\rm sph}); it does not charge (\gamma) once per row. Wrapping and applying the fixed affine response map contract TV, so (8) or (9) survives those operations.

There is also a rigorous public centering variant. Let (\bar M) be a fixed public positive semidefinite matrix, (C=vI+\bar M\succ0), and (X_S=C^{-1/2}(M_S-\bar M)C^{-1/2}). If (X_S\succeq-\rho I) for a fixed (0\le\rho<1), then the same Gaussian KL calculation and (x-\log(1+x)\le x^2/[2(1-\rho)]) for (x\ge-\rho) yield

\[
 \operatorname{TV}\bigl((S,P_S^{\otimes m}),
 (S,\mathcal N(0,C/(2\pi))^{\otimes m})\bigr)
 \le\sqrt{\frac{m\,\mathbb E\|X_S\|_F^2}{8(1-\rho)}}.
 \tag{10}
\]

For scalar (\bar M=\bar\lambda I), (\bar\lambda\ge0), one may take (\rho=\bar\lambda/(v+\bar\lambda)); (10) becomes (\sqrt{m\,\mathbb E\|M_S-\bar\lambda I\|_F^2/[8v(v+\bar\lambda)]}). Taking (\bar\lambda=\mathbb E\operatorname{tr}M_S/n) minimizes the numerator among scalar centers. A numerical improvement from centering requires a specified prior and its second moment; it does not follow from (L_*) alone.

### 4.1. The remaining decision-law interface

For an inverse-polynomial (delta_{\rm sph}), (8) needs only a polynomial factor in the padding width when (m,n) and (L_*) have polynomial size. A negligible comparison error (N^{-\omega(1)}) gives a superpolynomial factor through this certificate. A reduction against a particular inverse-polynomial distinguisher can instead choose a polynomially small comparison error below that distinguisher's advantage, if all other parameters still fit.

The [Langlois–Stehlé module decision law](https://perso.ens-lyon.fr/damien.stehle/downloads/MSIS.pdf), §2.3 and Theorem 4.7, is not a fixed spherical law: at each complex place its squared width is (a^2+a^2\sqrt n\,G_j), with (G_j\sim\Gamma(2,1)) drawn independently by place **once for the batch**. If the coefficient, secret, response torus, rank and modulus already match that theorem, the spherical comparison can be followed by a forward prior conversion whenever

\[
 0<v\le a^2<1:
 \qquad G_j\sim\Gamma(2,1),\qquad
 \text{add width squared }(a^2-v)+a^2\sqrt n\,G_j
 \text{ at place }j. \tag{11}
\]

Draw the (G_j) once and use conditionally independent added Gaussian rows. This maps the fixed sphere **exactly** to the LS shared-width law and maps the original ellipsoidal batch to within the same (delta_{\rm sph}) by data processing. The LS split-prime, polynomial-(q), width-times-modulus and rank promises still apply. In the Albrecht–Deo rank–modulus chart considered here, the output modulus is generally (q^k); (11) does not turn that chart into the unchanged-modulus relative-trace interface of the [trace-image comparison](ring-lwe-trace-image-module-hardness-interface.md). Thus (7)–(11) close the covariance comparison but do not by themselves supply the target decision oracle claimed there.
