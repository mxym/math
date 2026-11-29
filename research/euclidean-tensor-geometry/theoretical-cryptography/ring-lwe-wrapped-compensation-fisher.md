# The wrapped compensation exponent on a dyadic Ring-LWE torus

The compensation comparison in [LPR, Lemma 5.16](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf) and [PRSD, Lemma 7.2](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) draws a Gaussian auxiliary variable modulo the codifferent. The [unwrapped minimax exponent](https://github.com/mxym/math/blob/9b0d55bca895f101926c9da11f787baad95652a5/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-common-compensation-exponent.md) applies to the torus when wrapping loses negligible mass, but not automatically when wrapping is substantial. We settle a fixed-width wrapped regime on the dyadic cyclotomic torus. A small mixture of spherical widths is optimal, and its exponent is governed by a squared, scalar Fisher contraction. A single midpoint proposal can be strictly worse.

This is a statement about retaining probability on every event of a supplied auxiliary law. It gives neither an algorithm for Ring-LWE nor a lower bound for alternative reductions or for implementations.

## 1. Model and sharp exponent

Let \(n\to\infty\) through powers of two, \(m=n/2\). Use the \(n\) coefficient coordinates of the power basis, scaled so that the codifferent torus is \((\mathbb R/\mathbb Z)^n\). For \(K=\mathbb Q(\zeta_{2n})\) the trace metric is a common scalar on these coordinates; the lattice basis \((\zeta_{2n}^j/n)_{j=0}^{n-1}\) of the codifferent has Euclidean length \(n^{-1/2}\). Let \(B_j\) be the rank-two orthogonal projector on the \(j\)-th real canonical embedding plane, in those coordinates. For \(j=0,\ldots,m-1\), \(B_j\) has entries \((2/n)\cos((h-k)(2j+1)\pi/n)\). This follows from the real and imaginary parts of the odd-root Fourier matrix; in particular
\[
 B_iB_j=\boldsymbol 1_{i=j}B_j,\qquad
 \sum_jB_j=I,\qquad (B_j)_{hh}=1/m.
 \tag{1}
\]
In this notation \(C_\theta=\sum_j\theta_jB_j\), with \(\theta\in[-1,1]^m\), is the relative canonical covariance perturbation.

Fix a coefficient-coordinate standard deviation \(\sigma\in(0,\infty)\). Take \(\ell\) independent centered real Gaussians of covariance \(\sigma^2(I+uC_\theta)\), with common parameter \(\theta\) and \(0\le u<1\), and reduce each modulo the coefficient lattice. Call the batch law \(P_\theta\). Write \(N=n\ell\), and assume
\[
              \log N=o(n),\qquad (\log N)^4=o(\ell).
 \tag{2}
\]
Take a fixed \(a>0\), and optimize over arbitrary Borel probability measures \(Q\) on the batch torus, independently of \(\theta\), the quantity
\[
 {\cal B}_N=\sup_Q\,\inf_{\theta\in[-1,1]^m}
                  \inf_{A:\,P_\theta(A)\ge N^{-a}} Q(A).
\]
No requirement that \(Q\) factor over rows, places or coordinates is imposed.

For \(Z\) standard normal and \(Y=\sigma Z\bmod 1\), set
\[
 \psi=\big(\mathbb E[\mathbb E(Z\mid Y)^2]\big)^2,\qquad
 \gamma=\tfrac12\mathbb E[\mathbb E(Z^2-1\mid Y)^2].
\]
Both constants depend only on \(\sigma\) and lie in \((0,1)\). If \(Nu^2/\log N\to\lambda\in[0,\infty]\), then in the extended sense
\[
 \boxed{\quad\frac{-\log{\cal B}_N}{\log N}
         \longrightarrow a+\frac{\lambda\psi}{4}+\sqrt{a\lambda\psi}.\quad}
 \tag{3}
\]
For \(0<\lambda<\infty\), an equally weighted mixture over a uniform grid of \(O(\log N)\) spherical covariance values in \([\sigma^2(1-u),\sigma^2(1+u)]\) attains the exponent. Choose one grid value **once per batch**, and take all \(\ell\) rows independently at that value. The single midpoint proposal instead has sharp exponent
\[
                  a+\frac{\lambda\max(\psi,\gamma)}4+
                       \sqrt{a\lambda\max(\psi,\gamma)}.              \tag{4}
\]
For large enough fixed \(\sigma\), \(\gamma>\psi\), so the mixture is genuinely preferable in this sense.

In compensation units \(u=\delta/(2-\delta)\) for \(\delta=\alpha^2/\xi^2\). With canonical Gaussian squared-width midpoint \(\xi^2-\alpha^2/2\), the coefficient variance is \(n(\xi^2-\alpha^2/2)/(2\pi)\). Thus (3) describes the direct dyadic auxiliary comparison at fixed positive midpoint coefficient variance, where the shared ellipse specifies relative canonical variances. It does not fix a modulus or assess a cryptographic parameter set.

## 2. Wrapped covariance information

Use one row at spherical base covariance \(\sigma^2 I\), and call its law \(P_0\). For a symmetric \(D\), the score in relative covariance direction \(D\) is
\[
 S_D(y)=\tfrac12\,\mathbb E\big[ Z^{\mathsf T}D Z-\operatorname{tr}D\mid
                              \sigma Z\bmod\mathbb Z^n=y\big].
\]
The conditional-expectation description follows by differentiating the real Gaussian before wrapping, as also in [Cho and Jang, Proposition 2.1](https://arxiv.org/html/2610.37526v1#S2.SS1). At the spherical base the coordinates and their conditional lifts are independent, so
\[
 S_D=\tfrac12\sum_iD_{ii}\mathbb E[Z_i^2-1\mid Y_i]
            +\sum_{i<j}D_{ij}\mathbb E[Z_i\mid Y_i]\mathbb E[Z_j\mid Y_j].
\]
Every two distinct summands here have zero covariance by independence and centered scalar terms. Its variance is therefore
\[
 I(D)=\frac{\psi}{2}\operatorname{tr}(D^2)
                       +\frac{\gamma-\psi}{2}\sum_iD_{ii}^2.          \tag{5}
\]
For canonical directions the diagonal is constant. In particular the scalar direction \(I\) is Fisher orthogonal to \(C_\theta-\bar\theta I\), where \(\bar\theta=m^{-1}\sum_j\theta_j\).

For clarity on strictness, the circle density \(g_\sigma\) satisfies
\[
 \mathbb E(Z\mid Y)=-\sigma\,g'_\sigma/g_\sigma,\qquad
 \mathbb E(Z^2-1\mid Y)=\sigma^2 g''_\sigma/g_\sigma .
\]
These are not identically zero, by the nonzero first Fourier coefficient of the wrapped Gaussian, while the conditional variances are strictly positive because all periodic lifts have positive probability. This proves positivity and strict information loss by total variance. The constants vary continuously with \(\sigma>0\) by differentiating the locally uniformly convergent Fourier series and using positivity of the density. Writing \(b=e^{-2\pi^2\sigma^2}\), its leading nonconstant Fourier contribution is \(2b\cos(2\pi y)\). It gives
\[
       \mathbb E[\mathbb E(Z\mid Y)^2]\sim 8\pi^2\sigma^2 b^2,\qquad
       \gamma\sim16\pi^4\sigma^4 b^2\qquad(\sigma\to\infty).
\]
Consequently \(\psi\sim64\pi^4\sigma^4 b^4\), establishing the strict assertion in (4). These are statements about the constant as \(\sigma\) varies, not estimates uniform in a growing \(\sigma=\sigma_n\).

## 3. Uniform small-perturbation estimates

Here \(\sigma\) may range over a fixed compact positive interval and \(\|D\|_{\rm op}\) over a fixed bounded interval. Write \(P_{v,D}\) for one wrapped row of covariance \(\sigma^2(I+vD)\) and \(f_v=dP_{v,D}/dP_0\). For \(|v|\le 2u\) and \(nu^2=o(1)\), the following bounds are uniform:
\[
 \begin{split}
 \log\int f_v^{\,p}\,dP_0
   &=\tfrac12 p(p-1)v^2 I(D)+O_p(|v|^3 n^{3/2}),\\
 \|f_v-1\|_{2}&=O(|v|\sqrt n),\qquad
 \|f_v-1-vS_D\|_2=O(v^2 n).
 \end{split}                                                        \tag{6}
\]
The first assertion is for any fixed real \(p\), uniformly on compact \(p\)-intervals. Here and below \(L^p\) without an indicated reference uses \(P_0\).

We give details to control the dimension of the remainder, since a pointwise third-derivative bound would give a much weaker sample regime. Let \(g_v\) be the corresponding real Gaussian likelihood against the spherical real law. Diagonalize \(D\). The real \(\log\mathbb E g_v^p\) is a sum over eigenvalues of scalar Gaussian log moments, smooth and \(O_p(nv^2)\) with zero first derivative at \(0\). Indeed for eigenvalue \(d\) the factor is \((1+vd)^{-p/2}(1-pvd/(1+vd))^{-1/2}\). Since \(f_v=\mathbb E[g_v\mid Y]\), Jensen gives the same bound for wrapped powers \(p\le0\) or \(p\ge1\); intermediate powers are bounded above by one, and Cauchy–Schwarz with the reciprocal powers supplies boundedness below away from zero in all cases.

Under the true unwrapped law at \(v\), \(\partial_v\log g_v\) is one half of \(\sum_i d_i(1+vd_i)^{-1}(Z_i^2-1)\) for standard independent normals. Its fixed \(L^b\) norm is \(O_b(\sqrt n)\), by the chi-square moments (or their centered log moment on the \(1/\sqrt n\) scale). The next two derivatives have fixed \(L^b\) norms \(O_b(n)\), by the derivative formulas for the inverse covariance. Therefore \(A_k=(\partial_v^k g_v)/g_v\), for \(k=1,2,3\), has fixed \(L^b\) norm \(O_b(n^{k/2})\) under this law. For the wrapped density,
\[
         \frac{\partial_v^k f_v}{f_v}
             ={\mathbb E}_{v,D}[A_k\mid Y].
\]
The derivatives exist by differentiating the periodic summation at positive definite covariances; alternatively the unwrapped Gaussian derivatives have uniformly integrable domination on a local \(v\)-interval in each dimension. To pass the moment bounds through powers of \(f_v\), write
\(\int f_v^p\cdot dP_0=\mathbb E_{P_{v,D}}[f_v^{p-1}\cdot]\), use Hölder and the bounds for both signs of fixed powers of \(f_v\), then apply conditional Jensen. This bounds every term in the \(k\)-th derivative of \(\int f_v^p\) by \(O_p(n^{k/2})\) for \(k\le3\). The bounded reciprocal yields the same order for the third derivative of its logarithm. At zero the first derivative vanishes, and the second is \(p(p-1)I(D)\), because the first two derivatives of \(\int f_v=1\) vanish. This proves the first line of (6). Taking the \(L^2\) bounds for the first two derivatives of \(f_v\) by the same Hölder argument and integrating twice proves the second line.

We will also use the elementary exponential-tilting inference: if for some \(v_0>0\) a real variable \(T_N\) satisfies
\[
         \log {\mathbb E} e^{sT_N}/\log N
                          \longrightarrow s b_0+s^2v_0/2
\]
uniformly in the parameters being tested and for real \(s\) on compact intervals, then for \(z>0\) its upper-tail probability at \((b_0+z)\log N\) is \(N^{-z^2/(2v_0)+o(1)}\) uniformly. The upper bound is Chernoff. For the lower, tilt by \(s=(z+\epsilon)/v_0\); applying Chernoff under that tilt via the original log moments at \(s\pm t\) shows concentration between \((b_0+z)\log N\) and \((b_0+z+2\epsilon)\log N\), for any sufficiently small fixed \(t>0\). Undo the tilt on that interval and let \(\epsilon\downarrow0\). This proof does not use a relative Gaussian density approximation.

## 4. Achievability and the cost of one midpoint

Assume \(0<\lambda<\infty\), so (2) implies \(nu^2=O(\log N/\ell)=o(1)\). Let \(Q_t\) be the batch with spherical relative covariance \((1+ut)I\), for \(t\) in a grid on \([-1,1]\) of mesh at most \(1/\log N\). Against the component \(Q_t\) nearest \(\bar\theta\), the true relative direction is
\(D=(C_\theta-tI)/(1+ut)\), at spherical base \(\sigma\sqrt{1+ut}\). By (5) and (1),
\[
                   I(D)\le(\psi/2+o(1))n
\]
uniformly: the diagonal contribution beyond the contrast is \(O(n/(\log N)^2)\) and \(m^{-1}\sum_j(\theta_j-\bar\theta)^2\le1\). For the full log likelihood \(L=\log(dP_\theta/dQ_t)\), its log moment under \(P_\theta\) at \(s>0\) is the first line of (6) at \(p=s+1\), multiplied by \(\ell\). The remainder is \(O(\ell u^3 n^{3/2})=o(\log N)\), since \(\ell u^3 n^{3/2}=O((\log N)^{3/2}/\sqrt\ell)\). Thus uniformly the log moment divided by \(\log N\) is at most
\[
                          s(1+s)\lambda\psi/4+o(1).
\]
For any \(\epsilon>0\), Chernoff puts \(P_\theta(L>(\lambda\psi/4+\sqrt{a\lambda\psi}+\epsilon)\log N)=o(N^{-a})\). Integrating the likelihood on the remaining part of any admissible event gives the lower bound on its \(Q_t\)-mass. The mixture of the grid components loses at most a factor equal to the grid size, whose logarithm is \(o(\log N)\). This proves the achievable exponent in (3).

If only \(Q_0\) is used, formula (5) gives the uniform bound \(I(C_\theta)\le n\max(\psi,\gamma)/2\). It is attained by either a balanced sign pattern or the all-ones pattern, using (1) and \(m\) even for \(n\ge4\). The log-moment limit for that pattern is an equality from (6). Its likelihood upper tail at an exponent defined with \(0<a'<a\) has \(P_\theta\)-mass \(N^{-a'+o(1)}\) by exponential tilting, and its \(Q_0\)-mass is at most that times the inverse threshold likelihood. Sending \(a'\uparrow a\) proves (4).

## 5. Converse for every common proposal

Write \(D_j=B_j-I/m\) and let the score vector of a row at the spherical base be \(X=(S_{D_j}(Y))_{j=0}^{m-1}\). It sums to zero. By (5) its covariance under \(P_0\) is \(\psi(I-\mathbf1\mathbf1^{\mathsf T}/m)\). For each sign vector \(\tau\) with \(|\bar\tau|\le m^{-1/4}\), set \(D_\tau=\sum_j\tau_jD_j=C_\tau-\bar\tau I\). Equations (5)–(6), and \(I(D_\tau)=n\psi(1-\bar\tau^2)/2\), imply for a row under \(P_{u,C_\tau}\)
\[
 \begin{split}
 {\mathbb E} S_{D_\tau}&=u I(D_\tau)+O(u^2 n^{3/2}),\\
 {\rm Var}(S_{D_\tau})&= I(D_\tau)+O(u n^{3/2}+u^2 n^2).
 \end{split}                                                        \tag{7}
\]
For the mean, \(\mathbb E_0 S_{D_\tau}S_{C_\tau}=I(D_\tau)\) by Fisher orthogonality, and the \(L^2\) remainder is as in (6). For the second moment use Cauchy–Schwarz with \(\|f_u-1\|_2\) and the \(L^4(P_0)\) bound \(O(\sqrt n)\) of the score, which follows by conditional Jensen of the real Gaussian quadratic. The mean-square correction is \(O(u^2 n^2)\).

For \(h=u\sum_{b=1}^\ell X(Y_b)\), write \(S_\tau=\tau\cdot h\). The log moment of this score under its own planted \(P_\tau\) satisfies
\[
             \frac{\log{\mathbb E}_\tau e^{sS_\tau}}{\log N}
                     =s\lambda\psi/2+s^2\lambda\psi/4+o(1),
 \tag{8}
\]
uniformly for bounded \(s\) and the stated signs. To justify the expansion past (7), the centered real quadratic of a direction of bounded operator norm has fixed \(L^p\) norm \(O_p(\sqrt n)\) and log moment \(O(nt^2)\) for small \(t\), by diagonalization. Conditional Jensen gives those moment bounds for the wrapped score at \(P_0\). Under \(P_\tau\) the corresponding \(L^p\) norms stay \(O_p(\sqrt n)\) by Hölder and the bounded positive power moments of \(f_u\) used in (6). The exponential moments of \(s u|S_{D_\tau}|\) are uniformly bounded by Hölder and the same real-quadratic log moment \(O_s(nu^2)=o(1)\). Taylor with the exponential remainder in the row score then has error \(O_s(u^3 n^{3/2})\), and multiplication by \(\ell\) gives (8).

A common pointwise cover needs a norm bound on \(h\), not an approximate joint Gaussian distribution. We claim, uniformly in the corner laws (even without the balance restriction), for every fixed \(\epsilon,L>0\),
\[
 P_\tau\{\|h\|^2>(\lambda\psi/2+\epsilon)\log N\}=O(N^{-L}).
 \tag{9}
\]
Indeed, for any coefficient vector \(v\) of norm one, \(v\cdot X\) is the score of \(\sum_j v_jD_j\), whose Frobenius norm is at most \(\sqrt2\). Its fixed \(L^4(P_0)\) norm is uniformly bounded and all the individual \(X_j\)'s have uniformly bounded exponential moments at some fixed small positive order, by the real quadratic formula and conditional Jensen. From \(\|f_u-1\|_2=O(u\sqrt n)\), the planted mean vector of a row has norm \(O(u\sqrt n)\), its uncentered second moment is bounded in operator norm, and its trace is at most \(m\psi+O(m u\sqrt n)=m\psi+o(n)\).

By Hölder the one-coordinate exponential tails persist under \(P_\tau\). Clip an entire score vector to zero when any coordinate exceeds \(C_L\log N\) in absolute value; all \(\ell\) rows are unchanged with probability \(1-O(N^{-L-2})\) by a union bound with sufficiently large \(C_L\). The mean change in each row is at most \(O(\sqrt n\,N^{-(L+2)/2})\) by Cauchy–Schwarz (the tail exponent can be made arbitrarily large). Clipping can only decrease the uncentered second-moment quadratic form. For the Euclidean norm \(Z_*\) of the sum of the centered, clipped independent score vectors, the expectation is at most \(\sqrt{\ell(m\psi+o(n))}\). Apply [Bousquet, Theorem 2.3](https://www.numdam.org/item/CRMATH_2002__334_6_495_0/) to the scalar products with a countable dense set of unit vectors. Each centered scalar product has bounded variance, and its absolute envelope is \(b_n=O(\sqrt n\log N)\). The theorem, scaled by \(b_n\), gives tail at most \(e^{-x}\) above the expectation plus \(O(\sqrt{x(\ell+b_n\mathbb E Z_*)}+b_n x)\). At \(x=(L+2)\log N\) this deviation is \(o(\sqrt{\ell n})\): the three relative terms are bounded by constants times \(\sqrt{\log N/n}\), \((\log N)/\ell^{1/4}\) and \((\log N)^2/\sqrt{\ell}\). The total uncentered mean is \(O(\ell u\sqrt n)=o(\sqrt{\ell n})\), since \(\ell u^2=O(\log N/n)\). Reintroducing the negligible clipping error and multiplying by \(u\) proves (9).

Let \(\Lambda=\lambda\psi\), fix \(0<a'<a\), and take the family of events
\[
        A_\tau=\{\|h\|^2\le(\Lambda/2+\epsilon)\log N,\ 
                    S_\tau\ge(\Lambda/2+\sqrt{a'\Lambda})\log N\}
\]
indexed by the near-balanced signs. Equations (8)–(9) and exponential tilting give \(P_\tau(A_\tau)=N^{-a'+o(1)}\) uniformly. For any fixed observed point, the \(h\)-coordinates are just real numbers. Unconditioned random signs give a Rademacher log moment bounded by \(s^2\|h\|^2/2\). Conditioning on near-balance costs a factor \(1+o(1)\), since the discarded prior probability is at most \(m^{-1/2}\) by Chebyshev. Thus the pointwise fraction of these events containing this observation is at most
\[
          (1+o(1))N^{-(\Lambda/2+\sqrt{a'\Lambda})^2/(\Lambda+2\epsilon)}.
\]
Integrate this bound over any \(Q\), even if singular, then choose one event meeting it. Taking \(\epsilon\downarrow0\) and \(a'\uparrow a\) yields the converse in (3). For \(\lambda=0\), the upper comparison above with a fixed large Chernoff parameter and an arbitrarily small positive logarithmic threshold applies, and a partition of the atomless spherical law into \(\lfloor N^a\rfloor\) equal pieces supplies the converse. For \(\lambda=\infty\), restrict to a nested sub-box with any fixed finite positive scaled width; its exponent diverges as that choice grows.

## 6. Scope

The full-covariance wrapped score and fixed-dimensional Fisher regularity were studied by Cho and Jang, cited above. Neither that local metric result nor the earlier unwrapped compensation exponent yields the probability-transfer result on this dimension-growing torus. Here the distinction between the one common width and the growing number of canonical variance contrasts matters: the former can be covered by a subpolynomial number of spherical proposals, while the latter enforce (3). The result is limited to fixed positive midpoint coefficient variance, dyadic orthogonal coefficient geometry, the sample scales (2), and the universal-event auxiliary criterion. It does not imply that the same exponent holds for arbitrary oracles, other number fields, a growing \(\sigma\), or an alternative Ring-LWE proof. It yields neither a search algorithm nor a new worst-case to decision reduction.

The companion script checks the exact covariance algebra and finite approximations of the scalar Fisher factors on generated real examples. No precision or asymptotic claim rests on those numerical fixtures.
