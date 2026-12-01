# A near-integer transition in the gcd of \(n\) and \(\lfloor n^\alpha\rfloor\)

For a positive integer \(k\), let the exponent be \(\alpha_X=k+\varepsilon_X\) on the entire sample \(1\le n\le\lfloor X\rfloor\), where \(\varepsilon_X\to0\). Put
$$
\lambda_X=\varepsilon_X X^k\log X,\qquad
G_X(n)=\gcd(n,\lfloor n^{k+\varepsilon_X}\rfloor).
$$
We give the limiting gcd law when \(\lambda_X\) stays bounded, and a classical gcd law after leaving that scale. The transition is not symmetric: a negative displacement of magnitude less than one gives a floor shift of \(-1\), while a positive displacement of magnitude less than one gives a shift of \(0\).

**Theorem.**

* If \(\lambda_X\to\lambda\ne0\) is finite, then for each positive integer \(r\),
  $$
  \lim_{X\to\infty}\mathbb P(G_X=r)
      = \int_0^1 h_r(\lfloor\lambda t^k\rfloor)\,dt,\qquad
  h_r(m)=
  \begin{cases}
  \varphi(|m|/r)/|m|,&m\ne0,\ r\mid m,\\
  0,&\text{otherwise}.
  \end{cases}                                                \tag{1}
  $$
  Here \(n\) is uniform on \([1,\lfloor X\rfloor]\). On the one-point compactification of the positive integers, the limit has mass \(\int_0^1{\bf1}_{\{\lfloor\lambda t^k\rfloor=0\}}\,dt\) at infinity. This mass is \(\min(1,\lambda^{-1/k})\) for \(\lambda>0\), and zero for \(\lambda<0\). For \(\lambda_X\to0\), the limit is the point mass at \(1\) along negative \(\varepsilon_X\), and the point mass at infinity along nonnegative \(\varepsilon_X\).
* If \(|\lambda_X|\to\infty\), then
  $$
  \mathbb P(G_X=r)\ \longrightarrow\ \frac{1}{\zeta(2)r^2}
  \qquad(r=1,2,\ldots)                                        \tag{2}
  $$
  in each of the following ranges: \(k=1\) with no further restriction on the rate \(\varepsilon_X\to0\); or any fixed \(k\ge2\) when \(|\lambda_X|=o(X^{4/3})\). In either range convergence in (2) is also in total variation on the positive integers.

In particular the coprimality probability has the explicit finite-scale profile obtained by setting \(r=1\) in (1), and reaches \(6/\pi^2\) in the range (2). For example, when \(1<\lambda<2\), the finite-scale coprimality probability is \(1-\lambda^{-1/k}\), but it is \(1\) for \(-1\le\lambda<0\). This makes the finite-scale signed distinction visible without asymptotic notation.

The fixed nonintegral exponent problem Erdős #1149 was already solved by [Delmer and Deshouillers](https://doi.org/10.1023/A:1022337727769); [Bergelson and Richter, Theorem 1](https://arxiv.org/abs/1611.08044) extend it to suitable fixed Hardy-field functions. Neither is a uniform-in-\(X\) statement about an exponent tending to an integer. The slow-scale proof uses a direct interval argument of the same general kind as [Erdős and Lorentz](https://doi.org/10.4064/aa-5-1-35-44) for smooth sublinear functions; the finite mixed law and the curvature range are separate. [Chatterjee, Theorem 1.1](https://arxiv.org/abs/2611.04345) treats a fixed irrational coefficient of \(n^2\), a different type of approach to an integral phase.

## 1. Exact reduction and the bounded scale

Suppress the subscript on \(\varepsilon=\varepsilon_X\) while \(X\) is fixed and write
$$
F(x)=x^{k+\varepsilon}-x^k.
$$
Since \(n^k\) is an integer divisible by \(n\), the exact identity
$$
G_X(n)=\gcd(n,\lfloor F(n)\rfloor)
$$
holds also for negative \(F(n)\). For every fixed \(0<\delta<1\), uniformly in \(t\in[\delta,1]\) when \(\lambda_X\) is bounded, expansion of \(\exp(\varepsilon\log(tX))\) gives \(F(tX)=\lambda_X t^k+o(1)\).

