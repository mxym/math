# The exact four-thirds Gaussian conversion endpoint is infeasible

Let \(\Lambda\) be a fixed full-rank Euclidean lattice, \(\Gamma=\Lambda^*\) its dual, and \(\lambda=\lambda_1(\Gamma)>0\). In the Gaussian convention \(g_t(x)=t^{-d}\exp(-\pi\|x\|^2/t^2)\), consider exact conversion from one observation \(\theta+g_t\) to the discrete location experiment \(\theta+D_{\Lambda,s}\), simultaneously for all lattice centers \(\theta\). The kernel may be arbitrary.

**Theorem.** Along any feasible sequence \(t\to\infty\),
\[
 \liminf\left(s^2-\tfrac43 t^2\right)
   \ \ge\ \frac1{3\pi\lambda^2}
           \log\left(\frac{2\pi}{\mathsf K(\sqrt3/2)}\right)>0 ,
 \qquad
 \mathsf K(k)=\int_0^{\pi/2}(1-k^2\sin^2\theta)^{-1/2}\,d\theta .
\tag{1}
\]
In particular the exact line \(s^2=4t^2/3\) is infeasible for all sufficiently large \(t\), on every fixed full-rank lattice. The lower bound in (1) is greater than \(\log 2/(3\pi\lambda^2)\). It is not asserted to be the optimal additive constant.

The earlier [four-thirds obstruction](exact-gaussian-four-thirds-obstruction.md) gives \(s^2\ge4t^2/3-O_\Lambda(1)\). Here the sign of the offset is resolved. A seam-matched, even Fourier alias yields an explicit limiting residual. The nonnegative kernel density, rescaled differently parallel and perpendicular to the closest seam, sees that residual with asymptotically unit average mass. The theorem is an exact comparison of abstract location laws. It involves no efficiency, approximate sampling, lattice quotients, or scheme conclusion.

## 1. Normalization and the bounded-offset regime

Use the localization and exact equivariance reduction in the earlier obstruction, §1. For completeness the equivariance reduction averages a kernel over lattice translations, takes a diagonal weak-* limit of its output atom functions, and restores total mass from the positive Gaussian tests. Writing \(V=\det\Lambda\) and \(Z_s=\sum_{\Lambda}\exp(-\pi\|x\|^2/s^2)\), it yields a nonnegative density \(p\) such that
\[
 \sum_{u\in\Lambda}p(u-x)=1/V,\quad
 (g_t*p)(u)=C_s g_s(u),\quad C_s=s^d/(VZ_s),\quad
                \widehat p(w)=0\quad(w\in\Gamma\setminus\{0\}) .
\]
The periodization and equalities may be understood almost everywhere. Write
\[
 D=s^2-t^2,\qquad A=s^2/D,\qquad \omega=(1-1/A)D,\qquad
 H(x)=\frac{p(x)}{C_s g_{\sqrt D}(x)}\ge0.
\]
By completing squares at the sample locations,
\[
             \int H(x)g_{\sqrt\omega}(x-u/A)\,dx=1
                             \qquad(u\in\Lambda).
\tag{2}
\]
Let \(v\in\Gamma\) be shortest, \(e=v/\lambda\), and use orthonormal coordinates with first axis \(e\). For
\(f(x)=g_{\sqrt D}(x)\cos(2\pi v\cdot x)\), we have
\[
            \int (H-1)f=-e^{-\pi D\lambda^2}.
\tag{3}
\]
Indeed the integral against \(H\) is zero by \(\widehat p(\pm v)=0\), while the Gaussian Fourier coefficient is as displayed.

It is enough to consider any subsequence on which \(\eta=3s^2-4t^2\) is bounded above. The earlier leading lower bound bounds it below. Pass further so \(\eta\) converges to a finite value, denoted \(\eta_0\). Then \(D\to\infty\), \(A=4-\eta/D\), and \(A\to4\). Write
\[
                          a=A\lambda/2,\qquad b=a-\lambda.
\]
It suffices to bound \(\eta_0\) below. All estimates below are along such a bounded-offset sequence.

