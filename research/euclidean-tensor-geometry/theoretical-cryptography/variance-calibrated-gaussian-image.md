# Variance-calibrated Gaussian images below the kernel smoothing width

The usual infinite-domain Gaussian image argument controls every translated kernel mass by a smoothing bound. That suffices for total variation, but it is not necessary. We prove a different forward interface: for a supplied well-spread integer matrix, generate the matched discrete ellipsoid using the **actual** scalar input variance. Its law approximates the unchanged image even at a fixed source width, when the kernel has diverging nonzero dual Gaussian mass. With the usual width parameter instead of the actual variance, a different transition appears.

This is a theorem about given matrices and specified input laws, without an observation to invert or an unknown label. The output comparison retains the entire matrix label. It does not keep the input random vector in the joint distribution.

## 1. Deterministic statement and a dyadic corollary

Let \(A\) be a supplied \(D\times N\) integer matrix with \(N\to\infty\), columns \(a_i\), and \(Q=AA^{\mathsf T}\). Suppose there are absolute positive constants in the two conditions
\[
 c N s^2 I\preceq Q\preceq C N s^2 I,\qquad
 \sum_i\operatorname{dist}(\langle a,a_i\rangle,\mathbb Z)^2
       \ge c N\min(s^2\|a\|^2,1)\quad (a\in[-1/2,1/2]^D),       \tag{1}
\]
where \(1\le s\le N^{C_0}\) for a fixed \(C_0\). The second condition is a quantitative aperiodicity bound for the given columns. It implies \(A\mathbb Z^N=\mathbb Z^D\), since \(a\) in the dual of the image can be reduced into the cube modulo \(\mathbb Z^D\), where (1) then forces \(a=0\). Define
\[
             \ell_i=a_i^{\mathsf T}Q^{-1}a_i,\quad
             \ell_*=\max_i\ell_i,\quad U_2=\sum_i\ell_i^2,
                     \qquad D\ell_*\longrightarrow0 .            \tag{2}
\]
The \(\ell_i\) are the diagonal entries of the orthogonal row-space projector, so \(\sum_i\ell_i=D\), \(D^2/N\le D\ell_*\), and \(U_2\le D\ell_*\).

Draw independent \(V_i\in\mathbb Z\) with masses proportional to \(e^{-\pi k^2/\lambda^2}\), and let \(\nu=\operatorname{Var}(V_i)\). There is a fixed numerical \(\lambda_0\) such that for every declared \(\lambda\ge\lambda_0\), uniformly under (1)–(2),
\[
 d_{\rm TV}\!\left(\mathcal L(AV),D_{\mathbb Z^D,\sqrt{\,2\pi\nu Q\,}}\right)
 \le C'\left(U_2+e^{C'D-c'/\ell_*}+e^{-c'N}\right)=o(1) .         \tag{3}
\]
A matrix square root as subscript specifies the Gaussian width-square matrix \(2\pi\nu Q\), with mass proportional to \(\exp[-\pi y^{\mathsf T}(2\pi\nu Q)^{-1}y]\). The error is an asymptotic statistical approximation, not arbitrary-precision closeness of the two exact laws for a fixed instance.

**Random dyadic application.** Take \(d\) a power of two, \(D=rd\), \(N=md\), and \(A\) the coefficient matrix of an \(r\times m\) matrix over \(\mathbb Z[Y]/(Y^d+1)\) whose coefficients are independent of mass proportional to \(e^{-k^2/(2s^2)}\), \(1\le s\le N^{C_0}\). Choose
\[
 M=D+\ell,\qquad \ell\ge\log N,\qquad
                   \frac{m}{M\max(r,\log N)}\longrightarrow\infty . \tag{4}
\]
On events of probability at least \(1-e^{-c\ell}\), (1) holds, \(\ell_*\le C M/N\), and (3) holds uniformly. This follows from the concentration, aperiodicity and single-column estimates in §§2–3 of the [logarithmic-oversampling dyadic kernel note](dyadic-kernel-logarithmic-oversampling.md). It does **not** use that note's theta conclusion. Indeed (4) gives both \(m/(M\log N)\to\infty\) and \(D\ell_*\le C r M/m=o(1)\). The bound also applies jointly with the original \(A\) retained, after adding the exceptional probability; an arbitrary supplied output law may be used on singular labels. For bounded \(r\), (4) is \(m\gg M\log N\). For growing \(r\), it requires the stated extra oversampling.

