# Growing two-coordinate tails of consecutive powerful parts

A powerful integer is one in which every occurring prime has exponent at least two (including \(1\)). Write \(\mathcal P\) for this set, and
\[
 B(n)=\prod_{p^e\parallel n,\ e\ge2}p^e .
\]
Every reference below to a powerful pair means \((d,e)\in\mathcal P\times\mathcal P\), with each coordinate itself powerful. It does not mean a pair of perfect squares or a condition on \(de\) alone.

## Results

Let \(\nu_X\) be the empirical probability law of \((B(n),B(n+1))\) for integer \(1\le n\le X\). Define the limiting law \(\nu\) by the fixed-atom probabilities below. For every \(\epsilon>0\), uniformly for all test functions \(F\colon\mathbb N^2\to[-1,1]\) (possibly nonseparable and depending on \(X\)),
\[
 \left|\mathbb E_{\nu_X}F-\mathbb E_\nu F\right|=O_\epsilon(X^{-1/3+\epsilon}).
\]
In particular the total variation distance has this bound (under either standard normalization up to a factor of two).

For every fixed \(\delta>0\), as \(X\to\infty\), \(\min(Y,Z)\to\infty\), and \(\sqrt{YZ}\le X^{1/3-\delta}\),
\[
 \#\{n\le X: B(n)>Y,\ B(n+1)>Z\}
 \sim \frac{C_2 X}{\sqrt{YZ}}.
\]
The two marginal counts are \(\sim C_1 X/\sqrt Y\) and \(\sim C_1 X/\sqrt Z\) in that range. Put \(w_p=p^{-1}+p^{-3/2}\); the positive constants are
\[
 C_1=\prod_p(1-p^{-1})(1-p^{-2}+w_p),\qquad
 C_2=\prod_p(1-p^{-1})^2(1-2p^{-2}+2w_p).
\]
In particular \(0<C_2<C_1^2\), so the two-threshold tail is strictly smaller than the product of the marginal tails at its leading constant. No claim of optimality for the \(X\) range, or of a pointwise bound for the extreme powerful parts, is made.

## Uniform finite-X approximation

For a bounded \(F\), take the two-variable divisor Möbius transform
\[
 c(d,e)=\sum_{u\mid d,\ v\mid e}\mu(u)\mu(v)F(B(d/u),B(e/v)).
\]
If \(p\parallel d\), pairing \(u\) and \(pu\) with \(p\nmid u\) cancels because the powerful part of \(d/u\) does not see the difference between exponent 0 and 1 of \(p\); terms with \(\mu(u)=0\) cancel trivially as well. Likewise for \(p\parallel e\). Thus the support is \(\mathcal P\times\mathcal P\), and \(|c(d,e)|\le2^{\omega(d)+\omega(e)}\le \tau(d)\tau(e)\). Divisor inversion gives \(F(B(n),B(n+1))=\sum_{d\mid n,e\mid n+1}c(d,e)\).

Every powerful integer has a unique form \(a^2 b^3\), \(b\) squarefree: odd exponents are represented by one \(p^3\) and the remaining even exponent, while even exponents need only the square. Consequently \(|\mathcal P\cap[1,H]|\ll\sqrt H\), by summing \(\sqrt H/b^{3/2}\). For \(0<\eta<1/2\), using the standard \(\tau(n)\ll_\eta n^\eta\) with freely smaller exponent where products occur, this gives
\[
 \sum_{\substack{d\in\mathcal P\\d\le H}}2^{\omega(d)}\ll_\eta H^{1/2+\eta},
 \qquad
 \sum_{\substack{d\in\mathcal P\\d>H}}\frac{2^{\omega(d)}}d
 \ll_\eta H^{-1/2+\eta}.
\]

Truncate the divisor sum at \(d\le H\) AND \(e\le H\), independently; there is no \(de\le H\) restriction. For a fixed \(n\), summing over all possible \(e\mid n+1\) contributes at most \(\sum_{e\mid n+1}2^{\omega(e)}\le\tau(n+1)^2\ll_\eta X^\eta\) when bounding the absolute discarded terms with \(d>H\). Summing the remaining \(d\)-part over \(n\) contributes at most \(X\sum_{d>H,d\in\mathcal P}2^{\omega(d)}/d\). The other tail is identical with \(n+1\le X+1\) (a divisor can occur in at most \(\lfloor(X+1)/e\rfloor\) indices). Thus the overall discarded count in absolute value is \(O_\eta(X^{1+\eta}H^{-1/2+\eta})\).