## 2. Positive mass becomes Lebesgue under the seam scaling

Let \(B_D\) be the linear map that scales the first coordinate by \(D\) and the remaining coordinates by \(\sqrt D\); let \(J_D=\det B_D=D^{(d+1)/2}\). Define \(\nu_D(dy)=H(B_Dy)\,dy\). We claim that these positive measures converge vaguely to Lebesgue measure and have uniformly bounded mass on each translate of a unit cube.

First, any physical cube of side \(\sqrt D\) has \(H\)-mass \(O_\Lambda(D^{d/2})\): use the point of \(\Lambda/A\) nearest its center in (2). The covering radius stays bounded and the corresponding Gaussian is at least \(cD^{-d/2}\) throughout the cube. A scaled unit cube requires \(O(\sqrt D)\) of these cubes, giving its \(\nu_D\)-mass \(O_\Lambda(1)\). This provides vague subsequences and uniform control against envelopes that are summable over unit cubes.

For a smooth compactly supported test \(\phi\), multiply the identities (2) by
\((V/A^dJ_D)\phi(B_D^{-1}u/A)\) and sum. The left Riemann sum of the constants 1 converges to \(\int\phi\). On exchanging sum and integral, which is absolute by (2) and the compact support, the other side is
\[
 \int \left(\frac V{A^d}\sum_{u\in\Lambda}
      g_{\sqrt\omega}(B_Dy-u/A)\phi(B_D^{-1}u/A)\right)d\nu_D(y).
\tag{4}
\]
Inside the parentheses one may replace the grid sum by
\(\int g_{\sqrt\omega}(B_Dy-z)\phi(B_D^{-1}z)\,dz\), with pointwise error bounded by
\[
                     O_\phi(D^{-1/2})\exp[-c\,\operatorname{dist}(y,S)^2],
\tag{5}
\]
where \(S\) is a fixed compact neighborhood of the support. To verify (5), partition physical space into bounded-diameter cells for \(\Lambda/A\). The derivative in \(z\) of the product in the integrand is at most \(C_\phi D^{-1/2}\) times a Gaussian of width \(C\sqrt D\), supported in a fixed scaled neighborhood of \(S\). Taking the cell suprema only changes this Gaussian width and constants, because the cells have bounded diameter. For cells meeting the support, the distance from \(B_D y\) to such a cell is at least \(\sqrt D\,\operatorname{dist}(y,S)\) up to a bounded error. Split off half the Gaussian exponent to obtain the displayed scaled decay; the remaining broadened Gaussian grid sum is uniformly bounded, by comparison with cell integrals. This proves (5), which is integrable with \(O(D^{-1/2})\) bound against the translation-bounded \(\nu_D\).

The replacement integral is the convolution of \(\phi\) with the scaled Gaussian of width \(\sqrt\omega/D\) in the first coordinate and \(\sqrt{\omega/D}\) in the others. It converges uniformly on compacts to \(\psi*\phi\), where \(\psi\) is the point mass at zero in the first coordinate times a Gaussian of squared width \(3/4\) on the others. These convolutions have uniform Gaussian tail bounds outside the same scaled compact support, since all widths stay bounded. Thus every vague limit \(\nu\) satisfies \(\psi*\nu=dx\) as distributions. The uniform cube bound makes \(\nu\) tempered. The Fourier multiplier \(\widehat\psi(\xi)=\exp(-3\pi\|\xi_\perp\|^2/4)\) is nonzero everywhere, so the identity implies \(\widehat\nu=\widehat{dx}\): on each compactly supported Fourier test divide by this smooth positive multiplier, and then use distributional equality. The convolution and multiplier are well defined because convolution by this Gaussian on a subspace maps Schwartz tests to Schwartz tests. Therefore \(\nu=dx\); uniqueness of all vague limits proves the claim. The argument includes \(d=1\), when the limiting convolution has no perpendicular factor.

