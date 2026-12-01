# Matching upper and lower bounds for changes in the factorial exponent count

Research note, 1 December 2026. Author checked. Let \(h(m)\) count the distinct positive prime exponents in \(m!\), and put
\[
 T(X)=\#\{2\le m\le X:h(m)\ne h(m-1)\}.
\]
Then unconditionally
\[
 T(X)\asymp\frac X{\log X}.
 \tag{1}
\]
Each of the two signs of change occurs \(\asymp X/\log X\) times. A separate conditional transfer is proved in §5: if the empirical joint law of the two normalized gaps adjacent to a prime has a weak limit \(\mu\), then \(T(X)\log X/X\) tends to \(\mathbb E_\mu|\log(g_-/g_+)|\). In the independent exponential model this is \(2\log 2\).

[Erdős Problem 912](https://www.erdosproblems.com/912) asks instead for an asymptotic formula for \(h(m)\) itself. Equation (1) does not give such a formula. The [November 2026 working report, Theorem 2](https://www.erdosproblemaday.com/day/912-why-the-ratio-is-2-56-not-2-50) already gives \(T(X)=O(X/\log X)\), explains when the steps are \(0,\pm1\), and predicts \(2\log 2\) in a Poisson model. The lower bound here uses separation between the two adjacent prime gaps on a positive fraction of the central primes. See also [Banks, *On ratios of consecutive prime gaps*, Conjecture 1](https://math.colgate.edu/~integers/x50/x50.pdf), for considerably more detailed conjectural ratio information. Neither the unconditional lower bound here nor its proof assumes that conjecture.

The separate [gap-smoothing note](./erdos912-factorial-exponent-gap-smoothing.md) studies the size of the exponent count itself rather than its one-step variation.

## 1. Consecutive prime gaps give integer thresholds

For a prime \(q\), by Legendre's formula \(e_x(q)=v_q(x!)=\sum_{i\ge1}\lfloor x/q^i\rfloor\), a nonincreasing function of \(q\) along the primes. If \(q\le\sqrt x\), its exponent is unique among the positive exponents. For the preceding prime \(r<q\), if any, the real first terms differ by \(x(q-r)/(qr)>1\). For the following prime \(s>q\), if \(s\le\sqrt x\) the analogous first-term gap is at least one; if \(s>\sqrt x\), the second term drops from at least one to zero. Other Legendre terms cannot decrease these differences.

If \(m\) has no prime factor exceeding \(\sqrt m\), all its prime factors already lie at most \(\sqrt{m-1}\), except when \(m=q^2\) with \(q\) prime. For such a square with \(q\) odd, \(q\)'s exponent in \((q^2-1)!\) is \(q-1\); the first-term difference to the preceding prime is at least one, and the next prime is at least \(q+2\), with exponent at most \(q-2\). Thus this prime also holds a unique value before and after. Aside from \(m=4\), changing only these unique values leaves \(h\) unchanged. If \(m\ge3\) itself is prime, its new exponent \(1\) already occurs by Bertrand's postulate (or directly for \(m=3\)); again there is no change.

In the other case write \(m=kq\), with \(q>\sqrt m\) the uniquely determined large prime and \(2\le k<q\). Each prime dividing \(k\) holds a unique value before and after, since it is at most \(k\le\sqrt{m-1}\). This leaves the change from \(q\)'s old exponent \(k-1\) to new exponent \(k\), which has size at most one. For large \(X\), at most \(O(\sqrt X)\) values \(m\le X\) have \(k=q-2\) or \(q-1\), since then \(q=O(\sqrt X)\). Discard these and the finite initial exceptions. For \(k\le q-3\) one has \(m-1=kq-1\ge(k+1)^2\), so all primes at most \(\sqrt{m-1}\) have exponents at least \(k+1\). Both relevant floor intervals for \(x=m-1\) lie above \(\sqrt x\) (possibly starting at it with the endpoint excluded), where the exponent equals \(\lfloor x/p\rfloor\).

Let \(L=q-q^-\), \(R=q^+-q\) be the two adjacent prime gaps. The exponent \(k\) is absent from the other primes exactly when \(q^-\le (kq-1)/(k+1)\). The exponent \(k-1\) is vacated exactly when \(q^+>(kq-1)/(k-1)\). These give the exact signed step
\[
 h(kq)-h(kq-1)=
 {\bf1}_{(k+1)L\ge q+1}-{\bf1}_{(k-1)R>q-1}
 \qquad(2\le k\le q-3).
 \tag{2}
\]
Indeed, \(q^-\) lies below \((kq-1)/k\), and \(q\) is the first prime above \((kq-1)/k\). In particular there is a single consecutive interval of \(k\)'s with nonzero step for each \(q\), possibly empty. Its endpoints are cut-offs \(\lceil(q+1)/L\rceil-1\) and \(\lfloor(q-1)/R\rfloor+2\), each differing by \(O(1)\) from \(q/L\) and \(q/R\), respectively. Exact lower endpoints for \(k\) can additionally be clipped at \(2\).

## 2. Uniform sieve estimate and positive proportion of separated gaps

For \(s=2,3\), take distinct integer shifts \(0\in\{b_1,\ldots,b_s\}\), \(|b_i|\le U/2\), and \(\Delta=\prod_{i<j}|b_i-b_j|\). The standard upper-bound sieve gives, uniformly for \(U\) large,
\[
 \#\{U\le q\le2U:\ q+b_1,\ldots,q+b_s\ {\rm prime}\}
 \ll \frac U{(\log U)^s} F(\Delta),
 \qquad F(n)=\prod_{\ell\mid n}(1+12/\ell),
 \tag{3}
\]
where \(\ell\) runs over primes. For completeness, sift the product of the \(s\) forms by primes \(5\le\ell\le z=U^{1/100}\); every desired prime value exceeds \(z\). Let \(\rho(\ell)\) count the distinct forbidden residues, so \(1\le\rho(\ell)\le s\le3\). At squarefree products \(d\) of sifting primes the count of forbidden product zeros is \(U\,g(d)+O(\rho(d))\), where \(g(d)=\rho(d)/d\) and these functions are multiplicative on the support. The use of \(U\) rather than the number of integers in \([U,2U]\) costs an additional \(O(g(d))=O(\rho(d))\).

Here are explicit weights to justify (3). On that support let \(H(d)=\prod_{\ell\mid d}(1/g(\ell)-1)\) and \(Z=\sum_{d\le z}H(d)^{-1}\). A square of sieve weights \(\lambda_d\), \(\lambda_1=1\), bounds the count of survivors. The main quadratic form \(\sum_{d,e}g([d,e])\lambda_d\lambda_e\) equals \(\sum_l H(l)(\sum_{l\mid d}g(d)\lambda_d)^2\) because \(g([d,e])/(g(d)g(e))=\sum_{l\mid(d,e)}H(l)\). By finite Möbius inversion prescribe \(\sum_{l\mid d}g(d)\lambda_d=\mu(l)/(H(l)Z)\) over supported indices \(l\le z\). Then \(\lambda_1=1\), the main quadratic value is \(1/Z\), and inversion bounds \(|\lambda_d|\le(g(d)H(d))^{-1}\le d\), by the tail sum of \(H(e)^{-1}\) being at most \(Z\). Hence the total CRT error is \(O(z^6)\), since \(\rho([d,e])\le de\).

With \(V(w)=\prod_{5\le\ell\le w}(1-g(\ell))\), one has \(Z\gg V(z)^{-1}\). To see this, include each prime \(\ell\le z^c\) independently with probability \(g(\ell)\), for a sufficiently small absolute \(c>0\). The resulting product \(D\) has probability \(V(z^c)/H(D)\), and \(\mathbb E\log D\le3\sum_{\ell\le z^c}(\log\ell)/\ell\ll c\log z\). At least half the probability is on \(D\le z\) by Markov, giving \(Z\ge (2V(z^c))^{-1}\). By Mertens and \(g(\ell)\le3/\ell\), \(V(z^c)/V(z)\) is bounded. At \(\ell\nmid\Delta\) one has \(\rho(\ell)=s\). Thus \(V(z)\ll (\log z)^{-s}F(\Delta)\) by comparing with \((1-1/\ell)^s\): at nonexceptional primes the factors differ by \(1+O(\ell^{-2})\), and at exceptional primes the ratio is at most \((1-1/\ell)^{-s}\le 1+12/\ell\) for \(\ell\ge5\). This proves (3), including the harmless \(O(z^6)\) error.

For every fixed \(j>0\),
\[
 \sum_{n\le H} F(n)^j\ll_j H.
 \tag{4}
\]
In fact \(F(n)^j\le\prod_{\ell\mid n}(1+C_j/\ell)\). Expand in squarefree divisors and use \(\#\{n\le H:d\mid n\}\le H/d\), after which the sum is bounded by \(H\prod_\ell(1+C_j/\ell^2)\). In particular
\[
 \sum_{1\le a,b\le H}F(ab(a+b))^2\ll H^2.
 \tag{5}
\]
Indeed \(F(ab(a+b))\le F(a)F(b)F(a+b)\), and Hölder reduces the sum to the three sixth-moment bounds (4), each \(O(H^2)\) on the box because a fixed \(a+b\) occurs at most \(H\) times.

There are \(\sim U/\log U\) primes in \([U,2U]\). The sum of the left gaps over these primes is \(O(U)\) by telescoping, and so is the sum of the right gaps by Bertrand's postulate at the boundary. A large fixed \(C\) therefore makes the number with at least one gap \(>C\log U\) at most a quarter of the primes. Equations (3)–(4) for pairs show that those with at least one gap \(<\epsilon\log U\) number \(O(\epsilon U/\log U)\) for any fixed \(\epsilon>0\). Finally the shift box \(1\le a,b\le H=\lfloor C\log U\rfloor\) has \(O(H(\delta\log U+1))\) pairs with \(|a-b|\le\delta\log U\). Apply (3) to the three primes \(q-a,q,q+b\), then Cauchy–Schwarz using (5). The number of central primes with both gaps in the box and this close is
\[
 O_C\!\left((\sqrt\delta+(\log U)^{-1/2})\, U/\log U\right).
\]
First fix \(C\) large, then \(\epsilon,\delta>0\) small. For all sufficiently large \(U\) a positive fraction of the central primes therefore satisfy
\[
 \epsilon\log U\le L,R\le C\log U,\qquad |L-R|\ge\delta\log U.
 \tag{6}
\]

## 3. The unconditional lower bound

Take \(U=c\sqrt{X\log X}\) with \(c>0\) a sufficiently small fixed constant depending on \(\epsilon\) from (6). For each prime \(q\in[U,2U]\) satisfying (6), both cut-offs in (2) equal \(q/L+O(1)\) and \(q/R+O(1)\); their difference is at least \(\delta q/(C^2\log U)-O(1)\). Both exceed \(2\) and are less than \(q-3\) for large \(U\). Moreover \(kq\le X\) for the intervening \(k\): their upper endpoint is at most \(q/(\epsilon\log U)+O(1)\), and \(q\le2c\sqrt{X\log X}\). By (2) each such \(k\) gives a nonzero step. Different \(q\)'s cannot count the same \(m\), since each \(q>\sqrt m\) is that \(m\)'s unique large prime. Hence
\[
 T(X)\gg (U/\log U)^2\asymp X/\log X.
\]
For all \(x\) trivially \(h(x)\le2\sqrt{x}\): the primes at most \(\sqrt x\) contribute at most \(\sqrt x\) values, and primes larger than \(\sqrt x\) have exponents at most \(\sqrt x\). Telescoping the signed steps gives net \(O(\sqrt X)\). Together with the established upper bound (also recovered below), the lower bound therefore holds for each sign.

## 4. Uniform prime-scale tails

These estimates both recover the known upper bound and justify extending the conditional calculation to all prime scales. Write \(Y=\sqrt{X\log X}\) and keep only the terms of (2), changing \(T(X)\) by \(O(\sqrt X)\).

For \(q\ge BY\), \(B\ge2\) fixed, a nonzero step with \(kq\le X\) forces at least one true predicate in (2), hence at least one of \(L,R\) is \(\gg q^2/X\) (use \(k\ge2\)). On a dyadic band \(U\le q<2U\), the total of the two gaps is \(O(U)\), so only \(O(X/U)\) primes qualify. Each has at most \(X/U\) candidate \(k\)'s. Sum geometrically starting at \(U=BY\) to bound this tail by \(O(B^{-2}X/\log X)\).

For \(q\le\eta Y\), \(0<\eta<1/4\) fixed, first discard \(q\le X^{0.49}\) at total cost \(O(X^{0.98})\) by the bound \(k<q\). In each remaining dyadic band \(U\le q<2U\), for \(k\le U/\log U\) simply count primes by \(O(U/\log U)\) for each \(k\). For larger \(k\le\min(2U,X/U)\), a nonzero step implies one false predicate in (2), so \(L\) or \(R\) is at most \(4U/k=O(\log U)\). Equations (3)–(4) count at most \(O(U^2/(k\log^2 U))\) primes for this \(k\). The sum for the band is
\[
 \ll \frac{U^2}{\log^2 U}
       \left(1+\log^+\!\frac{X\log U}{U^2}\right).
\]
Use \(U\asymp\eta Y\,2^{-j}\) for the successive bands and \(\log U\asymp\log X\) for those retained. The resulting total is
\[
 O\!\left(\eta^2(1+|\log\eta|)\frac X{\log X}\right)+o(X/\log X).
 \tag{7}
\]
All constants in these two tail estimates can be chosen absolute. In the middle band for fixed \(\eta,B\), there are \(O(Y/\log Y)\) primes and each gives at most \(X/(\eta Y)\) values, giving \(O(X/\log X)\). This completes (1).

## 5. Separate conditional limit theorem

Suppose that the empirical law over primes \(q\le Q\), \(q\ge3\), of \((L/\log q,R/\log q)\) tends weakly to a probability measure \(\mu\) as \(Q\to\infty\). It suffices to consider weak convergence on \([0,\infty)^2\). Equations (3)–(4) for pairs rule out mass at zero in either coordinate: on a dyadic band, the fraction with gap at most \(\epsilon\log q\) is \(O(\epsilon)\) for fixed \(\epsilon\), and summing bands gives the same bound in the limit for arbitrarily small open neighbourhoods of zero. No condition on the speed of convergence is assumed.

Fix \(\eta,B\) as in §4. For \(\eta Y\le q\le BY\), the upper bound \(k\le X/q\) automatically lies below \(q-3\) for large \(X\). The number of \(k\ge2\) with a nonzero step is
\[
 \left|\min(X/q,q/L)-\min(X/q,q/R)\right|+O(1)
\]
by (2). Let \(u=q/Y\), \(a=L/\log q\), \(b=R/\log q\), and \(K=\sqrt{X/\log X}\). After division by \(K\) the main term is uniformly \(o(1)\) away from the bounded continuous function
\[
 f(u,a,b)=|\min(1/u,2u/a)-\min(1/u,2u/b)|,
\]
where \(\min(1/u,2u/0)\) means \(1/u\). This uniform approximation uses \(\log X/\log q\to2\) uniformly on the band and the clipping at \(1/u\). The function is uniformly Lipschitz in \(u\) on \([\eta,B]\), independently of \(a,b\), since on the linear piece \(\min(1/u,2u/a)=2u/a\) its slope is at most \(u^{-2}\).

Global empirical convergence and the prime number theorem, by taking differences of the prime sums at fixed multiples of \(Y\), imply convergence to the same gap law in every fixed interval in \(u\), with limiting prime weight \((Y/\log Y)\,du\). A Riemann partition in \(u\), using the uniform Lipschitz bound, therefore shows that the contribution on this band divided by \(X/\log X\) tends to \(2\int_\eta^B \mathbb E_\mu f(u,a,b)\,du\), since \(KY/\log Y\sim2X/\log X\). The rounding \(O(1)\) per prime is negligible. The unconditional tail bounds of §4 now justify \(\eta\downarrow0\), \(B\uparrow\infty\). Tonelli then gives
\[
 \lim_{X\to\infty} T(X)\frac{\log X}{X}
 =2\int_0^\infty\mathbb E_\mu f(u,a,b)\,du
 =\mathbb E_\mu |\log(b/a)|.
\]
For the last identity, if \(a\le b\), split the integral at \(\sqrt{a/2}\) and \(\sqrt{b/2}\). The first part equals \((1-a/b)/2\), the second \(\frac12\log(b/a)-(1-a/b)/2\), and the rest vanishes. The expectation is finite by the upper bound and positive by the unconditional lower bound. Each sign has half the limit because the net change is \(O(\sqrt X)\). For independent mean-one exponentials, \(\mathbb P(|\log(b/a)|>t)=2/(1+e^t)\) for \(t\ge0\), yielding the previously predicted \(2\log2\). This example is conditional only; no Poisson assertion for actual primes is used.

## Finite check (not used by the proof)

An independent incremental prime-valuation counter for \(m!\) up to \(m=250000\) was compared with (2) on all 161042 eligible \(m\) in that range. It found 15191 nonzero steps there, of which 7784 were positive and 7407 negative, all matching the formula. Grouping these by \(q\) gave the same count as exact clipping of the two integer thresholds for each such prime.
