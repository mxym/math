# When the leading Fourier block gives the sharp entropy contraction

For a fully specified convolution noise law on a finite abelian group, the largest nonconstant Fourier coefficient determines the contraction of squared \(L^2\) distance to uniform. The analogous entropy contraction can be larger, even for arbitrarily broad noise. We identify the limiting coefficient for a dominant Fourier block, a stable exactness condition, and a converse for pure block damping. In particular, for all sufficiently broad centered integer Gaussians reduced modulo arbitrary \(q\ge4\), the exact Haar-relative entropy contraction is the square of the first Fourier coefficient, with a single width threshold uniform in \(q\). This compares supplied laws; there is no inference problem.

## 1. A dominant-block criterion

Let \(G\) be finite abelian or compact abelian with normalized Haar law \(U\). We use probability kernels \(K\) with absolutely summable Fourier series. Write \(D(\mu)=D_{\rm KL}(\mu\|U)\) and define the **Haar-relative** coefficient
\[
 \eta(K)=\sup_{0<D(\mu)<\infty}\frac{D(K*\mu)}{D(\mu)} .
\tag{1}
\]
This is not the contraction coefficient over both a varying input and a varying reference. Let \(S=-S\) be a nonempty finite set of nonconstant characters (additive notation for the dual). Let \(\phi=(\phi_1,\ldots,\phi_d)\) be any real orthonormal basis vector for their span: take the real order-two characters and \(\sqrt2\) times cosine and sine for each other pair. Then \(d=|S|\), \(\|\phi(x)\|^2=d\), \(\mathbb E_U\phi=0\), and \(\operatorname{Cov}_U\phi=I_d\). Set
\[
 L(a)=\log\mathbb E_U e^{a\cdot\phi},\qquad
 C_S=\sup_{a\ne0}\frac{2L(a)}{\|a\|^2}.
\tag{2}
\]
This does not depend on the real basis. For a kernel \(K\) assume
\[
 |\widehat K(\chi)|=\lambda>0\quad(\chi\in S),\qquad
 \varepsilon=\sum_{\chi\notin S\cup\{0\}}|\widehat K(\chi)|.
\]
The phases within \(S\) need not be equal.

**Theorem 1.**
1. For \(\lambda+\varepsilon\) small enough depending only on \(d\),
\[
 \left|\frac{\eta(K)}{\lambda^2}-C_S\right|
 \ \le\ C_d\left(\lambda+\varepsilon+(\varepsilon/\lambda)^2\right).
\tag{3}
\]
In particular \(C_S\ge1\) and for \(\varepsilon=o(\lambda)\), \(\lambda\to0\), the asymptotic answer is exactly the optimal variance proxy of the Haar vector \(\phi\).
2. Assume that for some \(b>0\),
\[
 L(a)\le \tfrac12\|a\|^2-b\|a\|^4
             \qquad(\|a\|\le\sqrt d).
\tag{4}
\]
There exists \(c=c(d,b)>0\) such that \(\lambda\le c\) and \(\varepsilon\le c\lambda\) imply
\[
 \eta(K)=\lambda^2.
\tag{5}
\]
For every finite-entropy \(\mu\ne U\) the ratio in (1) is then strictly smaller than \(\lambda^2\); infinitesimal perturbations in \(S\) approach it. The thresholds are uniform over groups and character blocks with the displayed bounds.

For a pure real positive block, write
\[
 K_\lambda(x)=1+\lambda\sum_{\chi\in S}\chi(x)
\tag{6}
\]
as a density relative to Haar. It is a probability for \(0\le\lambda\le1/d\) and possibly beyond. Call \(\lambda\) admissible when the density is nonnegative.

**Theorem 2 (pure-block exactness dichotomy).** For a fixed block, equality \(\eta(K_\lambda)=\lambda^2\) at some admissible \(0<\lambda<1\), equivalently at all sufficiently small positive \(\lambda\), holds if and only if both of the following are true:
\[
  L(a)<\tfrac12\|a\|^2\quad\text{for every }a\ne0,\qquad
  \mathbb E_U(v\cdot\phi)^4-3<0\quad\text{for every unit }v.
\tag{7}
\]
If either condition fails then the ratio is strictly larger than \(\lambda^2\) for every admissible \(0<\lambda<1\). The degenerate case \(C_S=1\) with a zero fourth cumulant is genuinely different from (7).

## 2. Proof of the limiting and stable statements

