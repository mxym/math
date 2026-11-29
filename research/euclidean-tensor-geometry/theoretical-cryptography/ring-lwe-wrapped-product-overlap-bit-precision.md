# High-bit-precision overlap of two specified product wrapped Gaussians

We give a deterministic computation of the **population** total variation distance of two fully supplied product laws. The bit cost is polynomial at exponentially small absolute error when enough coordinate densities differ by at least inverse-polynomial size. The computation neither takes an observation nor chooses a hypothesis or center from data. In the dyadic canonical chart it applies to known forward error laws at their already prescribed means.

## 1. Statement

Write \(dx/(2\pi)\) for probability Haar on the circle of length \(2\pi\). The input consists of two lists of positive rational heats \(t_i,s_i\ge20\) and rational phases \(a_i,b_i\bmod 1\), \(1\le i\le n\). Let
\[
 p_i(x)=1+2\sum_{k\ge1}e^{-t_i k^2}\cos(k(x-2\pi a_i)),
 \qquad
 q_i(x)=1+2\sum_{k\ge1}e^{-s_i k^2}\cos(k(x-2\pi b_i)).
\]
Let \(p=\prod_i p_i\), \(q=\prod_i q_i\) as densities on the product torus. The Haar factor is also allowed, by taking its nome \(e^{-t_i}\) or \(e^{-s_i}\) to be zero. Define the first-mode separation
\[
 D_i=\left|e^{-t_i}e^{-2\pi i a_i}
                 -e^{-s_i}e^{-2\pi i b_i}\right|.
\]
Assume that a set of \(r\ge1\) coordinates has specified rational lower bound \(D_i\ge d>0\). This promise is only on the known descriptions; one can certify a bound with slack by approximating the displayed two complex numbers. Each other coordinate is arbitrary in the stated heat range, and can even have \(D_i=0\).

**Theorem.** For an integer \(P\ge1\), \(d_{\rm TV}(p,q)\) is deterministically approximable to absolute error \(2^{-P}\) in bit time polynomial in the complete input length, \(P\), and
\[
                          U=\left\lceil 10^6/d\right\rceil
                                 2^{\lceil 2(P+12)/r\rceil}.       \tag{1}
\]
In particular this is polynomial in the input and \(P\) whenever \(d\ge(n+P+2)^{-C_1}\) and \(P\le C_2 r\log_2(n+P+2)\) for fixed constants \(C_1,C_2\). It is an **additive** precision result for these continuous laws, not a relative guarantee for a vanishing distance. The algorithm does not assume that the output density is close to Haar in TV.