If \(\lambda_X\to\lambda\ne0\), the floor therefore agrees with \(\lfloor\lambda(n/X)^k\rfloor\) except for \(o(X)\) points on \([\delta X,X]\): the limiting function is strictly monotone and takes integer values at only finitely many points of \([\delta,1]\). For each nonzero floor value \(m\), the set of integers \(n\) with \(\gcd(n,m)=r\) is periodic modulo \(|m|\) and has density \(h_r(m)\). When \(m=0\), \(\gcd(n,0)=n\); only one sample point can contribute to any fixed positive integer \(r\). This proves (1) on the slice, then on the full interval on letting \(\delta\downarrow0\). Summing the limiting probabilities for finite \(r\) uses \(\sum_{r\mid |m|}\varphi(|m|/r)=|m|\); the remaining mass is the atom at infinity. This identifies weak convergence on the one-point compactification, which allows probability mass to escape from every fixed finite set.

If \(\lambda_X\to0\), then \(|F(n)|<1\) uniformly for \(1\le n\le X\) for large \(X\), by \(|e^u-1|\le |u|e^{|u|}\). For \(n>1\), \(F(n)<0\) if \(\varepsilon_X<0\), giving \(\lfloor F(n)\rfloor=-1\); otherwise \(F(n)\ge0\) and its floor is zero. This proves the signed statement including the case of exactly integral exponent.

## 2. A direct proof on the slowly growing scale

In the rest of the proof fix \(\delta\in(0,1)\) and \(r\ge1\). Write \(M_0=|\lambda_X|\). When \(M_0\to\infty\) but \(M_0\le(\log X)^4\), on the real interval \([\delta X,X]\) we have
$$
|F(x)|\asymp_{k,\delta}M_0,\qquad
|F'(x)|\asymp_{k,\delta} M_0/X,\qquad
|F''(x)|\ll_{k,\delta} M_0/X^2.                              \tag{3}
$$
These follow by differentiating \(F=x^k(e^{\varepsilon\log x}-1)\), since \(\varepsilon\log X=o(1)\) and \(\log x\asymp_\delta\log X\). In particular the floor is constant on each of \(O(M_0)\) intervals. If its value there is \(m\ne0\), counting integers with gcd \(r\) gives the interval length times \(h_r(m)\) with error \(O(\tau(|m|))\), uniformly in its endpoints. Indeed when \(r\mid m\), write \(n=ra\) and use inclusion-exclusion over the divisors of \(|m|/r\); otherwise there are no such sample points. Summing the errors over \(|m|\ll M_0\) gives \(O(M_0\log(M_0+2))=o(X)\).

The remaining integral divided by \(X\) is
$$
\frac1X\int_{\delta X}^{X}h_r(\lfloor F(x)\rfloor)\,dx.
$$
Under the change of variable \(y=F(x)\), reverse the endpoints if necessary and use weight \(w(y)=1/|F'(F^{-1}(y))|\). By (3) its supremum is \(O(X/M_0)\) and the supremum of \(|w'|\) is \(O(X/M_0^2)\). The mean identity
$$
\sum_{1\le m\le U}h_r(m)
=\frac1r\sum_{1\le j\le U/r}\frac{\varphi(j)}j
=\frac{U}{r^2\zeta(2)}+O_r(\log(U+2))                         \tag{4}
$$
follows by expanding \(\varphi(j)/j=\sum_{d\mid j}\mu(d)/d\), bounding floor errors by \(\sum_{d\le U}1/d\), and extending the absolutely convergent main sum. The same mean holds on negative integer ranges since \(h_r\) is even. Removing at most two partial unit intervals and replacing \(w\) by a constant on each whole unit interval costs \(O(X/M_0)\) in the unnormalized integral. Partial summation of (4) costs \(O_{k,\delta,r}(X\log(M_0+2)/M_0)=o(X)\) more. Thus the limit on the slice, with normalization by \(X\), is \((1-\delta)/(r^2\zeta(2))\).

