# Sharp finite shared-width approximation in the PRSD Gamma family

Drawing one random variance at an archimedean place and using it for a whole batch is not equivalent to drawing a new variance for every row. We quantify how many **positive, shared variance choices** suffice and are necessary to replace the continuous mixing law of one such block. The argument applies to the forward error law of [Peikert–Regev–Stephens-Davidowitz, Definition 6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), without changing the variance independently by row. It gives an explicit finite table, not a representation of the latent continuous prior in total variation and not a solution or decision procedure for Ring-LWE.

## 1. Statement

For \(k\ge1\), \(\beta\ge0\), and \(a\in\{1/2,1\}\), let
\[
        U\sim\operatorname{Gamma}(a,1),\qquad
        X\mid U\sim N(0,(\beta+U)I_k).
\]
Gamma uses shape and scale. Write \(M_*(k,\beta,a,L)\) for the least support size of a probability law \(\nu\) on positive variances for which the mixture of \(N(0,vI_k)\), \(v\sim\nu\), is within TV \(e^{-L}\) of \(X\). The atoms may be anywhere in \((0,\infty)\); they are not required to come from a given grid. The target and approximating laws here are on the **whole unwrapped vector** \(\mathbb R^k\). For absolute constants \(c,C,L_0>0\) and \(L\ge L_0\), put
\[
         B=\log\frac{\beta+L/4}{\beta+e^{-L/4}},\qquad
         D_L=L+\sqrt{kL}.
\]
Then
\[
       \max(1,c B D_L)\ \le\ M_*(k,\beta,a,L)\ \le\ C(L+B D_L).             \tag{1}
\]
The upper bound is constructive by positive Gauss–Legendre quadrature on explicit scalar intervals. With given nonnegative rational \(\beta\) and an integer bit target \(P\), the table can be rationalized in deterministic bit time polynomial in \(k,P\) and the input length for TV \(2^{-P}\), using the bound in (1) with \(L=P\log 2+O(1)\) or with any constant-factor larger integer accuracy once \(P\) is large enough. A positive common variance scale can be restored afterward. The bound concerns the number of choices for a finite description of a **known distribution**, not estimation from samples.

When \(\beta\le L\), the two orders match uniformly in the other parameters, since \(B\) is bounded below by an absolute constant. More generally the orders match on every range where \(B(1+\sqrt{k/L})\) is bounded below by a fixed positive number. For a positive fixed \(\beta\), this gives \(\Theta((L+\sqrt{kL})\log L)\) as \(L\to\infty\); for \(\beta=0\) it is \(\Theta(L^2+\sqrt{k}L^{3/2})\). The upper and lower bounds are not asserted to match when the baseline dominates that window. At a fixed sufficiently small error and bounded \(\beta\), the necessary and sufficient number is of order \(\sqrt{k}\), not constant. No lower bound for mixtures with nonzero means or nonspherical components is being asserted.

## 2. Positive quadrature, with dimension-sensitive interval widths

It suffices to prove the upper bound before rationalization with target error \(e^{-L}/2\). Take \(J=\lceil L\rceil\), \(l=2^{-8J}\) and \(h=8J\). Positivity and normalization allow us to discard \(U\notin[l,h]\) at cost at most its probability. In fact
\[
        \Pr(U<l)\le l^a/\Gamma(a+1),\qquad
        \Pr(U>h)\le 2^a e^{-h/2}
\]
by direct integration at zero and the moment generating function at \(1/2\). The sum is at most \(e^{-L}/16\) for sufficiently large absolute \(L_0\). Let \(\kappa\) be a rational in a fixed factor of \(2^{-6}\min(1,\sqrt{L/k})\), not exceeding this latter number. Partition \([l,h]\) by successive ratios \(1+\kappa\) of \(\beta+v\), clipping the last step at \(h\). The count is \(O(1+B_+/\kappa)\), with \(B_+=\log((\beta+h)/(\beta+l))\).

