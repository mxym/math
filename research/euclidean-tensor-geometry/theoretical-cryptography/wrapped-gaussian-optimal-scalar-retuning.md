# Balanced wrapped-Gaussian profiles: the second harmonic survives optimal scalar retuning

We compare two fully specified forward laws. A list of balanced width profiles induces a mixture of product wrapped Gaussians. What is its distance from the best product with one common width? The answer separates a profile-list effect from a marginal-shape effect. Averaging the widths produces a first-harmonic error; fitting the first harmonic instead removes that error, but can leave an order-one second-harmonic error. This second effect is absent on grids of sizes two and three. No parameter recovery, search problem, or protocol is involved.

## 1. Setting and main result

All logarithms are natural. Write \(U_q\) for uniform measure on \(\{0,1/q,\ldots,(q-1)/q\}\) when \(2\le q<\infty\), and Haar measure on the circle when \(q=\infty\). Grid points are taken mod 1. For \(t>0\) define the positive probability density relative to \(U_q\) by
\[
 p_t(x)=\frac{\sum_{k\in\mathbb Z}e^{-tk^2}e^{2\pi i kx}}{Z_q(t)},
 \qquad
 Z_q(t)=\begin{cases}\sum_{\ell\in\mathbb Z}e^{-tq^2\ell^2},&q<\infty,\\1,&q=\infty.\end{cases}
\tag{1}
\]
On a finite grid this is **exactly** the pushforward of the centered integer Gaussian with mass proportional to \(e^{-\pi j^2/s^2}\) under \(j\mapsto j/q\bmod 1\), with \(s^2=q^2t/\pi\). This follows by periodizing the Gaussian on the numerator, not by approximating a grid sample by an integral. In particular for dyadic \(n\) it describes independent integer Gaussian coefficients reduced in the additive coefficient coordinates of \((\mathbb Z/q)[X]/(X^n+1)\). Ring multiplication does not enter the model. Neither \(q\) nor the profile list refers to a protocol.

Let \(n\) be even, \(t=t_n\to\infty\), and \(0<\theta=\theta_n\le T\) for any fixed \(T<\infty\). The grid \(q=q_n\) may vary arbitrarily. Let
\[
 \bar p=(p_{t+\theta}+p_{t-\theta})/2,\qquad
 g=(p_{t+\theta}-p_{t-\theta})/(2\bar p),\qquad
 \sigma^2=\mathbb E_{\bar p}g^2,\qquad v=\sqrt n\,\sigma.
\]
Here and below \(\mathbb E_p\) means expectation under the indicated density. Put
\[
 h(x)=\tfrac12\log(1-x^2)+x\,\operatorname{arctanh}x,\qquad
 I=\mathbb E_{\bar p}h(g).
\tag{2}
\]
Draw a list \(\mathcal C\) of \(M=M_n\) independent uniform balanced vectors from \(\{a\in\{-1,1\}^n:\sum_i a_i=0\}\). Repeats are allowed. Fix the list, and define \(P_{\mathcal C}\) by uniformly averaging the \(M\) product laws \(\prod_i p_{t+\theta a_i}\). The assertions below concern the distance for a typical **fixed list**, not the distance of the ensemble-averaged density. Assume \(v\to\infty\) and
\[
 (nI-\log M)/v\ \longrightarrow c\in\mathbb R,\qquad \alpha=\Phi(-c).
\tag{3}
\]
In particular \(M\to\infty\). This is the exact centering; replacing \(I\) by \(\sigma^2/2\) need not preserve this window.