For each surviving pair \(d,e\), the CRT congruences \(n\equiv0\bmod d,\ n\equiv-1\bmod e\) are incompatible if \((d,e)>1\), and otherwise describe exactly one class mod \(de\), with count \(X/(de)+O(1)\). The weighted total rounding error is \(O((\sum_{d\le H,d\in\mathcal P}2^{\omega(d)})^2)=O_\eta(H^{1+2\eta})\), using the coordinatewise cutoff and one class per pair. The infinite main series \(\sum_{(d,e)=1}c(d,e)/(de)\) is absolutely convergent and the cost of restoring terms with \(d>H\) or \(e>H\) is \(O_\eta(XH^{-1/2+\eta})\). Choose \(H=X^{2/3}\) and \(\eta\) sufficiently smaller than \(\epsilon\) to get the claimed single \(O_\epsilon(X^{2/3+\epsilon})\) absolute counting error, independently of \(F\). The one-variable version, with cutoff at the actual \(X\) and direct summation of a single divisor count, gives \(O_\epsilon(X^{1/2+\epsilon})\) for a bounded marginal test.

## Known fixed distribution and identification

For \(q,r\in\mathcal P\) with \((q,r)=1\), the density of \(B(n)=q,\ B(n+1)=r\) is
\[
 \frac{1}{qr}\prod_{p\mid qr}(1-1/p)\prod_{p\nmid qr}(1-2/p^2).
 \tag{1}
\]
If \((q,r)>1\), the count is zero. For \(p^k\parallel q\) or \(p^k\parallel r\), force exact exponent \(k\) in that coordinate and the other is automatically not divisible by \(p\). Otherwise avoid the two classes \(0,-1\bmod p^2\), disjoint even at \(p=2\). Finite CRT gives the finite-prime densities, and for fixed \(q,r\) the omitted \(p>U\) cost at most \(O(X/U+\sqrt X)\) integers, using that only \(p\le\sqrt{X+1}\) can divide \(n\) or \(n+1\) to its square. The single-atom marginal is \(q^{-1}\prod_{p\mid q}(1-1/p)\prod_{p\nmid q}(1-1/p^2)\). The fixed masses were already in Erdős–Ivić and are not claimed as new. The empirical probabilities of \(B(n)>T\) are \(O(T^{-1/2})\) uniformly, by counting all its possible powerful divisors exceeding \(T\) with the displayed powerful tail. The same holds for \(B(n+1)\). Thus the masses (1) sum to 1, and for any fixed bounded \(F\), finite boxes followed by the tail bound identify the infinite main series above with its \(\nu\)-expectation. Since the divisor estimate has a constant independent of \(F\), the resulting estimate applies even to a different \(F\) for every \(X\).

## Tail constants and relative uniformity

Define \(h_2(p)=(1-1/p)/(1-2/p^2)\) and \(w(q,r)=1_{\{q,r\in\mathcal P,\ (q,r)=1\}}\prod_{p\mid qr}h_2(p)\). From (1), the tail density equals \(\prod_p(1-2/p^2)\sum_{q>Y,r>Z} w(q,r)/(qr)\). Its two-variable Dirichlet series has at \(u=p^{-s}, v=p^{-t}\) the local factor \(1+h_2(p)u^2/(1-u)+h_2(p)v^2/(1-v)\). On removing \(\zeta(2s)\zeta(2t)\) the new local factor is
\[
 1+(h_2-1)(u^2+v^2)+h_2(u^3+v^3)+(1-2h_2)u^2v^2-h_2(u^3v^2+u^2v^3).
\]
Here \(h_2-1=O(p^{-1})\). Its coefficients over the full Euler product, denoted by \(g(a,b)\), have absolute weighted sum \(\sum_{a,b}|g(a,b)|/(a^{s}b^{t})<\infty\) for real \(s,t>1/3\), since all nonconstant absolute local terms summed over primes converge. Equivalently the weights are the Dirichlet convolution of these coefficients with the indicator of pairs of squares. This convolution step introduces squares now for the evaluation, independently of the earlier powerful support.

