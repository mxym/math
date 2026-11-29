# Log-depth negacyclic Gaussian products: a first-order density law and stable coordinate geometry

Consider \(L+1\) independent standard real Gaussian coefficient vectors of length \(d=2N\). Multiply them as polynomials in \(\mathbb R[x]/(x^d+1)\), divide by \(d^{L/2}\), and keep \(k\) prescribed distinct coefficients, ordered by a supplied list \(S_d\). Here \(k\) is fixed, \(L=L_d\to\infty\), and \(d\to\infty\) through even integers. Denote the output by \(X_d\). These are fully specified **forward** laws, not unknown-input inference or an assertion about integer samples or cryptographic schemes.

We obtain the joint TV limit at the transition, its first-order density correction, and a stable multivariate TV limit past the transition. The first-order term is a compensated integral of Gaussian covariance jumps, retaining coordinate geometry that is absent from the limiting Gaussian.

## 1. Statement

Put \(\theta_j=(2j+1)\pi/d\), \(0\le j<N\), and let \(P_j\) be the real symmetric matrix on \(S_d\) with entries \((P_j)_{uv}=\cos((u-v)\theta_j)\). We view it as a \(k\times k\) matrix in the chosen order. The \(P_j\)'s are positive semidefinite, of trace \(k\), and \(N^{-1}\sum_j P_j=I\). Write
\[
 \xi_d=N^{-1}\sum_j\delta_{P_j}.
\]
When needed assume \(\xi_d\Rightarrow\xi\); it suffices to work along any convergent subsequence. The space of these marks is compact and \(\int P\,d\xi(P)=I\).

Let \(E\) be mean-one exponential, \(S_L=\sum_{\ell=1}^L\log E_\ell\), and let \(\mathbb P_t\) denote the tilt of the \(L\)-sample law by \(e^{tS_L-L\lambda(t)}\), with
\[
 \lambda(t)=\log\Gamma(1+t),\qquad
 a=\lambda'(1)=1-\gamma,\qquad
 v=\lambda''(1)=\pi^2/6-1,\qquad
 x_d=\frac{\log N-La}{\sqrt{Lv}}.
\]
Here \(\gamma\) is Euler's constant and \(\lambda(1)=0\). Write \(\varphi_C\) for the centered Gaussian density with positive definite covariance \(C\).

**Transition and first-order TV.** If \(x_d\to x\in\mathbb R\cup\{+\infty\}\), then
\[
  X_d\ \longrightarrow\ N(0,\Phi(x)I)\quad\text{in TV}.          \tag{1}
\]
If \(x_d\to-\infty\), \(X_d\to0\) in probability and its distance to any fixed nondegenerate Gaussian tends to one. In the finite window \(x\in\mathbb R\), put
\[
 \tau_d=\mathbb P_1(S_L\le\log N),\quad
 \tau=\Phi(x),\quad
 \epsilon_d=\frac{\phi(x_d)}{\sqrt{Lv}},
\]
where \(\Phi,\phi\) are the standard normal cdf and density. If \(\xi_d\Rightarrow\xi\), then for the density \(p_d\) of \(X_d\),
\[
 \left\|\epsilon_d^{-1}\bigl(p_d-\varphi_{\tau_d I}\bigr)
                -\mathcal G_{\tau,\xi}\right\|_1\longrightarrow0,
 \quad
 \mathcal G_{\tau,\xi}
   =\int\!\int_0^\infty
       \bigl(\varphi_{\tau I+yP}-\varphi_{\tau I}
                     -y\,{\bf1}_{y\le1}D\varphi_{\tau I}[P]\bigr)
                     \frac{dy}{y^2}\,d\xi(P).                 \tag{2}
\]
Here \(D\varphi_C[P]\) is the first covariance derivative. The integral converges absolutely in \(L^1\) and \(\mathcal G_{\tau,\xi}\ne0\). In particular the TV to this specified Gaussian equals \(\epsilon_d\|\mathcal G_{\tau,\xi}\|_1/2+o(\epsilon_d)\). The reference uses the exact tilted cutoff variance \(\tau_d\), not \(\Phi(x)\) or \(\Phi(x_d)\) at the finer scale. Even optimizing over every positive definite centered Gaussian covariance does not improve the order: the best TV divided by \(\epsilon_d\) tends to \(\tfrac12\inf_H\|\mathcal G_{\tau,\xi}-D\varphi_{\tau I}[H]\|_1>0\), with \(H\) any real symmetric matrix.