Put \(m=\mathbb E_\mu\phi\). The identity
\[
 L(a)=\sup_\mu\{a\cdot\mathbb E_\mu\phi-D(\mu)\}
\]
is proved by subtracting the relative entropy to the exponential tilt \(e^{a\cdot\phi-L(a)}U\). Consequently
\[
 C_S=\sup_{\mu:0<D(\mu)<\infty}\frac{\|m\|^2}{2D(\mu)}.
\tag{8}
\]
Indeed a bound \(L(a)\le C\|a\|^2/2\) for all \(a\) implies \(D(\mu)\ge\|m\|^2/(2C)\) by optimizing \(a\), and this latter bound inserted in the variational expression gives the former. Taylor expansion at zero gives \(C_S\ge1\).

Write the output density \(1+f_1+h\), where \(f_1\) is the part on \(S\) and \(h\) the rest. On the real block, convolution acts by \(\lambda\) times an orthogonal map. Thus \(\|f_1\|_2^2=\lambda^2\|m\|^2\), \(\|f_1\|_\infty\le\sqrt d\,\lambda\|m\|\), and \(f_1\perp h\). Also \(\|h\|_\infty\le\varepsilon\), and for nonconstant \(\chi\) the elementary bound \(|\widehat\mu(\chi)|\le \sqrt{2D(\mu)}\) follows by Pinsker relative to Haar. Hence \(\|h\|_2^2\le 2\varepsilon^2D(\mu)\). Writing \(F(z)=(1+z)\log(1+z)-z\), we have uniformly for small \(\lambda+\varepsilon\)
\[
 D(K*\mu)=\int F(f_1+h)\,dU
 =\tfrac12\bigl(\lambda^2\|m\|^2+\|h\|_2^2\bigr)
         \bigl(1+O_d(\lambda+\varepsilon)\bigr).
\]
Here \(\|f_1+h\|_\infty\le d\lambda+\varepsilon\), and \(C_S\) is bounded in terms of \(d\), for example by (8), \(\|\phi\|_\infty=\sqrt d\), and Pinsker. Dividing by \(\lambda^2D(\mu)\), using the upper bound on \(h\), and taking suprema with (8) proves (3).

For (5), (4) first implies that \(\mathbb E_U(a\cdot\phi)^3=0\) for all \(a\): the cubic term in \(L\) would otherwise violate the bound in one direction arbitrarily near zero. Put \(\nu_m=e^{m\cdot\phi-L(m)}U\) and \(R=D_{\rm KL}(\mu\|\nu_m)\). The exact Gibbs identity gives
\[
 D(\mu)=R+\|m\|^2-L(m)\ge \tfrac12\|m\|^2+b\|m\|^4+R.
\tag{9}
\]
All Fourier coefficients of \(\nu_m\) off the constant and \(S\) have magnitude at most \(C_d\|m\|^2\): uniformly expand \(e^{m\cdot\phi}=1+m\cdot\phi+O_d(\|m\|^2)\), and \(e^{L(m)}\ge1\). By Pinsker relative to \(\nu_m\), this gives the improvement
\[
 \|h\|_\infty\le C_d\varepsilon(\|m\|^2+\sqrt R).
\tag{10}
\]
It is important to measure the residual after tilting, not to bound all modes by only \(\sqrt{D(\mu)}\).

For bounded \(z\) near zero one has \(F(z)=z^2/2-z^3/6+O(z^4)\). The pure \(f_1\) cubic integrates to zero. The cross cubic containing exactly one \(h\) is bounded by \(C_d\lambda^2\varepsilon(\|m\|^4+R)\), from (10) and \(2\|m\|^2\sqrt R\le\|m\|^4+R\). Cross terms with two or three \(h\)'s are at most \(C_d(\lambda+\varepsilon)\|h\|_2^2\). The quartic remainder is bounded by \(C_d(\lambda^4\|m\|^4+\varepsilon^2\|h\|_2^2)\), since \(|f_1+h|^4\le8(|f_1|^4+|h|^4)\) and \(\|h\|_\infty\le\varepsilon\). Orthogonality eliminates quadratic cross terms, and (10) gives
\[
 D(K*\mu)\le\tfrac12\lambda^2\|m\|^2+
 C_d(\varepsilon^2+\lambda^2\varepsilon+\lambda^4)(\|m\|^4+R).
\tag{11}
\]
Choose \(c(d,b)\) small enough that the second coefficient is at most \(\tfrac12\lambda^2\min(1,b)\). Equation (9) proves strict inequality unless \(m=0\) and \(R=0\), which is \(\mu=U\). The opposite supremum bound follows by taking the input density \(1+\delta v\cdot\phi\) for small real \(\delta\), since its quadratic ratio is \(\lambda^2\).

## 3. Necessity for the pure branch