For \(j=1,2\) write \(\psi_j(x)=2\cos(2\pi j x)\), and \(\beta_j=\|\psi_j\|_{L^2(U_q)}^2\). For \(j=1\), \(\beta_1=4\) on \(q=2\) and \(2\) otherwise. For \(q\ge4\) or \(q=\infty\), \(\psi_1,\psi_2\) are centered and orthogonal; \(\beta_2=4\) at \(q=4\), and \(2\) otherwise. Write \(\rho=e^{-t}\) and define
\[
 B=\rho(\cosh\theta-1),\qquad
 A=\rho^4\bigl[\cosh(4\theta)-(\cosh\theta)^4\bigr]
   =\rho^4\sinh^2\theta(6+7\sinh^2\theta).
\tag{4}
\]
The two scales are \(u_1=\sqrt{n\beta_1}\,B\) and \(u_2=\sqrt{n\beta_2}\,A\), with \(u_2=0\) by definition if \(q=2,3\). For \(0\le u<\infty\) let
\[
 {\cal F}_\alpha(u)=\mathbb E(1-\alpha e^{uZ-u^2/2})_+,\qquad Z\sim N(0,1).
\tag{5}
\]
It is continuous increasing, strictly so for \(0<\alpha<1\), with \({\cal F}_\alpha(0)=1-\alpha\) and \({\cal F}_\alpha(\infty)=1\). For example the increasing property follows by conditional Jensen along the exponential Brownian martingale, strictly because its conditional law can cross the positive-part kink. The endpoints follow by bounded convergence.

**Theorem.** Under (3), in probability over the list:
1. \(\mathrm{TV}(P_{\mathcal C},\bar p^{\otimes n})\to1-\alpha\).
2. If \(u_1\to\tau_1\in[0,\infty]\), then \(\mathrm{TV}(P_{\mathcal C},p_t^{\otimes n})\to {\cal F}_\alpha(\tau_1)\).
3. Let \(t_*\) be the large-\(t\) solution of \(\mathbb E_{p_{t_*}}\psi_1=\mathbb E_{\bar p}\psi_1\). If \(u_2\to\tau_2\in[0,\infty]\), then
\[
 \mathrm{TV}(P_{\mathcal C},p_{t_*}^{\otimes n})\ \longrightarrow\
 {\cal F}_\alpha(\tau_2),
 \qquad
 \inf_{\widetilde t>0}\mathrm{TV}(P_{\mathcal C},p_{\widetilde t}^{\otimes n})
 \ \longrightarrow\ {\cal F}_\alpha(\tau_2).
\tag{6}
\]
The infimum allows choosing \(\widetilde t\) after the list is fixed. If \(q=2,3\), then \(\bar p=p_{t_*}\) exactly. In all cases
\(\sigma^2=(\rho\sinh\theta)^2(\beta_1+O_T(\rho))\), uniformly in \(q\) and even as \(\theta\downarrow0\).

As one separation, take fixed \(\theta>0\), \(q\ge4\) or the circle, and \(\rho=n^{-a}\) with \(1/8<a<1/2\). Then (3) is feasible, using \(M=\lceil\exp(nI-cv)\rceil\). The mean-time reference has limiting TV 1, while the best scalar width has limiting TV \(\Phi(c)\). At \(a=1/8\) the best width instead has a nonzero second-harmonic scale \(u_2\), with a strictly larger TV limit. For \(0<a<1/8\), even the best width gives TV tending to 1. Grids \(q=2,3\) do not have that second transition.

## 2. A balanced-profile likelihood lemma

We prove slightly more than part 1: writing \(Q=\bar p^{\otimes n}\) and \(L_{\mathcal C}=dP_{\mathcal C}/dQ\), we show \(L_{\mathcal C}\to\alpha\) in joint probability under \(Q\) and the list. The argument applies on arbitrary one-coordinate spaces, and only uses \(\mathbb E_{\bar p}g=0\), \(\sup|g|\le K\sigma\to0\), \(v\to\infty\), and (3).

Fix the observation \(x\), write \(g_i=g(x_i)\), and let \(L_a(x)=\prod_i(1+a_i g_i)\). If the signs were independent fair, averaging this likelihood would give 1. Tilting fair signs by \(L_a\) instead gives independent signs \(S_i\) of means \(g_i\). Write \(B_0=\{\sum_i S_i=0\}\), \(\pi_x\) for this independent tilted law, and \(\pi_0\) for fair signs. For the balanced sign average and the tilted balanced posterior we therefore have exactly
\[
 D(x):=\mathbb E_{a\ {\rm balanced}}L_a(x)=\frac{\pi_x(B_0)}{\pi_0(B_0)},
 \qquad
 \mathbb E_{a\ {\rm balanced}}L_a(x)\,1_E=D(x)\pi_x(E\mid B_0).
\tag{7}
\]
The latter identity is for any event \(E\) of signs at fixed \(x\).