## 2. Uniform facts about a one-dimensional tilted discrete Gaussian

The variance \(\nu=\nu_\lambda\) lies between \(c\lambda^2\) and \(C\lambda^2\) for \(\lambda\ge\lambda_0\). The upper bound follows by completing the square and maximizing the translated Gaussian sum at an integral center; a lower bound follows from the mass of integers of size between \(\lambda\) and \(2\lambda\). The standardized variable \(V_i/\sqrt\nu\) is uniformly sub-Gaussian.

Write \(M_1(w)=\mathbb E\exp(wV_i/\sqrt\nu)\). Uniform sub-Gaussianity gives an entire moment-generating function with uniformly bounded modulus on fixed complex disks. On a sufficiently small fixed disk, \(|M_1(w)-1|\le C|w|\) by the same exponential moment bound and \(|e^z-1|\le |z|e^{|z|}\). The analytic log with value zero at zero is consequently well defined there. Symmetry and the standardized variance give
\[
                    \log M_1(w)=w^2/2+O(|w|^4)                 \tag{5}
\]
uniformly on a smaller fixed disk by Cauchy estimates. The constants are independent of \(\lambda\ge\lambda_0\).

We also use a global bound on the characteristic function of the *tilted* scalar, with any real tilt, not just tilt zero. Completing the square gives a lattice Gaussian of the same width \(\lambda\) and some real center \(c_1\). Its normalized characteristic function \(\phi_{\lambda,c_1}(a)\) satisfies
\[
             |\phi_{\lambda,c_1}(a)|
                  \le e^{-c_2\lambda^2\operatorname{dist}(a,\mathbb Z)^2}
                            \quad(a\in\mathbb R) .               \tag{6}
\]
Here is an argument uniform in \(c_1\). If \(V,V'\) have this same shifted law independently, integral comparisons of the Gaussian sum give uniformly bounded fourth moment \(C\lambda^4\) for \(V-V'\) and second moment at least \(c\lambda^2\). For the latter, each shifted interval \([c_1+\lambda,c_1+2\lambda]\), \([c_1-2\lambda,c_1-\lambda]\) has a positive constant probability, independently of \(c_1\), by counting integers and bounding their weights. The inequality \(1-\cos x\ge x^2/2-x^4/24\) then shows \(1-|\phi_{\lambda,c_1}(a)|^2\ge c\lambda^2 a^2\) when \(|a|\lambda\le c_3\) for some absolute \(c_3>0\). For \(c_3/\lambda\le |a|\le1/2\) use modulated Poisson summation. The absolute numerator is bounded by the unmodulated shifted dual mass; the denominator is at least \(1-\varepsilon_\lambda\) in the same normalization, with
\(\varepsilon_\lambda=\sum_{k\ne0}e^{-\pi\lambda^2 k^2}\).
Relative to the centered characteristic function, this costs at most \((1+\varepsilon_\lambda)/(1-\varepsilon_\lambda)\). The centered bound (7) in the cited kernel note gives \(e^{-c_4\lambda^2 a^2}\) for \(\lambda\ge\sqrt{2\pi}\), changing its constant for the different width convention. Increasing the numerical \(\lambda_0\) so that
\(\log[(1+\varepsilon_{\lambda_0})/(1-\varepsilon_{\lambda_0})]\le c_4c_3^2/2\)
absorbs the cost in this remaining range. Periodicity proves (6).

## 3. Fourier inversion at the calibrated mean

