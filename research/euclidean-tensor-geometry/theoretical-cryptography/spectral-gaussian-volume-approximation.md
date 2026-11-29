# A spectral threshold for relative approximation of supplied integer Gaussian sums

**Scope.** This is a partition function for a completely given quadratic model on integer coefficients. The result concerns randomized relative counting and an exact scalar convexity/phase boundary. It does not concern estimating a hidden parameter from data or any particular scheme. In particular the spectral condition below is an algorithmic sufficient condition, and its sharpness for one representation is **not** a hardness statement.

## 1. Model and results

Write \(D=\operatorname{diag}(a_i)\), \(a_i\in[a_-,a_+]\) for fixed positive bounds, \(K\succeq0\) a rational symmetric matrix, and \(\theta\) a supplied rational translate. The quadratic form is \(D-K\), and the sum of interest is
\[
 Z(D,K,\theta)=\sum_{x\in \theta+\mathbb Z^n}
                 e^{-x^{\mathsf T}(D-K)x/2}.
\tag{1}
\]
There is no rank, degree, sparsity or entry-sign restriction on \(K\). Define \(s(a)\) to be the variance of the law on \(\mathbb Z+1/2\) with weights \(e^{-a x^2/2}\), and \(S=\operatorname{diag}(s(a_i))\).

**Theorem A.** On the promise
\[
                  \|S^{1/2} K S^{1/2}\|_{\rm op}\le 1,
\tag{2}
\]
there is an FPRAS for (1), with bit complexity polynomial in the rational input length, \(1/\varepsilon\) and \(\log(1/\zeta)\). It returns an estimate within \(e^{\pm\varepsilon}\) with probability \(1-\zeta\). **The boundary is included**; there is no inverse spectral-gap parameter in the time bound. In the Gaussian integral representation below, (2) is the exact condition for convexity of the negative log integrand **uniformly for all shifts**. At any greater norm with \(D-K\) still positive definite, the all-half shift gives a negative Hessian direction at the origin.

As a simple dense example, let \(H\) be a normalized Sylvester Hadamard matrix of order \(m=4^j\), so its entries are rational. Set
\[
 K=\frac c2\begin{pmatrix}I&H\\H^{\mathsf T}&I\end{pmatrix},\qquad D=aI .
\]
This is \(c\) times a projector of rank \(m\) and fits (2) for a fixed sufficiently small \(c>0\), while its off-diagonal absolute row sum is \(c\sqrt m/2\). Neither bounded treewidth nor bounded degree nor a small absolute row sum is needed. Coordinatewise prescribed affine sublattices are also handled by substitution into (1) whenever the **rescaled** diagonal and spectral assumptions hold.

**Finite exceptional-rank extension.** Fix a rank bound \(k_0\) and a positive constant \(\alpha\). Suppose a rational decomposition \(K=K_0+LL^{\mathsf T}\) is supplied, where \(K_0\succeq0\) obeys (2), \(L\) has at most \(k_0\) columns, and \(D-K\succeq\alpha D\). Then the same FPRAS conclusion holds even if the full \(K\) violates (2). The bit cost is polynomial with \(k_0,a_\pm,\alpha\) fixed; the count of grid points in the exceptional direction is a polynomial raised to the power \(k_0\). This is a sufficient condition on a supplied decomposition, not a procedure for finding a minimizing decomposition.

For a sharp one-dimensional family of auxiliary potentials, fix \(a>0\) and take \(K=(c/n)\mathbf1\mathbf1^{\mathsf T}\) with \(0<c<a\), and all shifts \(1/2\). Write \(Z_0(a)=\sum_{u\in\mathbb Z+1/2}e^{-a u^2/2}\), \(c_*=1/s(a)\), and \(f(h)=\log\mathbb E e^{hX}\) for this normalized unary law. Define \(\kappa=-f^{(4)}(0)/24\).