We verify a conditional local-normal statement:
\[
 D\to 1,\quad
 {\cal L}_{\pi_x}\bigl((\log L_S-nI)/v\mid B_0\bigr)
   \ \Longrightarrow\ N(0,1)
 \quad\text{in }Q\text{-probability}.
\tag{8}
\]
Let \(b_i=\operatorname{arctanh}g_i\), \(m_x=\sum_i h(g_i)\).
The exact log likelihood is \(m_x+\sum_i b_i(S_i-g_i)\). Since the \(g_i\) are independent under \(Q\), bounded by \(K\sigma\), and centered, we have
\[
 \frac{\sum_i g_i}{\sqrt n}=o_{\mathbb P}(1),\quad
 \frac{\sum_i g_i^2}{n\sigma^2}\to1,\quad
 \frac{m_x-nI}{v}=o_{\mathbb P}(1).
\tag{9}
\]
For the third estimate, \(h(g)=O(\sigma^2)\), so its normalized sum has variance \(O(\sigma^2)\). Similarly \(\sum_i b_i^2(1-g_i^2)/v^2\to1\). The off-diagonal normalized covariance
\(\sum_i b_i(1-g_i^2)/(\sqrt n v)\) is \(o_{\mathbb P}(1)\): its numerator is \(\sum_i g_i+O(n\sigma^3)\), and the normalized first term is \(O_{\mathbb P}(n^{-1/2})\). The sign-sum normalized variance is \(1-o(1)\).

To obtain the conditional statement, for \(z\in\mathbb R\) use Fourier inversion of the even-integer sign sum. The numerator of its characteristic function centered at \(m_x\) is
\[
 \mathbb E_{\pi_x}\!\left[
  e^{iz\sum_i b_i(S_i-g_i)/v}1_{B_0}\right]
  =\frac{1}{\pi}\int_{-\pi/2}^{\pi/2}
     \mathbb E_{\pi_x}e^{i\vartheta\sum_i S_i+
                   iz\sum_i b_i(S_i-g_i)/v}\,d\vartheta .
\tag{10}
\]
Under \(\vartheta=y/\sqrt n\), for fixed \(y,z\) the integrand tends in \(Q\)-probability to \(e^{-(y^2+z^2)/2}\). Indeed the individual centered phases are \(O((|y|+|z|)/\sqrt n)\); the sum of third absolute moments is \(O((1+|y|+|z|)^3/\sqrt n)\), and the means and variances follow (9). For domination, the \(i\)th factor has modulus at most
\(\exp(-\frac12(1-g_i^2)\sin^2(\vartheta+zb_i/v))\).
As \(|zb_i/v|\le C_K|z|/\sqrt n\), on the whole integration domain, when \(|y|\ge 2C_K|z|+1\), this gives an integrable bound \(e^{-c_0 y^2}\) on the product for all large \(n\). Indeed \(|\vartheta+zb_i/v|\) is at least \(|\vartheta|/2\), at most \(2\pi/3\), so its sine has absolute value bounded below by a constant times \(|\vartheta|\). On the remaining fixed \(y\)-interval the modulus is at most 1. Along any subsequence choose a further subsequence with (9) almost surely and apply dominated convergence. At \(z=0\), (10) gives the same asymptotic mass \(\sqrt{2/\pi}/\sqrt n\) as for fair signs. Division and the characteristic-function continuity theorem now give (8). As \(\mathbb E_QD=1\), convergence \(D\to1\) also holds in \(L^1(Q)\). A separate finite bound makes the approximation by the product explicit:
\[
 \mathbb E_Q(D-1)^2
   =\sum_{k=1}^{n/2}\sigma^{4k}\,
       \frac{\binom{n/2}{k}^2}{\binom{n}{2k}}
   \le \frac{\sigma^4}{1-\sigma^4}.
\tag{8a}
\]
To see this, expand the product \(L_a\) in monomials \(\prod_{i\in J}g_i\), orthogonal in \(L^2(Q)\). The common balanced-sign coefficient on subsets of cardinality \(j\) is the coefficient of \(z^j\) in \((1+z)^{n/2}(1-z)^{n/2}\), divided by \(\binom nj\). The odd coefficients vanish. Vandermonde gives \(\binom{n/2}{k}^2\le\binom n{2k}\). This bound is for the ensemble mean only; the fixed-list window needs the truncations below.