First suppose some third moment \(\int(v\cdot\phi)^3\,dU\) is nonzero. Choose the sign of \(v\) for a positive moment and take \(\mu\) of density \(1+\delta v\cdot\phi\). For fixed \(0<\lambda<1\), the cubic coefficient of \(D(K_\lambda*\mu)-\lambda^2D(\mu)\) in positive \(\delta\) is
\[
 \tfrac16(\lambda^2-\lambda^3)\int(v\cdot\phi)^3\,dU>0.
\]
Thus exactness fails. Otherwise all cubic terms on the real block vanish. For every possible output \(1+\lambda m\cdot\phi\) one has
\[
 D(K_\lambda*\mu)\ \ge\ \tfrac12\lambda^2\|m\|^2,
\]
strictly if \(m\ne0\). Indeed \(F(z)-z^2/2+z^3/6>0\) for \(z\ne0\) and \(z\ge-1\), by the positive fourth derivative and continuity at \(-1\); integrate with zero cubic. This already rules out exactness if \(C_S>1\), by (8).

It remains to consider \(C_S=1\). If \(L(a)=\tfrac12\|a\|^2\) at a nonzero \(a\), then differentiating the global supporting inequality at contact yields \(\nabla L(a)=a\). The input exponential tilt with parameter \(a\) has \(m=a\) and \(D(\mu)=\tfrac12\|a\|^2\), so the preceding strict output inequality again violates exactness. Next suppose a unit \(v\) has zero fourth cumulant. A positive fourth cumulant is ruled out by \(C_S=1\). For input tilt by \(t v\), analyticity and the vanishing third moments give
\[
 L(tv)=t^2/2+O(t^5),\quad
 v\cdot m=t+O(t^4),\quad m=t v+O(t^3),
\]
and thus \(D(\mu)=t^2/2+O(t^5)\), \(\|m\|^2=t^2+O(t^5)\). The output quartic excess over \(\lambda^2\|m\|^2/2\) is
\(\frac{\lambda^4t^4}{12}\int(v\cdot\phi)^4\,dU+O_\lambda(t^5)>0\) to leading order. This too gives failure for every positive admissible \(\lambda<1\).

Conversely (7) implies (4): Taylor expansion on the compact unit sphere has zero cubic and a uniformly negative quartic coefficient; away from zero on the compact ball, strictness gives a positive gap divided by \(\|a\|^4\). Then Theorem 1 applies with \(\varepsilon=0\). This proves the dichotomy. In the no-cubic case the normalized ratio \(\eta(K_\lambda)/\lambda^2\) is also nondecreasing over admissible positive \(\lambda\). Indeed for \(g=m\cdot\phi\), integrate
\[
 \frac{\int F(\lambda g)}{\lambda^2}
 =\tfrac12\int g^2+
 \int_0^1(1-s)s^2\int\frac{\lambda^2 g^4}{1+s\lambda g}\,dU\,ds ,
\]
using \(1/(1+x)=1-x+x^2/(1+x)\) in the integral remainder after the linear term of \(F\). The cubic contribution vanishes. The last integrand is increasing in \(\lambda\), since \(2+s\lambda g>0\) in its domain. Endpoint zero densities follow by continuity. This monotonicity is not needed for (7).

## 4. Features: why order three is not the only exception

