# A positive coarse-grid reconstruction with an explicit Gaussian heat allowance

A finite response chart need not preserve an arbitrarily fine discretization of a fully given wrapped Gaussian forward law. If one can reserve a known small **heat variance** for the reconstruction, a positive kernel from a coarse bin index already attains exponentially small error in the number of bins. It preserves the Haar null exactly. The kernel is not an estimator of a center or a width; it is one fixed randomized map for all the stipulated shifts and all sufficiently broad input Gaussians.

This gives a classical representation option for the standard finite-input convention in [PRSD §2](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf). It does not justify interpreting an arbitrary measurable real oracle as receiving the same exact inputs on a computer. In particular the heat allowance is a change of the known **input** experiment, not a same-width reverse map.

## 1. Statement and kernel

On \(\mathbb T=\mathbb R/\mathbb Z\) write \(G_s\) for the centered wrapped Gaussian of Fourier coefficients \(e^{-s k^2}\), \(k\in\mathbb Z\). Thus \(s\) is heat; the corresponding unwrapped variance is \(s/(2\pi^2)\). Let \(m\ge1024\) equal response bins have centers \(c_j=(j+1/2)/m\), \(j=0,\ldots,m-1\), and set
\[
                        t=\frac{64}{m},\qquad J=\lfloor m/1024\rfloor.
\]
Let \(P_J(z)\) be the degree-\(2J\) Taylor truncation at zero of \((\pi z/\sin\pi z)^2\). Define a periodic function \(A\) by its Fourier coefficients
\[
                             \widehat A(k)=e^{-t k^2}P_J(k/m).     \tag{1}
\]
The function \(A\) is an actual probability density and satisfies \(G_t/2\le A\le 3G_t/2\).

The reconstruction of an input bin \(j\) returns \(c_j+U+W\bmod1\), with \(U\) independent uniform on \([-1/(2m),1/(2m)]\) and \(W\sim A\) independent. Universal constants \(C,\kappa>0\) give, uniformly in \(s\ge1/m\) and every real center \(u\),
\[
       \operatorname{TV}\big(\operatorname{Bin}_m(G_s+u) K_m,\,
                                               G_{s+t}+u\big)
                         \le C e^{-\kappa m}.                      \tag{2}
\]
The uniform distribution on the \(m\) bin indices is mapped to Haar **exactly** in the ideal kernel. No divisibility among bin count, center denominators, and an abstract coefficient modulus is needed.

For a prescribed \(d\)-dimensional wrapped Gaussian whose coefficient heat matrix is expressed by Fourier coefficients \(e^{-k^{\mathsf T}Qk}\), suppose **\(Q\succeq I_d/m\)**. Apply the same rule independently coordinate by coordinate. The output from the binned version of the given law is within \(Cd e^{-\kappa m}\) of the given shift plus the wrapped Gaussian with heat matrix \(Q+tI_d\). This dimension bound also holds jointly with all retained public labels or shared latent variables on which the known centers and matrices depend, provided the same lower floor holds conditionally.

Equivalently, to represent a prescribed target with heat \(Q_{\rm target}\succeq(65/m)I_d\), use the binned **input** at \(Q_{\rm target}-(64/m)I_d\), then this positive reconstruction. Taking \(m\) of order \(P+\log(d+1)\) at a fixed positive target eigenvalue floor gives error \(2^{-P}\), with a known debit \(64/m\) in heat. There is no claim of this resolution at exactly the same input and output widths. Runtime of our bit construction is polynomial in \(m\), not merely in \(\log m\).

## 2. Positivity of the completed reciprocal-sinc filter

Put \(R=1/2\) and write \(P_J(z)=1+\sum_{j=1}^J a_j z^{2j}\). Euler's sine product shows that on \(|z|=R\),
\[
        \left|\frac{\sin\pi z}{\pi z}\right|
                 \ge\prod_{r=1}^\infty (1-R^2/r^2)=2/\pi .
\]
Consequently \(|a_j|\le 3R^{-2j}\) by Cauchy's estimate. The important point is to bound the correction **relative to the Gaussian near the far side of the circle**, not just in absolute Fourier norm.