Choose \(\delta\to\infty\) with \(\delta=o(v)\) and split the list likelihood into \(L_a\le M e^{-\delta}\), \(M e^{-\delta}< L_a\le M e^\delta\), and \(L_a>M e^\delta\). Given \(x\), the independent list entries give conditional variance at most \(e^{-\delta}D(x)\) for the average of the first pieces. Their conditional mean tends to \(\alpha\) in \(Q\)-probability by (7), (8), and (3). The middle pieces have joint expected average \(o(1)\) by the same posterior statement, since the interval width on the standardized scale tends to zero, and \(D\) is uniformly integrable. The chance of any last piece under the joint law is at most \(e^{-\delta}\), by a union bound and \(\mathbb E_Q L_a=1\) for every fixed \(a\). This proves joint convergence in probability. Taking expectations of the bounded \((1-L_{\mathcal C})_+\) proves part 1 in probability over the list.

A useful consequence is the following transfer. If a comparison product \(R=r^{\otimes n}\) satisfies \(r>0\) and \(w=\bar p/r-1\) has \(\mathbb E_r w^2 = s_n^2\), \(\|w\|_\infty=O(n^{-1/2})\), \(n s_n^2\to u^2<\infty\), then
\[
 \mathrm{TV}(P_{\mathcal C},R)\ \longrightarrow\ {\cal F}_\alpha(u)
 \quad\text{in probability over the list}.
\tag{11}
\]
Indeed, under \(R\), \(\log(dQ/dR)\Rightarrow uZ-u^2/2\): the Taylor remainder is \(o(1)\), the sum of squares concentrates, and the triangular-array CLT applies for \(u>0\) (variance suffices at zero). The reverse second moment is bounded:
\(\mathbb E_Q(dR/dQ)^2=(\mathbb E_r(1+w)^{-1})^n\le e^{O(n s_n^2)}\).
Thus the previous joint convergence of \(L_{\mathcal C}\) holds also under \(R\), with the list independent of the base. Replace \(L_{\mathcal C}\) by \(\alpha\) in \((1-L_{\mathcal C}\,dQ/dR)_+\): the expectation of the absolute error under the joint law tends to zero by tightness of \(dQ/dR\) and boundedness of the function. The integral with \(\alpha\) in its place is deterministic and converges by the normal limit. This proves (11); no joint independence between the common shift and a likelihood statistic is assumed.

## 3. Uniform grid expansion and optimality of the first-moment fit

Write \(p[\xi]=p_{-\log\xi}\), \(0<\xi<1\). For \(q\ge4\) or the circle, (1) gives
\[
 p[\xi]=1+\xi\psi_1+\xi^4\psi_2+R_\xi,\qquad
 \|(\xi\partial_\xi)^jR_\xi\|_\infty=O(\xi^9),\quad j=0,1,2.
\tag{12}
\]
The bounds are uniform over these grids for \(\xi\le1/2\). For the numerator, differentiate the absolutely convergent tail of modes \(|k|\ge3\); a derivative produces a factor \(k^2\). For the denominator the only nonconstant modes have \(|k|\ge q\), so the same bounds hold with \(\xi^{16}\) in place of \(\xi^9\). At \(q=2,3\) it suffices to use \(p[\xi]=1+\xi\psi_1+O(\xi^4)\), with the same two derivative bounds on the remainder. (For \(q=2\) the raw second harmonic is constant and normalization removes it.) In all cases \(\partial_\xi p[\xi]=\psi_1+O(\xi^3)\), uniformly. A symmetric average of a remainder at \(t\pm\theta\) differs from its middle value by \(O_T(\theta^2)\) times its uniform second heat-time derivative. The same principle applies to the evaluation at \(\xi=\rho\cosh\theta\) since \(\log\cosh\theta=O_T(\theta^2)\).

