# Near-spectral positive heat compression when the heat time shrinks

A finite positive bottleneck for a heat channel must use at least its spectral dimension, while a uniformly sampled Gaussian bridge pays a packing factor. We give an interpolation bound when the heat time itself vanishes on the inverse logarithmic error scale. The construction uses a coarse positive grid only for a low band and then one probability law per real output mode above that band. Unlike a fixed-time positive Fourier construction, its low-band cost is controlled even though the minimum heat density tends exponentially to zero.

## 1. Model and statement

Let \(X=\mathbb R^d/\Gamma\) be a fixed flat torus, with Haar probability and covering radius \(\rho>0\), and let \(\Gamma^*\) be the dual lattice. The heat density \(p_t\) in our normalization has \(\widehat p_t(k)=e^{-\pi t|k|^2}\) and equals the periodization of \(\operatorname{covol}(\Gamma)t^{-d/2}e^{-\pi|x|^2/t}\). The target at a supplied input \(x\in X\) is \(p_t(x-y)\,dy\). A positive \(r\)-symbol approximation has output distributions \(\nu_1,\ldots,\nu_r\), and nonnegative row weights summing to one, giving \(\sum_j a_j(x)\nu_j\). Write \(r_+(t,\varepsilon)\) for the least \(r\) achieving uniform row TV error at most \(\varepsilon\). The model and the bridge/grid comparisons are as in the [fixed-time result](https://github.com/mxym/math/blob/fbbc17b966432ed1cfc9009a970d08a58e672b17/research/euclidean-tensor-geometry/theoretical-cryptography/positive-torus-heat-compression.md).

Put \(L=\log(1/\varepsilon)\), \(R=\sqrt{L/(\pi t)}\) and \(B=\operatorname{covol}(\Gamma)v_d R^d\), where \(v_d\) is unit-ball volume. Write \(\Delta_d\) for the maximal lattice sphere-packing density in dimension \(d\). In the regime \(t\to0,\ L\to\infty\) with
\[
  \frac{tL}{\pi\rho^2}\longrightarrow\Lambda\in[0,\infty],
\]
set
\[
 \alpha_0=\frac{9-\sqrt{17}}8,\qquad
 \eta(\Lambda)=
 \begin{cases}
   1,&0\le\Lambda\le4,\\[2pt]
   [\sqrt{\Lambda}\min(\alpha_0,\,1-\Lambda^{-1/2})]^{-1},
                                      &4<\Lambda<\infty,\\[2pt]
   0,&\Lambda=\infty .
 \end{cases}                                                          \tag{1}
\]
Then
\[
 1\ \le\ \liminf\frac{r_+(t,\varepsilon)}B
     \ \le\ \limsup\frac{r_+(t,\varepsilon)}B
     \ \le\ 1+(\Delta_d^{-1}-1)\eta(\Lambda)^d.                          \tag{2}
\]
In particular \(r_+(t,\varepsilon)\sim B\) if \(tL\to\infty\), even when \(t\to0\). For any fixed \(4<\Lambda<\infty\), the upper bound is strictly below the heat-bridge constant in dimensions 8 and 24. The previous bridge lower bound applies there since \(\log(1/t)=o(L)\). Formula (2) is an upper-bound tradeoff, not a matching constant for every finite \(\Lambda\), and \(4\) is a sufficient threshold for this separation rather than a necessary one.

This is a comparison of specified forward probability laws. It neither recovers an input from a sample nor asserts a result about an implemented protocol.

## 2. Positive truncations and the band choices

The lower bound in (2) is the earlier spectral inverse-kernel bound in its uniform-time form; it applies to arbitrary output measures. If \(\Lambda\le4\), use the earlier optimal grid upper bound. We prove the hybrid upper bound for \(4<\Lambda\le\infty\).

For all sufficiently small \(t\) put
\[
 \Lambda_t=\frac{tL}{\pi\rho^2},\quad
 \alpha=\min(\alpha_0,1-\Lambda_t^{-1/2}),\quad
 a=\alpha t,\quad b=(1-\alpha)t,\quad s=ab/t,\quad
 U=(1+\sqrt t)\frac{\rho}{a},\quad M=(1+\sqrt t)R.                        \tag{3}
\]
Here \(\alpha>1/2\), it is bounded away from 1, and \((1-\alpha)\sqrt{\Lambda_t}\ge1\), so \(bM\ge(1+\sqrt t)\rho\). Also \(U<M\) for all large parameters and \(U/R\to\eta(\Lambda)\). Two inequalities explain the split:
\[
 \alpha^2\le1-\alpha,\qquad \alpha\le4(1-\alpha)^2.                   \tag{4}
\]
The latter is equality at \(\alpha_0\), and the former is strict there since its difference \(\alpha_0^2+\alpha_0-1=(53-13\sqrt{17})/32<0\). Both hold on the stated interval of \(\alpha\).

For notation let \(p_{c,\le V}\) denote Fourier truncation to the ball \(|k|\le V\) at time \(c\). When \(cV\) is bounded below by a positive constant, the omitted absolute mass is at most
\[
 C_\Gamma (V+1)^d e^{-\pi cV^2}.                                       \tag{5}
\]
Indeed in shells \([V+j,V+j+1]\) the number of dual-lattice points is at most \(C_\Gamma(V+j+1)^d\), and the exponential factor past the first shell has a geometrically summable bound because \(cV\) is bounded below. The constant can depend on that lower bound. On the other hand \(p_c(z)\ge\operatorname{covol}(\Gamma)c^{-d/2}e^{-\pi\rho^2/c}\) at every \(z\), by using a nearest lattice translate in its periodization.

Take \(h=p_{a,\le U}\), \(g=p_{b,\le M}\). Both are positive probability densities: \(aU=(1+\sqrt t)\rho\) and \(bM\ge(1+\sqrt t)\rho\), so (5) is \(o(c^{-d/2}e^{-\pi\rho^2/c})\) for each corresponding pair \((c,V)\). Here \(a,b\asymp t\). If \(M\) is larger than a fixed multiple of \(1/t\), the bound follows by monotonicity of the Gaussian tail and the estimate at \(V=(1+\sqrt t)\rho/b\), so no additional restriction on the growth of \(L\) is needed. In particular for small \(t\)
\[
       g(z)\ \ge\ 2w,\qquad
       w=\tfrac14\operatorname{covol}(\Gamma)b^{-d/2}
                                                   e^{-\pi\rho^2/b}.   \tag{6}
\]

## 3. Grid core preserves the low output coefficients exactly

Choose a full sublattice \(J\subset\Gamma^*\) with shortest nonzero length \(>2U\). It annihilates a finite subgroup \(Z\) of \(X\) with \(|Z|=[\Gamma^*:J]\). Use the positive grid core
\[
            K_0(x,y)=\frac1{|Z|}\sum_{z\in Z}h(x-z)g(y-z).            \tag{7}
\]
Its row integral is one, since the Fourier support of \(h\) intersects \(J\) only at zero. The Fourier coefficient in \(y\) at \(k\) with \(|k|\le U\) is exactly \(e^{-\pi t|k|^2}e(-k\cdot x)\), where \(e(t)=e^{2\pi it}\). In the two-factor sum, a frequency \(u\) of \(h\) and \(k\) of \(g\) contribute only if \(u+k\in J\). For \(|u|,|k|\le U\) this forces \(u=-k\). Thus the core makes no error on the low output band even though it is not a convolution operator in the higher band.

Subtract the same constant \(w\) from each \(g(y-z)\) in (7); by (6) this gives a positive factorization of \(K_0-w\) with mass \(1-w\) in each row and no additional symbols. Normalize the decoder densities by \(1-w\) and multiply their original weights by \(1-w\).

We bound the remaining nonconstant coefficient budget. The target high-band budget in \(p_{t,\le M}\) is at most \(C(U+1)^d e^{-\pi tU^2}=o(w)\), since
\[
                         tU^2\ \ge\
                    (1+\sqrt t)^2\,\frac{\rho^2}{b}                    \tag{8}
\]
by \(\alpha^2\le1-\alpha\). Subtracting the core adds high-band Fourier coefficients from nonzero \(j\in J\). Their absolute budget, allowing all output frequencies rather than only those \(\le M\), is at most
\[
 \begin{split}
  \sum_{j\in J\setminus0}\sum_{u\in\Gamma^*}
                                  e^{-\pi(a|u|^2+b|j-u|^2)}
   &\le C_\Gamma t^{-d/2}
                                  \sum_{j\in J\setminus0}e^{-\pi s|j|^2}\\
   &\le C_\Gamma' t^{-d/2}
                                    e^{-\pi s\lambda_1(J)^2}
     =o(w). 
 \end{split}                                                         \tag{9}
\]
For the first bound complete the square at \((b/t)j\). The sum of a fixed translated dual Gaussian is \(O_\Gamma(t^{-d/2})\) uniformly over its center (by Poisson summation or shell counts). For the second, count shells by packing disjoint balls of radius \(\lambda_1(J)/2\); the sum is \(O_d(e^{-\pi s\lambda_1(J)^2})\) once \(s\lambda_1(J)^2\ge1\). Finally \(\lambda_1(J)>2U\), so
\[
               s\lambda_1(J)^2>4sU^2
                 \ge (1+\sqrt t)^2\,\frac{\rho^2}{b}
\]
by the second inequality in (4). The factor \((1+\sqrt t)^2\) in (8)–(9) gives a growing exponent margin of order \(t^{-1/2}\) relative to (6), absorbing the polynomial factors. The estimates bound sums of supremum norms in \(x\) of the coefficient contributions, not merely a supremum of a sum.

## 4. One symbol per remaining real mode, and the count

Write the remaining row function \(p_{t,\le M}-(K_0-w)\) as
\[
                    w+\sum_\xi C_\xi f_\xi(x)\psi_\xi(y),
             \qquad U<|k_\xi|\le M,                                  \tag{10}
\]
where \(\psi_\xi\) is a zero-mean sine or cosine with absolute value at most one, \(C_\xi\ge0\), and \(|f_\xi|\le1\). Take \(C_\xi\) to be the supremum of the absolute real coefficient, discarding any zero coefficients. The sum of these numbers is \(o(w)\) by (8)–(9); converting conjugate pairs to two real coefficients loses at most a factor two. Such a function has an explicit positive mixture with one symbol per real mode and one extra symbol. Put
\[
 G_0(y)=1-w^{-1}\sum_\xi C_\xi\psi_\xi(y),\qquad
 G_\xi(y)=G_0(y)+\tfrac12\psi_\xi(y).
\]
They are probability densities for small \(t\). Give \(G_\xi\) weight \(2 C_\xi(1+f_\xi(x))\), and give \(G_0\) the remaining mass \(w\) minus the sum of these weights. These weights are nonnegative since the sum is \(o(w)\). Direct expansion gives (10). Together with the low-band core this is a positive exact representation of the full Fourier truncation \(p_{t,\le M}\). The Fourier cutoff has row TV error at most \(\varepsilon\) eventually: at \(M=(1+\sqrt t)R\) its tail relative to \(e^{-L}\) is at most polynomial in \(M\) times \(e^{-(2\sqrt t+t)L}\) by (5), and \(\Lambda_t>4\) implies \(\log(M+1)=O(\log L)\) and \(\sqrt t L\gg \log L\).

The number of high-band real modes is the count of dual vectors in the shell, since each pair \(\pm k\) gives two real modes. It is
\[
       \operatorname{covol}(\Gamma)v_d (M^d-U^d)+o(R^d).
\]
As in the packing-grid upper bound, for any fixed lattice of packing density arbitrarily close to \(\Delta_d\), dilate its basis to minimum length just above \(2U\) and round into \(\Gamma^*\). The basis perturbation has relative operator size \(O_\Gamma(1/U)\), so a slightly larger dilation preserves the strict shortest-length bound and changes covolume only by a relative \(o(1)\). Thus the grid core can use asymptotically at most \(\operatorname{covol}(\Gamma)v_d U^d/\Delta_d\) symbols in the limsup, by taking the chosen lattice density up to \(\Delta_d\). Add the two counts, use \(M/R\to1\) and \(U/R\to\eta(\Lambda)\), and obtain (2).

## 5. Prior scope

The earlier [positive compression result](https://github.com/mxym/math/blob/fbbc17b966432ed1cfc9009a970d08a58e672b17/research/euclidean-tensor-geometry/theoretical-cryptography/positive-torus-heat-compression.md) proves the fixed-time spectral count by a core of bounded size, plus the all-time grid upper bound and a bridge lower bound from [Cohn–Elkies linear programming](https://arxiv.org/abs/math/0110009). The sharp cases for the latter are [Viazovska](https://arxiv.org/abs/1603.04246) and [Cohn–Kumar–Miller–Radchenko–Viazovska](https://arxiv.org/abs/1603.06518). None of these packing results is new here. The additional construction in (2) is a core with unequal time splits and unequal input/output band cutoffs, followed by exact real-mode correction under a vanishing positive budget. Signed numerical-rank bounds for Gaussian kernels (for example [Bermanis–Wolf–Averbuch](https://www.cs.tau.ac.il/~amir1/PS/cover_nr1.pdf)) do not enforce positivity of the row weights and decoder densities. The finite checker verifies the alias algebra and split inequalities in exact arithmetic. The finite-\(\Lambda\) optimum beyond the upper bound (2) remains open here.
