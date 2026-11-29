# A Schwarz-strip bound for the additive four-thirds Gaussian conversion gap

For a fixed full-rank Euclidean lattice \(\Lambda\), the exact Gaussian conversion [threshold](https://github.com/mxym/math/blob/204e5b3ee956d7b17ed20daa6e1400f00a7a29fd/research/euclidean-tensor-geometry/theoretical-cryptography/exact-lattice-gaussian-four-thirds.md) has leading squared-width ratio \(4/3\). The earlier [endpoint obstruction](https://github.com/mxym/math/blob/c62a7d86d0dc84f7988d09c0049960cbc2412625/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-four-thirds-endpoint.md) also gives a strictly positive asymptotic additive gap. Here a two-band alias relation makes the limiting positive-density mode the boundary value of a bounded analytic function. Schwarz's lemma gives a strictly larger explicit constant.

Let \(\Gamma=\Lambda^*\), \(\lambda=\lambda_1(\Gamma)>0\), and use \(g_t(x)=t^{-d}\exp(-\pi\|x\|^2/t^2)\). With one observation of \(\theta+g_t\), an arbitrary Markov kernel is required to output exactly \(\theta+D_{\Lambda,s}\) simultaneously for every \(\theta\in\Lambda\). Here the discrete law has weights proportional to \(\exp(-\pi\|u\|^2/s^2)\). 

**Theorem.** Along every sequence of such feasible pairs with \(t\to\infty\),
$$
\liminf\left(s^2-\tfrac43t^2\right)
      \ \ge\ \frac{\log(2+\sqrt3)}{3\pi\lambda^2}.
\tag{1}
$$
In particular this strengthens the known positive offset on all fixed lattices, not just rectangular ones. The bound is sharp for the bounded-strip problem isolated in the proof, which is only a necessary condition for the original experiment; we do not assert the additive optimum of exact conversion.

## 1. Exact normalization and a translation-bounded scaled density

Use the original [four-thirds obstruction](https://github.com/mxym/math/blob/afa9ddfce01e684dd286c7e93897438157730261/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-four-thirds-obstruction.md), §1, to symmetrize the experiment and localize the offset. More explicitly, averaging a kernel over lattice translations and taking common weak-* limits of its atom functions gives an equivariant kernel; monotone convergence against the strictly positive Gaussian restores total mass one. Averaging also over simultaneous negation of input and output gives an even equivariant density \(p\ge0\). With \(V=\det\Lambda\) and \(Z_s=\sum_{u\in\Lambda}e^{-\pi\|u\|^2/s^2}\), it satisfies
$$
 \sum_{u\in\Lambda}p(u-x)=1/V,\qquad
 (g_t*p)(u)=C_sg_s(u),\qquad
 C_s=s^d/(VZ_s),\qquad
 \widehat p(w)=0\quad(0\ne w\in\Gamma).
$$
The normalization is the standard one obtained by writing the output atom as \(V p(u-x)\); the nonzero Fourier coefficients follow from periodization. Use the Fourier convention \(e^{-2\pi i x\cdot\xi}\).

It suffices to restrict any sequence to one on which \(\eta=3s^2-4t^2\) stays bounded above. The prior \(s^2\ge(4/3)t^2-O_\Lambda(1)\) also bounds \(\eta\) below. Pass to a subsequence with \(\eta\to\eta_0\in\mathbb R\). Then, writing
$$
D=s^2-t^2,\qquad A=s^2/D=4-\eta/D,\qquad
\omega=(1-1/A)D,\qquad \rho=\frac{p}{C_sg_{\sqrt D}},
$$
we have \(D\to\infty\) and \(A\to4\). Completing squares gives the exact sampling law
$$
 (\rho*g_{\sqrt\omega})(u/A)=1\qquad(u\in\Lambda).
\tag{2}
$$
The density ratio \(\rho\) need not be bounded.

Choose a shortest \(v\in\Gamma\setminus0\), set \(e_1=v/\lambda\), and take orthonormal coordinates parallel and perpendicular to \(e_1\). Let \(B_D\) be scaling by \(D\) in the first coordinate and \(\sqrt D\) in the others and put \(J_D=\det B_D\). Define the positive scaled densities \(\rho_D(y)=\rho(B_Dy)\). In these coordinates,
$$
 (\rho*g_{\sqrt\omega})(x)=1+O_\Lambda(D^{-1})
                         \quad\text{uniformly for real }x .
\tag{3}
$$
For this, the logarithm of \(e^{\pi\|x\|^2/\omega}(\rho*g_{\sqrt\omega})(x)\) is convex, by the Laplace transform and Hölder. It is finite on the mesh by (2); every point is a convex combination of the vertices of a lattice-basis cell of bounded diameter, which proves finiteness and the upper bound in (3). Indeed the Jensen excess of \(\|x\|^2\) is bounded by the squared cell diameter. For the lower bound use a mesh point \(g\) within bounded distance of \(x\), compare \(g\) to the midpoint of \(x\) and \(2g-x\), and use the uniform upper bound for the latter. The convexity comparison costs only \(O(\|g-x\|^2/\omega)\).

The rescaled positive density \(\rho_D\) has uniformly bounded mass on every unit cube. To see it, (3) gives a bounded convolution with a normalized Gaussian of widths \(\sqrt\omega/D\) and \(\sqrt{\omega/D}\) in the respective directions. Integrate that convolution over a fixed enlargement of a cube; every point of the original cube puts a uniformly positive Gaussian mass into the enlargement, since both widths are bounded. This proves the cube bound, hence uniform tempered distribution bounds for \(\rho_D\) and all its modulations by characters.

Write \(g_1^{\perp}(w)=e^{-\pi\|w\|^2}\) on the \((d-1)\)-dimensional transverse space; in dimension one omit the transverse integral. Put
$$
 \bar\rho_D(y_1)=\int \rho_D(y_1,w)g_1^\perp(w)\,dw .
$$
Its convolution in \(y_1\) with the Gaussian of width \(\sqrt\omega/D\) equals \(1+O(D^{-1})\) uniformly: integrate the rescaled version of (3) in the transverse center against a Gaussian of squared width \(1-\omega/D\), which completes the transverse variance to one. Because \(\sqrt\omega/D\to0\) and \(\bar\rho_D\) has a uniform unit-interval mass bound, \(\bar\rho_D(y_1)\,dy_1\) converges vaguely to Lebesgue measure. One can test against smooth compactly supported functions, replace the test by its convolution at this vanishing width (uniform approximation on compacts and Gaussian tails), and use the stated mass bound on the complement.

## 2. The two dominant aliases yield a bounded analytic strip

Let \(a=A\lambda/2\) denote the seam location. Consider the full modulated density \(F_D^+(y)=\rho_D(y)e^{-2\pi i aD y_1}\) and its conjugate \(F_D^-\). By the cube bound a subsequence converges vaguely locally as complex measures; convergence extends to Schwartz tests by the summable tails. The projected modulations
$$
 f_D(y_1)=\bar\rho_D(y_1)e^{-2\pi i aD y_1}
$$
then also converge on Schwartz tests to a function \(f\in L^\infty(\mathbb R)\) with \(\|f\|_\infty\le1\). Indeed their absolute measures are dominated by \(\bar\rho_Ddy_1\), which converges to Lebesgue. Evenness of \(\rho\) and the transverse Gaussian gives
$$
f(-y_1)=\overline{f(y_1)} .
\tag{4}
$$

Poisson sampling holds here in distributions. The \(A\Gamma\)-periodization of \(e^{-\pi\omega\|\xi\|^2}\widehat\rho(\xi)\) equals a constant multiple of the reciprocal-lattice Dirac comb supported on \(A\Gamma\). To check this, its Fourier coefficients on the torus are, up to the common torus volume factor, the values \((\rho*g_{\sqrt\omega})(u/A)\); they are all one by (2). For each fixed \(D\), \(\rho\) is tempered by the scaled cube bound. Multiplying its Fourier transform by the Gaussian and summing translates converges on compact smooth tests by the derivative bounds of a Gaussian times a tempered distribution; integrating the torus coefficients against a character is equivalently pairing the unperiodized transform with that character. This justifies the distribution identity, not a pointwise Poisson formula for \(\rho\).

Near the positive seam test this identity at
$$
 \xi=ae_1+(z/D)e_1+\zeta/\sqrt D,\qquad \zeta\perp e_1 .
$$
The shifted point by \(-Av\) is the negative seam with the *same* \(z,\zeta\). No Dirac atom lies there. Divide by the common Gaussian factor \(e^{-\pi\omega(a^2+\|\zeta\|^2/D)}\) and use frequency test functions compactly supported in \(z,\zeta\). After the common Jacobian normalization, the two terms are the Fourier transforms of \(F_D^+,F_D^-\) multiplied respectively by
$$
 \exp(\mp\pi\omega A\lambda z/D-\pi\omega z^2/D^2).
$$
These multipliers tend in all compact derivatives to \(\exp(\mp3\pi\lambda z)\), because \(\omega A/D=A-1\to3\). The other aliases are negligible: at the unscaled midpoint their squared-distance excess is
$$
A^2(\|\gamma\|^2+\gamma\cdot v)>0
             \quad(\gamma\in\Gamma\setminus\{0,-v\}).
$$
Shortestness and Cauchy–Schwarz give strictness, and the excess grows quadratically for distant \(\gamma\). The compact scaled perturbations preserve a uniform positive gap at all the other nearby lattice points. Derivatives of the scaled Gaussian factors cost polynomials in \(D\) and \(1+\|\gamma\|\) only. The modulated densities centered at these other aliases have the *same* uniform cube bound, thus uniformly bounded action against fixed Schwartz seminorms after taking Fourier transforms. Summing the exponential-gap terms therefore goes to zero. This proves the limiting relation on compact frequency tests. Testing transversely against \(g_1^\perp(\zeta)\), which is its own Fourier transform, is justified by first cutting it off and then using Schwartz convergence in the transverse variable (the limiting normal multipliers are bounded on the chosen compact \(z\)-test). The projected relation is
$$
 e^{-3\pi\lambda z}\widehat f(z)
            +e^{3\pi\lambda z}\widehat{\overline f}(z)=0 .
\tag{5}
$$
It is initially a relation of distributions on compactly supported frequency tests; no global multiplication of a tempered distribution by an uncontrolled positive exponential is being asserted.

Let \(H=3\lambda\). Relation (5) says that the top boundary value \(-\overline f\) has Fourier transform \(e^{-2\pi H z}\widehat f(z)\) in this local distribution sense. Take the bounded harmonic Poisson interpolation on the strip \(0<\operatorname{Im}w<H\) with bottom \(f\) and top \(-\overline f\). Its norm is at most one by the positive strip Poisson kernels (the two masses sum to one). At height \(r\) those kernels multiply the two boundary Fourier transforms by
$$
 \frac{\sinh(2\pi(H-r)z)}{\sinh(2\pi H z)}
 \quad\hbox{and}\quad
 \frac{\sinh(2\pi r z)}{\sinh(2\pi H z)}
$$
respectively, with removable extensions at zero. By (5), the combined multiplier on \(\widehat f\) is \(e^{-2\pi r z}\) locally, by an elementary hyperbolic-sine identity. The Fourier Cauchy–Riemann equation follows on every compact frequency test, hence as distributions, so the bounded interpolant is holomorphic. Denote it by \(F(w)\). In interpreting point evaluations one may split the Fourier line with a smooth cutoff: on the positive tail use \(\widehat f\) with \(e^{-2\pi r z}\), and on the negative tail use \(-\widehat{\overline f}\) with \(e^{2\pi(H-r)z}\). Both are decaying Schwartz multipliers on their respective tails. Thus all the evaluations used below are well-defined without any growth assumption beyond bounded boundary values.

By uniqueness of the bounded harmonic interpolation, (4) implies \(F(-\overline w)=\overline{F(w)}\). The top–bottom boundary relation also gives \(F(\overline w+iH)=-\overline{F(w)}\). The first says that \(F\) is real on the imaginary axis; the second makes it purely imaginary on the strip midline. In particular
$$
                             F(3i\lambda/2)=0 .
\tag{6}
$$

## 3. The forced evaluation at height \(\lambda\)

Let \(f_{\rm G}(x)=g_{\sqrt D}(x)e^{2\pi i v\cdot x}\); its transform is \(e^{-\pi D\|\xi-v\|^2}\). Since \(\widehat p(-v)=0\),
$$
             \int(\rho-1) f_{\rm G}=-e^{-\pi D\lambda^2}.
\tag{7}
$$
We subtract an allowed linear combination of the Gaussian tests in (2), keeping the signs of the resulting two bands rather than taking their absolute values.

Use the base Voronoi cell \(\mathcal V_A\) of \(A\Gamma\) with cutoff \(\chi\) which equals 1 away from \(2/D\)-neighborhoods of its facets and 0 within \(1/D\) of them. It is a product of smooth cutoffs in the inward distances to the facets. On the base cell put \(P=\chi\,e^{\pi\omega\|\xi\|^2}\widehat f_{\rm G}\), and extend periodically. This is smooth, vanishing near the seams before extension. Define \(\widehat q=e^{-\pi\omega\|\xi\|^2}P\), \(E=f_{\rm G}-q\). The torus Fourier coefficients of \(P\) are absolutely summable, so \(q\) is a summable combination of the translates in (2), also integrable against \(|\rho-1|\) since their integrals there are at most 2. Therefore \(\int(\rho-1)q=0\). Moreover \(\widehat E(0)=0\) as \(\chi=1\) there. Equation (7) gives the exact identity
$$
                             \int \rho E=-e^{-\pi D\lambda^2}.
\tag{8}
$$

For clarity we give the two limiting frequency profiles and bounds on the discarded terms. The midpoint \(v/2\) has only \(0,v\) as closest points, since \(\|\gamma-v/2\|^2-\|v/2\|^2=\|\gamma\|^2-\gamma\cdot v>0\) for \(\gamma\ne0,v\). Thus fixed neighborhoods of the two midpoint seams \(\pm ae_1\) meet no other facets. Let \(c(z)\) be the cutoff viewed from the positive seam, equal to one for \(z\le-2\) and zero for \(z\ge-1\); here \(z=D(\xi_1-a)\). In scaled frequencies \((z,\zeta)\) at the respective seams, multiply \(\widehat E\) by \(e^{\pi D\lambda^2-\pi\eta\lambda^2}\). The positive-seam main term is
$$
 (1-c(z)) e^{-2\pi\lambda z}
         e^{-\pi(z-\eta\lambda/2)^2/D} e^{-\pi\|\zeta\|^2};
$$
it comes from the original Gaussian tail minus its base-cell \(\chi\) part. The negative-seam main term is
$$
 -c(z)e^{2\pi(A-2)\lambda z}
         e^{-\pi(z-\eta\lambda/2)^2/D} e^{-\pi\|\zeta\|^2};
$$
it is the \(-Av\) alias from the positive base-cell seam. For the second formula compare squared frequencies at \(\xi\) and \(\xi-Av\): their Gaussian damping ratio is \(e^{2\pi(A-1)\lambda z}\). Multiplying the two profiles by smooth fixed-radius patch localizers (one on smaller patches) does not change their scaled limits. Each profile converges in Schwartz seminorms in \((z,\zeta)\), by the exponential one-sided normal decay and the transverse Gaussian. Their one-dimensional limits, omitting the minus sign on the second, are
$$
       B_+(z)=(1-c(z))e^{-2\pi\lambda z},\qquad
       B_-(z)=c(z)e^{4\pi\lambda z}.
\tag{9}
$$

Here are uniform estimates to justify the remainder. The zero-tile residual supported near other facets, or off the positive patch, has squared distance from \(v\) at least \(\lambda^2+\delta\) for some \(\delta>0\) and all large \(D\), using the strict Voronoi facet gap at \(A=4\). Points outside the cell also satisfy the corresponding half-space distances; far away the Gaussian controls integration after splitting off half the gap. For an alias by \(A\gamma\), with base point \(u\), the exponent divided by \(\pi D\) is
$$
 \|u-v\|^2+(1-1/A)(\|u+A\gamma\|^2-\|u\|^2).
$$
Write \(r=\|\gamma\|\), \(c_\gamma=v\cdot\gamma/r\), and \(s=u\cdot\gamma/r\ge-Ar/2\). The normal quadratic is \((s-c_\gamma)^2+(A-1)(2rs+Ar^2)\), with nonnegative perpendicular square. At \(A=4\) its derivative at the lower endpoint is \(2r-2c_\gamma\ge0\), giving lower bound \((2r+c_\gamma)^2\ge\lambda^2\); equality requires \(\gamma=-v\) and is attained only at the positive base-seam midpoint. Bounded aliases other than this have uniform positive gap by finiteness and continuity as \(A\to4\). For large \(r\) the boundary derivative stays positive and the boundary value grows quadratically, giving a summable Gaussian margin. For \(\gamma=-v\) there is a uniform positive gap off the specified patch because the normal derivative towards that unique minimum is strictly negative and the transverse square is strictly positive away from zero. These conclusions also follow from the earlier [all-lattice alias estimate](https://github.com/mxym/math/blob/afa9ddfce01e684dd286c7e93897438157730261/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-four-thirds-obstruction.md), §2, with the bounded alias continuity at \(A=4\) allowing \(A<4\) here.

Every fixed derivative of the omitted normalized frequency terms costs only a polynomial in \(D,1+r\) because the cutoffs have fixed profiles and scale \(D\). Thus the mixed derivative \(L^1\) norms needed for two integrations by parts in each coordinate of the unnormalized remainder are \(O(e^{-\pi D\lambda^2-\delta' D}\operatorname{poly}(D))\) for some \(\delta'>0\). There are no seam jumps, since the cutoff vanishes before each seam. Under the anisotropic rescaling, Fourier inversion consequently gives
$$
 J_D e^{\pi D\lambda^2} E_{\rm rem}(B_Dy)
               =o(1)\prod_j(1+y_j^2)^{-1}
$$
as a pointwise envelope in absolute value. This uses just the mixed derivatives of orders zero or two in each coordinate; the rescaling costs powers of \(D\), absorbed by the gap. The remainder is negligible against \(\rho_D\) by the cube bound. The same uniform summable envelope holds for the two retained patches by their Schwartz convergence. These estimates justify (8)'s integrability and the following scaled limit.

Writing \(\check B\) for inverse Fourier transform, the inverse transforms of the main profiles in (9) have transverse factor \(g_1^\perp\) and modulations \(e^{\pm2\pi i aD y_1}\). The determinant \(J_D\) cancels under \(x=B_Dy\) in (8). Along the chosen subsequence, dividing (8) by \(e^{-\pi D\lambda^2}\) and taking the limit gives
$$
 -1=e^{\pi\eta_0\lambda^2}
       \left(\int\overline{f(y)}\,\check B_+(y)\,dy
                       -\int f(y)\,\check B_-(y)\,dy\right).
\tag{10}
$$
By (4) the first Fourier pairing is \(\langle\widehat f,B_+\rangle\), and the second is \(\langle\widehat{\overline f},B_-\rangle\). Relation (5) turns their difference into the value \(F(i\lambda)\). In detail the test on \(\widehat f\) contributes \((1-c)e^{-2\pi\lambda z}\); the negative of the second test contributes \(c e^{-2\pi\lambda z}\) after the allowed change to the top boundary, \(e^{-6\pi\lambda z}e^{4\pi\lambda z}=e^{-2\pi\lambda z}\). This is precisely the split-tail definition of the Fourier evaluation at height \(\lambda\) following (5). Therefore
$$
                         F(i\lambda)=-e^{-\pi\eta_0\lambda^2}.
\tag{11}
$$

## 4. Schwarz's lemma and the numerical improvement

The conformal map \(w\mapsto\tanh(\pi(w-3i\lambda/2)/(6\lambda))\) takes this strip to the unit disk and its central point to zero. Since \(|F|\le1\) and (6) holds, Schwarz's lemma gives
$$
               |F(i\lambda)|\le\tan(\pi/12)=2-\sqrt3 .
$$
Together with (11) this says \(\eta_0\ge\log(2+\sqrt3)/(\pi\lambda^2)\). The bounded-above subsequence argument proves (1), without assuming exact attainment or monotonicity of the feasibility threshold. Multiplication of the disk map by \(-i\) gives a bounded analytic function satisfying both reflected boundary conditions and saturating the evaluation bound; this checks sharpness of this *limiting strip constraint*, not realizability by exact Gaussian kernels.

The old offset uses \(\log(2\pi/\mathsf K(\sqrt3/2))\), where \(\mathsf K(k)=\int_0^{\pi/2}(1-k^2\sin^2\theta)^{-1/2}d\theta\). Jensen gives \(\mathsf K(\sqrt3/2)\ge(\pi/2)\sqrt{8/5}\), hence \(2\pi/\mathsf K(\sqrt3/2)\le\sqrt{10}<2+\sqrt3\). The improvement is therefore strict for every lattice. The new argument retains the phase relation locked by **exact sampling** and uses its analytic shape, rather than bounding an absolute residual integral.

## Scope and replay

The prior exact normalization and coarse localization are as in the fixed [four-thirds obstruction](https://github.com/mxym/math/blob/afa9ddfce01e684dd286c7e93897438157730261/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-four-thirds-obstruction.md); the sharper predecessor already established endpoint impossibility by a different even-seam residual. The elementary strip Poisson Fourier multipliers are recorded, for example, in [Appendix B of *A Generalized Three Lines Lemma in Hardy-like Spaces*](https://doi.org/10.1007/s11785-026-01997-3), with strip height rescaled. Standard approximate Gaussian randomized rounding (e.g. [Peikert](https://web.eecs.umich.edu/~cpeikert/pubs/pargauss.pdf)) is a different problem.

The companion `python3 verify_gaussian_schwarz_offset.py` checks the exact scaled exponent identities, the boundary multiplier algebra, and the comparison of constants. It supplies no numerical assumption on the compactness or holomorphy steps. All conclusions concern exact abstract Gaussian location comparisons only, not efficiency, approximation, quotients, or any cryptographic scheme.