For the residual channel, subtracting the two first harmonics gives \(g=-\rho\sinh\theta\,(\psi_1+O_T(\rho))\) uniformly; the first derivative estimate ensures the remainder retains a factor \(\theta\). Also \(\bar p=1+O_T(\rho)\). Hence the variance assertion follows, as does the bounded score condition of §2. It also gives \(\rho\sqrt n\to\infty\) under the assumptions, and \(I=\sigma^2/2+O(\sigma^4)\).

Put \(m_1(\xi)=\int\psi_1 p[\xi]\,dU_q\). For small \(\xi\) its derivative is \(\beta_1+O(\xi^3)\). It is zero at \(\xi=0\), and the arithmetic mean of \(m_1(\rho e^{\pm\theta})\) belongs to this small monotone range. This proves existence and uniqueness of the broad calibration \(\xi_*=e^{-t_*}\), with \(\xi_*\asymp_T\rho\). For \(q=2,3\) even densities with total mass 1 have a single free nonconstant coordinate, hence \(\bar p=p[\xi_*]\). At \(q\ge4\) or on the circle the rough choice \(r=\rho\cosh\theta\) removes the first mode. By (12) and the symmetric average estimates,
\(\bar p-p[r]=A\psi_2+O_T(\rho^9\theta^2)\).
Project on \(\psi_1\) and use the derivative of \(m_1\) to get \(|\xi_*-r|=O_T(\rho^9\theta^2)\); the derivative bound for \(p[\xi]\) now gives
\[
  \bar p-p[\xi_*]=A\psi_2+O_T(\rho^9\theta^2).
\tag{13}
\]
Separately the original mean-time reference satisfies
\[
 \bar p-p[\rho]=B\psi_1+O_T(\rho^4\theta^2)
\tag{14}
\]
on every grid. These estimates are relative in the following sense: \(A\asymp_T \rho^4\theta^2\) and \(B\asymp_T \rho\theta^2\), even if \(\theta\) tends rapidly to zero. Division by a comparison density \(1+o(1)\) when the scales are bounded does not change the limiting normalized variance. Equations (13), (14) and (11) therefore give the finite-scale limits for the original and calibrated comparisons, with \(\beta_2=4\) properly including the Nyquist second mode at \(q=4\).

Here are the details ruling out a better scalar width. First, \(m_1(e^{-\widetilde t})\to0\) implies \(\widetilde t\to\infty\), uniformly over the grids. On the circle \(m_1=2e^{-\widetilde t}\). On a grid, its Fourier numerator is nonnegative and includes the first coefficient, so it is bounded below uniformly when \(\widetilde t\) stays in a compact positive interval (the denominator is bounded by \(Z_2(\widetilde t)\)). At small time use the exact integer-Gaussian representation (1): for \(Y=J/q\) in that representation, \(\mathbb E Y^2\le \widetilde t/(2\pi^2)\). To see the bound, put \(b=\pi^2/(q^2\widetilde t)\) and differentiate \(\sum_j e^{-bj^2}=\sqrt{\pi/b}\sum_k e^{-\pi^2k^2/b}\) in \(b\); the second factor is increasing, giving \(\mathbb E J^2\le1/(2b)\). Then \(m_1\ge 2(1-\widetilde t)\) by \(1-\cos u\le u^2/2\). This proves the asserted uniformity.