**Theorem B.** Here \(0<c_*<a\) and \(\kappa>0\). The scalar potential \(f(h)-h^2/(2c)\) has a unique global maximizer 0 for \(c\le c_*\). For \(c>c_*\) it has exactly two global maximizers, of opposite signs, with the positive one strictly between \(0\) and \(a/2\) and tending to 0 as \(c\downarrow c_*\). For \(c_n=c_*+\lambda/\sqrt n\) with fixed real \(\lambda\),
\[
 n^{-1/4}\frac{Z(D,K,\mathbf1/2)}{Z_0(a)^n}
 \ \longrightarrow\
 \frac{1}{\sqrt{2\pi c_*}}\int_{\mathbb R}
                 \exp\left(\frac{\lambda\,u^2}{2c_*^2}-\kappa u^4\right)du.
\tag{3}
\]
The rescaled auxiliary field \(n^{1/4}h\) converges to the law with density proportional to the integrand in (3). The normalized sum of the integer coordinates, \(n^{-3/4}\sum_i X_i\) under (1), converges to \(s(a)\) times the same law.

## 2. The exact unary curvature bound

For a shift \(\theta\) and a scalar \(a>0\), write
\[
 \Theta_a(v)=\sum_{j\in\mathbb Z}e^{-a(j-v)^2/2},
 \qquad \omega=2\pi/a.
\]
Completing the square gives the log moment generating function \(f_{a,\theta}(h)\) on \(\theta+\mathbb Z\):
\[
 f_{a,\theta}(h)=\frac{h^2}{2a}
        +\log\Theta_a(h/a-\theta)-\log\Theta_a(-\theta).
\tag{4}
\]
Poisson summation and the Jacobi triple product express \(\Theta_a(v)\), up to a positive \(v\)-independent constant, as
\[
                  \prod_{\ell\ge1}(1+2r_\ell\cos(2\pi v)+r_\ell^2),
          \qquad r_\ell=e^{-2\pi^2(2\ell-1)/a}.
\]
Its derivatives of all fixed orders converge normally on the real line. For \(0<r<1\) the second derivative in \(t\) of \(\log(1+2r\cos t+r^2)\) at cosine \(u\) is
\[
 -\frac{2r[(1+r^2)u+2r]}{(1+2ru+r^2)^2}.
\tag{5}
\]
Where the numerator in brackets is nonnegative (5) is nonpositive. Where it is negative, (5) is strictly decreasing as a function of \(u\): writing \(w=(1+r^2)u+2r<0\) and \(d=1+2ru+r^2>0\), its derivative is \(-2r(1+r^2)/d^2+8r^2w/d^3<0\). Thus every summand attains its strict maximum at \(u=-1\). By (4)
\[
 0<f''_{a,\theta}(h)\le s(a)
       =\frac1a+\omega^2\sum_{\ell\ge1}\frac{2r_\ell}{(1-r_\ell)^2},
\tag{6}
\]
and equality holds exactly when \(h/a-\theta=1/2\bmod 1\). The left inequality is variance positivity. Since \(a\in[a_-,a_+]\), a fixed rational \(\gamma>0\) may be chosen so that \(a s(a)\ge1+\gamma\): the first term in (6) alone gives the positive uniform excess \((8\pi^2/a_+)e^{-2\pi^2/a_-}\). Consequently \(S\succeq(1+\gamma)D^{-1}\). Under (2), \(K\preceq S^{-1}\preceq D/(1+\gamma)\). Thus \(D-K\) is uniformly positive even at the boundary of (2).

## 3. Gaussian integration and an explicit bit reduction