## 3. A curvature criterion with an absolute large-divisor tail

We use an elementary two-range estimate when \(F\) is a real \(C^2\) function on \([\delta X,X]\) and there is a number \(M\) such that throughout this interval
$$
|F''(x)|\asymp M/X^2,\qquad
\left|\left(\frac{F(x)}x\right)'\right|\asymp M/X^2,\qquad
M/\log X\to\infty,\qquad M=o(X^{4/3}).                        \tag{5}
$$
The comparability constants are fixed; all errors in this section may depend on them and \(\delta\). Write \(G(n)=\gcd(n,\lfloor F(n)\rfloor)\) (no particular formula for \(F\) is needed here). Take an integer cutoff \(Q\) such that
$$
Q\to\infty,\qquad M/Q^2\to0,\qquad Q/M\to0,\qquad MQ/X^2\to0.
$$
For example take the integer part of
\(\sqrt M\,\min(M^{1/4},(X^2/M^{3/2})^{1/2})\). The assumptions in (5) give all four limits, and also \(Q=o(X)\) since \(Q^2<MQ\) eventually.

**Small divisors.** For \(d\le Q\) and \(n=da\), the exact identity
\(\lfloor d y\rfloor=d\lfloor y\rfloor+\lfloor d\{y\}\rfloor\) for all real \(y\) gives
$$
d\mid\lfloor F(da)\rfloor
 \quad\Longleftrightarrow\quad
 \{F(da)/d\}\in[0,1/d).
$$
In particular this interval is half-open even for negative arguments. Consider \(f_d(a)=F(da)/d\) on \([\delta X/d,X/d]\); it has \(|f_d''|\asymp dM/X^2\). The van der Corput second-derivative bound at frequency \(h\ge1\) is
$$
\left|\sum_{a\in[\delta X/d,X/d]\cap\mathbb Z} e^{2\pi i h f_d(a)}\right|
 \ll \sqrt{hM/d}+\frac{X}{\sqrt{hMd}}.
$$
Here \(X/d\to\infty\) uniformly on \(d\le Q\), so the \(O(1)\) rounding in interval length is harmless. Apply Erdős–Turán to the above half-open interval, with frequency cutoff the integer part of \((X^2/(dM))^{1/3}\), which tends to infinity uniformly over \(d\le Q\). Using \(\sum_{h\le H}h^{-1/2}\ll\sqrt H\) and \(\sum_{h\ge1}h^{-3/2}<\infty\), the count is
$$
\#\{n\in[\delta X,X]\cap\mathbb Z:d\mid G(n)\}
=\frac{(1-\delta)X}{d^2}
 +O\left(1+X^{1/3}M^{1/3}d^{-2/3}+\frac{X}{\sqrt{Md}}\right).  \tag{6}
$$
The error summed in absolute value over every \(d\le Q\) is
$$
O\left(Q+(XMQ)^{1/3}+X\sqrt{Q/M}\right)=o(X).                 \tag{7}
$$

**Large divisors.** If an integer \(d>Q\) divides \(G(n)\), write \(n=da\) and \(\lfloor F(n)\rfloor=db\) with \(a\ge1\) and \(b\in\mathbb Z\). Then \(a\le X/Q\) and
$$
\left|\frac{F(n)}n-\frac b a\right|<\frac1n\le\frac1{\delta X}.
$$
By (5), the image of \(F(x)/x\) on the slice is an interval of length \(O(M/X)\); for each \(a\) there are therefore \(O(1+aM/X)\) choices of \(b\) in the enlarged image. For each such pair \((a,b)\), \(F(x)/x\) is strictly monotone with derivative bounded below in absolute value by a constant times \(M/X^2\). The preimage of the tolerance interval around \(b/a\) thus has length \(O(X/M)\). Because \(n\) is a multiple of \(a\), this allows \(O(1+X/(aM))\) possible \(n\), and hence as many \(d\). Summing over \(a\le X/Q\) bounds the number of pairs \((n,d)\) with \(d>Q\) by
$$
O\left(\frac XQ+\frac{MX}{Q^2}+\frac XM\log X\right)=o(X).     \tag{8}
$$
This is a count with absolute values, not a claim about cancellation in a large-divisor Möbius sum.

