# The fixed-phase mean in Brent's random-map calculation

Source: Richard P. Brent, [*An improved Monte Carlo factorization algorithm*](https://doi.org/10.1007/BF01933190), BIT 20 (1980), 176–184 ([author-hosted paper](https://maths-people.anu.edu.au/~brent/pd/rpb051i.pdf)), §§2–4. This note concerns only evaluations of an abstract, uniformly random function in the period-finding model of those sections. It does not study the later factorization variants, any modular map, the probability of finding a divisor, or bit time.

Section 2 defines an independent uniform logarithmic phase \(u\) and also mentions using fixed \(u=0\). The mean \(1.9828\ldots\) in (4.7) averages over the phase. Under the same random-function assumption, the fixed-phase model has a nonconstant periodic limiting mean as a function of \(\log_2\sqrt N\). The effect is small but does not vanish with \(N\).

## 1. Fixed dyadic boundaries and finite random maps

Let \(F\) be uniform among all maps of an \(N\)-point set to itself, with a fixed starting point. Write \(m\ge0\) for the tail length and \(n\ge1\) for the period of its orbit, so \(\tau_N=m+n\) is the first repeat index. Let \(W_N\) count only the function evaluations in the paper's \(B_2\) period calculation with \(u=0\).

The exact integer boundaries from §2 are \(0,2,4,8,\ldots\); no rounding is needed at \(u=0\). At an anchor \(j<m\) the orbit never returns to its anchored value. At an anchor \(j\ge m\) the first return is after \(n\) more evaluations. Except for the initial interval and its bounded-size cases, the first applicable anchor is consequently the least power of two at least \(\max(m,n)\), since a later block beginning at \(j\) has length \(j\). In all cases,
\[
 W_N=n+2^{\lceil\log_2\max(m,n)\rceil}+E_{m,n},\qquad |E_{m,n}|\le2.
 \tag{1}
\]
The exceptional pairs are \((m,n)=(0,1),(0,2),(1,1)\): the first interval can finish at \(1\) or \(2\), and the first positive anchor is \(2\), not \(1\). This is the boundary convention of §2, not the shifted anchors in every later presentation.

As long as an orbit visits new points, the images just exposed are independent uniform choices. This gives, for \(1\le r\le N\) and \(0\le j<r\),
\[
 \Pr(\tau_N=r,\ m=j)=\frac1N\prod_{\ell=1}^{r-1}(1-\ell/N),
 \qquad
 \Pr(\tau_N>r)=\prod_{\ell=1}^{r}(1-\ell/N).
 \tag{2}
\]
The latter probability is at most \(\exp(-r(r+1)/(2N))\) up to \(r=N\) and is zero thereafter. Consequently \(\tau_N/\sqrt N\) tends to a Rayleigh variable \(T\), density \(t e^{-t^2/2}\) on \(t>0\). Conditional on \(\tau_N=r\), \(m/r\) is uniform on the grid \(\{0,1/r,\ldots,(r-1)/r\}\). As \(r\) tends to infinity in probability, this gives the joint limit
\[
 (m/\sqrt N,n/\sqrt N)\ \Longrightarrow\ (\mu,\nu):=(TU,T(1-U)),
 \tag{3}
\]
with \(U\) uniform on \([0,1]\) and independent of \(T\). The tail estimate in (2) makes all fixed positive moments of \(\tau_N/\sqrt N\) uniformly integrable when the moment of one higher order is used.

## 2. The phase-dependent limit

Put \(\theta_N=\{\log_2\sqrt N\}\), viewed modulo one, and define
\[
 Z=\max(\mu,\nu),\quad H_\theta(z)=2^{\lceil\log_2 z+\theta\rceil-\theta}\ (z>0),
 \quad G(\theta)=\mathbb E[\nu+H_\theta(Z)].
\]
Every subsequence with \(\theta_N\to\theta\) on the circle satisfies
\[
 \frac{W_N}{\sqrt N}\ \Longrightarrow\ \nu+H_\theta(Z),
 \qquad
 \frac{\mathbb E W_N}{\sqrt N}\ \longrightarrow\ G(\theta).
 \tag{4}
\]
Indeed, the normalization of the dyadic term in (1) is exactly \(H_{\theta_N}\) of the normalized maximum. The discontinuities in its argument occur only at a countable set of thresholds, and \(Z\) has a continuous distribution. The term is bounded by twice that maximum, so (2)–(3) also justify convergence of means. The same argument shows \(G\) is continuous and periodic. Every phase can be realized along integer \(N\), for example by taking integer parts of \(4^{k+\theta}\). It follows by compactness that (4) describes all subsequential laws, and that \(\mathbb E W_N/\sqrt N=G(\theta_N)+o(1)\) without any restriction on the integer sizes.

## 3. Fourier coefficients and the phase average

Let \(a=\log 2\), \(\omega_k=2\pi k/a\), and use the convention \(\widehat G(k)=\int_0^1G(\theta)e^{-2\pi i k\theta}\,d\theta\). The periodic factor \(h(x)=2^{\lceil x\rceil-x}\) satisfies \(\widehat h(k)=1/(a+2\pi i k)\) by integration over \(0<x<1\). Since \(H_\theta(z)=z h(\theta+\log_2 z)\), for \(k\ne0\) we obtain
\[
 \widehat G(k)
  =\frac{\mathbb E[Z^{1+i\omega_k}]}{a+2\pi i k}
  =\frac{3\,2^{(1+i\omega_k)/2}\Gamma((3+i\omega_k)/2)}
           {2(2+i\omega_k)(a+2\pi i k)} .
 \tag{5}
\]
To verify the second equality, write \(Z=TV\) with \(V=\max(U,1-U)\), whose density is \(2\) on \([1/2,1]\). The two independent moments at \(s=1+i\omega_k\) are
\[
 \mathbb E T^s=2^{s/2}\Gamma(1+s/2),\qquad
 \mathbb E V^s=\frac{2(1-2^{-s-1})}{s+1}=\frac{3}{2(2+i\omega_k)}.
\]
These operations are justified by \(|Z h(\theta+\log_2 Z)|\le2Z\) under the phase integral. The gamma function has no zeros, so the first harmonic is nonzero. In fact, the gamma recurrence and reflection formula give
\[
 |\widehat G(k)|
 =\frac{3\sqrt{2\pi}}
 {4a\sqrt{4+\omega_k^2}\sqrt{\cosh(\pi\omega_k/2)}}\qquad(k\ne0).
\]
Thus these coefficients give an absolutely convergent Fourier profile. As a numerical scale check, the magnitude of the first coefficient is about \(0.00033438\); nonconstancy follows from (5), not from the numerical value.

The mean across phases is
\[
 \widehat G(0)=\mathbb E\nu+\frac{\mathbb E Z}{\log 2}
 =\sqrt{\pi/8}\left(1+\frac{3}{2\log 2}\right),
\]
which is precisely (4.7). In particular the phase average is valid as stated, but it is not a phase-independent leading constant for (1). For comparison, [Bai–Brent 2008, Theorem 2.5](https://maths-people.anu.edu.au/~brent/pd/rpb231.pdf) gives the deterministic boundary count for a shifted dyadic convention. The distinction quantified here is the limiting random-map phase profile, not a new period-finding method.