On the real line write \(g_t(x)=\sqrt{\pi/t}\,e^{-\pi^2x^2/t}\). The inverse Fourier transform of \(u^{2j}e^{-t u^2}\), with exponent \(e^{2\pi i u x}\), can be evaluated by moving the contour by \(i\pi x/t\); it has modulus at most
\[
              g_t(x)\big(\sqrt{j/t}+\pi |x|/t\big)^{2j}.           \tag{3}
\]
Indeed completing the square leaves the expectation of the polynomial \((V+i\pi x/t)^{2j}\) for \(V\sim N(0,1/(2t))\). Its \(2j\)-th absolute moment root is at most \(\sqrt{j/t}\), and the triangle inequality in \(L^{2j}\) gives (3). The contour shift is justified for the Gaussian times a polynomial because the vertical side integrals vanish as the real bounds grow.

Put \(v=(1/256+\pi/64)/R<1/9\). For \(|x|\le1\), (3) with \(j\le m/1024\) bounds the correction series, divided by \(g_t(x)\), by \(3v^2/(1-v^2)<3/80\). For \(|x|=s'>1\) the same estimate before summing bounds its \(j\)-th term by \(3v^{2j}(s')^{2j}g_t(x)\). On periodizing over \(x+\ell\), compare such a term with the nearest translate's Gaussian, whose distance from 0 is at most \(1/2\). Since \(2j\log s'\le(m/1024)((s')^2-1)\), the relative bound is at most
\[
                      3v^{2j}\exp\!\big(-(\pi^2 m/256)(s')^2\big).
\]
Here we use \(t=64/m\) and \(s'>1\). Summing these tails over the integer translates gives a multiplier less than 1 even at \(m=1024\), for example by shell counting and \(\pi>3\). Thus the entire correction has absolute value less than \(G_t/2\). The periodized polynomial transforms give exactly (1) by Poisson summation or by computing each of their Fourier integrals directly. The zeroth coefficient is 1. This proves positivity, normalization, and the uniform domination used in the sampler below. A finite reciprocal-sinc Fourier correction without this relative argument need not define a positive probability kernel.

## 3. Frequency aliases and arbitrary shifted inputs

Write \(S(z)=\sin(\pi z)/(\pi z)\), \(S(0)=1\). For a scalar Gaussian input of shift \(u\), the Fourier coefficient of the distribution concentrated at the recorded bin centers is
\[
   b_k=\sum_{\ell\in\mathbb Z}(-1)^\ell
          S\big((k+\ell m)/m\big)
          e^{-s(k+\ell m)^2} e^{-2\pi i(k+\ell m)u}.                \tag{4}
\]
To see the half-cell sign, integrate the Fourier series over each symmetric bin, which gives the first factor \(S\). Discrete averaging over the centers keeps frequencies equal modulo \(m\) and multiplies the surviving difference \(\ell m\) by \(e^{2\pi i\ell/2}\). Formula (4) is absolutely convergent, and \(|b_k|\le1\) because it is the Fourier coefficient of a probability. The reconstruction coefficient is \(b_k e^{-t k^2}P_J(k/m)S(k/m)\).

For \(|k|\le m/4\), the \(\ell=0\) term differs from the desired coefficient \(e^{-(s+t)k^2}e^{-2\pi iku}\) by the factor \(P_J(k/m)S(k/m)^2-1\), of absolute value \(O(4^{-J})\) by the same Cauchy estimate. The remaining terms of (4) have sum of absolute values at most \(O(e^{-c m})\) for a constant \(c>0\), since \(|k+\ell m|\ge(|\ell|-1/4)m\) and \(s\ge1/m\). The factors multiplying them are bounded on this low range. All these estimates are uniform in the arbitrary shift.

For the large frequencies use the global upper bound
\[
          |P_J(k/m)|\le 3(J+1)\max(1,(|k|/(Rm))^{2J})
                      \le 3(J+1)\exp\!\big( J k^2/(R^2m^2)\big).
\]
This follows from \(\log w\le w^2/2\) for \(w\ge1\). Multiplying by \(e^{-t k^2}\) leaves a bound \(3(J+1)e^{-32 k^2/m}\) by the chosen constants. The sum for \(|k|>m/4\), also for the desired Gaussian coefficients, is \(O(e^{-c' m})\) with a smaller absolute \(c'>0\). The low-frequency count is \(O(m)\), so summing the errors and absorbing polynomial factors proves (2). For an exactly uniform bin index the only nonzero input-center frequencies are multiples of \(m\); the one additional uniform-box factor \(S(k/m)\) kills all the nonzero ones. This proves exact Haar output.

For the vector conclusion, first split off an independent spherical Gaussian of heat \(1/m\) in the declared coefficient coordinates. The rest is a possibly correlated Gaussian, including singular remainder, and may be combined with the stipulated shift. Condition on this remainder and all retained variables. The input now has independent scalar heat-\(1/m\) coordinates at arbitrary shifts, so (2) and a product hybrid give the \(Cd e^{-\kappa m}\) bound. Integrating the conditioning gives exactly the target heat \(Q+tI_d\) in the ideal comparison, and retains the law of the conditioned variables. The proof does not assume that source bins are unconditionally independent or that a shared width can be redrawn per coordinate.

## 4. Bit precision and the scope for Ring-LWE

To implement \(W\sim A\) at a requested precision, rejection from the ordinary wrapped \(G_t\) has an absolute constant rate, using the ratio \(A/G_t\) and the domination in §2. Its evaluation is polynomial bit work in \(m\) and the desired precision. The denominator is uniformly bounded below by \(\sqrt{\pi/t}e^{-\pi^2/(4t)}\) from the nearest translate, whose logarithmic magnitude is \(O(m)\). Both Fourier series and their first derivatives have explicitly bounded tails by §3 (multiplication by \(|k|\) does not change Gaussian convergence). Thus a polynomial cut and working precision polynomial in \(m\) and the requested bits (including the (O(m)) binary denominator guard), suffice for a uniformly accurate bounded acceptance coin. The coefficients of \(P_J\) are computable by the finite formal-power-series recursion for the square inverse of the sine series. Denominators and powers are controlled by the analytic coefficient and high-frequency bounds; polynomial-bit interval arithmetic suffices.

As usual, a finite random output is not asserted to be TV-close to a continuously supported law. Couple the normal proposal and the independent uniform box to bounded dyadic approximations, cutoff the Gaussian tails, and put guard bits into the acceptance coin using the derivative bounds above. Caps on rejection and on uniform comparisons give any requested failure probability and any requested closeness in the circular metric away from failure. If both sides use a specified final finite coefficientwise encoding, an error in their coupled observations can occur only near its bin boundaries or on the exceptional event. The reconstructed conditional densities are uniformly bounded in each coordinate: \(A\le3G_t/2\) and convolution with the independent box and a center mixture cannot raise the sup norm. Since \(\|G_t\|_\infty=O(1+\sqrt m)\), the probability of a boundary crossing for a dyadic positional error \(\rho\) is at most a constant times \(\rho(1+\sqrt m)\) times the total number of scalar boundaries across coordinates. This proves a bounded-bit implementation to any desired TV error on the final finite encoding. The ideal kernel preserves Haar; the finite implementation has its stated controllable approximation, or can use directly generated uniform final bins for the separately stipulated Haar experiment.

In a standard dyadic cyclotomic coefficient chart the canonical metric is a common scalar times the power-basis metric, so for **given spherical forward laws** the heat allowance and debit are spherical in either convention. For a stipulated conditional anisotropic law one instead uses its given lower coefficient floor. Labels generated from ring multiplication and shared Gaussian parameters may be retained because the comparison is uniform in shifts and conditional charts. Neither a secret, an input label, nor an actual width parameter is estimated. What can be reduced is the internal front-end bin resolution needed for a given Gaussian generation/comparison, if a known \(64/m\) heat allowance is available. This is not a proof that the original input distribution or its hardness assumption can be changed freely. It does not decrease the required stock in Lemma 6.6, extend the decision oracle's own precision guarantees, or remove the outer quantum step.

There is prior positive interpolation of already binned distributions, e.g. [Carter, *A continuous Gaussian approximation to a nonparametric regression in two dimensions, §2*](https://carter.faculty.pstat.ucsb.edu/discrete.pdf), and a [same-width dyadic deficiency result](ring-lwe-quantized-experiment-deficiency.md) in this repository. Neither same-width guarantee gives the present explicit heat-debit comparison. Reciprocal sinc and frequency aliases are classical; the key new proof here is that a line-Gaussian-relative truncated correction stays **positive** at a heat of order \(m^{-1}\), producing exponential output accuracy with exact ideal Haar preservation. We neither assert this heat order is necessary nor treat a signed deconvolution as a Markov kernel.

The companion verifier checks the finite Taylor, alias-sign, and bound arithmetic. The analytic positivity and exponential estimates are proved above.