For example, two distinct declared heat families with first modes of order \(n^{-1/2}\) and a uniformly bounded away from one ratio on a fixed positive fraction of the positions can use the same prescribed means. The theorem still allows \(P\) of order \(n\), even though the distance need not go to either endpoint. For instance if all first-mode differences with equal phases are \(c/\sqrt n\) for fixed \(c>0\) and both nomes are \(O(n^{-1/2})\), then \(\int\sqrt{p_iq_i}=1-D_i^2/4+O(n^{-3/2})\) by Taylor expansion about one. The product Hellinger affinity tends to \(e^{-c^2/4}\); the inequalities \(1-\mathrm{affinity}\le d_{\rm TV}\le\sqrt{1-\mathrm{affinity}^2}\) give the asserted two-sided separation. Contrast the \(\operatorname{poly}(1/\epsilon)\) accuracy scalings in [Feng–Liu–Liu, SODA 2024](https://doi.org/10.1137/1.9781611977912.70) for finite product distributions and [Bhattacharyya–Feng–Srivastava, AISTATS 2025](https://proceedings.mlr.press/v258/bhattacharyya25a.html) for general unwrapped Gaussians: neither algorithm is being invoked here. Their relative-error goals are different.

## 2. Exact scalar frequency integral

For complex \(u\), define
\[
 H_i(u)=\int p_i(x)^{1/2+iu}q_i(x)^{1/2-iu}\,\frac{dx}{2\pi}.
\]
The real positive densities in this integral use their real logarithms. In particular \(H_i\) is entire. For \(|\Im u|\le1/4\), Hölder with the two positive complementary real exponents proves \(|H_i(u)|\le1\), independently of \(n\) and the real part of \(u\).

For positive real \(v,w\), put \(X=\log(v/w)\). The identity
\(\min(v,w)=\sqrt{vw}e^{-|X|/2}\) and the Fourier transform of \(e^{-|X|/2}\) give
\[
 1-d_{\rm TV}(p,q)=
 \frac1\pi\int_0^\infty
       \Re \left[\frac{\prod_i H_i(u)}{u^2+1/4}\right]du.             \tag{2}
\]
Indeed the two-sided inverse transform has \(1/(2\pi)\) and this same denominator. Fubini is justified by integrable \(1/(u^2+1/4)\) and the product Hellinger bound. Conjugacy gives the half-line formula. This step uses no approximation of the log-likelihood distribution by a normal.

## 3. Uniform stationary phase even close to cancellation

Put \(\tau=2^{-20}\), a common upper bound for all nomes. For one coordinate write \(z=e^{-t}e^{-2\pi i a}\), \(w=e^{-s}e^{-2\pi i b}\), \(D=|z-w|>0\). The \(k\)-th complex mode is \(F_k(z)=z^k|z|^{k^2-k}\). Its real differential on the disk \(|z|\le\tau\) has norm at most \(k^2\tau^{k^2-1}\), including at zero. The exponent \(k^2-k\) is even, so there is no singular derivative at zero. It follows, for the maximum of the first three sup norms (orders \(0,1,2\)), that
\[
 \|p_i-q_i-2\Re[(z-w)e^{ix}]\|_{C^2}
        \le 2D\sum_{k\ge2}k^4\tau^{k^2-1}\le 100D\tau^3, \qquad
 \|p_i-1\|_{C^2},\ \|q_i-1\|_{C^2}\le3\tau.
\]
For instance for the first series the ratio of successive terms for \(k\ge2\) is at most \((3/2)^4\tau^5\); the first term is \(32\tau^3\). The other bound follows the same way, with first term \(2\tau\).

Use
\[
 \log p_i-\log q_i=(p_i-q_i)\int_0^1((1-v)q_i+vp_i)^{-1}\,dv .
\]
The \(C^2\) norm of the reciprocal factor minus 1 is at most \(20\tau\), by differentiating a number within \(3\tau\) of one and with both derivatives at most \(3\tau\). Leibniz's rule and the preceding bounds give
\[
 \left\|\frac{\log p_i-\log q_i}{D}
                    -2\cos(x+\arg(z-w))\right\|_{C^2}
                   \le 300\tau < 1/100.                           \tag{3}
\]
Thus the small divisor \(D\), even if much smaller than an individual nome, is the correct phase scale. The positive amplitude \(A=\sqrt{p_iq_i}\) has sup norm at most 2 and first derivative sup norm at most 1.

For completeness, split a period where the absolute cosine in (3) is at least \(1/2\), and its complement. There are at most five intervals after cutting at the period's endpoint. On the first part the normalized phase \(\psi=(\log p_i-\log q_i)/D\) has \(|\psi''|\ge 9/10\) with constant sign on each interval, and on the second \(|\psi'|\ge 1\), \(|\psi''|\le3\). For \(\lambda=|u|D\ge1\), on a first-part interval discard \(|\psi'|\le\lambda^{-1/2}\) at cost at most \(5\lambda^{-1/2}\) before Haar normalization. On each of at most two remaining pieces integration by parts uses the boundary terms \(A/(i\lambda\psi')\), the term with \(A'\), and the total variation of \(1/\psi'\), controlled by its largest endpoint magnitude since \(\psi'\) is monotone with no zero there. This gives \(O(\lambda^{-1/2})\) with absolute constants. On a second-part interval integrate by parts directly, bounding the derivative of \(1/\psi'\) by 3, to get \(O(\lambda^{-1})\). These estimates, or adding the displayed bounds over the five intervals, give the conservative
\[
                   |H_i(u)|\le
                          \min\{1,1000(|u|D)^{-1/2}\}
                            \qquad(u\in\mathbb R).                 \tag{4}
\]
For \(\lambda<1\) the Haar Hellinger bound suffices. For unmarked coordinates it suffices to use \(|H_i|\le1\), even when their phase is identically zero. Applying (4) to the \(r\) marked coordinates for \(u\ge U\), their product is at most \(2^{-P-12}\) by (1). The discarded integral in (2) is bounded by \(2^{-P-12}/U\). This uniform tail, not stationary phase in the high-dimensional product directly, makes negligible absolute error affordable.

## 4. Deterministic evaluation with binary input

Here are elementary finite rules, including the guard at the non-smooth overlap threshold in (2).

