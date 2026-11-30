# Certified high-bit log densities for the shared PRSD Gamma forward prior

A whole batch drawn from the shifted-chi-square width prior in the Ring-LWE hardness proof has independent archimedean **blocks**, not independent rows after mixing the width. A small total-variation replacement of that prior does not ordinarily evaluate its log density in a deep tail. Here we give a deterministic polynomial-bit evaluation of the exact **unwrapped** density at any supplied synthetic argument. The core is a convex energy on the log-variance axis: a real sublevel interval bounds the complex growth needed for certified integration.

## 1. Statement and connection to the standard forward law

Let \(a\in\{1/2,1\}\), \(\beta>0\), \(s\ge0\), and \(k\ge1\). The first two real parameters are given in binary as rational numbers and \(k\) as a binary integer. Define
\[
 I_{a,k}(\beta,s)
   =\int_0^\infty u^{a-1}
        \exp\!\left[-u-\frac{s}{\beta+u}\right](\beta+u)^{-k/2}\,du.    \tag{1}
\]
For any requested \(P\ge1\), \(\log I_{a,k}(\beta,s)\) is deterministically approximable to absolute error \(2^{-P}\) in time polynomial in the binary input length and \(P\). This uses \(\log k\), not \(k\), once the radial argument \(s\) is supplied. There is no polynomial bound assumed on the numerical size of \(s,\beta,\beta^{-1}\) or on \(|\log I_{a,k}(\beta,s)|\).

For a given baseline variance \(B_0>0\) and scale \(\theta>0\), let a prescribed block have the law
\[
 U\sim\operatorname{Gamma}(a,1),\qquad
 E\mid U\sim N(0,(B_0+\theta U)I_k).
\]
Its Lebesgue density at a prescribed \(e\) is
\[
 p(e)=\frac{(2\pi\theta)^{-k/2}}{\Gamma(a)}\,
           I_{a,k}\!\left(\frac{B_0}{\theta},\frac{\|e\|^2}{2\theta}\right). \tag{2}
\]
The same result holds for known shifts of the argument or an already specified invertible Euclidean change of coordinates, after exact quadratic-energy evaluation and controlled evaluation of the log determinant; no inverse problem is posed. Rational inputs can be replaced by polynomial-bit-computable inputs with supplied binary magnitude bounds and a positive lower bound on \(\beta\) (and on \(\theta\) for the overall density). The bounds themselves may be exponentially small or large in that bit description.

In [PRSD, Definitions 2.14–2.15 and 6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), the Gaussian shape is drawn once for the entire batch. At a real or complex place of real dimension \(h_j\in\{1,2\}\), write \(k_j=h_j\ell\) for \(\ell\) rows, \(a_j=h_j/2\), and use orthonormal canonical coordinates, including \(\sqrt2\) scaling at a complex place. The displayed Gaussian width convention gives
\[
       B_0=\frac{\alpha^2 f(n)^2}{4\pi},\qquad
       \theta_j=\frac{\alpha^2}{4\pi^2 h_j}.
\]
The conditional variance is \(B_0+\theta_jU_j\), with \(U_j\) an independent Gamma variable for each place; the real or complex place then uses its *one* \(U_j\) for all rows. To check the scales, PRSD draws \(h_j\) independent scalar normals of variance \(1/(2\pi h_j)\) to form the squared width, which is divided by \(2\pi\) to obtain a Euclidean variance. Their sum of squares is \(\chi^2_{h_j}/(2\pi h_j)\) and \(\chi^2_{h_j}/2\) is \(\operatorname{Gamma}(h_j/2,1)\). Summing (2)'s logarithms over places, with \(P+O(\log(n+1))\) requested bits at each, therefore evaluates the exact **unwrapped joint noise density**. With stipulated public coefficients and signal values, it also evaluates the given unwrapped conditional forward density, by subtracting the stipulated shifts. Neither stage estimates a width, signal, or label from observations.

This does not evaluate the lattice periodization of the mixture on the codifferent torus or replace a wrapped experiment by the corresponding unwrapped density. It leaves PRSD's decision oracle, Gaussian stock hypotheses and quantum step as they stand.

## 2. Log-variance energy and a relative tail budget