Factor \(K=B W^{-1}B^{\mathsf T}\), with \(B\) rational \(n\times r\) of full column rank \(r\), and \(W\) diagonal rational with \(I\preceq W\preceq4I\). This is possible with polynomial bit size: perform rational pivoted \(LDL^{\mathsf T}\) on the positive-semidefinite matrix, retaining only positive pivots. The remaining Schur complement of a zero pivot with zero diagonal has no corresponding cross entries by positive semidefiniteness. Fraction-free elimination, or the principal-minor ratios for the nonzero pivots, bounds the bit size. For each retained positive diagonal coefficient \(d\), pick a binary power \(u\) with \(u^2/4<d\le u^2\), absorb \(u\) into the corresponding column, and put \(W_{ii}=u^2/d\). The zero-rank case is just a product of unary sums. For positive rank, the Gaussian moment identity and nonnegative Fubini give
\[
 \frac{Z(D,K,\theta)}{\prod_i\Theta_{a_i}(-\theta_i)}
 =\frac{(\det W)^{1/2}}{(2\pi)^{r/2}}
       \int_{\mathbb R^r}e^{-\Phi(g)}\,dg,\qquad
 \Phi(g)=\tfrac12g^{\mathsf T}Wg-\sum_i f_{a_i,\theta_i}((Bg)_i).
\tag{7}
\]
In particular
\[
 0\preceq W-B^{\mathsf T}SB\preceq \nabla^2\Phi(g)\preceq W\preceq4I .
\tag{8}
\]
The middle bound follows from (6); nonzero eigenvalues of \(W^{-1/2}B^{\mathsf T}SBW^{-1/2}\) are those of \(S^{1/2}KS^{1/2}\). This proves convexity for all shifts. If the norm exceeds 1 and the sum is finite, take \(\theta_i=1/2\) and \(g=0\) to make every inequality \(f_i''\le s(a_i)\) exact at once. This proves the convexity threshold; it is not a claim about impossibility of approximation above it.

Even at equality in (2) there is a uniform quadratic bound at infinity, for a different reason. The explicit quadratic part of (4) gives
\[
 W-B^{\mathsf T}D^{-1}B\succeq \frac{\gamma}{1+\gamma} W.
\]
The remaining log-theta difference in (4) is bounded in absolute value by a fixed rational constant \(C_\Theta\), using periodicity, the nearest unary point's weight \(e^{-a_+/8}\) and the uniform upper Gaussian sum. Let \(A=n C_\Theta\), \(F=\Phi+A\), and use \(c_0=\gamma/(2(1+\gamma))\). Then throughout \(\mathbb R^r\)
\[
                     c_0\|g\|^2\le F(g)\le 2A+2\|g\|^2 .
\tag{9}
\]
This step uses the strict excess of the *maximum shifted* unary variance over \(1/a\); a bound on the Hessian alone would lose uniform complexity at spectral equality.

Here are details of the randomized bit reduction, avoiding exact comparisons with transcendental membership boundaries. All unary functions or derivatives in the argument can be evaluated to absolute accuracy \(2^{-P}\) at rational inputs \(h\) of polynomial magnitude in time polynomial in \(P\) and the bit size of \(h\). Use (4), reduce its two theta arguments modulo 1 into \([-1/2,1/2]\), and truncate the unary sums and their first two derivatives at radius \(O_{a_\pm}(P+1)\). The tails are bounded by Gaussian series with polynomial factors. The denominator is at least \(e^{-a_+/8}\), so computing ratios and logarithms at the indicated precision uses ordinary rational approximations to exponentials and logarithms with polynomial bit cost. The \(h^2/(2a_i)\) term and its derivative are explicit, with no cancellation of exponentially large exponentials.

For \(0<\varepsilon<1\), choose an integer \(R\ge1\) making the integral of \(e^{-F}\) outside the \(R\)-ball at most \(\varepsilon/20\) times the whole. This can be done with \(R\) polynomial in \(n,\log(1/\varepsilon)\): the upper-tail integral is at most \(e^{-c_0 R^2/2}(2\pi/c_0)^{r/2}\), whereas \([-1/r,1/r]^r\), inside the unit ball, gives a lower bound \((2/r)^r e^{-2A-2}\). Choose \(R\) using rational upper bounds for the logarithms in these expressions. All arguments \((Bg)_i\) on this ball are in a rational interval \([-H,H]\) of polynomial length, since \(K\preceq D\) and \(W\preceq4I\) imply \(\|B\|_{\rm op}^2\le4a_+\).