Combining (6)–(8), the proportion of integers in the slice with a prime \(p>R\) dividing \(G(n)\), normalized by \(X\), is \(O(1/R)+o(1)\) for any fixed \(R\ge2\): sum (6) over \(R<p\le Q\), then use (8). For \(\gcd=r\), first require \(r\mid G(n)\) and exclude \(rp\mid G(n)\) for all \(p\le R\); ordinary finite inclusion-exclusion now uses finitely many moduli \(rd\), each eventually at most \(Q\). By (6) its limiting normalized count is
$$
\frac{1-\delta}{r^2}\prod_{p\le R}\left(1-\frac1{p^2}\right).
$$
The two events can disagree only where some prime \(p>R\) divides \(G(n)\). Taking \(X\to\infty\) first and then \(R\to\infty\) proves the desired slice limit under (5).

## 4. Verify the curvature scales and finish

It remains to apply (5) to \(F=x^{k+\varepsilon}-x^k\) when \(M_0>(\log X)^4\).

For \(k\ge2\) and \(M_0=o(X^{4/3})\), take \(M=M_0\). On the slice, \(|\varepsilon|\log X=o(1)\), and differentiation gives
$$
\begin{aligned}
F''(x)&=x^{k-2}\{k(k-1)(e^{\varepsilon\log x}-1)
               +((2k-1)\varepsilon+\varepsilon^2)e^{\varepsilon\log x}\},\\
(F(x)/x)'&=x^{k-2}\{(k-1)(e^{\varepsilon\log x}-1)
                           +\varepsilon e^{\varepsilon\log x}\}.
\end{aligned}
$$
Each brace has its stated nonzero leading term proportional to \(\varepsilon\log x\): the other terms are smaller by \(O(1/\log X+|\varepsilon|\log X)\). Thus both absolute derivatives are comparable to \(M_0/X^2\), with constants depending on \(k,\delta\). All other assumptions of (5) are immediate.

For \(k=1\) the exact derivatives instead are \((1+\varepsilon)\varepsilon x^{\varepsilon-1}\) and \(\varepsilon x^{\varepsilon-1}\), respectively. Take \(M=|\varepsilon|X^{1+\varepsilon}\); the absolute derivatives are again comparable to \(M/X^2\). We have \(M\le X^{1+o(1)}\), which is \(o(X^{4/3})\). If \(|\varepsilon|\log X\le1\), then \(M\ge e^{-1}M_0/\log X\); if \(|\varepsilon|\log X>1\), then \(M\ge X^{3/4}/\log X\) for all sufficiently large \(X\), since \(\varepsilon\to0\). In both cases \(M/\log X\to\infty\) on the current range.

The two ranges \(M_0\le(\log X)^4\) and \(M_0>(\log X)^4\) give the same limiting normalized count on the slice whenever \(M_0\to\infty\). Letting \(\delta\downarrow0\) proves (2). The limiting masses sum to one, so pointwise convergence implies total variation: truncate at a fixed integer \(B\), use convergence on \(1\le r\le B\), and then send \(B\to\infty\).

## Scope

All estimates are for the exponent held fixed over each sample, but allowed to change with sample size. The proof has no conclusion for \(k\ge2\) when the perturbation lies beyond the stated \(o(X^{4/3})\) window, and no optimality claim for that window. The bounded-case law is distinct from the Hardy-field asymptotic for a fixed nonintegral exponent. The result is a written mathematical proof; it has not been externally refereed or formalized.
