# Exact Gaussian comparison from a finite residue to the circle

If a noise distribution is first specified as a discrete Gaussian modulo an odd integer, it does not follow that it can be interpreted as an exact wrapped continuous Gaussian experiment at the nominal matching variance. We determine the smallest extra circular heat time in the broad regime. The answer has an antipodal parity effect, and at a distinguished width where the leading alias contributions cancel, even the coefficient of the logarithmic correction changes.

The result concerns two supplied finite-state statistical families and exact state-independent comparison in the sense of [Blackwell](https://doi.org/10.1214/aoms/1177729032). It is not a secret-recovery task, a finite sampler implementation, a modulus-switching construction for a cryptosystem, or an oracle reduction. It addresses a single mathematical step that can otherwise be hidden when comparing discrete and continuous error conventions.

## 1. Model, threshold, and regimes

Let \(q\ge3\) be odd and \(\sigma>0\). The source at state \(h\in\mathbb Z/q\) is \(h+E\bmod q\) with \(E\) having integer mass proportional to \(e^{-\pi z^2/\sigma^2}\). The target is the location \(2\pi h/q\) on the angle circle, with circular heat time \(t>0\); its density relative to Haar is
\[
                    \Theta_t(x-2\pi h/q),\qquad
                    \Theta_t(x)=\sum_{k\in\mathbb Z}e^{-tk^2}e^{\mathrm{i}kx}.
\]
Let \(T(q,\sigma)\) be the least time allowing a single exact Markov kernel from the source to the target, the same for every state. The least time is unchanged for any number of independent copies on different state coordinates, with the same grid and both families products, even when arbitrary joint kernels are allowed.

Write
\[
        t_0=\frac{\pi\sigma^2}{q^2},\quad N=\frac{q+1}{2},\quad
        \rho=\frac{\pi\sigma^2}{q},\quad
        F_{N-1}(a,x)=\sum_{|k|\le N-1}e^{-ak^2}e^{\mathrm{i}kx}.
\]
For fixed odd \(q\) and \(\sigma\to\infty\),
\[
             T(q,\sigma)=t_0+\Delta_q+o(1),\qquad
             \Delta_q=\min\{a:F_{N-1}(a,\cdot)\ge0\}>0.              \tag{1}
\]
In particular \(\Delta_3=\log2\) and \(\Delta_5=\frac12\log2\).

For the growing-\(q\) results use
\[
       R_\eta=\max_{\theta\ge0}\frac{\eta\cos\theta}{\cosh\theta}
         \quad(\eta=\pm1),\qquad \varepsilon_N=(-1)^N .
\]
Here \(R_+=1\), whereas \(R_-\) is achieved at the unique \(\theta\in(\pi/2,\pi)\) satisfying \(\tan\theta=-\tanh\theta\). Define
\[
 S(\rho)=\sum_{j\in\mathbb Z}
            \frac{(-1)^j e^{-\pi j}}{1+e^{-\rho(2j+1)}}
            \quad(\pi/2<\rho<\infty),\qquad
 S(\infty)=\frac1{1+e^{-\pi}} .
\]
The sum is nonzero except at \(\rho=\pi\), and its sign for finite \(\rho\) is the sign of \(\rho-\pi\).

If \(q\to\infty\) and \(\rho\to\rho_0\in(\pi/2,\infty]\setminus\{\pi\}\), then
\[
 T(q,\sigma)-t_0
   =\frac{\pi}{2N}-\frac{\log N}{4N^2}
     +\frac{1}{2N^2}\log\!\left(
          \frac{|S(\rho_0)| R_{\varepsilon_N\operatorname{sgn}S(\rho_0)}}{\sqrt2}
                           \right)+o(N^{-2}).                     \tag{2}
\]
The same expansion with \(S(\infty)\) gives \(\Delta_q\) itself.

At the exact resonance \(\sigma^2=q\), put
\[
          S_1=\sum_{j\ge0}
            \frac{(-1)^j e^{-\pi j}(2j+1)}
                              {1+e^{-\pi(2j+1)}}>0.
\]
In this case the threshold instead satisfies
\[
 T(q,\sqrt q)-t_0
  =\frac{\pi}{2N}-\frac{3\log N}{4N^2}
    +\frac{\log\log N}{2N^2}
    +\frac{1}{2N^2}\log\!\left(\frac{3 S_1 R_{\varepsilon_N}}{2\sqrt2}\right)
    +o(N^{-2}).                                                    \tag{3}
\]
Neither (2) nor (3) asserts a limit for all ways of approaching the resonance, or for \(\rho_0\le\pi/2\).

## 2. Exact comparison reduces to positivity, not a width heuristic

Let \(\mu\) be the probability law of \(E\bmod q\). By scalar Poisson summation its Fourier transform at a residue \(r\) is
\[
 \widehat\mu(r)
  =\frac{\sum_{j\in\mathbb Z}e^{-t_0(r+jq)^2}}
             {Z},\qquad Z=\sum_{j\in\mathbb Z}e^{-\pi\sigma^2j^2}.   \tag{4}
\]
All these eigenvalues are strictly positive, so the \(q\times q\) location channel is invertible on signed measures. It has at most one Markov comparison kernel for any prescribed target. Inverting the equations in the finite state space gives the translation-covariant rows \(k_t(x-2\pi z/q)\,dx/(2\pi)\), where
\[
             k_t(x)=\sum_{k\in\mathbb Z}
                 \frac{e^{-tk^2}}{\widehat\mu(k\bmod q)}e^{\mathrm{i}kx}.
                                                                        \tag{5}
\]
For every \(t>0\) the series converges absolutely because the denominator runs over only finitely many positive values. Its integral is one. Thus exact comparison is equivalent to \(k_t\ge0\) everywhere, also when arbitrary noncovariant kernels are admitted. The feasibility interval is upward closed by an independent further heat convolution, is nonempty for sufficiently large \(t\), and is closed within \(t>0\). It is bounded away from zero for fixed \(\sigma>0\), since \(|\widehat\mu(1)|<1\) and a probability Fourier coefficient has modulus at most one. Therefore the minimum defining \(T\) exists. In the product experiment the same finite matrix is inverted by its tensor product, so the unique signed kernel is the product of (5); it is positive if and only if the scalar kernel is positive. Each factor has integral one, so choosing all other coordinates where their factor is positive detects a negative scalar value.

For fixed \(q\), write \(t=t_0+a\) near any fixed \(a>0\). The inverse kernel converges uniformly to \(F_{N-1}(a,\cdot)\). Indeed every residue has a unique centered representative \(r\) of magnitude at most \(N-1\). At that frequency the leading term of (4) is \(e^{-t_0 r^2}/Z\), and \(Z\to1\). At other lifts the extra factor is exponentially small since \(k^2-r^2\ge q\), with the absolute series dominated by the heat weights. The positivity of \(F_{N-1}(a)\) is itself monotone in \(a\), again by heat convolution, and strictly positive for any \(a>\Delta_q\). At \(a=0\), positivity is impossible because its first Fourier coefficient is one, which for a probability would concentrate it on a point; its continuous density has integral one. Thus \(\Delta_q>0\). Uniform convergence and this monotonicity prove (1).

For \(q=3\), positivity of \(1+2e^{-a}\cos x\) gives the exact value. For \(q=5\), let \(u=e^{-a}\) and \(z=\cos x\). The polynomial is \(1-2u^4+2uz+4u^4z^2\), which at \(u=1/\sqrt2\) is \((z+1/\sqrt2)^2\). For slightly larger \(u\) its interior minimum \(1-2u^4-1/(4u^2)\) is negative, and heat monotonicity proves the asserted threshold.

The image-sum and Fourier forms used here are classical; see [Kurz–Gilitschenski–Hanebeck](https://arxiv.org/abs/1405.6397) for their scalar wrapped-density truncation bounds. The previous [finite Gaussian nonembedding theorem](https://github.com/mxym/math/blob/cd2902523c36d2ae1eab24d1ff3a5ed523756aad/research/euclidean-tensor-geometry/theoretical-cryptography/finite-gaussian-markov-embedding.md) considers homogeneous continuous-time chains on the same finite state space, not positive transport to the circle. The [infinite-lattice exact discretization results](https://github.com/mxym/math/blob/cd2902523c36d2ae1eab24d1ff3a5ed523756aad/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-four-thirds-obstruction.md) have an infinite unknown center set and a different direction of comparison. Neither discretization nor continuous-time embeddability determines the positivity threshold above.

## 3. Magnified antipodal comparison away from resonance

Divide (5) by its positive factor \(Z\), and put \(t=t_0+a\). It becomes
\[
  \frac{k_t(x)}Z
     =\sum_k e^{-a k^2}w_q(k)e^{\mathrm{i}kx},\qquad
      w_q(k)=\frac{e^{-t_0 k^2}}{\sum_{j\in\mathbb Z}e^{-t_0(k+jq)^2}}.
                                                                        \tag{6}
\]
Write \(D_q(a,x)=\Theta_a(x)-k_t(x)/Z\). For \(1\le k<q\) write \(k=N+j\). If only the \(k\) and \(k-q\) aliases are kept in the denominator of (6), then
\[
               1-w_q(k)=\frac1{1+e^{-\rho(2j+1)}} ,                 \tag{7}
\]
since \(k^2-(q-k)^2=q(2j+1)\). The relative error in the denominator from all other aliases is \(O(e^{-\rho q})\) uniformly when \(\rho\) is bounded below by a positive constant: their squared gap from the nearest of \(k,k-q\) is at least \(q^2\), with later gaps growing quadratically. The \(k=0\) correction is of the same order. For \(k\ge q\), the absolute contribution to \(D_q\) is \(O(e^{-a q^2})\) when \(a\sim\pi/(2N)\). In the regimes \(\liminf\rho>\pi/2\), both errors are exponentially smaller than \(e^{-aN^2}\), even with the \(O(\sqrt N)\) total weight of the retained terms.

For a fixed real \(c\) set \(a=\pi/(2N)-(\log N)/(4N^2)+c/N^2\). On the antipodal scale \(x=\pi-\theta/N\) and compact \(\theta\)-intervals, (7) gives
\[
          \frac{D_q(a,\pi-\theta/N)}{2e^{-aN^2}}
                    =\varepsilon_N\cos\theta\,S(\rho_0)+o(1).        \tag{8}
\]
To justify passage to the bilateral series, for \(j\ge0\) the factor \(e^{-a((N+j)^2-N^2)}\) decays geometrically in \(j\), and for \(j<0\) it is bounded by \(e^{(\pi+o(1))|j|}\) while the defect (7) is at most \(e^{-2\rho|j|+\rho}\). Fix a lower bound \(\rho_{\min}>\pi/2\) valid eventually. The latter factor is at most \(e^{\rho_{\min}}e^{-2\rho_{\min}|j|}\) since \(2j+1<0\). This gives a uniform summable geometric bound, also if \(\rho\to\infty\). For \(\rho_0=\infty\), the weight (7) tends to \(\mathbf1_{j\ge0}\), giving the stated \(S(\infty)\). In the hard truncation \(F_{N-1}\) the defect is exactly this latter step series, so (8) also holds for \(\Delta_q\) with \(S(\infty)\).

Poisson gives on the same scale
\[
 \Theta_a(\pi-\theta/N)
   =2\sqrt{\pi/a}\,e^{-\pi^2/(4a)}(\cosh\theta+o(1))
\]
uniformly on compact \(\theta\)-intervals from the two nearest translates. Moreover for all \(\theta\in[0,\pi N]\) the nearest translate alone gives
\(\Theta_a\ge\sqrt{\pi/a} e^{-\pi^2/(4a)} e^{\theta/3}\) for all sufficiently large \(N\). Here if \(u=\theta/N\), the increase in the Poisson exponent is \((2\pi u-u^2)/(4a)\ge\pi u/(4a)\). The same geometric bound used for (8) is uniform for the magnitude of its numerator on the full circle. Consequently the normalized ratio has exponentially small uniform tail as \(\theta\) leaves compact intervals.

Finally \(aN^2-\pi^2/(4a)=-\frac12\log N+2c+o(1)\) and \(\sqrt{\pi/a}\sim\sqrt{2N}\). Combining these with (8), the supremum of \(D_q/\Theta_a\) differs by \(o(1)\) from
\[
        e^{-2c}|S(\rho_0)|\,R_{\varepsilon_N\operatorname{sgn}S(\rho_0)}/\sqrt2 .
\]
A supremum strictly below one gives positivity of (6), and a supremum strictly above one gives a negative point. The upward-closed threshold is bracketed by taking \(c\) just above and below the logarithm in (2). This proves (2) and the same statement for \(\Delta_q\).

For the sign of \(S\), a direct specialization of [Ramanujan's bilateral summation](https://dlmf.nist.gov/17.8.E2) is useful. Put \(Q=e^{-2\rho}\), \(z=-e^{-\pi}\), \(A=-e^{-\rho}\) and \(\vartheta(u;Q)=(u;Q)_\infty(Q/u;Q)_\infty\) in \(q\)-Pochhammer notation. In the range \(Q<|z|<1\), take the two numerator/denominator parameters \(A,AQ\) and divide out \(1-A\) to get
\[
    S(\rho)=\sum_{j\in\mathbb Z}\frac{z^j}{1-AQ^j}
     =\frac{(Q;Q)_\infty^2\vartheta(Az;Q)}
                  {\vartheta(A;Q)\vartheta(z;Q)} .
\]
Both denominator factors are positive. For \(\rho>\pi\), \(Q<Az<1\) and the numerator is positive; for \(\pi/2<\rho<\pi\) one has \(Q^2<Az<Q\) and exactly one product factor is negative. At \(\rho=\pi\) it is zero. For the parity constants, the maximum of \(\cos\theta/\cosh\theta\) is one. For the negative sign the first negative-cosine lobe has its unique maximum in \((\pi/2,\pi)\) by differentiation; all \(\theta\ge\pi\) yield at most \(1/\cosh\pi\), which is strictly smaller.

## 4. Cancellation at the exact resonance

Let \(\sigma^2=q\), so that \(\rho=\pi\) and \(t_0=\pi/q\). Work at
\[
             a=\frac{\pi}{2N}-\frac{3\log N}{4N^2}
                    +\frac{\log\log N}{2N^2}+\frac{c}{N^2}.
\]
Now the two edges \(k=N+j\), \(\widetilde k=q-k=N-1-j\), \(0\le j\le N-2\), should be paired rather than separated. Their defects from (7) are \(L_j=1/(1+e^{-\pi(2j+1)})\) and \(1-L_j\). Also \(k^2-\widetilde k^2=q(2j+1)\), and their \(\pi\)-phases have opposite signs. The paired contribution to \(D_q(a,\pi-\theta/N)\) is
\[
  2(-1)^{N+j}e^{-a(N+j)^2} L_j
       \left[\cos((N+j)\theta/N)
                   -e^{(a-t_0)q(2j+1)}\cos((N-1-j)\theta/N)\right],
                                                                        \tag{9}
\]
up to the exponentially negligible other-alias errors described above. This is the cancellation not accounted for by using only the absolute magnitude of an edge coefficient.

For fixed \(j,\theta\), divide the bracket by \((\log N)/N\). The angular difference is \(O((2j+1)\theta/N)\), whereas
\[
        (t_0-a)q=(3/2+o(1))(\log N)/N.
\]
Thus the limit of the divided bracket is \(\frac32(2j+1)\cos\theta\), uniformly on compact \(\theta\)-intervals. Globally the undivided bracket is at most \(C(2j+1)(\theta+\log N)/N\), by the cosine Lipschitz bound and \(1-e^{-x}\le x\). The remaining exponential in (9) after pulling out \(e^{-aN^2}\) decays geometrically in \(j\). It follows that the analog of (8), divided by \((\log N)/N\) on its left, has limit \(\frac32\varepsilon_N \cos\theta\,S_1\). The series \(S_1\) is positive because the alternating magnitudes decrease strictly: consecutive ratios are at most \(3e^{-\pi}(1+e^{-\pi})<1\). The global bracket estimate and the lower bound on \(\Theta_a\) justify uniform suppression of the large-\(\theta\) tail by \(C(1+\theta/\log N)e^{-\theta/3}\). The far aliases remain negligible even after dividing by \((\log N)/N\).

Here \(aN^2-\pi^2/(4a)=-\frac32\log N+\log\log N+2c+o(1)\), so
\[
   \frac{e^{-(aN^2-\pi^2/(4a))}}{\sqrt{\pi/a}}\frac{\log N}{N}
                              \longrightarrow e^{-2c}/\sqrt2 .
\]
The same positivity bracketing now gives the parity constant and (3). This is a threshold for a supplied discrete-to-continuous location comparison only. It neither asserts that independently rounded canonical errors have exactly this source law nor supplies a conversion of a standard random-coefficient secret problem.
