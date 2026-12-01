# A sharp strip-positive prime-sum envelope

We compute the sharp uniform upper envelope for the prime and Archimedean terms of the quadratic Dirichlet explicit formula when the real part of the transformed test function is nonnegative throughout the strip. The extremum is over bounded real coefficient arrays. Its sharpness does not assert attainability for a particular character.

## Statement

Let X≥1. Let g be continuous, real, and even, supported in [−X,X], and g(0)=1. Assume Re h(z)≥0 in |Im z|≤1/2, where h(z)=∫ g(t)e^(izt)dt. Fix η∈{−1,1}, and allow a real array c=(c_n) with |c_n|≤1. Define the no-zero term of the quadratic Dirichlet explicit formula in the usual normalization,
$$
L_\eta(g;c)=2\sum_{n\ge2}\frac{\Lambda(n)c_n}{\sqrt n}g(\log n)
+\log(8\pi)+\gamma
-\int_0^\infty\frac{1-g(t)}{2\sinh(t/2)}\,dt
+\eta\int_0^\infty\frac{g(t)}{2\cosh(t/2)}\,dt.
$$
Allow value −∞ if the first integral diverges; no divergence can increase the objective. Write
$$
C=\lim_{u\to\infty}\left(\sum_{2\le n\le e^u}\frac{\Lambda(n)}{n+1}-u\right)
=-\gamma-\sum_{n\ge2}\frac{\Lambda(n)}{n(n+1)}.
$$
Then, with an absolute error constant,
$$
\sup_{g,c}L_\eta(g;c)=2X+4C+\log(4\pi)+\gamma+\eta+O(1/X).
$$
The same asymptotic holds if one restricts g to continuous piecewise C² functions with piecewise one-sided derivatives. The lower test is g_X(t)=(1−|t|/X)_+ sech(t/2), with the artificial envelope c_n=1. No assertion of sharpness is made for any fixed actual character or input.

For a primitive nonprincipal quadratic character, take c_n to be its values and η its parity. In the standard unconditional explicit formula the omitted term is the sum over nontrivial zeros of h((ρ−1/2)/i), with real part taken after summation. Each real contribution is nonnegative under strip positivity, so the formula with that term discarded supplies a lower bound on log of the conductor. The theorem gives a ceiling on this particular lower bound for every admissible test function, even one chosen using the coefficients. If X=o(log of the conductor), the ceiling is o(log of the conductor) when the conductor grows. This is about a support parameter, not the time to sum, and does not apply to other uses of the zeros, to sign tests only at known actual zeros, or to replacing this formula by another invariant. Primitive-trivial cases introduce pole terms and are not used in the conductor interpretation.

## 1. Boundary positivity and compact autocorrelation

Put ψ(t)=g(t)cosh(t/2). Real evenness gives Re h(x+i/2)=Re h(x−i/2)=∫ψ(t)e^(ixt)dt. Thus strip positivity is equivalent to nonnegative Fourier transform of ψ: the converse follows from the maximum principle for Re h on rectangles and the uniform Riemann–Lebesgue limit h(x+iy)→0 as |x|→∞ for |y|≤1/2. The uniformity follows because {g(t)e^(−yt): |y|≤1/2} is compact in L¹ and the Fourier transform has sup norm bounded by the L¹ norm. Equivalently, ψ is positive definite by Bochner: continuous integrable ψ with nonnegative Fourier transform has the required inverse transform as a finite positive measure, since Gaussian damping, approximate inversion at 0 and monotone convergence show that the transform has total integral 2πψ(0).

The one-dimensional Boas–Kac–Kreĭn factorization gives, after translating the root's support, an f∈L²([0,X]) with norm 1 such that ψ(t)=∫f(u+t) overline(f(u))du. Complex f is allowed and is sufficient; no real/even root assumption. In particular |ψ(t)|≤1 and |g(t)|≤sech(t/2). With c_n retained, the prime part of L equals 4∑_{n≤e^X} c_n w_n ψ(log n), where w_n=Λ(n)/(n+1). This rewriting uses the exact identity sech((log n)/2)/sqrt(n)=2/(n+1).

## 2. Discrete arithmetic operator

Write a_n=log n and define the symmetric operator with nonnegative kernel on L²([0,X]), with all functions extended by zero,
$$
(T_XF)(u)=\frac12\sum_{2\le n\le e^X}w_n\bigl(F(u+a_n)+F(u-a_n)\bigr).
$$
The coefficients may make the original quadratic form signed; taking the absolute value inside each autocorrelation gives the upper bound 4⟨|f|,T_X|f|⟩ for the prime part, with no assertion that |ψ| is positive definite. The sum is finite. The row mass is
$$
(T_X1)(u)=\tfrac12\bigl(W(u)+W(X-u)\bigr),
\qquad W(v)=\sum_{2\le n\le e^v} w_n\quad(v\ge0).
$$
Endpoints and atomic jumps are included by either convention up to null sets in u.

Classical PNT with zero-free-region error and partial summation give W(v)=v+C+ε(v), with |ε(v)|≤B(v) for a bounded envelope B satisfying ∑_{j≥0} sup_{j≤v≤j+1}B(v)<∞; one may use B(v)=K(1+v)^2 exp(−c√v) with fixed constants. Indeed for ∑_{n≤e^v}Λ(n)/n, the error after subtracting v and a constant consists of E(e^v)/e^v and the integral of E(t)/t² from e^v to infinity, where E(y)=∑_{n≤y}Λ(n)−y. Its constant is −γ because the Laplace–Stieltjes transform at s>0 is −ζ'(1+s)/ζ(1+s)=1/s−γ+O(s), whereas the expansion with an integrable remainder yields 1/s+C_0+O(s). The difference between the two weights is the absolutely convergent series ∑Λ(n)/(n(n+1)) with an exponentially small tail in v.