For the single pair \(\{\chi,-\chi\}\) where \(\chi\) has order \(q\ge4\) or infinite order, let \(X=\operatorname{Re}(e^{i\varphi}\chi)\) under Haar. Then \(|X|\le1\), \(\mathbb E X=\mathbb E X^3=0\) and \(\mathbb E X^2=1/2\), uniformly in the phase. For each real \(s\), the cubic polynomial interpolating \(e^{sx}\) at \(-1,0,1\) with the double condition at 0 dominates it on \([-1,1]\): the Hermite remainder has the sign of \(s^4 e^{s\xi}(x+1)x^2(x-1)\). Its expectation depends only on the first three moments, and these match masses \(1/4,1/2,1/4\) at \(-1,0,1\). It follows that
\[
 \mathbb E e^{sX}\le \tfrac12(1+\cosh s)=\cosh^2(s/2).
\]
For the orthonormal feature \(\sqrt2 X\) this yields (4) with \(b=1/96\): for \(0\le y\le1\), \(\tanh y\ge y/2\) by concavity and \(\tanh 1>1/2\). Hence \(y-\tanh y=\int_0^y\tanh^2 v\,dv\ge y^3/12\), so \(y^2-2\log\cosh y\ge y^4/24\). Apply this with \(y=\|a\|/\sqrt2\). For a single real order-two character, its MGF is \(\cosh a\), which gives the same type of gap directly. A fixed number of such pairs with independent feature vectors under Haar can be combined by adding their log MGFs; \(\sum_j\|a_j\|^4\ge\|a\|^4/\#\text{pairs}\) supplies (4). The cubic assertion alone would not give this.

For explicit independent obstructions use \(G=C_2\times C_r\) and let \(S\) be the \(r\) characters nontrivial on the \(C_2\) factor. The real basis can be taken as \(\phi_j(x,y)=\sqrt r\,(-1)^x1_{\{y=j\}}\). The Haar feature law is therefore uniform on \(\{\pm\sqrt r\, e_j:1\le j\le r\}\). There are no cubic moments. At \(r\ge4\), the direction \(e_1\) has fourth moment \(r>3\), hence \(C_S>1\). At \(r=3\), for any unit direction and \(k\ge1\) the \(2k\)-th moment is \(3^{k-1}\sum_j |v_j|^{2k}\le(2k-1)!!\), strictly bounded by the Gaussian moment at \(k\ge3\). The log-MGF bound is strict at all nonzero parameters but the fourth cumulant is zero at \(e_1\). Here \(C_S=1\) and yet exact spectral contraction fails at every positive admissible damping. At order three the single pair already has a cubic moment, so exactness fails, independently of this higher-block example.

## 5. Integer Gaussian residues and products

For \(q\ge2\), the centered integer Gaussian with mass proportional to \(e^{-\pi j^2/s^2}\) pushed to \(C_q\) has Fourier coefficients
\[
 \widehat p_{t,q}(k)
 =\frac{\sum_{\ell\in\mathbb Z}e^{-t(k+q\ell)^2}}
        {\sum_{\ell\in\mathbb Z} e^{-t q^2\ell^2}},\qquad
 t=\pi s^2/q^2 .
\tag{12}
\]
This is the direct Poisson formula for the given noise law, and is not the exponential of a fixed generator on the finite cycle. For all \(q\ge4\), \(S=\{\pm1\}\) has common positive multiplier \(\lambda=\widehat p_{t,q}(1)=e^{-t}(1+O(e^{-8t}))\) uniformly; the complementary sum is \(O(e^{-4t})\), since all of its nontrivial congruence classes have minimum representative at least 2. By (4) for one pair and Theorem 1,
\[
 \eta(p_{t,q})=\widehat p_{t,q}(1)^2
 \quad \text{for every }q\ge4,\ t\ge t_0
\tag{13}
\]
for one absolute \(t_0\). This is exact for the sampled wrapped-Gaussian kernel, not a limiting \(1+o(1)\) comparison to a different finite walk. At \(q=2\) exactness holds at all times by the positive even power series for \(D((1+a,1-a)U)\); at \(q=3\) this kernel is the already studied ternary Potts channel and has the cubic obstruction at all finite positive times. The continuous circle heat flow has sharp entropy contraction at every time by classical results; it is not a new special case of (13).

The Haar-relative contraction for a product of supplied convolution channels is exactly the maximum of their single-coordinate coefficients, even over correlated classical inputs. The chain rule bounds the output entropy by \(\max\eta_i\sum_i\mathbb E D(P_{X_i\mid Y_{<i}}\|U_i)\); each term is the marginal divergence plus \(I(X_i;Y_{<i})\le I(X_i;X_{<i})\). A perturbation on one coordinate shows the matching supremum lower bound. Thus (13) also gives an exact sharp entropy contraction for known independent residue noise on coefficient arrays in the additive group of a supplied dyadic ring. This statement needs no multiplicative or secret-bearing data.

## 6. Prior scope and exclusions

[Makur and Zheng](https://arxiv.org/abs/1510.01844) give general comparison bounds and the local \(\chi^2\) lower bound for \(f\)-divergence contraction coefficients. [Gu and Polyanskiy](https://arxiv.org/abs/2005.05444) compute the uniform-reference Potts contraction and give nonlinear log-Sobolev inequalities; the binary and ternary statements here are included to complete the examples, not as new formulas. [Weissler](https://www.sciencedirect.com/science/article/pii/0022123680900427) and the [sharp finite-cycle log-Sobolev theorem](https://arxiv.org/abs/2605.29035) treat the circle heat/Poisson semigroups and nearest-neighbor random-walk Dirichlet form respectively. The sampled Gaussian residue coefficients (12) are different. The contribution here is the dominant-block variance-proxy identification, the stable exactness proof using the off-block Gibbs residual, the strict-quartic converse and critical counterexample, and the resulting uniform broad-residue conclusion. No claim is made outside the fixed Haar reference or for intermediate widths on the finite grids; no hardness assumption, recovery procedure, protocol, or deployment is involved.