Set \(m=k/2\), \(\gamma=m-a\), and make the change \(u=\beta(e^x-1)\), \(x\ge0\). Exactly,
\[
 \begin{split}
 I_{a,k}(\beta,s)
   &=\beta^{a-m} e^{\beta-F_*}J,\\
 F(x)&=\beta e^x+(s/\beta)e^{-x}+\gamma x,\qquad
 F_*=\min_{x\ge0} F(x),\\
 J&=\int_0^\infty e^{-G(x)}w(x)\,dx,\qquad
              G(x)=F(x)-F_*,\quad w(x)=(1-e^{-x})^{a-1}.
 \end{split}                                                       \tag{3}
\]
In the case \(a=1\), \(w=1\) including at zero. Otherwise \(1\le w(x)\le2(1+x^{-1/2})\) for \(x>0\), by \(1-e^{-x}\ge x/2\) for \(0\le x\le1\) and \(1-e^{-1}>1/2\). In particular the possible endpoint singularity is integrable. The energy \(F\), unlike the full weighted integrand, is strictly convex: \(F''=\beta e^x+(s/\beta)e^{-x}>0\). Its minimum is at \(x_*=0\) if \(F'(0)\ge0\); otherwise \(x_*=\log(v_*/\beta)\), where \(v_*\) is the positive root of \(v^2+\gamma v-s=0\). If \(s=0\) and \(F'(0)<0\), this positive root is \(-\gamma\). For \(\gamma\ge0,s>0\), the root can be evaluated without cancellation as \(2s/(\sqrt{\gamma^2+4s}+\gamma)\).

For explicit guards take \(L\ge2\) larger than the input bit length, so \(2^{-L}\le\beta\le2^L\), \(s\le2^L\), and \(|\gamma|\le2^L\). Put
\[
 X=32\left(L+\lceil\log_2(P+2)\rceil+20\right),\qquad M=4X+100,
 \qquad \tau=P+M+\lceil\log_2(8X+8)\rceil+30 .
\]
On \([0,X+1]\), \(|F'|\le2^{3X}\). For example the three terms of \(F'\) have absolute values at most \(2^{L+2(X+1)},2^{2L},2^L\). Also \(F'(X-1)>1\), and \(F(X)-F(0)>\tau\): the term \(\beta e^{X-1}\ge2^{X-1-L}\) dominates the other bounded terms of \(F'\); in the difference of \(F\), \(\beta e^X\ge2^{X-L}\) dominates \(2^L(1+X)+2^{2L}+\tau\). These inequalities are immediate even at the smallest allowed \(L,P\). Thus \(x_*<X-1\), \(G(X)>\tau\), and convexity gives \(\int_X^\infty e^{-G}w\le2e^{-\tau}\), using \(w\le2\) for \(x\ge1\) and derivative at least one thereafter.

At the other end there is a uniform lower bound
\[
                 J\ \ge\ e^{-1}2^{-3X-1}\ \ge\ 2^{-M}.             \tag{4}
\]
Indeed the interval of length \(2^{-3X-1}\) to the right of \(x_*\) lies in \([0,X]\), has \(G\le1\), and \(w\ge1\). This is a lower bound for the *normalized* integral; neither the original density nor \(e^{-F_*}\) has to be stored. Any subset of \([0,X]\) on which \(G>\tau-1\) contributes at most \(6X e^{-(\tau-1)}\) to \(J\), from the integral bound on \(w\). Thus the stated tails cost less than \(2^{-P-M-20}\) in total. Put \(\delta=2^{-2(P+M+30)}\); deleting intervals of total length at most \(4\delta\) anywhere on \([0,X]\) costs at most \(2^{-P-M-24}\), because \(e^{-G}\le1\) and \(\int_0^{4\delta}2(1+x^{-1/2})\,dx=8\delta+8\sqrt\delta\).