First, compute \(H_i(u)\) at given real rational \(u\in[0,U]\). The scalar density series is holomorphic for complex \(x\); for \(|\Im x|\le1/4\) the distance of each density from one is at most \(2\sum_{k\ge1}\tau^{k^2}e^{k/4}\le4\tau\). There is a single analytic logarithm given by the power series about one. The integrand for \(H_i(u)\) is periodic and has modulus at most \(e^{C(1+U)}\) there. Move the contours for its Fourier coefficients by \(\pm i/4\). A periodic \(N\)-node trapezoidal rule therefore has error at most \(C'e^{C(1+U)-N/4}/(1-e^{-N/4})\): the nodes select precisely multiples of \(N\). This is the usual analytic periodic estimate (e.g. [Trefethen–Weideman, Theorem 3.2](https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf)). Accuracy \(2^{-Q}\) needs \(N=O(U+Q+1)\). At the real nodes the densities are bounded away from zero, and their powered expression has derivative in the two positive density values bounded by \(O(U+1)\). The scalar Gaussian series can be truncated after \(O(Q+\log(U+2)+1)\) terms, then evaluated with \(O(Q+\log(U+2)+1)\) guard precision or more to allow summation. A numerically large \(t_i k^2\) is simply compared to a polynomial-bit cutoff before evaluating its negligible exponential. Angles use rational mod-one arguments. Logs, square roots and phases are ordinary polynomial-bit elementary evaluations on these inputs. Thus the specified \(H_i(u)\) cost is polynomial in \(U,Q\) and the binary descriptions, not in the numerical heats or \(2^Q\).

For the outer integral, the complex function
\[
             G(u)=\frac{\prod_i H_i(u)}{u^2+1/4}
\]
has modulus at most 16 throughout \(|\Im u|\le1/4\), by the complementary-exponent Hölder bound and the distance to the two poles. Partition \([0,U]\) into intervals of length at most \(1/64\). On an interval centered at \(m\) of half-length \(h\le1/128\), its degree-\((k-1)\) Taylor polynomial about \(m\) has uniform error at most \(32(8h)^k\) by Cauchy on the circle of radius \(1/8\). Instead of taking derivatives, use interpolation at \(k\ge2\) equispaced points of the interval. Its Lebesgue bound is at most \((2e)^{k-1}\): each cardinal basis polynomial is bounded by \((k-1)^{k-1}/(j!(k-1-j)!)\), and sum over \(j\). Consequently integrating the interpolant costs an error at most \(C(U+1)(2e/16)^k\) in total. Choose \(k=O(P+\log(U+2))\) to make this less than \(2^{-P-12}\). The integration weights are exact rational integrals of the cardinal polynomials. Their aggregate absolute norm is at most \(U(2e)^{k-1}\); computing them exactly in rational arithmetic has polynomial bit complexity in the degrees and interval and node encodings.

Compute each \(H_i\) at a real node with \(Q=P+O(k+\log(U+2)+\log(n+1))\) bits, with sufficiently large fixed constants. Errors of their product grow by at most \(2n\) times the per-factor tolerance since all true factors have modulus at most one. A corresponding approximation of \(1/\pi\) and rational finite arithmetic give the requested error in (2). Taking \(1-\) the overlap and clipping to \([0,1]\) proves the stated additive error. The resulting deterministic time can have a large power of \(U\); the theorem needs only its polynomial dependence, not a benchmark speed or a guarantee that (1) is optimal.

## 5. Ring-LWE connection and limitations

In the full dyadic cyclotomic ring the power basis has diagonal canonical trace metric. A prescribed **spherical** canonical Gaussian error, expressed in its trace-dual torus coordinates, therefore has independent wrapped Gaussian coordinates. The same holds for an already specified diagonal coefficient metric. At a **given** mean from the standard forward law, the two mathematical lists above compare its predeclared heat or phase profiles. For example no modular factorization, canonical field-isolation step, or lattice Gaussian input oracle is needed to compute the TV error budget of applying a declared spherical heat adjustment in this chart. The high-bit result concerns whole-product TV, not just a coordinatewise triangle bound.

A general ideal metric, arbitrary anisotropic canonical noise in the dyadic coefficient chart, an unconditioned mixture over a common latent label, and a shared random width integrated out are not asserted to be such products. This value computation supplies no test of observed data and does not remove a decision oracle or a quantum step in the [standard reductions](https://eprint.iacr.org/2017/258). All inputs are supplied distributions, and the result is purely an evaluation theorem. The accompanying finite replay tests rational/formal bounds and toy analytic identities; it does not implement a forward sampler, a statistical test or any cryptographic system.