For \(a=1\) use the coordinate \(v=x\); for \(a=1/2\) use \(v=x^2\), \(x\ge0\). In both cases, up to a fixed constant, the prior measure is \(e^{-v(x)}\,dx\). On one interval in this \(x\) coordinate let \(x_0\) be its midpoint, \(r\) its half-length, \(v_0=v(x_0)\), \(s_0=\beta+v_0\). On the complex disk \(|x-x_0|\le2r\) one has
\[
     |v(x)-v_0|\le2(v_{\rm right}-v_{\rm left})
                    \le2\kappa(\beta+v_{\rm left})\le 2\kappa s_0 .
\]
For the square coordinate, use \(r\le x_0\) and \(v_{\rm right}-v_{\rm left}=4x_0r\), so \(4x_0r+4r^2\le8x_0r\). In the linear coordinate the bound is immediate. The complexified variance \(s=\beta+v(x)\) has positive real part, and the centered Gaussian kernel \(g_s(z)=(2\pi s)^{-k/2}\exp(-\|z\|^2/(2s))\) is analytic in \(s\) there. For complex \(s\) in that disk,
\[
    \|g_s\|_{L^1(\mathbb R^k)}
       = (|s|/\operatorname{Re}s)^{k/2}
       \le \exp(C_0 k\kappa^2).                                         \tag{2}
\]
The equality is the ordinary integral of the absolute value, using \(\operatorname{Re}(1/s)=\operatorname{Re}(s)/|s|^2\); the inequality uses \(s_0\) real, \(|\operatorname{Im}s|\le2\kappa s_0\), and \(\operatorname{Re}s\ge(1-2\kappa)s_0\). Also \(|e^{-v(x)}|\le e^{2h}\) on the disk, since \(v_0\ge0\) and the interval length in \(v\) is at most \(h\). Thus the integrand \(e^{-v(x)}g_{\beta+v(x)}\) has \(L^1\)-norm at most \(e^{C_2 L}\) there. Cauchy's coefficient formula, integrating in the complex variable first and applying Minkowski in the real output \(z\), is valid by (2). Its Taylor polynomial of degree \(2m-1\) consequently has \(L^1\) remainder at most \(2e^{C_2 L}4^{-m}\) at every real \(x\) in the interval.