**Stable region.** Suppose \(\log N/L\to c\in(0,a)\). Let \(\alpha\in(0,1)\) be the unique solution of \(\alpha\lambda'(\alpha)-\lambda(\alpha)=c\), and let \(b_d\) be the exact upper quantile \(N\mathbb P(S_L>b_d)=1\). If \(\xi_d\Rightarrow\xi\), then \(\sqrt{N/e^{b_d}}\,X_d\) converges in TV to a symmetric \(2\alpha\)-stable vector with characteristic function
\[
  \exp\left(-\frac{\Gamma(1-\alpha)}{2^\alpha}
                  \int (u^{\mathsf T}Pu)^\alpha\,d\xi(P)\right).           \tag{3}
\]
This includes anisotropic stable laws even though all single-coordinate margins have the same limit. No statement here covers growing \(k\).

## 2. The exact conditional covariance

Evaluate each real Gaussian polynomial at the upper-half-plane roots \(e^{i\theta_j}\), dividing each complex result by \(\sqrt d\). Orthogonality of the full odd-root Fourier transform, with conjugate pairs, gives independent complex Gaussians of density \(\pi^{-1}e^{-|z|^2}\) at these half-grid points. Across the \(L+1\) polynomials all resulting coordinates are independent. In this normalization the Fourier coordinates of the normalized product are the products of these independent complex coordinates.

Conditional on the first \(L\) polynomials, the final Fourier places are independent complex Gaussians with covariance magnitudes \(W_j\), where \(W_j\) are independent copies of \(e^{S_L}\). Undoing the transform on the selected coordinates gives a centered real Gaussian with random covariance
\[
 C_d=\sum_{j=0}^{N-1}Y_jP_j,\qquad
 Y_j=W_j/N.                                                   \tag{4}
\]
The factor \(1/N\) arises from the two real coordinates of a conjugate pair. Explicitly the inverse expression is \(2/\sqrt d\) times a sum of real parts, each real part of a standard complex Gaussian having variance \(1/2\). The cosine-sine vectors give the positive semidefinite marks \(P_j\); direct Fourier orthogonality gives their mean \(I\). All \(W_j>0\), so \(C_d\) is positive definite for each realization.

For the weak-law transition, choose \(\omega_L\to\infty\) with \(\omega_L=o(\sqrt L)\) and truncate the \(W_j\)'s at \(Ne^{-\omega_L}\). The average matrix of these terms has mean \(\mathbb P_1(S_L\le \log N-\omega_L)I\). Each entry's variance is at most \(e^{-\omega_L}\): the capped nonnegative \(Y_j\) is at most \(e^{-\omega_L}\) and the sum of its expectations is at most one. By the tilted central limit theorem the mean tends to \(\Phi(x)I\), including infinite \(x\) by tightness. The mass between \(Ne^{-\omega_L}\) and \(Ne^{\omega_L}\) has expected trace equal to \(k\) times a shrinking standardized interval probability under \(\mathbb P_1\), which vanishes by the same CLT (uniform convergence to the continuous normal cdf). A sample above \(Ne^{\omega_L}\) occurs with probability at most \(e^{-\omega_L}\) by the union bound and \(\mathbb E W_j=1\). Thus \(C_d\to\Phi(x)I\) in probability. At a positive limit the centered Gaussian kernel is continuous in TV and bounded by one, giving (1). At limit zero the conditional Gaussian goes to zero in probability, by first bounding its variance on the event that the trace is small. To get TV to a nondegenerate law tending to one use the probability difference of a fixed small ball and then let its radius decrease.

## 3. A tilted local estimate

For \(t>-1\) the law of one tilted \(\log E\) has density
\[
              f_t(s)=\Gamma(1+t)^{-1}e^{(1+t)s-e^s}.
\]
For \(t\) in any compact subinterval of \((-1,\infty)\), its variance is bounded below and its third moments bounded above. Its centered characteristic function has a uniform quadratic Gaussian bound near zero, by the uniform third moment and the variance bound. Away from zero on a compact annulus its modulus is uniformly less than one, by nonlattice continuity and compactness. On the far tail it is \(O((1+|u|)^{-2})\) uniformly, by integrating \(f_t\) by parts twice; all derivative \(L^1\) bounds follow directly from this density. Fourier inversion split into these regions proves the uniform density local CLT
\[
 \sup_{t,z}\left|
     \sqrt{L\lambda''(t)}\,f_{L,t}\bigl(L\lambda'(t)+z\sqrt{L\lambda''(t)}\bigr)
                         -\phi(z)\right|\longrightarrow0,                \tag{5}
\]
where \(f_{L,t}\) is the density of \(S_L\) under \(\mathbb P_t\). In detail one rescales the Fourier variable by \(\sqrt{L\lambda''(t)}\); on fixed bounded rescaled intervals the centered characteristic function raised to \(L\) converges uniformly to \(e^{-u^2/2}\), the remaining small original frequencies are dominated by \(Ce^{-c u^2}\), the fixed annulus contributes \(O(\sqrt L\,\delta^L)\), and the far tail is \(O(\sqrt L\,2^{-L})\) after taking a sufficiently large fixed cutoff. This gives \(L^1\) convergence of the Fourier integrands and hence (5).

In the finite transition window, let \(Y=e^{S_L}/N\). Tilt at \(t=1\). For any \(y>0\),
\[
 N\,\mathbb P(Y>y)
   =y^{-1}\int_0^\infty e^{-z} f_{L,1}(\log N+\log y+z)\,dz.              \tag{6}
\]
It follows from (5), for \(x_d\to x\) finite, that
\[
 \frac{N\,\mathbb P(Y>y)}{\epsilon_d}\to y^{-1}
 \quad\text{for each }y>0,\qquad
 N\,\mathbb P(Y>y)\le C\epsilon_d/y\quad\text{for all }y>0.                \tag{7}
\]
For the limit use \(z\) bounded first and then dominate by \(Ce^{-z}\); the normalized tilted density tends to one at the specified point. The global bound uses only the uniform density bound in (5) and the lower bound on \(\phi(x_d)\). Thus the measures \(N\mathcal L(Y)/\epsilon_d\) converge vaguely on \((0,\infty)\) to \(dy/y^2\), with a uniform tail bound at infinity. In particular
\[
 N\,\mathbb E[Y^2{\bf1}_{Y\le\eta}]\le 2C\epsilon_d\eta
                     \qquad(\eta>0).                                  \tag{8}
\]

## 4. The first-order density correction

Write \(F(C)=N(0,C)\) as a probability measure even for positive semidefinite \(C\). We work with the total variation norm on signed measures, equal to the \(L^1\) norm for densities (twice the usual probability TV distance). For \(C\) in a fixed neighborhood of \(\tau I\) it is twice differentiable in this norm with uniformly bounded second derivative. This is immediate by differentiating the Gaussian density: the derivatives are Gaussian densities times polynomials in the standardized coordinates with uniformly bounded coefficients there. In particular
\[
 D\varphi_C[P](z)=\tfrac12\bigl(z^{\mathsf T}C^{-1}PC^{-1}z
                  -\operatorname{tr}(C^{-1}P)\bigr)\varphi_C(z).
\]
Below we take \(d\to\infty\) first for fixed \(\eta\in(0,1)\).

Define the small-part covariance \(B=\sum_jY_jP_j{\bf1}_{Y_j\le\eta}\) and \(\tau_d(\eta)=\mathbb P_1(S_L\le\log(\eta N))\), so \(\mathbb E B=\tau_d(\eta)I\). The Frobenius fluctuation obeys \(\mathbb E\|B-\mathbb EB\|_F^2\le C_k\epsilon_d\eta\) by (8), independence and \(\|P_j\|_F\le k\). As \(\tau_d(\eta)\to\tau>0\), Taylor's formula gives
\[
 \big\|\mathbb EF(B)-F(\tau_d(\eta)I)\big\|_{\rm var}\le C_{k,\tau}\epsilon_d\eta.       \tag{9}
\]
To justify (9) on a possibly singular \(B\), use the Taylor remainder only within a fixed positive definite neighborhood. Outside, the difference after subtracting the first derivative is bounded by \(2+C\|B-\mathbb EB\|\), which is bounded by \(C'\|B-\mathbb EB\|^2\) on that event. The linear term has expectation zero.

On the event of a single \(Y_j>\eta\), the correction from replacing \(C_d\) by \(B\) is \(F(B+Y_jP_j)-F(B)\). The error in summing this correction over all \(j\), including configurations with several \(Y_j>\eta\), is \(O((N\mathbb P(Y>\eta))^2)\): on configurations with \(K\ge2\) large terms it is bounded by \(2+2K\), whose expectation there is bounded by a constant times \(\mathbb E[K(K-1)]\). It is \(o_\eta(\epsilon_d)\) by (7). For a summand with \(Y_j>\eta\), the small matrix \(B\) excludes row \(j\) and is then independent of \(Y_j\). This leave-one-out small matrix concentrates about \(\tau_d(\eta)I\) uniformly in \(j\), by (8) and the mean change at most \(k/N\). The error replacing its Gaussian by that baseline in the correction is \(o(1)\) in expected total variation norm, uniformly in \(j\) and \(Y_j\): adding \(Y_jP_j\) is convolution with a (possibly singular) Gaussian and contracts the norm. The sum of the replacement errors is \(o_\eta(\epsilon_d)\) since \(N\mathbb P(Y>\eta)=O(\epsilon_d/\eta)\).

We have proved the signed-measure estimate
\[
 \begin{split}
 \mathcal L(X_d)-F(\tau_d(\eta)I)
  =\sum_j\mathbb E\big[{\bf1}_{Y_j>\eta}
     (F(\tau_d(\eta)I+Y_jP_j)-F(\tau_d(\eta)I))\big]\\
                       +O_{\rm var}(\epsilon_d\eta)+o_{{\rm var},\eta}(\epsilon_d).
 \end{split}                                                            \tag{10}
\]
After division by \(\epsilon_d\), the sum converges in the variation norm to the integral over \(y>\eta\) of the same difference at \(\tau I\), against \(dy/y^2\,d\xi(P)\). Indeed on \(y\in[\eta,M]\) the Gaussian difference is continuous into \(L^1\) uniformly in the compact mark space, so finite partitions of unity approximate this norm-valued integral using (7) and \(\xi_d\Rightarrow\xi\). The tail \(y>M\) costs at most \(C/M\) in the normalized estimate. Cutoff boundaries have zero limit mass.

Also
\[
  \frac{\tau_d(\eta)-\tau_d(1)}{\epsilon_d}
       =-\!\int_{\eta<y\le1}y\,\frac{N\,d\mathcal L(Y)(y)}{\epsilon_d}
         \longrightarrow \log\eta.
\]
It contributes \((\log\eta)D\varphi_{\tau I}[I]\) in the normalized estimate. This is exactly the compensating term of (2) on \((\eta,1]\), since \(\int P\,d\xi=I\). The missing compensated integral on \((0,\eta]\) has \(L^1\) norm \(O(\eta)\) by the second derivative bound. Letting \(\eta\downarrow0\) proves (2), including its norm convergence and TV consequence. This argument does not obtain the output correction by interchanging a first moment with a stable limit: the small-jump variance and the rare one-large-jump term are controlled separately.

For an explicit check that the correction is nonzero, its Fourier transform under convention \(e^{iu\cdot z}\) is
\[
 \widehat{\mathcal G_{\tau,\xi}}(u)=
 e^{-\tau|u|^2/2}\int\bigl(\beta\log\beta+(\gamma-1)\beta\bigr)\,d\xi(P),
 \qquad \beta=\tfrac12 u^{\mathsf T}Pu,                                  \tag{11}
\]
where \(0\log0=0\). The inner scalar integral is
\(\int_0^\infty(e^{-\beta y}-1+\beta y{\bf1}_{y\le1})\,dy/y^2\); differentiate at positive \(\beta\) to get \(\log\beta+\gamma\) by the standard exponential integral at zero, then integrate from zero. For \(u=\rho w,\ |w|=1\), the expression inside the outer exponential in (11) is \((\rho^2/2)\log(\rho^2/2)+O(\rho^2)\) because the mean of \(w^{\mathsf T}Pw\) is one and this quantity is bounded by \(k\). Thus it is nonzero for all sufficiently small \(\rho>0\). The coefficient of \(\rho^2\log\rho\) also cannot be matched by any covariance derivative, whose Fourier transform is a quadratic form times \(e^{-\tau|u|^2/2}\). The finite-dimensional covariance-derivative space is closed in \(L^1\), so the infimum distance to it is positive. To justify the optimization limit, any near-minimizing centered Gaussian has TV \(O(\epsilon_d)\) from \(F(\tau_d I)\) by (2) and the triangle inequality. Test its characteristic function at each \(e_i\) and \(e_i+e_j\): these values remain uniformly positive, and their logarithms show entrywise covariance difference \(O(\epsilon_d)\). After division by \(\epsilon_d\), its covariance perturbation is therefore bounded, and the uniform Gaussian Taylor expansion proves the lower limit. Conversely, each fixed perturbation \(H\) is approached by taking covariance \(\tau_d I+\epsilon_d H\), giving the upper limit.

## 5. The stable region and geometry

The function \(t\lambda'(t)-\lambda(t)\) increases strictly for \(t>0\), starts at zero and equals \(a\) at \(t=1\). To show \(b_d/L\to\lambda'(\alpha)\), apply the tilt at any fixed \(t>0\) to the event \(S_L>L\lambda'(t)\). Equation (5) gives its probability as
\[
 e^{-L(t\lambda'(t)-\lambda(t))}
   \int_0^\infty e^{-tz} f_{L,t}(L\lambda'(t)+z)\,dz
       =\Theta_t\!\left(L^{-1/2}e^{-L(t\lambda'(t)-\lambda(t))}\right).
\]
Taking fixed \(t\)'s on either side of \(\alpha\) sandwiches the quantile, proving the limit. Then for all large \(d\), the unique \(t_d\) with \(\lambda'(t_d)=b_d/L\) exists in a compact subinterval of \((0,1)\) and tends to \(\alpha\). The local estimate at this tilt gives, for \(V=e^{S_L-b_d}\),
\[
 N\mathbb P(V>y)\to y^{-\alpha}\ (y>0),\qquad
 N\mathbb P(V>y)\le C y^{-t_d}\ (y>0).                                \tag{12}
\]
Indeed the numerator in the tail ratio to \(y=1\) is \(y^{-t_d}\) times the integral of \(e^{-t_dz} f_{L,t_d}(b_d+\log y+z)\); the denominator integral is of order \(L^{-1/2}\), and for fixed \(y\) their ratio tends to one. The uniform upper bound follows from (5).

The empirical point process of independent \(V_j=e^{S_{L,j}-b_d}\) with deterministic marks \(P_j\) converges on weight ranges bounded away from zero to a Poisson point process of intensity \(\alpha y^{-1-\alpha}dy\,d\xi(P)\). For compactly supported continuous tests, multiply the independent one-point Laplace factors. Their deviations from one are \(O(1/N)\) by (12), the total log error is \(O(1/N)\), and vague convergence times the weak empirical mark law gives the limiting exponent. Approximating tests by finite sums of separate weight and mark functions makes this last product-measure step uniform. Large weights can be removed at probability \(O(M^{-t_*})\), where \(t_*>0\) is a lower bound for \(t_d\); weights below \(\eta\) have expected sum \(O(\eta^{1-t^*})\) for an upper bound \(t^*<1\), by integration in (12). The same controls hold for the Poisson law. Therefore the rescaled covariance \(\sum_j V_jP_j\) converges in distribution to the absolutely convergent random matrix \(C_*=\sum_{(y,P)}yP\) over this point process. It is positive definite almost surely: from the mean \(I\) one can choose a finite list from the support of \(\xi\) whose sum has trivial kernel and hence is positive definite, then small neighborhoods preserve this property. Each neighborhood of positive \(\xi\)-mass receives infinitely many Poisson points near zero almost surely. A finite selection with one from each suffices even with their varying positive weights.

The Gaussian laws with these random covariances converge in TV. For example, couple the matrices to converge almost surely by the representation theorem for weak convergence on finite-dimensional matrix space; continuity of the Gaussian kernel at the positive definite limit and integration give TV convergence. Integrating the Gaussian characteristic function over the independent Poisson jumps gives (3), since
\(\int_0^\infty(1-e^{-\beta y})\alpha y^{-1-\alpha}dy=\Gamma(1-\alpha)\beta^\alpha\).
The homogeneous exponent of degree \(2\alpha\) gives the symmetric strictly stable law.

For two selected coefficients, the antipodal pair \(S_d=\{0,d/2\}\) has \(P_j=I\) at every odd root. An adjacent pair \(S_d=\{0,1\}\) has limiting off-diagonal \(\cos\theta\) with \(\theta\) uniform on \([0,\pi]\). Its marginals agree with the antipodal pair's; along \(u=(1,1)/\sqrt2\) the exponent in (3) is strictly smaller because \(0<\alpha<1\) and \(\mathbb E(1+\cos\theta)^\alpha<1\). Thus even for two coefficients the full stable limit is not determined by its marginals. The two patterns already differ in the first-order transition correction (11): their coordinate axes agree, but along a diagonal direction the average of \(\beta\log\beta\) differs strictly by strict convexity of \(x\log x\).

## Context and replay

[Kabluchko, *Limiting distributions for sums of independent random products*](https://arxiv.org/pdf/0904.4127), especially Theorem 3 and Lemma 5, already establishes the scalar product-sum transition and stable regime (in greater generality than the exponential factors here). We use the same tilted-law mechanism and make no novelty claim for the scalar product-sum limits themselves. The statements here concern the selected **output of the polynomial product** in TV, including its first-order signed density correction and the geometry of multivariate stable output, not just weak limits of scalar covariance weights. The [two-factor additive-energy theorem](negacyclic-gaussian-coefficient-energy.md) instead concerns two factors and growing projection dimension. No real or integer noise law, implementation, or hardness is asserted.

Run `python3 verify_logdepth_negacyclic_gaussian.py` for deterministic Fourier/mark and rare-jump identity checks and an independent numerical replay of the scalar compensated integral. These finite checks do not replace the asymptotic proof.