For the constant term, unweighted Schur would give only X/2+O(1), not the required precision. Set
$$a=X/2+C,\quad \delta_X(u)=\tfrac12\bigl(\epsilon(u)+\epsilon(X-u)\bigr),\qquad H(u)=1+\delta_X(u)/a.$$
For X sufficiently large, H is bounded away from zero and infinity. Since T_X1=a+δ_X,
$$
T_XH=aH+a^{-1}T_X\delta_X.
$$
The positive atomic measure ∑w_nδ_{a_n} has bounded mass in every interval of length 1, since W(v)=v+C+O(1) and each atom is bounded. Consequently T_X|δ_X|(u)=O(1) uniformly in X and u: split the target points u±a_n∈[0,X] into unit strips measured from either endpoint; each strip and direction has uniformly bounded total mass, and the envelope B has summable unit-strip maxima. Thus (T_XH)/H=a+O(1/X) essentially uniformly.

For clarity the weighted Schur inequality applies to this atomic, zero-truncated kernel directly. For positive H,
$$
2|F(u)F(v)|\le |F(u)|^2\frac{H(v)}{H(u)}
+|F(v)|^2\frac{H(u)}{H(v)}.
$$
Integrating along each legal shifted pair and using symmetry yields ⟨F,T_XF⟩≤∫|F(u)|²(T_XH)(u)/H(u)du for real nonnegative F (also bounds the absolute quadratic form for complex F). Hence the prime part is at most 4a+O(1/X)=2X+4C+O(1/X). Conversely use f≡1/√X on [0,X], with coefficients all +1. The autocorrelation is (1−|t|/X)_+, and its prime part is exactly (4/X)∫_0^X W(v)dv=2X+4C+O(1/X). The summability of ε is exactly what ensures the stated remainder on both sides. No use of PNT against a kernel whose oscillation is uncontrolled.

## 3. Archimedean term and compatibility of the extremizers

For each η the change in the Archimedean term with g(t), t>0, has positive coefficient
$$A_\eta(t)=\frac{1}{2\sinh(t/2)}+\frac{\eta}{2\cosh(t/2)}>0.$$
Since g(t)≤sech(t/2), the term is at most that of g_∞(t)=sech(t/2) (used only for comparison). The two integrals at g_∞ are log 2 and 1: write u=t/2, then for the first integral use v=cosh u to get ∫_1^∞[v(v+1)]^(−1)dv, and for the second use ∫_0^∞sech² u du. The upper term is log(4π)+γ+η. The triangular test from §2 has g_∞(t)−g_X(t)=g_∞(t)min(t/X,1) for t≥0, and ∫_0^∞t g_∞(t)A_\eta(t)dt<∞, so the loss is O(1/X). It is a legitimate explicit-formula test: g_X is piecewise smooth and its entire Fourier transform decays O_X((1+|Re z|)^(-2)) uniformly in the bounded strip by twice integrating by parts across its breakpoints. This proves the full supremum with one admissible lower test and separately justifies the upper bound for the standard explicit-formula regularity class.

## Sources and independent controls

- A. R. Booker, G. A. Hiary and J. P. Keating, [*Detecting squarefree numbers*](https://arxiv.org/abs/1304.6937), Duke Math. J. 164 (2015), 235–275, equations (3)–(4) and §2.1. This is the direct source of the conductor setup and its test-function/finite-matrix optimization under GRH; the present envelope instead optimizes over the full-strip-positive cone and gives a uniform upper bound. Before discarding zero terms, the unconditional formula is the Guinand–Weil explicit formula with zeros kept at their complex coordinates (see Iwaniec–Kowalski, *Analytic Number Theory*, §5.5).
- The Odlyzko–Poitou strip transformation is classical. See [Poitou, *Sur les petits discriminants*](https://www.numdam.org/item/SDPP_1976-1977__18_1_A6_0/) and [Belabas, Diaz y Diaz and Friedman, *Small generators of the ideal class group*](https://repositorio.uchile.cl/bitstream/handle/2250/154648/S0025-5718-07-02003-0.pdf?sequence=3), Theorem 5.1 and equation (18), for the same cosh weighting/max-principle equivalence. The half-support factorization is the classical one-dimensional result of Boas, Kac and Kreĭn; see [Ehm, Gneiting and Richards](https://doi.org/10.1090/S0002-9947-04-03502-0), introduction.
- Adjacent rather than identical: [Zhu, *Weil positivity in compact windows*, v2](https://arxiv.org/abs/2608.24827v2) concerns spectral bounds on the Riemann-zeta Weil form with the pointwise prime comb; that is not the present strip-positive class or the prime-power kernel weighted by 1/(n+1). Main incremental claim here is the uniform discrete translate bound including the constant and O(1/X); no novelty asserted for the strip construction, autocorrelation extremal test, or explicit formula.
- Cross-checks used 850 finite symmetric shifted-pair matrices to test the row sum, weighted Schur inequality, and triangular cumulative identity in exact arithmetic. The Archimedean evaluations also agree with numerical quadrature.