## 3. An even alias glued across the two nearest faces

Let \(\mathcal V_A=A\mathcal V_\Gamma\) be the centered Voronoi cell of \(A\Gamma\). The closest points of its boundary to \(v\) and \(-v\) are respectively \(a e\) and \(-a e\), with distance \(b\). These points are in the relative interiors of opposite faces, normal to \(v\). One way to see the strictness is that at the unscaled midpoint \(v/2\), any \(w\in\Gamma\setminus\{0,v\}\) has
\(\|w-v/2\|^2-\|v/2\|^2=\|w\|^2-w\cdot v>0\) by shortestness, with equality forcing \(w=v\). Also the supporting plane of any other facet has strictly larger distance from \(v\) than \(b\), by Cauchy–Schwarz and shortestness. The corresponding gaps are uniform for \(A\) near 4 since the facet list is fixed under scaling.

We choose an even smooth cutoff \(\chi\) on the base cell. It is one except near its boundary, and it is also one in fixed small neighborhoods of \(\pm ae\), including those face patches. It vanishes near all seams except for patches on this one pair of faces, where its values agree under the translation \(Av\). For a construction, take a product of cutoffs in signed distances to all faces (zero within a small fixed distance of a face, one beyond twice that distance), and add disjoint radially identical bumps centered at \(\pm ae\) in the remaining region, setting \(\chi=1-(1-\chi_{\rm interior})(1-\chi_{\rm bumps})\). The bump supports can be small enough to meet no other face, and their inner neighborhoods large enough that a smaller patch containing the seam midpoint has \(\chi=1\). Their boundary values in tangential coordinates coincide. The fixed distance threshold can then be taken small enough that, wherever \(1-\chi\ne0\) and outside those midpoint neighborhoods, the distance to both \(\pm v\) exceeds \(b\) by a fixed positive amount.

On the base cell put
\[
 P(\xi)=\chi(\xi)e^{\pi\omega\|\xi\|^2}\widehat f(\xi),
 \quad
 \widehat f(\xi)=\tfrac12\big(e^{-\pi D\|\xi-v\|^2}
                                      +e^{-\pi D\|\xi+v\|^2}\big),
\]
and extend \(P\) periodically over \(A\Gamma\). It is continuous across the surviving seam because the two paired points have coordinates \((a,y)\) and \((-a,y)\), and \(e^{\pi\omega\|\xi\|^2}\widehat f(\xi)\) is even in the normal coordinate. Away from that patch, either the torus function is smooth or it vanishes near a seam. Set \(\widehat q=e^{-\pi\omega\|\xi\|^2}P\), and \(E=f-q\). Here \(q\) denotes the approximating function, not a width parameter.

The torus Fourier coefficients of \(P\) are absolutely summable. To check this at the seam, use a smooth torus partition into the seam patch and the remaining smooth region. In the patch, \(P\) is continuous and smooth up to the flat seam on both sides, with compact support in the patch after localization. Tangential derivatives are smooth along the seam; two normal distributional derivatives are finite measures, including the possible first-derivative jump. Integrate by parts twice normally and any fixed even number of times tangentially. This gives a coefficient bound with normal decay \((1+|\xi_1|^2)^{-1}\) and arbitrarily high polynomial tangential decay. These products are summable over the fixed dual lattice \(\Lambda/A\), by bounded numbers of points per translated orthonormal unit cube. Constants need not be uniform in \(D\) for this summability. Thus \(q\) is an absolutely summable combination of the translates in (2). Their integrals against \(|H-1|\) are at most 2, so \(\int(H-1)q=0\). Finally \(\widehat E(0)=0\) because \(\chi=1\) there. Once integrability of \(E\) is noted from the envelope below, (3) gives exactly
\[
                               \int H E=-e^{-\pi D\lambda^2}.
\tag{6}
\]

## 4. The leading residual at the seam