Only dyadic endpoints and bounded comparisons are needed to enclose the main part. Compute \(x_*,F_*\) to sufficient absolute precision that a dyadic \(\widehat x\in[0,X-1/2]\) has \(G(\widehat x)\le1/16\) and that approximate values of \(G\) on demand have error \(<1/8\). The formulas above, or bisection using the strictly increasing derivative and the derivative upper bound, give these accuracies using polynomial bits. On each side of \(\widehat x\), bracket the level \(\tau\): if the endpoint's approximate value is at most \(\tau\), retain the endpoint. Otherwise bisect between it and \(\widehat x\), choosing inside/outside by the comparison of the approximate value to \(\tau\), until the gap is at most \(\delta\), and retain the inside endpoint. This does not require an exact comparison at a root. An outside bracket point has \(G>\tau-1\) and, by convexity and the cheap point \(\widehat x\), every point farther outside on its side does too. The outside-to-inside gap on each side costs an interval of length at most \(\delta\). The resulting retained interval \([l,h]\) has all \(0\le G\le\tau+1\), again by convexity. Removing one more slice of length \(\delta\) from each end leaves \([l+\delta,h-\delta]\); failure to have a nonempty interior would contradict (4) and the discarded mass bounds. No root or phase value must be decided exactly merely because a level is hit.

## 3. Polynomially many panels with a uniform complex bound

Cover this trimmed interval by intervals \([c-r,c+r]\) with
\[
 0<2r\le1,\qquad [c-2r,c+2r]\subset[l,h],\qquad
                           c-2r\ge\delta/2.                       \tag{5}
\]
One direct construction, from each original endpoint to the midpoint, uses the distance shells \([\delta,2\delta],[2\delta,4\delta],\ldots\), clipping the last shell at the midpoint and subdividing any panel of length greater than one. The doubled interval of a full shell keeps at least half its starting distance from that endpoint and cannot cross the opposite endpoint. This holds also for a shortened shell. Subdivision cannot extend a doubled interval beyond that of the parent. Thus there are \(O(X+\log(X/\delta))\) panels, all with rational endpoints of polynomial bit length.

Fix a panel. Write \(d_0=2r\), \(K=\tau+1\), \(A=\beta e^c>0\), \(B=(s/\beta)e^{-c}\ge0\). Real convexity and the two values at \(c\pm d_0\) give
\[
 |F'(c)|d_0\le K,\qquad (A+B)(\cosh d_0-1)\le K,\qquad
                             (A+B)d_0^2\le2K.                      \tag{6}
\]
The middle inequality follows by adding the values at the two endpoints and subtracting twice the central value. For complex \(|z|\le d_0\), the identity
\[
 F(c+z)-F(c)
   = F'(c)z+A(e^z-1-z)+B(e^{-z}-1+z)
\]
and \(|e^z-1-z|\le(e/2)|z|^2\) give \(|F(c+z)-F(c)|\le(1+e)K\). The branch of \((1-e^{-x})^{a-1}\) positive for \(x>0\) is analytic on \(\operatorname{Re}x>0\), since \(1-e^{-x}\) has positive real part there. On the disk in (5) its modulus is at most \(4\delta^{-1/2}\). Consequently
\[
          |e^{-G(c+z)}w(c+z)|
                     \le 4\delta^{-1/2}e^{(1+e)K}
                            \quad (|z|\le2r).                     \tag{7}
\]
This estimate, independent of numerical curvature, is the point of the sublevel construction. No convexity of the singular weight or analyticity at zero is assumed.

Use Taylor polynomials in the scaled variable \(u=(x-c)/r\). Cauchy's estimate at radius 2 bounds the tail after degree \(D\) on \([-1,1]\) by twice the bound in (7) times \(2^{-D-1}\). The logarithm of (7) is \(O(P+M+\log X)\), so a degree \(D=O(P+M+\log X)\) with a sufficiently large absolute constant gives a uniform absolute error \(<2^{-P-M-18}/(X+1)\). Integrating each finite polynomial exactly by the symmetric monomial integrals and summing panel lengths gives error less than \(2^{-P-M-18}\), before arithmetic rounding. This degree is needed at only polynomially many panels. A uniform real mesh of comparable pointwise resolution would not do this in the high-curvature case.

## 4. Bit implementation and the return of the logarithm

Only positive elementary constants and formal degree-\(D\) power series are required. For example on a panel, compute \(A,B,e^{-c},1-e^{-c}\) and \(e^{-F(c)+F_*}\) at guarded precision. Subtract \(F(c)-F_*\) *before* exponentiating. The two \(F\)'s can be exponentially large as numbers, but by the initial derivative and magnitude bounds they have only \(O(X)\) integer bits. The difference on a panel is at most \(K\), up to arithmetic error. At a rational small \(c\) use guarded subtraction or the ordinary small-argument exponential series; \(1-e^{-c}\ge\delta/4\) on (5).