Take the positive \(m\)-node [Gauss–Legendre quadrature](https://dlmf.nist.gov/3.5) on each \(x\) interval. It integrates all polynomials of degree \(2m-1\) exactly, and its weights sum to the interval length. Comparing the integral with the quadrature term costs at most twice the latter uniform remainder times interval length. The sum of the \(x\) lengths is at most \(h+\sqrt h\), so \(m=\lceil C_3 L\rceil\), for a sufficiently large absolute \(C_3\), makes the total \(L^1\) error from this step less than \(e^{-L}/16\) also after including the fixed prior prefactor. This is an unnormalized positive Gaussian mixture with weights equal to quadrature weights times \(e^{-v(x_i)}\) times that prefactor. Its mass differs from the true clipped mass by at most that same \(L^1\) bound. Restoring total mass one therefore costs at most the tail and this error again, not the number of intervals times the global error. This proves the claimed accuracy with
\[
                    O(L(1+B_+/\kappa))                               \tag{3}
\]
positive nodes.

For all \(\beta\ge0\) and all sufficiently large \(L\), \(B_+\le C B\) with an absolute constant. Write \(b_-=e^{-L/4}\), \(b_+=L/4\); split \(B_+\) at \(\beta+b_-\) and \(\beta+b_+\). The upper-end increment is at most \(C B\), using \((h-b_+)/(\beta+b_+)\le C(b_+-b_-)/(\beta+b_-)\) and \(\log(1+Cz)\le C\log(1+z)\) for \(C\ge1,z\ge0\). The lower-end increment is \(\log((\beta+b_-)/(\beta+l))\). For \(\beta\ge1\) it is at most \(b_-/\beta\), which is \(O(B)\) by \(B\ge(b_+-b_-)/(\beta+b_+)\). For \(b_-\le\beta<1\), it is at most \(\log2\) and \(B\) is bounded below. For \(0\le\beta<b_-\), the increment is \(O(L)\) because \(l=2^{-8J}\), whereas \(B\ge\log(b_+/(2b_-))\ge L/4\) for large \(L\). Equations (3) and \(L/\kappa=O(D_L)\) prove the upper order in (1).

**Bit model.** For a requested \(P\), take a rational or integer \(L\ge P\log2\) within a constant factor (or use certified bounds and round upward with additive constant slack). Compute the interval endpoints by rational geometric multiplication; the rational bit lengths grow linearly in the number of steps times the bits in the step, and the number of steps is polynomial in \(k,P\). Transfer to the \(x\) intervals by polynomial-bit square root computations as required. The \(O(L)\) Legendre nodes on \([-1,1]\) are simple interior roots of the explicit rational three-term recurrence polynomials. Rational real-root isolation and bisection give these nodes with the requisite accuracy in polynomial bit time. The weights are \(2/((1-z_i^2)(P_m'(z_i))^2)>0\), so positive interval arithmetic gives rational approximants. Root separation and nonzero denominator lower bounds of \(2^{-\operatorname{poly}(m)}\) follow from the integer-scaled polynomials' nonzero resultants (and \(P_m(\pm1)=(\pm1)^m\)); polynomial guard bits suffice. The other weights are elementary exponentials on \([0,h]\). Each unnormalized weight can be rounded nonnegatively with additive error \(2^{-P-O(\log(2+\#\text{nodes}))}\), and then all are renormalized, since their total mass is bounded below. For the variances the bound
\[
             \|\partial_{\log s}g_s\|_1
                =\tfrac12\mathbb E|\chi_k^2-k|\le\sqrt{k/2}
\]
makes relative precision \(2^{-P-O(\log(k+2))}\) per variance sufficient; every variance is at least \(l=2^{-8J}\), so this costs only polynomial guard bits. Choose constants in those budgets to make the extra TV at most \(2^{-P}/2\). For a known real \(\beta\) with a polynomial-bit approximation procedure and logarithmic magnitude bounds, approximate it by a nonnegative rational first. On \(U\ge l\) the same derivative estimate guarantees the requisite error at polynomial additive precision for \(\beta\); the remaining prior tail is already negligible. This avoids claiming TV closeness of a finite floating-point output to a continuous distribution. The finite object produced here is the table of mixture probabilities and variance parameters for continuous component laws.

## 3. Necessity: bounded harmonic null tests after the log radial map

The described unwrapped approximation implies the same TV bound after the deterministic radial-log transform and reduction modulo any chosen real period. For the true law, log squared radius up to a deterministic shift is
\[
                     Y+Z,\qquad
    Y=\log(\beta+U),\qquad
    Z=\log G-\psi(k/2),\quad G\sim\operatorname{Gamma}(k/2,1)
\]
with independence, where \(\psi=\Gamma'/\Gamma\). Indeed \(\|X\|^2/(\beta+U)\) is \(\chi^2_k=2G\). For a mixture of \(m\) positive centered spherical components the \(Z\) is unchanged and \(Y\) is replaced by an \(m\)-atomic log-variance law. This is a comparison of radial distributions of **given forward errors**, not an estimator of the mixing variable.

The characteristic function in the convention \(\varphi(t)=\mathbb E e^{itZ}\) is
\[
        \varphi(t)=e^{-it\psi(x)}\Gamma(x+it)/\Gamma(x),\qquad x=k/2 .
\]
The centering phase matters for the derivative bound. Euler's product and the series for the log derivative, see [DLMF 5.8 and 5.7](https://dlmf.nist.gov/5.8), give
\[
  \log|\varphi(t)^{-1}|
       =\tfrac12\sum_{j=0}^{\infty}\log(1+t^2/(x+j)^2)
       \le C\min(t^2/k,|t|),\qquad
  \left|\frac{\varphi'(t)}{\varphi(t)}\right|
       =|\psi(x+it)-\psi(x)|\le C|t|/k .                              \tag{4}
\]
For the quadratic bound use \(\log(1+u)\le u\) and \(\sum_j(x+j)^{-2}\le x^{-2}+x^{-1}\le C/k\). For the linear bound compare the decreasing nonnegative sum with its first term plus \(\int_0^\infty\log(1+t^2/u^2)\,du\), which equals \(\pi|t|\) by scaling and integration by parts. Use \(\log(1+(t/x)^2)\le 2|t|/x\) for the first term. For the log derivative use the convergent reciprocal difference series, \(|1/(x+j)-1/(x+j+it)|\le |t|/(x+j)^2\).

We need a **bounded-function** scalar deconvolution inequality, without an extra factor depending on the number of nodes or number of Fourier modes. Choose an even smooth cutoff \(\chi\) supported in \([-2,2]\) and equal to one on \([-1,1]\). For \(M>0\) the multiplier \(m_M(t)=\chi(t/M)/\varphi(t)\) is the Fourier transform (with sign \(-itx\)) of a convolution kernel \(K_M\) satisfying
\[
                   \|K_M\|_{L^1(\mathbb R)}
                       \le C\exp(C\min(M^2/k,M)).                       \tag{5}
\]
To prove (5), scale to \(u=t/M\), which does not change the kernel \(L^1\)-norm. Set \(H(u)=\chi(u)/\varphi(Mu)\); (4) bounds both \(\|H\|_2\) and \(\|H'\|_2\) by \(C(1+M^2/k)\exp(C\min(M^2/k,M))\). Cauchy–Schwarz with \((1+z^2)^{-1}\) and Plancherel give \(\|\check H\|_1\le C(\|H\|_2+\|H'\|_2)\). The extra \(1+M^2/k\) is absorbed into the exponential, either by \(\log(1+M^2/k)\le M^2/k\) if \(M\le k\), or by \(\log(1+M^2/k)\le2M\) otherwise. In particular the constants are uniform even for very small \(M\). Periodize the kernel modulo a length \(B\); its \(L^1\)-norm over that period is no larger. If \(p\) is a trigonometric polynomial with modes \(|2\pi j/B|\le M\), the convolution \(F=K_M*p\) on this circle (periodized kernel, unnormalized integration over one period) satisfies
\[
          \mathbb E_Z F(y+Z)=p(y),\qquad
          \|F\|_\infty\le C e^{C\min(M^2/k,M)}\|p\|_\infty .             \tag{6}
\]
Indeed each mode is divided by \(\varphi(2\pi j/B)\) in \(F\), and averaging the translate multiplies by it. The two conjugation conventions match, and a real \(p\) gives a real \(F\).

For the true \(Y\), the specified \(B\) in (1) is the log span from \(U=b_-\) to \(U=b_+\). Reducing \(Y\) modulo \(B\) gives a measure at least \(c e^{-L/2}\) times Haar. In fact its density before wrapping on that interval is
\[
         (\beta+v)v^{a-1}e^{-v}/\Gamma(a),\qquad v=e^y-\beta .
\]
Because \(B\ge (b_+-b_-)/(\beta+b_+)\) and \((\beta+v)/(\beta+b_+)\ge v/b_+\) there, multiplying this density by \(B\) gives a lower bound \(c v^a e^{-v}\ge c e^{-L/2}\). This part tests an entire fundamental period; the other translates only increase the measure. Notice why the period can grow with accuracy for an unbounded mixing law.

For a proposed \(m\)-atomic approximation let \(D=2m\) and \(v(y)=(e^{2\pi i j y/B})_{j=0}^{D-1}\). Let \(P_\perp\) project orthogonally off the span of \(v(y_i)\) at all the proposed log-variance nodes, taken modulo \(B\), and put \(p(y)=\|P_\perp v(y)\|^2/D\). Then \(0\le p\le1\), its mean against Haar is \(\operatorname{rank}(P_\perp)/D\ge1/2\), and it vanishes at all the proposed nodes. It has maximum angular frequency at most \(M=2\pi D/B\). The approximation's expectation of \(F(Y+Z\bmod B)\) is zero by (6); the true expectation is at least \(c e^{-L/2}/2\). On the other hand their difference is at most \(2 e^{-L}\|F\|_\infty\). Thus
\[
                 C\min(M^2/k,M)\ \ge\ L/2-O(1).
\]
Uniformly for sufficiently large \(L_0\), both \(M^2/k\gtrsim L\) and \(M\gtrsim L\) follow. This gives \(m\gtrsim B(\sqrt{kL}+L)\) as asserted. Unlike a bound on each Fourier coefficient separately followed by a matrix norm inequality, this proof uses one bounded null test and pays no \(\log m\) loss in the exponent.

## 4. Actual batch interface and scope

In the orthonormal real coordinates of [PRSD Definition 6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), let \(h_j\in\{1,2\}\) be the real dimension of place \(j\) and \(\ell\) the number of rows sharing its width. The former is one for a real place, two for a complex place including its conjugate. Put \(k_j=h_j\ell\), \(a_j=h_j/2\). As computed in the [previous prior-normalization note](ring-lwe-prsd-gamma-prior-sphericalization.md), the real orthonormal variance at this place is
\[
   \frac{\alpha^2 f(n)^2}{4\pi}+\frac{\alpha^2}{4\pi^2 h_j}U_j,\qquad
           U_j\sim\operatorname{Gamma}(a_j,1).
\]
Different \(U_j\)'s are independent. The ratio \(\beta_j=\pi h_j f(n)^2\) is known; PRSD stipulates \(f(n)=\omega(\sqrt{\log n})\), so it need not be bounded. The upper bound in (1) covers any such specified ratio; order equality requires the regime stated there, not a fixed-\(\beta\) assumption secretly imposed on the reduction.

Choose one finite table per place at error \(\epsilon/b\), where \(b\) is the number of places and \(\epsilon\) is a desired batch error. Draw **one** independent table index per place and reuse its variance for all \(\ell\) rows of that place. The sum of separate table sizes is polynomial in the declared \(n,\ell,\log(1/\epsilon)\), even though the full Cartesian product support need not be. Conditional on a given index vector, the centered Gaussian coordinates have exactly the intended repeated-width form. Product TV and then translations and the common torus quotient give an error at most \(\epsilon\) for the whole batch, jointly with any stipulated source signals independent of the entire error draw. Any common deterministic observation or digitization preserves that bound. The lower bound need not survive the torus quotient. It does not give a lower bound against arbitrary nonspherical components, nor a product-of-support lower bound for coupled cross-place finite mixtures. The output does not retain the original latent widths; comparing those continuous widths in TV with a finite table would instead give distance one. No claim is made that every conditional query of the existing proof sees the same average batch, or that the proof's oracle or quantum step can be removed.

For prior art, [Ma–Wu–Yang, §5.4](https://arxiv.org/pdf/2404.08913) treats local moment matching, the convolution/Toeplitz lower-bound route, and the order \( \log(1/\epsilon)\) for a compact one-dimensional scale example. These techniques are not new here. The [Loregian–Mercuri–Rroji variance-Gamma approximation](https://doi.org/10.1016/j.spl.2011.11.014) uses positive Gauss–Laguerre quadrature for a finite normal mixture. No novelty is claimed for the very existence of a finite mixture or for Gaussian quadrature. The contribution in (1) is the sharp number of positive **shared** scales in the indicated joint block/accuracy regime for a shifted Gamma prior: the complex variance \(L^1\) bound with dimension-sensitive localization, and the log radial inverse-filter argument combined with a period chosen from the actual Gamma tails. The associated checker verifies small exact algebraic identities used in the positive quadrature and radial spectral proof, not any numerical inference, hypothesis test on an actual system, or parameter recommendation.