Write frequency coordinates near \(ae\) as
\(\xi=ae+(z/D)e+y/\sqrt D\), \(y\perp e\). In the patch where the two cutoffs equal one, the residual is zero on the base-cell side \(z<0\). On the other side, the nearest alias is at \(\xi-Av\). Multiplying the difference by \(e^{\pi D b^2}\), its leading expression is
\[
 \tfrac12 {\bf1}_{z\ge0}e^{-\pi z^2/D-\pi\|y\|^2}
                       \big(e^{-2\pi b z}-e^{-2\pi a z}\big).
\tag{7}
\]
Indeed the original term centered at \(v\) contributes the first exponential, while the term in \(\widehat f(\xi-Av)\) centered at \(-v\) contributes \(e^{2\pi b z}\) before the alias multiplier \(e^{-2\pi(A-1)\lambda z}\). The relation \((A-1)\lambda-b=a\) gives the last exponential. The two remaining terms have the extra factor \(\exp(-4\pi a\lambda D)\); on the fixed patch they give a vanishing error, also after derivatives. More explicitly their normal exponents use \(a+\lambda\) and \(a-2\lambda=O(D^{-1})\) in place of \(b,a\), and the scaled normal variable on the patch is \(O(D)\).

Localize to a smooth smaller patch whose cutoff is one near \(ae\), and similarly at its negative. Formula (7) on the rescaled positive patch converges in \(L^1(dz\,dy)\) to
\[
 \mathcal E(z,y)=\tfrac12{\bf1}_{z\ge0}
   (e^{-2\pi\lambda z}-e^{-4\pi\lambda z})e^{-\pi\|y\|^2}.
\tag{8}
\]
Its mixed derivatives, two in any chosen axes and zero in the others, are uniformly finite measures in total variation. This follows directly from (7): it is continuous at \(z=0\) (the bracket vanishes), its derivative has at most a finite jump there, and the positive rates \(a,b\) ensure integrability of all these derivatives on the positive half-space. The patch cutoffs in rescaled coordinates have bounded derivatives. The exponentially suppressed terms satisfy the same bounds with vanishing norms. The negative patch is the reflection, because \(\widehat E\) is even.

