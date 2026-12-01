# Ordinary and logarithmic-time laws for the support-preserving successor of semiprimes

**Research note, internally checked.** This studies two distributions of the successor in [Erdős Problem 459](https://www.erdosproblems.com/459), restricted to the integers with two distinct prime factors. The successor is allowed to drop a prime from the support; requiring equality of prime supports gives a different function.

For \(n>1\) set
\[
 f(n)=\min\{m>n:\operatorname{rad}(m)\mid\operatorname{rad}(n)\}.
\]
All logs are natural. Below \(p<q\) denote primes and each \(pq\) is counted once.

**Theorem 1 (ordinary sampling).** Choose \(pq\le X\) uniformly among squarefree semiprimes. Then
\[
 \left(\frac{\log\log p}{\log\log X},\
       \frac{\log(f(pq)/(pq))}{\log p}\right)
 \ \Longrightarrow\ (U,V),
 \qquad U,V\text{ independent uniform on }[0,1].
\]
In particular \(f(pq)/(pq)\to\infty\) in probability under this sampling.

**Theorem 2 (fixed-ratio population in logarithmic time).** For any fixed \(\kappa>1\), put
\[
 W_\kappa(x)=\frac{\log x}{x}
        \#\{p<q,\ pq\le x,\ f(pq)\le\kappa pq\}.
\]
When \(t\) is uniform on \([0,T]\), \(W_\kappa(e^t)\) has a weak limit as \(T\to\infty\). Its distribution is given by the convergent Haar series in §3. Its mean, which is also the limit of the time-averaged first moment, equals
\[
 \sum_{p\le\kappa}\frac1p+
 \log\kappa\sum_{p>\kappa}\frac1{p\log p}.
 \tag{1}
\]
The law is nonconstant and has unbounded support, so \(\limsup_{x\to\infty}W_\kappa(x)=\infty\). No joint rational-independence conjecture about logarithms is needed. The ordinary relative density in Theorem 1 and the unbounded limsup of this more finely normalized count are compatible.

## 1. Exact reduction and adjacent work

Among integers supported on \(\{p,q\}\), the least larger mixed product is \(p^2q\), the least allowable pure \(q\)-power is \(q^2\), and the remaining candidate is the next pure \(p\)-power. Thus, with \(k=\lfloor\log q/\log p\rfloor+1\),
\[
 \frac{f(pq)}{pq}=\min\{p,\ q/p,\ p^k/q\}.
 \tag{2}
\]
The last term is strictly in \((1,p)\): a prime \(q\ne p\) cannot be a power of \(p\). In particular the last term wins if \(q>p^2\).

[Erdős and Graham, *Old and new problems and results in combinatorial number theory*, p. 91](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf) ask for bounds on \(f\). On the [problem discussion](https://www.erdosproblems.com/forum/thread/459), Cambie gives \(f(n)=(1+o(1))n\) for almost all **integers**, using the existence of two small prime divisors; that statement does not apply to almost all semiprimes. [De Vlieger, *The NextRegular(n) Function*, §2](https://vincico.com/seq/SA20230501.pdf#page=2) discusses this successor and pure powers in the semiprime case. We use the classical unmarked semiprime count from Landau; see (1.3) and the sharper results in [Crișan and Erban](https://people.maths.ox.ac.uk/~erban/papers/paperDCRE.pdf#page=2). The elementary identity (2) is not the distributional contribution.

## 2. Proof of the ordinary law

Write \(L=\log X\). Fix \(0<a<b<1\), and restrict first to \(e^{L^a}<p\le e^{L^b}\). With \(Y=X/p\), uniformly on this range
\[
 \pi(Y)-\pi(Y/L^2)=(1+o(1))\frac{X}{pL}.
 \tag{3}
\]
The number of omitted allowable \(q\le Y/L^2\) is \(O(X/(pL^3))\), by the prime number theorem upper bound, and every \(q>Y/L^2\) has \(q>p^2\) for large \(X\). For such \(q\),
\[
 \left|\frac{\log q}{\log p}-\left(\frac{L}{\log p}-1\right)\right|
       \le \frac{2\log L}{L^a}=o(1).
 \tag{4}
\]
Thus for a \(C^1\) periodic function \(g\) of period one, the scaled contribution of this strip to the mean of \(g(\log q/\log p)\) is
\[
 \frac1{\log L}\sum_{e^{L^a}<p\le e^{L^b}}\frac{g(L/\log p)}p+o(1).
 \tag{5}
\]
Here the scaling uses the total \((1+o(1))X\log L/L\) squarefree semiprimes; the at most \(\pi(\sqrt X)\) repeated-prime terms do not change Landau's formula.

By the classical prime number theorem with error \(O(z\exp(-c\sqrt{\log z}))\), the sum in (5) equals
\[
 \int_{L^a}^{L^b} g(L/y)\frac{dy}{y}+o(1).
 \tag{6}
\]
For the uniform error, use partial summation with \(h(z)=g(L/\log z)/z\), for which
\(\lvert h'(z)\rvert\ll_g z^{-2}(1+L/(\log z)^2)\). Both endpoint terms and the error integral are \(O_g(L^{O(1)}\exp(-c L^{a/2}))\). Substituting \(u=L/y\) in (6) gives the integral of \(g(u)/u\) from \(L^{1-b}\) to \(L^{1-a}\). The zero-mean part of \(g\) has a bounded periodic primitive, so contributes \(O_g(L^{b-1})\) by integration by parts. The constant part contributes
\[
 (b-a)\log L\int_0^1g(u)\,du .
\]
With \(g=1\) this also proves the marginal uniform mass on every interior strip, accounting in the limit for the whole population as \(a\downarrow0,b\uparrow1\). These strip tests, density of smooth periodic functions, and (4) prove that the first coordinate together with the phase \(\{\log q/\log p\}\) converge to the product of uniform laws (the phase initially lives on the circle). On the retained range (2) expresses the second coordinate as \(1-\{\log q/\log p\}\); its seam has measure zero in the limit. This proves Theorem 1.

For the final assertion of that theorem, for every fixed \(a>0\), outside the first-coordinate event \(\log\log p/\log L\le a\) one has \(\log p\ge L^a\). There \(\log(f(pq)/(pq))\le\log\kappa\) implies that the second coordinate is at most \(\log\kappa/L^a\). The limiting uniform law, followed by \(a\downarrow0\), gives probability zero for any fixed upper bound \(\kappa\).

## 3. Proof of the logarithmic-time law

For \(p\le\kappa\), all \(q>p\) qualify by (2), and their contribution to \(W_\kappa(x)\) tends to \(1/p\). For \(p>\kappa\), the pure \(q\)-power can qualify only if \(q\le\kappa p\). The aggregate count of these balanced pairs is at most
\[
 \pi(\sqrt x)\,\pi(\kappa\sqrt x)
     \ll_\kappa x/(\log x)^2.
 \tag{7}
\]
The normalized contribution is \(o(1)\). Thus we may omit the balanced-pair option wherever it adds a pair not already counted by the pure \(p\)-power condition. The mixed product does not qualify for \(p>\kappa\).

For \(p>\kappa\) the pure \(p\)-power condition in (2) is exactly
\[
 q\in [p^j/\kappa,p^j),\qquad j\ge2. \tag{8}
\]
The bands are disjoint and automatically above \(p\). Write \(Y=x/p\), \(k=\lfloor\log Y/\log p\rfloor\), and \(z=Y/p^k=p^{\{\log x/\log p\}}\), so \(1\le z<p\). The length below \(Y\) in (8) is, for each fixed \(p\) and large \(Y\),
\[
 (1-\kappa^{-1})\sum_{j=2}^{k}p^j+(Y-p^{k+1}/\kappa)_+ .
\]
It follows that the \(p\)-contribution to \(W_\kappa(e^t)\) is
\[
 \frac1p F_{\kappa,p}\big(p^{\{t/\log p\}}\big)+o_p(1),
 \qquad F_{\kappa,p}(z)=
   (1-\kappa^{-1})\frac{p}{(p-1)z}+
      \left(1-\frac p{\kappa z}\right)_+ .
 \tag{9}
\]
Indeed, cut away the region below \(Y/(\log Y)^2\), whose total number of integers is \(o(Y/\log Y)\). On the rest, the prime number theorem estimates the number in each band by length divided by \(\log Y\) with combined \(o(Y/\log Y)\) error, uniformly in the position of \(Y\) in its band. To see the combined error, truncate one extra interval at the lower cutoff if needed; the sum of all remaining endpoints is \(O_p(Y)\) by the geometric progression, their logs are uniformly \(\log Y+O(\log\log Y)\), and any endpoint discrepancy of one is summed over \(O_p(\log Y)\) bands. Finally \((\log x)/(\log Y)\to1\) for fixed \(p\). Both endpoint values of \(F_{\kappa,p}\) on \([1,p]\) agree, making (9) a continuous function of the circle phase. Also \(0<F_{\kappa,p}\le1\).

The crucial uniform tail is in time average, not at each \(x\). For \(P>\kappa\), extend the integrals for individual \(pq\le e^T\) up to infinity, using
\[
 \int_{\log(pq)}^\infty t e^{-t}\,dt=\frac{\log(pq)+1}{pq}.
\]
The contribution of \(p>P\) to the time-averaged normalized count from (8) is at most
\[
 \frac1T\sum_{p>P}\frac1p
  \sum_{\substack{j\ge2\\j\log p\le T+\log\kappa}}
  \ \sum_{\substack{q\ {\rm prime}\\p^j/\kappa\le q<p^j}}
        \frac{\log(pq)+1}{q}
 \ll_\kappa \sum_{p>P}\frac1{p\log p}
 \quad(T\ge1).
 \tag{10}
\]
In fact \(pq\le e^T\) and (8) imply the displayed restriction on \(j\), and the omitted restriction \(pq\le e^T\) only increases the sum. The inner prime sum is \(O_\kappa(1)\) by \(q\ge p^j/\kappa\), \(\log(pq)+1\ll j\log p\), and \(\pi(p^j)\ll p^j/(j\log p)\); the number of bands is at most \((T+\log\kappa)/\log p\). The series in (10) converges by partial summation of the prime number theorem upper bound. Equation (7) has vanishing time-averaged contribution, so (10) suffices for the population tail.

Define \(H\) to be the closure of \(t\mapsto(t/\log p\bmod1)_{p>\kappa}\), \(t\in\mathbb R\), in the product of circles. For \(U=(U_p)_{p>\kappa}\) Haar-uniform on \(H\), the limiting variable is
\[
 Z_\kappa=\sum_{p\le\kappa}\frac1p+
          \sum_{p>\kappa}\frac1p F_{\kappa,p}(p^{U_p}).
 \tag{11}
\]
Every finite set of coordinates of the time flow is equidistributed on its compact orbit closure, by the character criterion: the time average of \(\exp(2\pi i\beta t)\) is zero unless \(\beta=0\), where it is one. These are exactly the corresponding Haar averages. Each individual \(U_p\) is uniform. Evaluating its mean gives
\[
 \frac1{\log p}\int_1^p F_{\kappa,p}(z)\frac{dz}{z}
       = \frac{\log\kappa}{\log p}.
 \tag{12}
\]
Indeed, the first term integrates to \(1-1/\kappa\) before division by \(\log p\), and the second, supported on \([p/\kappa,p]\), integrates to \(\log\kappa-1+1/\kappa\). Hence (11) converges almost surely and in \(L^1\), by nonnegativity and the summable means. Equations (9)–(10) let us pass from finite-coordinate convergence to the full weak limit by bounded Lipschitz tests, and also to convergence of the time-averaged first moments. This gives (1).

For two different primes \(p,r\), no nonzero relation \(m/\log p+n/\log r=0\) holds for integers \(m,n\): clearing denominators would give \(r^m p^n=1\). Thus the coordinates are pairwise independent under Haar. In particular the variance of the limit law is
\[
 \operatorname{Var}(Z_\kappa)=
     \sum_{p>\kappa}\frac{\operatorname{Var}(F_{\kappa,p}(p^{U_p}))}{p^2}>0;
\]
the series is finite because \(F_{\kappa,p}\le1\), and each function with \(p>\kappa\) is nonconstant. The finite sums are Cauchy in \(L^2\) by this variance bound and the summable means. This is a statement about the law in (11), not a claim of time-averaged second moment convergence for \(W_\kappa\).

To see unbounded support, \(F_{\kappa,p}(1)=(1-1/\kappa)p/(p-1)\); the sum of these values weighted by \(1/p\) diverges. Any fixed target is exceeded by a finite prefix at the identity of \(H\). Continuity of that prefix gives an open neighbourhood in \(H\) of positive Haar measure where it still exceeds the target, and all omitted terms are nonnegative. Weak convergence even implies positive lower time density for exceeding each fixed target (with the density allowed to depend on that target). No pointwise asymptotic of the form \(W_\kappa(x)\sim\) constant follows; the unbounded limsup precludes it.

**Separate finite check.** Enumeration of support-preserving products verified (2) for all 4,465 distinct prime pairs below 500, and verified the ratio test at four sample thresholds (17,860 tests). These checks concern the exact reduction only; the limiting assertions are proved above.