Set \(\eta=\varepsilon/100\). Obtain rational upper bounds
\[
    0\le s_i^+-s(a_i)\le\frac{\eta}{16a_+(1+R^2)}
\]
by rigorous unary evaluation, with a fixed rational bound \(C\ge\max_i s_i^+\). Use \(\tau=\eta/[4(1+R^2)]\). Because \(W-B^{\mathsf T}SB\succeq0\), even when (2) is an equality, the rational matrix \(W-B^{\mathsf T}S^+B+\tau I\) is positive semidefinite; its correction contributes at most \(\eta/8\) on the ball. This rational regularization is why one need not decide exact transcendental spectral equality.

Decompose \(\Phi(g)+(\tau/2)\|g\|^2\) into the rational convex quadratic with this corrected matrix plus the unary convex functions
\[
 v_i(h)=s_i^+h^2/2-f_{a_i,\theta_i}(h),\qquad 0\le v_i''\le C .
\]
On \([-H,H]\) replace each \(v_i\) by the maximum of rational approximate tangent lines from a uniform mesh. At spacing at most \(\eta/(4n(1+C))\), the nearest exact tangent underestimates \(v_i\) by at most \(C\,(\eta/(4n(1+C)))^2/2\); all exact tangents are lower bounds. Compute each intercept and slope so that the resulting line differs from its exact tangent by at most \(\eta/(2n)\) on the interval, using unary evaluations at precision \(O(\log(n(1+H)/\eta))\). The total replacement error is at most \(\eta\). Add the rational offset \(A+\eta\) to the quadratic and these piecewise linear functions. The result \(\widetilde F\) is convex with exact rational evaluations at rational points, and on the ball \(0\le F\le\widetilde F\le F+3\eta\). Its upper bound there, say \(U\), is polynomial by (9).