Let \(y\in\mathbb Z^D\) be a specified output location. The tilt \(\tau=Q^{-1}y/\nu\) yields real coordinates
\[
       w_i=\sqrt\nu\,\langle \tau,a_i\rangle,\qquad
              W(y)=\sum_i w_i^4 .
\]
On the frequency cube let \(b=2\pi\sqrt\nu\,Q^{1/2}a\) and \(u_i=\langle Q^{-1/2}a_i,b\rangle\). Exponential tilting followed by Fourier inversion gives the exact identity
\[
 \Pr(AV=y)=
 e^{-\langle\tau,y\rangle}\prod_i M_1(w_i)
 \int_{[-1/2,1/2]^D} e^{-2\pi i\langle a,y\rangle}
           \prod_i\frac{M_1(w_i+i u_i)}{M_1(w_i)}\, da .          \tag{7}
\]
Take a small fixed \(a_0>0\), below a quarter of the disk radius in (5), whose further numerical restriction is given below. For \(W(y)\le a_0^4\), all \(|w_i|\le a_0\). By (5), the multiplier outside the integral in (7) is
\[
 \exp\!\left[-\frac{y^{\mathsf T}Q^{-1}y}{2\nu}+O(W(y))\right],
                                                                    \tag{8}
\]
since \(\sum_i w_i^2=y^{\mathsf T}Q^{-1}y/\nu\).

The central region in the integral is \(s\|a\|\le\delta_0\) and \(\max_i|u_i|\le a_0\), for a fixed small \(\delta_0<1/2\). The first condition puts it inside the cube. On this region, \(\sum_i u_i^2=\|b\|^2\) and \(\sum_i w_i u_i=2\pi\langle a,y\rangle\). Consequently the integrand is
\[
                         e^{-\|b\|^2/2+H(b)},\qquad
          |H(b)|\le C_5\left(W(y)+\sum_i u_i^4\right).           \tag{9}
\]
This is a complex expansion; only the absolute value of the remainder is used.

