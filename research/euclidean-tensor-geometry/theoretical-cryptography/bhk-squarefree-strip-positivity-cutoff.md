# A full-strip positivity cutoff in the BHK squarefree certificate model

This is an audit of an explicit-formula certificate, with a uniform bound for one specified analytic relaxation. It is not a squarefree-decomposition or factoring algorithm and uses no data about actual keys or targets.

## 1. Source theorem: input, output, and the two uses of hypotheses

[Booker–Hiary–Keating, *Detecting squarefree numbers*, Duke Mathematical Journal 164 (2015), 235–275](https://doi.org/10.1215/00127094-2856619), [author manuscript](https://research-information.bris.ac.uk/ws/files/35583042/BHK.pdf), Proposition 2.3 and Appendix A.3, takes a specified positive integer $N$. Its outputs are a squarefree certificate or a nontrivial square divisor, not a full factorization. A proof that an integer is **not squarefull** is logically weaker than proving squarefreeness: the former only requires that some prime exponent equal 1, whereas the latter requires that every prime exponent equal 1.

For odd $N$, Section 1.2 uses $d=(-1)^{(N-1)/2}N\equiv1\bmod4$ and writes $d=\Delta\ell^2$ with $\Delta$ a fundamental discriminant. On the nonsquare branch $\Delta\ne1$. The underlying primitive character is not supplied as an oracle. Where the relevant small square divisors have been excluded, the prime-power symbols needed in the explicit formula can be read from the known symbol for $d$; see Appendix A.3. The prime-sign mechanism being audited is the implication of (4) and its twisted version (6), not the alternative theta-function discussion in §1.2 or the combined zero constraints in §4.1.

In the authors' Proposition 2.3, quadratic Dirichlet GRH is a hypothesis of the **soundness** as well as of the analysis. It permits discarding the zeros as a sum of nonnegative real-frequency terms. Its running-time bound $\exp((\log N)^{\theta^*+o(1)})$ is stated on the **squarefree-input branch**, with $\theta^*$ defined by a worst-case asymptotic property of zero gaps over twisting families. The manuscript does not deduce $\theta^*<1$ from GRH; the value $2/3$ is Conjecture 3.1, not a proved fixed-input bit bound. Appendix A.3 uses finite precision for the displayed arithmetic sums, with a positive separation margin, and does not assume access to a zero-gap oracle. In particular, permitting nonnegative tests on the real line here is not an unconditional correctness argument.

## 2. The fully robust sign relaxation

Let $X>0$ and let $g$ be real even continuous with support in $[-X,X]$ and $g(0)=1$. Use the source Fourier convention
$$
 h(z)=\int_{\mathbb R} g(x)e^{izx}\,dx=2\int_0^X g(x)\cos(zx)\,dx .
$$
Take test functions regular enough for the explicit formula, e.g. continuous piecewise smooth functions with derivative of bounded variation. If $\rho=\beta+i\gamma$ is a nontrivial zero of a nonprincipal primitive quadratic Dirichlet $L$-function, the corresponding full argument of $h$ is $\gamma+i(1/2-\beta)$. The conservative replacement of GRH considered here is to assume nothing about zeros beyond their membership in the strip and impose
$$
 \operatorname{Re}h(t+iy)\ge0\qquad(t\in\mathbb R,\ |y|\le1/2).       \tag{S}
$$
Then every zero term can be dropped by sign even without GRH. This is a condition on the tests, not a hypothesis about zeros. The boundary-to-strip passage and the $\cosh(x/2)$ change of variable are classical; see [Belabas–Diaz y Diaz–Friedman, *Small generators of the ideal class group*, §4, equations (17)–(21)](https://www.math.u-bordeaux.fr/~kbelabas/pub/OnBach.pdf), attributing the mechanism to Odlyzko/Poitou. That work concerns a different (class-group) application.

**Theorem (uniform cutoff obstruction).** For every $g$ satisfying (S), and *even allowing arbitrary* real coefficients $|\xi(n)|\le1$ on prime powers, one has
$$
 \left|2\sum_{n\ge2}\frac{\Lambda(n)\xi(n)}{\sqrt n}g(\log n)\right|
    \le 2X+O(1),                                                   \tag{1}
$$
with an absolute implied constant. There is no monotonicity, derivative bound uniform in $X$, or uniform restriction on oscillations of $g$ in this conclusion. The remaining archimedean part of the conductor lower bound (4) is bounded above by an absolute constant. Hence every legitimately twisted lower bound of the form (6) in this model is at most
$$
 2X-\log|q|+O(1).                                                  \tag{2}
$$
The constant 2 is sharp in (1)'s **relaxed arithmetic envelope**. It is not claimed sharp for actual conductor certification.

To relate this to the squarefree proof, suppose all primes at most $e^Y$ have been excluded from the hidden square multiplier $\ell$. To reach the BHK success criterion by a conductor lower bound alone, the bound must exceed $\log|d|-2Y$: that forces $\ell<e^Y$, hence $\ell=1$. From (2), a necessary condition for this criterion is
$$
 X+Y\ge \tfrac12\log |d|+\tfrac12\log|q|-O(1).                       \tag{3}
$$
With a common cutoff $X=Y$ this entails $X\ge\frac14\log|d|-O(1)$. Thus merely changing the admissible tests to (S), while dropping the entire zero term and retaining this certificate criterion, cannot have a prime-power cutoff $e^X$ subexponential in the bit length. This is a bound on the **cutoff required by that certificate model**, not a bit-time lower bound for general algorithms, a sieve lower bound, or a claim that every certificate must use a prime list.

## 3. Proof of the uniform arithmetic bound

Set $F(x)=g(x)\cosh(x/2)$. Because $g$ is real even,
$$
 \widehat F(t)=\operatorname{Re}h(t+i/2).
$$
In particular (S) implies that $F$ is positive definite. For the continuous compactly supported class this follows from Fourier inversion, or by inserting a Gaussian approximate identity and using the nonnegative transform. Conversely, boundary nonnegativity of $\widehat F$ ensures (S): the lower boundary has the same real part, and $h(t+iy)\to0$ uniformly as $|t|\to\infty$ for $|y|\le1/2$. The latter is the Riemann–Lebesgue lemma uniformly on the compact $L^1$ family $\{g(x)e^{-yx}:|y|\le1/2\}$, by a finite net. The harmonic minimum principle on rectangles and a limit then give the assertion.

By the one-dimensional [Boas–Kac–Krein convolution-root theorem](https://doi.org/10.1215/S0012-7094-45-01215-4), as stated also in the introduction of [Ehm–Gneiting–Richards](https://doi.org/10.1090/S0002-9947-04-03502-0), a continuous positive definite $F$ supported in $[-X,X]$ has a possibly complex convolution root supported in an interval of length $X$. Translate that interval to $[0,X]$ and write
$$
 F(t)=\int_{\mathbb R} u(s+t)\overline{u(s)}\,ds,\qquad
 \int_0^X |u(s)|^2\,ds=F(0)=1.
$$
For $0<t\le X$, the elementary product inequality gives
$$
 2|F(t)|\ \le\
 \int_t^X |u(s)|^2\,ds+\int_0^{X-t}|u(s)|^2\,ds .
 \tag{4}
$$
This is essential: a pointwise bound on $|F|$ alone would lose a factor of two, and a continuous-area comparison would not justify sampling arbitrarily oscillatory functions at prime-power locations.

Define $M(v)=\sum_{2\le n\le e^v}\Lambda(n)/(n+1)$ for $v\ge0$. Uniformly on this half-line $M(v)=v+O(1)$. Indeed $\sum_{n\le x}\Lambda(n)/n=\log x+O(1)$ follows by comparing $\sum_{n\le x}\Lambda(n)\lfloor x/n\rfloor=\log(\lfloor x\rfloor!)$ with $x\sum_{n\le x}\Lambda(n)/n$. The error after division by $x$ is $O(1)$ from the elementary Chebyshev bound $\sum_{n\le x}\Lambda(n)=O(x)$; the latter follows by bounding each dyadic increment with the central binomial coefficient. Replacing $n$ by $n+1$ in the denominator costs at most the convergent series $\sum (\log n)/(n(n+1))$.

Multiply (4) by $\Lambda(n)/(n+1)$ at $t=\log n$ and sum. The two integrals give the exact row masses
$$
 2\sum_n\frac{\Lambda(n)}{n+1}|F(\log n)|
 \ \le\ \int_0^X |u(s)|^2\big(M(s)+M(X-s)\big)\,ds
 \ \le\ X+O(1).                                                     \tag{5}
$$
Endpoint choices do not affect the integral. No approximation of $F(\log n)$ by a smooth function of $n$ is used. On the other hand
$$
 \frac{2}{\sqrt n}g(\log n)=\frac{4}{n+1}F(\log n)
$$
holds exactly. Equation (5) proves (1), even after taking absolute values term by term.

Finally the root representation gives $|F(x)|\le1$, so $|g(x)|\le1$. In (4) of the source the term with integrand $(1-g(x))/(2\sinh(x/2))$ is nonpositive after its outer minus sign. The absolute value of the other integral is at most $\int_0^\infty dx/(2\cosh(x/2))=\pi/2$. This proves (2), keeping the twist penalty from (6).

For the leading-constant check, take $F_X(t)=(1-|t|/X)_+$ and $g_X(t)=F_X(t)/\cosh(t/2)$. It is a permitted boundary-positive test since $F_X$ is the autocorrelation of the normalized indicator of $[0,X]$. With artificial coefficients $\xi(n)=1$, the sum in (1) equals
$$
 \frac4X\int_0^X M(v)\,dv=2X+O(1).
$$
The archimedean terms for this family are also $O(1)$ as $X\to\infty$: near zero $1-g_X(t)=O(t/X+t^2)$, and both kernels are integrable at infinity. The all-positive artificial coefficient comparison does not assert a family of successful BHK certificates or use any actual test integer.

## 4. Checks and limits

Fixed rational fixtures independently checked the atomic row inequality and the triangle integration identity for 792 signed step functions / atom tables, totaling 19,372 evaluated translates. The factorial identity was separately checked by exact integer arithmetic in 99 fixed finite cases. These fixtures do not test any actual Dirichlet zeros or inputs and do not replace the uniform proof.

The obstruction uses the full-strip **individual** sign condition and total omission of the zero side. It does not rule out using actual zero information, an estimated signed zero sum, joint constraints as in BHK §4.1, or any different mathematical certificate. It does not alter the GRH theorem or the gap conjecture in the source.