Choose an integer \(M\ge\max(2U+4,100 U^2/\varepsilon,4)\) and take the convex body
\[
 {\cal K}=\{(g,v)\in\mathbb R^r\times\mathbb R^M:
          \|g\|\le R,\ \widetilde F(g)+\|v\|_\infty\le M\}.
\tag{10}
\]
Its membership for rational queries is exact. It contains the origin's unit ball (since \(R\ge1\), \(\widetilde F(g)\le U\), and \(M\ge U+1\)) and lies in a known ball of polynomial radius, because \(\|v\|_\infty\le M\). Its volume divided by \((2M)^M\) is exactly
\[
               \int_{\|g\|\le R}(1-\widetilde F(g)/M)^M\,dg.
\]
For \(0\le u\le U\), the ratio of \((1-u/M)^M\) to \(e^{-u}\) lies between \(e^{-2u^2/M}\) and 1, by the elementary logarithm series for \(u/M\le1/2\). Thus the displayed normalized volume approximates \(\int e^{-F}\) within a factor \(e^{\pm\varepsilon/5}\), by the Gaussian tail and bounded potential errors. Apply [Dyer–Frieze–Kannan's randomized convex volume theorem](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/ConvergeRates/Dyer.pdf) to the explicit rational membership oracle, using a constant fraction of the remaining error and median amplification. The body dimension, radius bounds, oracle complexity and arithmetic bit lengths are polynomial. Multiplying by \(e^A\), the explicit Gaussian factor and the unary factors in (7) with the remaining precision budget proves Theorem A. No claim is made of deterministic polynomial time or of efficiency logarithmic in \(1/\varepsilon\).

## 4. A bounded number of nonconvex directions

For the extension, keep the split \(K_0=B W^{-1}B^{\mathsf T}\) above and introduce \(h\in\mathbb R^k\) for \(L L^{\mathsf T}\), where \(k\le k_0\). The integral has potential
\[
 \Phi(g,h)=\tfrac12(g^{\mathsf T}Wg+\|h\|^2)
            -\sum_i f_i((Bg+Lh)_i).
\]
The full potential may be nonconvex, but as a function of \(g\) at each fixed \(h\) it is convex by (8) applied to \(K_0\). Completing the square as in (4), the joint quadratic baseline has matrix
\[
 \operatorname{diag}(W,I_k) - [B\ L]^{\mathsf T}D^{-1}[B\ L]
      \ \succeq\ \alpha\operatorname{diag}(W,I_k),
\]
because \([BW^{-1/2}\ L][BW^{-1/2}\ L]^{\mathsf T}=K\preceq(1-\alpha)D\). This preserves (9) for \((g,h)\), with lower constant \(\alpha/2\), and \(\|[B\ L]\|_{\rm op}\) is uniformly bounded. The same relative tail argument truncates jointly to \(\|g\|\le R,\ h\in[-R,R]^k\), which contains the joint \(R\)-ball. If \(k=0\) this is the previous argument; if \(r=0\) omit the inner randomized integration.

On the truncated region \(\|\nabla_h\Phi\|\) is polynomially bounded. For example, \(|f_i'(t)|\le |f_i'(0)|+s(a_i)|t|\), the first means are uniformly bounded, and \(|t|\le\|[B\ L]\|_{\rm op}\sqrt{1+k}\,R\). A uniform rational mesh with cell diameters at most \(\eta/\operatorname{poly}(n,R,1+k)\) therefore changes every conditional integrand \(e^{-F(g,h)}\) by at most \(e^{\pm\eta}\) along a cell, simultaneously for all \(g\). Integrating \(g\) preserves this inequality. Approximate the outer integral by the weighted sum of the inner integrals at rational cell centers. There are polynomially many because \(k\) is fixed; their weights are exactly computable cell volumes.

For each center \(h\), run the inner convex-body reduction of Section 3. In the potential decomposition the shift \(Lh\) gives only rational linear and constant contributions to the auxiliary quadratic; the rational Hessian correction for \(g\) is unchanged. The unary tangent meshes cover the larger polynomial interval for \(Bg+Lh\), and the bounds \(0\le F\le U\) on the truncated region are uniform in the centers. The body still contains a unit ball and has a polynomial radius bound. Use failure probability divided by the number of mesh points and any fixed sufficiently small fraction of the error budget in each call. A union bound and positivity of the weighted sum give the full relative guarantee. This directly handles interactions of arbitrarily large rank in the convex directions.

## 5. Half-shift mean-field threshold and critical window

Let \(X\) have the half-shift unary law with parameter \(a\). From (4) and the product,
\[
 f(h)=\frac{h^2}{2a}+g(h),\quad
 g(h)=\sum_{\ell\ge1}
       \log\bigl(1+b_\ell(1-\cos(\omega h))\bigr),\quad
 b_\ell=\frac{2r_\ell}{(1-r_\ell)^2}>0 .
\tag{11}
\]
The function \(g\) is even and periodic with period \(a\). For \(0<h<a/2\), each summand in \(g'(h)/h\) is a positive constant times
\[
                  \frac{\sin(\omega h)/(\omega h)}
                       {1+b_\ell(1-\cos(\omega h))}.
\]
This is strictly decreasing because its numerator is positive and strictly decreasing, while its denominator strictly increases. From (11),
\[
 \frac{d}{dh}\big(f(h)-h^2/(2c)\big)\big/h
       =1/a-1/c+g'(h)/h
\]
strictly decreases from \(s(a)-1/c\) to \(1/a-1/c<0\). Replacing \(h\) by a shortest representative modulo \(a\) keeps \(g(h)\) and increases the total potential if \(|h|>a/2\), since the quadratic coefficient is negative. This proves the global maximizer statements and continuity of the positive maximizer at the threshold. Direct Taylor expansion gives
\[
     \kappa=\omega^4\sum_{\ell\ge1}
              \left(\frac{b_\ell}{24}+\frac{b_\ell^2}{8}\right)>0 .
\tag{12}
\]
In particular the maximizer at \(c=c_*\) is quartic, not higher-order.

The scalar specialization of (7) gives the exact normalized partition function
\[
 \frac{Z}{Z_0(a)^n}=\sqrt{\frac{n}{2\pi c_n}}
                 \int_{\mathbb R} e^{n(f(h)-h^2/(2c_n))}\,dh.
\tag{13}
\]
Set \(h=n^{-1/4}u\). The exponent converges uniformly on compact \(u\)-sets to \(\lambda u^2/(2c_*^2)-\kappa u^4\). For small fixed \(h_0>0\) and \(|h|\le h_0\), the Taylor remainder and \(c_n=c_*+O(n^{-1/2})\) give an integrable domination \(\exp(C_\lambda u^2-\kappa u^4/2)\). Outside that neighborhood, the strict global maximum at criticality gives a fixed negative gap on any compact annulus; on its unbounded complement the bounded periodic part and the uniformly negative quadratic coefficient give a Gaussian tail. These tails vanish after multiplication by \(n^{1/4}\). Thus dominated convergence gives (3) and the stated convergence of the auxiliary field. Conditionally on that field, the integer coordinates under (1) are independent with mean \(f'(h)\) and variance at most \(s(a)\). Chebyshev's inequality makes the difference between \(n^{-3/4}\sum_iX_i\) and \(n^{1/4}f'(h)\) tend to zero in probability; \(f'(h)=s(a)h+O(h^3)\) gives the remaining claim.

## Prior context

- [Eldan–Koehler–Zeitouni](https://arxiv.org/abs/2007.08200) prove a spectral-norm high-temperature condition for Glauber dynamics of Ising models on the finite hypercube. Here the unbounded shifted integer alphabet instead contributes the exact unary curvature (6); the method is positive Gaussian integration and convex volume, not a claimed discrete mixing bound. The Hubbard–Stratonovich identity and volume algorithms themselves are classical. [Koehler–Lee–Risteski, Section 2](https://proceedings.mlr.press/v178/koehler22a.html) split off a small number of large interaction eigenvalues for binary spins; the finite exceptional-rank extension uses the same separation principle, with a different convex treatment of the remaining unbounded integer coordinates and with uniform control through their spectral equality. For theta expressions for discrete Gaussians see [Agostini–Améndola](https://arxiv.org/abs/1801.02373); [Su–Su–Wang, Lemma A.4](https://arxiv.org/abs/2410.09296) record a nearby unary theta monotonicity.
- The \(\sqrt n\) critical window and quartic law come from the classical generalized Curie–Weiss mechanism ([Ellis–Newman](https://link.springer.com/article/10.1007/BF01013342); [Ellis–Newman–Rosen](https://doi.org/10.1007/BF00536186)). The content here is verifying the global maximizer structure and the exact critical coefficient and location for half-integer Gaussian spins, and matching that transition to the uniform auxiliary convexity threshold.
- In the repository, [weak-coupling deterministic approximation](weakly-coupled-shifted-gaussian-fptas.md) uses bounded degree and a small edge interaction disc, while [multiscale elimination](multiscale-sparse-gaussian-elimination.md) uses bounded treewidth with widely varying weights. [Signed low-rank cubature](signed-low-rank-gaussian-cubature.md) is deterministic and applies under different numerical conditions when the **entire** coupling has fixed rank, with no unary-width band. The spectral sufficient condition here is randomized, includes its own convexity boundary and is incomparable in scope; it allows dense unbounded-degree, growing-rank interactions. It neither claims a general algorithm for arbitrary supplied lattice Gaussian sums nor interprets nonconvexity as hardness. The companion checker tests exact integer Hadamard and boundary correction identities and floating synthetic unary, mean-field and two-field formulas; it is not a reimplementation of the convex volume theorem.