We need its *integrated* fourth-order correction, not a bound by the largest coefficient times the fourth power of the whole radius. For nonzero columns put \(v_i=Q^{-1/2}a_i/\sqrt{\ell_i}\), so \(|v_i|=1\) and \(\sum_i\ell_i v_i v_i^{\mathsf T}=I\). A zero column has \(u_i=0\) and can be omitted. For \(G\) standard real Gaussian, the Gaussian Brascamp–Lieb frame inequality yields
\[
 \mathbb E\!\left[e^{C_5\sum_i u_i(G)^4}
                    \mathbf1_{\{\max_i|u_i(G)|\le a_0\}}\right]
 \le\prod_i (\mathbb E f_i(g))^{\ell_i},\quad
 f_i(g)=e^{C_5\ell_i g^4}\mathbf1_{\{|\sqrt{\ell_i}g|\le a_0\}}, \tag{10}
\]
where each \(g\) on the right is standard real normal. For reference, the frame inequality follows from a short Ornstein–Uhlenbeck argument. Smooth positive approximations of \(f_i\) evolved under the one-dimensional semigroup define \(F(t)=\mathbb E\prod_i(P_t f_i)(v_i^{\mathsf T}G)^{\ell_i}\). Differentiating and applying Gaussian integration by parts gives the integral of the product times
\(\sum_i\ell_i g_i^2-\|\sum_i\ell_i g_i v_i\|^2\), with \(g_i\) its corresponding scalar logarithmic derivatives. This is nonnegative because the map with columns \(\sqrt{\ell_i}v_i\) has operator norm one. At \(t\to\infty\) the integral is the product of scalar averages. Bounded approximation and Gaussian dominated convergence give the result for the truncated functions in (10). This is the standard Gaussian form of the geometric [Brascamp–Lieb inequality](https://arxiv.org/abs/0804.0886).

Choose \(a_0\) also so that \(C_5a_0^2\le1/4\). On the support of \(f_i\), \(C_5\ell_i g^4\le g^2/4\); hence
\(\mathbb E f_i(g)\le 1+C_6\ell_i\) by \(e^u-1\le u e^u\) and the bounded scalar integral of \(g^4 e^{g^2/4}\). The product in (10) is at most \(\exp(C_6 U_2)\). Thus by (9) and \(|e^z-1|\le e^{|z|}-1\), relative to the full Gaussian volume, the central integral error is bounded by \(e^{C_5W(y)+C_6U_2}-\Pr(G\text{ is central})\).

### The tails of the integral and local probability

The Gaussian probability that \(G\) is not central is at most
\[
                   e^{C_7D-c_7/\ell_*}+e^{C_7D-c_7\nu N}.
\]
Indeed \(\max_i|u_i|>a_0\) forces \(\|b\|>a_0/\sqrt{\ell_*}\), and \(s\|a\|>\delta_0\) forces \(\|b\|>c\sqrt{\nu N}\) by the lower eigenvalue bound on \(Q\). Use the exponential moment of \(\|G\|^2\) in both cases. On the part of the cube with \(s\|a\|\le\delta_0\) but some \(|u_i|>a_0\), use (6) and (1): the modulus of the product in (7) is at most \(e^{-c\|b\|^2}\), using \(\nu\asymp\lambda^2\) and the upper bound on \(Q\). Dividing its integral by the full Gaussian integral in \(b\) therefore costs at most \(e^{C_8D-c_8/\ell_*}\). On the rest of the cube, \(s\|a\|>\delta_0\), (1) and (6) give \(e^{-c\nu N}\) before normalizing by the Gaussian volume in \(a\). The logarithm of the reciprocal Gaussian volume is \(O(D\log(N s\lambda))\), which is \(o(\nu N)\) uniformly in \(\lambda\ge\lambda_0\): use \(D^2/N=o(1)\), \(s\le N^{C_0}\), and \(\log \lambda=O(\nu)\). Thus this part also costs at most \(e^{-c'N}\).

The Gaussian volume in \(a\) is \((2\pi\nu)^{-D/2}(\det Q)^{-1/2}\). Combining the central and tail bounds with (8) proves that, for every \(y\) with \(W(y)\le a_0^4\),
\[
 \frac{\Pr(AV=y)}
 {(2\pi\nu)^{-D/2}(\det Q)^{-1/2}e^{-y^{\mathsf T}Q^{-1}y/(2\nu)}}
     =1+O\!\left(W(y)+U_2+e^{C'D-c'/\ell_*}+e^{-c'N}\right).     \tag{11}
\]
The denominator here is a continuous density evaluated on integer points, not an assertion that integrating a step function is exact. Poisson summation and the lower eigenvalue bound on \(Q\) show its sum over \(\mathbb Z^D\) is \(1+O(e^{-cN})\). Indeed the nonzero dual error is at most \((1+C e^{-c\nu Ns^2})^D-1\).

Under \(Y\sim D_{\mathbb Z^D,\sqrt{2\pi\nu Q}}\), the real linear variable \(w_i(Y)\) is \(\sqrt{\ell_i}\)-sub-Gaussian by square completion and maximization of the shifted Gaussian sum at zero. Therefore
\(\mathbb E W(Y)\le C U_2\) and \(\Pr(W(Y)>a_0^4)\le C U_2\). Total variation can be integrated as the deficiency \( (1-P_Y/Q_Y)_+\) against the reference, where \(P_Y,Q_Y\) are the two masses. Bound it by 1 on the exceptional reference points, and by (11) elsewhere. This proves (3).

## 4. Consequences specific to the forward interface

**Strictly below uniform kernel smoothing.** If \(P\) is orthogonal projection onto the kernel, then \(\Lambda^*=P\mathbb Z^N\), by the projection-dual identity. On (2), all \(2N\) projections of the signed unit vectors are nonzero and distinct for large \(N\). Indeed a difference of two such vectors has support at most two, on which the orthogonal row-space projector has squared action bounded by \(2\ell_*\) times squared norm, by Cauchy–Schwarz. Each projected vector has length at most one. The nonzero dual mass of the kernel at width \(\lambda\) is therefore at least \(2N e^{-\pi\lambda^2}\), which diverges for fixed \(\lambda\), while (3) still holds. This is not a claim that all individual translated masses are flat.

**The uncalibrated comparison has a distinct cutoff.** For \(D\to\infty\) write \(t=\pi\lambda^2\) and put
\[
 \delta_\lambda=1-\frac{2\pi\nu}{\lambda^2}
    =2\pi\lambda^2\frac{\sum_k k^2 e^{-\pi\lambda^2 k^2}}
                            {\sum_k e^{-\pi\lambda^2 k^2}} .
\]
This exact identity follows by differentiating the scalar Poisson formula; as \(t\to\infty\), \(\delta_\lambda\sim4t e^{-t}\). If \(\sqrt D\,\delta_\lambda\to a\in[0,\infty]\), the distance of the actual image from the **width-parameter** ellipse \(D_{\mathbb Z^D,\sqrt{\lambda^2 Q}}\) tends to
\[
                         2\Phi(a/(2\sqrt2))-1                 \tag{12}
\]
with value 1 at \(a=\infty\). To justify the discrete-to-continuous step, scale the integer coordinates by the common factor \(\sqrt{2\pi}/(\lambda\sqrt{Ns^2})\) and jitter inside the resulting ordinary cubes. The continuous covariance eigenvalues for both comparison Gaussians are then uniformly bounded above and below by (1) and \(2\pi\nu/\lambda^2\asymp1\). A Gaussian density with such covariance changes in integrated absolute value by \(O(D/(\lambda s\sqrt N))=o(1)\) when replaced by its cube-center step density; use the log-density bound \(C(h\sqrt D\|x\|+h^2 D)\) at mesh \(h\), Gaussian exponential moments, and normalization, as in [the labeled spherical comparison](dyadic-gaussian-image-spherical-replacement.md), §4. Jitter preserves TV of the two discrete laws because rounding back is a left inverse.

After continuous whitening, the comparison is \(N(0,(1-\delta_\lambda)I_D)\) versus \(N(0,I_D)\). Its likelihood relative to the latter is
\((1-\delta_\lambda)^{-D/2}\exp[-\delta_\lambda\|G\|^2/(2(1-\delta_\lambda))]\).
For finite \(a\), the chi-square central limit theorem gives log-likelihood with limiting mean \(-a^2/4\) and variance \(a^2/2\); integrate its bounded overlap with 1. For infinite \(a\), the event \(\|G\|^2\le D(1-\delta_\lambda/2)\) separates the compared laws by Chebyshev's inequality. Together with (3) this proves (12). In particular
\[
 t=\tfrac12\log D+\log\log D+c
          \quad\Longrightarrow\quad
            d_{\rm TV}\longrightarrow 2\Phi(e^{-c}/\sqrt2)-1 .
\]
This is a total-variation statement for the actual forward image, rather than a kernel smoothing cutoff. At that window the displayed lower bound on nonzero kernel mass still diverges, since (2) gives \(D^2/N\to0\).

**Classical sampling of the replacement.** If \(A\), \(\lambda^2\) and the reference law are given with the usual binary data, the calibrated ellipse can be sampled classically to any requested extra TV precision. Compute \(Q\) by integer arithmetic and approximate \(\nu\) using the above rapidly convergent scalar Poisson sums. In the known \(\mathbb Z^D\) basis the Gram–Schmidt lengths in precision \((2\pi\nu Q)^{-1}\) are at most \(1/\sqrt{\lambda_{\min}(2\pi\nu Q)}\). The backward scalar Gaussian proposal followed by the positive shifted-theta correction in [the Gaussian stock certificate](ring-lwe-determinant-compatible-gaussian-stock.md), §§2–3, then has acceptance bounded away from zero (in fact it tends to 1). Scalar arithmetic, Gaussian sampling and truncation are polynomial in the input bits and the requested precision; a certified slightly perturbed \(\nu\) suffices by continuity with a polynomial-in-\(D\) relative precision budget. The sampler's extra precision does not change the approximation error (3). No lattice-kernel or unknown-preimage calculation, unknown observation, or decision oracle is required for the stipulated replacement law.

**Source comparison.** [Agrawal–Gentry–Halevi–Sahai, Theorem 2 and Lemma 10](https://iacr.org/archive/asiacrypt2013/82710350/82710350.pdf), [Kirshanova–Nguyen–Stehlé–Wallet, Theorem 4](https://eprint.iacr.org/2020/057.pdf), and [Albrecht–Felderhoff–Lai–Lapiha–Woo, §§4–5](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) connect a width-parameter-matched image to the smoothing of the kernel. They cover different matrices or guarantee stronger small errors. The present route uses a dimension-growing, variance-calibrated local Gaussian comparison with the explicit real-space and phase conditions (1) and the leverage condition (2). It bypasses smoothing **for this declared forward-TV interface**, not for every translated coset or every reduction, and it does not yield a negligible error at fixed width and arbitrary polynomial oversampling. It gives a matrix-dependent ellipse, not an independent spherical law unless another comparison is available. It is not a search or decision theorem for Ring-LWE or a replacement for an outer quantum step.

The small accompanying exact checker verifies the projection-frame, tilting cancellation, calibration normalization, and tilted scalar product algebra, not the asymptotic probability proof.