For each proposed \(\xi=e^{-\widetilde t}\) set
\[
 d=\sqrt n\,\frac{m_1(\xi_*)-m_1(\xi)}{\beta_1}.
\tag{15}
\]
For any bounded interval of \(d\), all these references are in the broad region uniformly. The inverse of \(m_1\) there has uniformly bounded derivative; since \(\rho\sqrt n\to\infty\), the entire fixed interval of \(d\) is available for large \(n\), and \(\xi_*-\xi=(d+o(1))/\sqrt n\) uniformly. If \(u_2\) stays bounded, (12) and (13), or exact calibration at \(q=2,3\), imply
\[
 n\,\mathbb E_{p[\xi]}(\bar p/p[\xi]-1)^2
   =u_2^2+\beta_1 d^2+o(1)
\tag{16}
\]
with \(\|\bar p/p[\xi]-1\|_\infty=O(n^{-1/2})\) on each such interval. In (16) the two leading modes are orthogonal, and no second mode is included on \(q=2,3\).
For any fixed \(d\), (11) gives the appropriate limit (or the formula with an \(o_{\mathbb P}(1)\) error if \(\beta_1\) varies, by subsequences). This holds uniformly on each bounded interval: the products \(p[\xi]^{\otimes n}\) are uniformly Lipschitz in \(d\) in TV there. One can see this from the uniform derivative and density lower bound, a one-coordinate squared Hellinger bound \(C|\xi-\xi'|^2\), and its product amplification by at most \(n\). A finite net and continuity of (5) give the claim. By monotonicity of (5), the limit is minimized at \(d=0\).

Finally, for \(|d|\ge D\), the expectation of the statistic \(\sum_i\psi_1(x_i)\) differs between \(P_{\mathcal C}\) and \(p[\xi]^{\otimes n}\) by at least \(\beta_1 D\sqrt n\). Its variance under either law is at most \(4n\): under each profile coordinates are independent and the mean of the sum is the same for every balanced profile, so mixing adds no variance to that sum. The event placing the sum on one side of the midpoint of the means yields TV at least \(1-32/(\beta_1^2 D^2)\), deterministically in the list. This proves the compact restriction needed for (6) at finite \(\tau_2\). It also proves the divergent mean-time case using (14).

If \(u_2\to\infty\), only \(q\ge4\) or the circle eventually occurs. For \(|d|\le D\), the expectation gap in \(\sum_i\psi_2(x_i)\), divided by \(\sqrt n\), is \(\sqrt n\,\beta_2 A(1+o(1))+O_T(D\rho^3)\) uniformly by (13) and \(\partial_\xi\int\psi_2 p[\xi]\,dU_q=O(\xi^3)\). The variance is again at most \(4n\). Its midpoint event gives TV tending to 1 uniformly on this bounded \(d\) range. Outside the range the first moment bound applies; let \(D\to\infty\). This proves (6) also at \(\tau_2=\infty\).

## 4. Prior scope and limits

The likelihood step uses the soft-covering viewpoint. [Cuff, *Soft Covering with High Probability*, Thm. 2](https://arxiv.org/pdf/1605.06396) proves a normal-rate achievability statement for an i.i.d. random code over a fixed finite-alphabet channel. [Yagli and Cuff, *Exact Exponent for Soft Covering*, Defs. 19–20, Lem. 2 and Thm. 2](https://arxiv.org/pdf/1801.00714) use the same constant-composition ensemble and prove concentration and the fixed-channel, fixed-excess-rate exponent relative to the ensemble output, which is not a product in general. We do not claim either ensemble or the likelihood cutoff as new. The content here is the local balanced posterior calculation for vanishing channel separation, convergence of the actual likelihood in base probability, and its use to compare, including optimization over, mismatched spherical references across all circular grids. [Jammalamadaka et al., *A General Approach for Obtaining Wrapped Circular Distributions via Mixtures*, §4](https://jammalam.faculty.pstat.ucsb.edu/html/Some%20Publications/2017_Wrapped%20CDs%20via%20Mixtures_Sankhya.pdf) treats wrapped scale-mixtures and their Fourier descriptions; our optimization concerns a product of marginals at a growing dimension and a fixed typical list rather than a single circular fit. The earlier [unwrapped covariance-profile calculation](https://github.com/mxym/math/blob/d674e0fef5446a3f5b730c59f4c27a0071b91096/research/euclidean-tensor-geometry/theoretical-cryptography/gaussian-covariance-mixture-window.md) derives a related profile-window expression via Gaussian determinant moments; that expression alone does not give the nonlinear harmonic error after optimal retuning on a grid, or cover the balanced-list small-channel argument here.

All profile widths and the construction of the reference are supplied. This is an asymptotic distribution comparison, not an algorithm to infer a hidden profile and not a conclusion about general Ring-LWE, a secret-bearing experiment, or any scheme. No efficiency in sampling the exponentially large list, no conclusion for structured deterministic profile families, and no sharper finite-dimensional errors are claimed.