We give details that no other frequency patches affect the limit. On the zero tile outside the two small neighborhoods, the residual \((1-\chi)\widehat f\) has an exponential gap from \(e^{-\pi D b^2}\), by the cutoff construction at the other faces. The original Gaussian terms outside the zero tile have their unique closest exterior points at the two seam midpoints and the same gap off the patches. On a translated tile \(\xi=z_0+Aw\), \(z_0\in\mathcal V_A\), the alias exponent for a center \(v'\in\{v,-v\}\), divided by \(\pi D\), is
\[
 F_w(z_0)=\|z_0-v'\|^2
                +(1-1/A)(\|z_0+Aw\|^2-\|z_0\|^2).
\]
At \(A=4\), write \(r=\|w\|,\ c=v'\cdot w/r,\ s=z_0\cdot w/r\). In the half-space \(s\ge-Ar/2\), the normal part of \(F_w\) is
\((s-c)^2+(A-1)(2rs+Ar^2)\), whose normal derivative at \(-Ar/2\) is \((A-2)r-2c\ge0\). Its minimum there plus the nonnegative perpendicular square gives \(F_w\ge(Ar/2+c)^2\ge b^2\). Equality is possible only for \(w=-v'\), at \(z_0=(A/2)v'\). For this one alias the normal derivative in the relevant half-space has magnitude bounded below near its minimizer, as can be read directly in coordinates along \(v'\); the transverse Gaussian has its unique minimum at zero. Thus outside the patch there is a gap. All other bounded \(w\) have a gap by finiteness and continuity as \(A\) tends to 4, on the cells \(\mathcal V_A=A\mathcal V_\Gamma\). For \(\|w\|\) larger than a fixed radius the normal derivative at the boundary stays positive uniformly near \(A=4\), and \((Ar/2+c)^2\) grows quadratically. This supplies uniform summable Gaussian control on all distant tiles.

Derivatives of the expressions just bounded cost only fixed polynomials in \(D\) and \(1+\|w\|\), including the traces of one-sided derivatives at any seam. The only seams where \(\widehat q\) glues nonsmoothly are translates of the flat pair above; continuity means that two normal derivatives give just the first-derivative jump as an additional finite surface measure. Tangential derivatives of those jumps satisfy the same exponential bounds, since their supports are away from all face edges. These facts give the same exponential gap, up to a polynomial, in the total variations of all mixed derivatives used in (8) for the remainder off the two patches. Rescaling frequencies by widths \(1/D,1/\sqrt D\) changes the bounds only by powers of \(D\), which are absorbed by the gap. This justifies discarding the remainder not only in \(L^1\) but in the pointwise physical envelope resulting from Fourier inversion.

In those inversion coordinates, let \(e_D\) denote the inverse Fourier transform of the normalized positive-patch residual in \((z,y)\). Then \(e_D\) converges uniformly, by (8), to
\[
 e_\infty(\xi_1,\xi_\perp)=
       \frac{\lambda}{4\pi(\lambda-i\xi_1)(2\lambda-i\xi_1)}
                                     e^{-\pi\|\xi_\perp\|^2}.
\tag{9}
\]
This is the elementary inverse transform of the two decaying exponentials and the transverse Gaussian. Integration by parts in each coordinate twice, using the total variation bounds, gives the uniform envelope
\[
                 |e_D(\xi)|\le C\prod_{j=1}^d(1+\xi_j^2)^{-1}.
\tag{10}
\]
More formally apply the product of \(1-(2\pi)^{-2}\partial^2\) to the rescaled residual in the distributional sense; its inverse is bounded by its total variation. The rescaled remainder has the same envelope with coefficient tending to zero. The physical residual is therefore \(e^{-\pi D b^2}/J_D\) times twice the real part of \(e^{2\pi i a x_1}e_D(B_D^{-1}x)\), up to that vanishing envelope. In particular it is integrable, as used in (6).

## 5. The positive offset

Bound (6) using \(H\ge0\), (10), the unit-cube mass bound, and the vague convergence of \(\nu_D\) in §2. The latter and the uniform envelope imply
\(\int |e_D|\,d\nu_D\to\int |e_\infty|\,dy\): use compact test functions and uniform convergence there, then sum the envelope over cubes in the complement. With the change of variables \(x=B_D y\), the factor \(J_D\) cancels, and the oscillatory phase has absolute value one. Thus
\[
 e^{-\pi D(\lambda^2-b^2)}
                           \ \le\ 2\int |e_\infty(y)|\,dy+o(1).
\]
The transverse factor in (9) integrates to one. In the normal integral substitute \(\xi_1=\lambda t\), then \(t=\tan\theta\), to obtain
\[
 2\int |e_\infty|
    =\frac1{2\pi}\int_{\mathbb R}
              \frac{dt}{\sqrt{(1+t^2)(4+t^2)}}
    =\frac{\mathsf K(\sqrt3/2)}{2\pi}<\frac12.
\]
The strict inequality also follows by comparing the integrand to \(1/(1+t^2)\). Since \(D(\lambda^2-b^2)=\lambda^2 A\eta/4\), the limiting left side is \(e^{-\pi\lambda^2\eta_0}\). Rearranging and dividing the resulting bound on \(\eta_0\) by 3 proves (1). The offset theorem concerns sequences of feasible exact kernels and does not assume attainment or monotonicity of the optimum.

The Fourier-alias method for the preceding qualitative scale and its comparison with Gaussian shift-invariant approximation and randomized rounding is discussed in the [earlier obstruction](exact-gaussian-four-thirds-obstruction.md). Here the quantitative difference is matching the even Gaussian **across** the seam instead of cutting it off before the seam, and using the exact weak limit of the positive scaled measures rather than only a bounded-mass estimate. The accompanying checker verifies the elementary seam exponents and the integral constant, not the compactness or measure arguments.