The nonconstant part of \(F(c+ru)-F(c)\) has the explicit truncated series
\[
   A(e^{ru}-1)+B(e^{-ru}-1)+\gamma r u .
\]
Its exponential series is formed formally after removing the constant term. Similarly for the singular block, factor \(1-e^{-c}\) out of \(1-e^{-c}e^{-ru}\) and use the binomial expansion to degree \(D\) in the remaining series with zero constant term. For \(a=1\) that factor is one. Each inner exponential \(e^{\pm ru}\) has explicit finite rational coefficients up to degree \(D\). One may approximate the scalar input constants by sufficiently fine dyadics, then form all truncated powers and integrals by exact rational arithmetic. To see that the guard polynomial suffices, \(|A|,|B|,|\gamma|\), all absolute magnitudes in the formulas, and the reciprocal of the minimum denominator are at most \(2^{O(X+P+M)}\). Truncated powers of degree at most \(D\) in zero-constant terms use at most \((D+1)^{O(D)}\) coefficient products of degree \(O(D)\) in these constants and rational combinatorial coefficients. The same bound with another polynomial factor applies to error propagation on replacing any one constant. Denominators are powers of the supplied rational denominators times factorials and the small integers from integration, with total bit length polynomial in \(D,P,X\) and in the input. Thus polynomially many guard bits make the integral arithmetic error less than \(2^{-P-M-18}\). No conditioning on an accidental numerical comparison is needed. Square root, logarithm and exponential with these precision and magnitude budgets have ordinary polynomial bit implementations.

Choose the approximation of \(F_*\) sufficiently accurate (for example error \(2^{-P-30}\)) when using the factor \(e^{-F(c)+F_*}\). Using the same value in every panel multiplies the target integral by \(e^{\widehat F_* -F_*}\), which costs at most \(2^{-P-30}\) in its logarithm; it does not change the analytic truncation analysis except by this constant factor. With \(\widehat J\) the computed positive integral, (4) and the total tail/quadrature error bound yield
\[
             |\log\widehat J-\log J|<2^{-P-4}.
\]
Returning \((a-m)\log\beta+\beta-F_*+\log J\), computing the elementary constants to enough bits for the multiplication by \(m\), proves the theorem.

For the extension to bit-computable inputs, at positive \(\beta\) one may differentiate the normalized integral:
\[
 |\partial_s\log I|\le\beta^{-1},\qquad
 |\partial_\beta\log I|\le m/\beta+s/\beta^2.
\]
These follow either by differentiating under the positive integral on compact parameter intervals, or by bounding the changes in each conditional log kernel before integrating. They permit binary approximation with polynomial guard bits on the supplied magnitude bounds; \(\log\theta\) is treated the same way. Thus (2) also applies with usual explicit constants such as \(\pi\), without assuming an exact rational representation of them.

## 5. Scope compared with related computations

[Hintz–Hofert–Lemieux, *Normal variance mixtures: Distribution, density and parameter estimation*, §5](https://arxiv.org/abs/1911.03017) already formulate numerical joint log-density evaluation for general normal variance mixtures and give an adaptive randomized quasi-Monte Carlo algorithm. We do not claim novelty for that integral or for mode-centered integration on its own. The distinction here is the **deterministic relative bit guarantee** for this specific positive shifted-Gamma family, including a binary-encoded dimension, arbitrarily big log cost, and the endpoint shape \(1/2\). The strict convex log-variance energy and its complex estimate (6)–(7) are what provide that uniform guarantee.

The [fixed shared-width approximation](ring-lwe-prsd-finite-shared-width.md) in this directory instead proves finite-support approximation of the entire law in total variation. Exponentially rare pointwise density values do not follow from an unconditional TV estimate, however small. The present proof neither changes that table nor generalizes it to a wrapped joint likelihood. Conditioning on prescribed deterministic shifts is permitted, but none of the arguments computes such shifts from a torus value. Numerical reference fixtures and geometric checks in the companion script test the formulas, not the asymptotic or bit-complexity proof.