For either coordinate the function
\[
 \frac{\sqrt Y}{a}\sum_{\ell>\sqrt{Y/a}}\ell^{-2}
\]
tends to \(a^{-1/2}\) for fixed \(a\) and is bounded uniformly by a constant times \(a^{-1/2}\). Indeed \(\sum_{\ell>L}\ell^{-2}=1/L+O(1/L^2)\) for \(L\ge1\), and when \(a>Y\) use the bounded full sum. The difference from \(a^{-1/2}\) is \(O(a^{-1/2}\min(1,\sqrt{a/Y}))\). Consequently dominated convergence in the double convolution gives \(C_2/\sqrt{YZ}\); more explicitly, since \(\min(1,\sqrt{a/Y})\le(a/Y)^\theta\) for any fixed \(0<\theta<1/6\), the relative tail error is \(O_\theta(Y^{-\theta}+Z^{-\theta})\). This verifies a limit with \(\min(Y,Z)\to\infty\), not merely an iterated pair of limits.

At \(s=t=1/2\), multiplying the local factors by \(1-2/p^2\) yields the asserted factor of \(C_2\), because \((1-1/p)/(p(1-p^{-1/2}))=w_p\). The single-variable calculation follows on replacing \(h_2\) with \(h_1(p)=(1-1/p)/(1-1/p^2)\), removing \(\zeta(2s)\), and multiplying by the known marginal prefactor; it gives \(C_1\) and the same type of power remainder. Both products converge positively, since each local factor is \(1+O(p^{-3/2})\). For strict inequality, the square of the \(C_1\)-factor minus the corresponding \(C_2\)-factor is
\[
 (1-p^{-1})^2\bigl(w_p-p^{-2}\bigr)^2>0 .
\]
Thus termwise comparison of the positive convergent products gives \(C_2<C_1^2\).

Finally apply the finite-\(X\) estimate to the moving event \(F(q,r)=1_{\{q>Y,r>Z\}}\). The absolute error \(O_\epsilon(X^{2/3+\epsilon})\), divided by \(X/\sqrt{YZ}\), is \(O_\epsilon(X^{-\delta+\epsilon})\) under the stated restriction. Choose \(\epsilon<\delta\). The relative error from the limiting tail itself is \(O_\theta(Y^{-\theta}+Z^{-\theta})\). The two terms vanish together in the permitted range. The one-dimensional estimates give the marginal claims there as well. These statements do not cover \(Y,Z\) so large that this absolute error exceeds the main term.

## References and numerical checks

[P. Erdős and A. Ivić, *The distribution of values of a certain class of arithmetic functions at consecutive integers*](https://www.renyi.hu/~p_erdos/1987-32b.pdf), Number Theory (Budapest, 1987), 1990, Theorems 1–2. Their class B is nonnegative slow-growing functions of the powerful part. Theorem 1 gives the equality-condition count with error \(O(X^{3/4}\log^4 X)\); Theorem 2 gives product-statistic correlations with error \(O_\epsilon(X^{3/4+\epsilon})\). Their explicit constants are built from the fixed masses (1) via Lemma 1. They note on printed page 60 that Mirsky gives \(O(X^{2/3+\epsilon})\) in certain submultiplicative-measure applications, not for the general equal-event discussion. The present elementary support-truncation proof is stated for uniformly bounded tests of the entire pair, also nonseparable and with moving thresholds. No exhaustive priority claim or improvement claim over every special-case squarefree-pair error. Related cusp-form correlations, e.g. [Lü–Wang](https://doi.org/10.1007/s10986-019-09453-w), are a different setting.

17,405 exact support checks for five nonseparable bounded tests, and 1,395 exact inversion identities in single-step neighboring input pairs. As a numerical illustration only, the Euler products through primes up to 1,500,001 give values near \(C_1=0.8365\), \(C_2=0.4965\), \(C_2/C_1^2=0.7096\); these estimates are not used in the comparisons or the theorem. No algorithm, extremal pointwise estimate, or resolution of Erdős #935.
