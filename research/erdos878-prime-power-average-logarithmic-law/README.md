# An absolutely continuous logarithmic law for Erdős's prime-power average

**Research note, 1 December 2026.** Analytic proof checked internally, not externally refereed.

For \(n\ge1\), let \(f(n)\) be the sum, over primes \(p\mid n\), of the largest power of \(p\) not exceeding \(n\). Put \(H(x)=\sum_{n\le x}f(n)/n\), and let \(\log_j\) denote the \(j\)-fold iterated natural logarithm.

**Main theorem.** Under the probability measure \(dx/(x\log X)\) on \([1,X]\), the variable \(H(x)/x\) converges weakly as \(X\to\infty\) to an **absolutely continuous** law \(\nu\). Every fixed positive moment also converges. The mean is
$$
\sum_p \frac{1-1/p}{p\log p},
$$
and the variance is the sum of the individual prime-coordinate variances specified below. Neither the limiting law nor its absolute continuity assumes any linear independence conjecture. In particular, for each fixed real \(u\), the logarithmic measure of \(H(x)/x>u\) converges to \(\nu((u,\infty))\).

The law has unbounded support. We give unconditional double-exponential upper and triple-exponential lower tail estimates (not a matching unconditional pair). Under rational independence of \(1/\log p\) the triple-exponential scale is exact, with an additive constant after three logarithms. Independently, pointwise on an unbounded sequence of integer \(x\), we obtain
$$
\frac{H(x)}x \ \ge\ \frac1e\,\log_4 x-O(1).
\tag{1}
$$

**Relation to known results.** [Erdős, *On two unconventional number theoretic functions and on some related problems*, pp. 117–120](https://www.renyi.hu/~p_erdos/1984-16.pdf) proves unbounded upper limit for \(H(x)/x\) and an \(O(\log_3 x)\) bound. His (19) records a lower bound of order \(\log_4 x\) infinitely often with an unspecified positive coefficient. His Theorem 9 concerns \(f(n)/n\), not \(H(x)/x\). The exact periodic kernel used here is already in [Lipkovitz's November 2026 Lean development for Erdős #878(v)](https://github.com/rivkalipko/erdos-878-asymptotics), which proves a pointwise asymptotic equivalent with primes \(p\le(\log x)^2\); see [its scoped Palomar record](https://palomar-registry.org/entry?id=PALOMAR-2026-11-19-000034&version=1). We rederive the elementary all-prime kernel expansion for use in the proof and do not count that kernel or the pointwise equivalent as new. The increment is the logarithmic law, especially unconditional absolute continuity via convex trajectories, and the estimates on its tail. [Akbary–Ng–Shahabi, Lemma 2.3](https://arxiv.org/abs/1306.1657) give the standard finite Kronecker–Weyl averaging tool in a general limiting-distribution setting. We did not find the same regularity or tail result in these sources or in [Kitamura's work on separate parts of #878](https://github.com/KitaKen1/erdos-878-lean). No bound \(H(x)\ll x\log_4 x\) for all \(x\) is claimed.

## 1. Arithmetic expansion

For each prime \(p\), set
$$
L_p=\log p,\quad a_p=\frac{L_p}{p-1},\quad
r_p(t)=t-L_p\lfloor t/L_p\rfloor,\qquad
K_p(r)=\frac{e^{-r}}p(r+a_p)\quad (0\le r<L_p).
$$
Make \(K_p\) periodic with period \(L_p\). It is continuous at the wrap because \(L_p+a_p=pa_p\). We have
$$
e^{-t}H(e^t)=\sum_{p\le e^t}K_p(r_p(t))+O(1/t)\qquad(t\to\infty).
\tag{2}
$$

Indeed, for fixed \(p\le x\), write \(J=\lfloor\log x/\log p\rfloor\). The contribution of \(p\) from \(p^k\le n<p^{k+1}\), \(p\mid n\), is
$$
\sum_{\substack{p^{k-1}\le m<p^k\\pm\le x}}\frac{p^{k-1}}m
=p^{k-1}\log\frac{\min(p^{k+1},x)}{p^k}+O(1),
\qquad 1\le k\le J.
$$
The error is absolute by comparing the discrete harmonic interval with its integral; it includes the possible contribution at \(x\) if \(x\) is an exact multiple. The sum of the full layers and the last layer is \(x K_p(r_p(\log x))-a_p\). In fact the full layers contribute \(a_p(p^{J-1}-1)\), and the last one contributes \(p^{J-1} r_p(\log x)\). The total number of layers is at most \(\pi(x)+\sqrt x\log x/\log 2=O(x/\log x)\); the sum of the omitted \(a_p\)'s is \(O(\log x)\) by the standard estimate \(\sum_{p\le x}(\log p)/p\ll\log x\). This proves (2). Using \(n<x\) instead changes the normalized sum by at most \(\omega(x)/x\) at integral \(x\) and has no effect on any conclusion.

## 2. Haar law and moments

Let \(G\) be the closure in \((\mathbb R/\mathbb Z)^{\mathcal P}\), with the product topology, of the one-parameter group
$$
\theta(t)=(t/L_p\bmod 1)_p,\qquad t\in\mathbb R,
$$
where \(\mathcal P\) is the set of all primes. Let \(m_G\) be normalized Haar probability. A coordinate \(g_p\in\mathbb R/\mathbb Z\) will be evaluated by \(K_p(L_pg_p)\) using any real representative. Each finite projection \(G_z\) to \(p\le z\) is itself the closed orbit subgroup in its finite torus, and the pushforward of \(m_G\) to it is Haar. Averages of continuous functions of those coordinates along \(\theta(t)\), \(0\le t\le T\), converge to their Haar integrals. For completeness, verify this on the integer-frequency characters: a frequency \(\sum_{p\le z}k_p/L_p\ne0\) has vanishing time average and zero Haar integral; a frequency equal to zero yields the identically-one character on the orbit and its closure. Trigonometric polynomial approximation then gives the averaging assertion.

Write \(S_z(g)=\sum_{p\le z}K_p(L_pg_p)\). The marginal coordinate \(L_pg_p\) is uniform on its period. For any fixed \(q\ge1\), the integral of \(K_p^q\) over one period is \(O_q(p^{-q})\): use \(a_p\le1\) and extend the integral of \(e^{-qr}(r+1)^q\) to infinity. Hence
$$
\big\|K_p(L_pg_p)\big\|_{L^q(m_G)}
\ll_q\frac1{p(\log p)^{1/q}}.
\tag{3}
$$
The right side is summable over primes by Chebyshev's prime counting upper bound and partial summation. Thus \(S=\sum_p K_p(L_pg_p)\) is finite almost everywhere and \(S_z\to S\) in every such \(L^q\). Denote the law of \(S\) by \(\nu\).

The same bound, enlarged by a factor at most \(2^{1/q}\), applies to the \(L^q(dt/T)\) norm on \([0,T]\) of \(\mathbf 1_{\{p\le e^t\}}K_p(r_p(t))\). For \(p\le e^T\), the interval meets at most \(T/L_p+1\le2T/L_p\) periods' worth of the nonnegative integrand, and for larger \(p\) there is no term. More precisely, the integral over \([0,T]\) is bounded by \((\lfloor T/L_p\rfloor+1)\) copies of the full-period integral. Minkowski therefore bounds the \(p>z\) tail uniformly in \(T\) by \(O_q(\sum_{p>z}1/[p(\log p)^{1/q}])\). For fixed \(z\) the cutoff \(p\le e^t\) can be dropped on \([0,T]\) at cost \(o(1)\) in this norm. The normalized error in (2) also tends to zero in each such norm, since it tends to zero pointwise at infinity and is bounded on compact intervals. Combining finite-coordinate averaging with these bounds proves weak convergence using bounded Lipschitz tests and convergence of every \(q\)-th moment for \(q\ge1\) by convergence of the \(L^q\) norms. For \(0<q<1\), use \(|a^q-b^q|\le |a-b|^q\) and the \(L^1\) estimate. The variable \(t=\log x\) converts this to the measure in the theorem.

The mean of a single term is
$$
\mu_p=\frac1{L_p}\int_0^{L_p}K_p(r)\,dr
=\frac{1-1/p}{p L_p}.
$$
For a distinct pair \(p,q\) the two coordinates are independent under \(m_G\): an integer relation between \(1/L_p,1/L_q\) would give a nontrivial equality of powers of distinct primes. Hence the projected group is the full two-dimensional torus. The variance of \(\nu\) is consequently
$$
\sum_p\left(\frac1{L_p}\int_0^{L_p}K_p(r)^2\,dr-\mu_p^2\right).
\tag{4}
$$
In particular the tail over \(p>z\) has mean \(O(1/\log z)\) and variance \(O(1/z)\), by (3), pairwise independence, and \(\sum_{n>z}n^{-2}\ll1/z\). Independence of all coordinates at once is not used here.

## 3. Unconditional absolute continuity

For \(m_G\)-almost every \(g\), \(S(g+\theta(j))\) is finite at every integer \(j\); translate a full-measure set and take a countable intersection. Fix such a \(g\). For each prime the function
$$
B_p(t)=e^t K_p\big(L_p(g_p+t/L_p\bmod 1)\big)
$$
is nonnegative, continuous, and piecewise affine. Between wraps of the representative \(r=L_p(g_p+t/L_p\bmod 1)\) its slope is \(e^{t-r}/p\), constant there. At a wrap the slope jumps up from \(e^{t-L_p}/p\) to \(e^t/p\). In particular \(B_p\) is convex and its distributional second derivative is a positive discrete measure supported on the wraps.

The sum \(B(t)=\sum_p B_p(t)\) is finite on all of \(\mathbb R\), since a convex partial sum between consecutive integer times is bounded by interpolation between the two finite full-sum values there. Thus \(B\) is a finite convex function, and convergence of the partial sums is locally uniform by monotonicity and continuity of \(B\). Taking distributional second derivatives shows that \(B''\) is the sum of the positive discrete measures from the individual primes: for each nonnegative smooth compactly supported test function, the sum of these integrals converges to \(\langle B'',\varphi\rangle\). This also bounds the sum of masses locally by choosing a test function at least one on a given compact interval. Therefore \(B''\) is a locally finite purely atomic measure, even if the union of its sets of atoms is dense. Its right derivative \(b=B'_+\) is monotone and has ordinary derivative zero almost everywhere, since the absolutely continuous part of \(B''\) is zero.

The locally Lipschitz function \(F(t)=e^{-t}B(t)\) has \(F'(t)=e^{-t}(b(t)-B(t))\) at almost every \(t\). Its derivative is nonzero almost everywhere. In fact, if the set on which \(b(t)=B(t)\) and both functions are differentiable with \(b'(t)=0\) had positive measure, choose a non-isolated point \(t\) in that set. The derivative of \(b-B\) at \(t\) must be zero by approaching along other points of the set. But \(B'(t)=b(t)=B(t)>0\) (even a single prime term is everywhere positive), so that derivative is \(-B(t)<0\), a contradiction.

A locally Lipschitz real function with nonzero derivative almost everywhere pulls back Lebesgue null sets to null sets. Here this also follows without the area formula: cover its differentiability points with nonzero derivative by the countable classes where \(|F(s)-F(t)|\ge k^{-1}|s-t|\) whenever \(|s-t|<1/m\), for positive integers \(k,m\). Split each class into intervals of length \(<1/m\). On each part the inverse on the image is \(k\)-Lipschitz, hence sends null sets to null sets; the omitted points already are a null set. Applying this to \(F(t)=S(g+\theta(t))\) for \(0\le t\le1\), then averaging over \(g\) and using translation invariance of Haar, shows \(\nu(A)=0\) for every Lebesgue null Borel set \(A\). This proves the claimed absolute continuity.

## 4. How rare the large values are

The maximum of \(K_p\) is
$$
M_p=\frac1p e^{a_p-1},
$$
attained at \(r=1-a_p\in(0,L_p)\). The upper endpoint inequality follows from \(L_p>(p-1)/p\). The limit
$$
C_G=\lim_{z\to\infty}\left(\max_{g\in G}S_z(g)-\frac1e\log\log z\right)
\tag{5}
$$
exists and is finite. To see this, use the prime Mertens constant \(B_1=\lim_{z\to\infty}(\sum_{p\le z}1/p-\log\log z)\). Then
$$
\sum_{p\le z}M_p-\frac1e\log\log z
\ \longrightarrow\
C_*=\frac{B_1}{e}+\sum_p\frac{e^{a_p-1}-e^{-1}}p ,
$$
where the series converges absolutely. On the other hand, \(D_z=\min_{g\in G}\sum_{p\le z}(M_p-K_p(L_pg_p))\) is nondecreasing, with an upper bound by testing \(g=\theta(1)\). For \(p\ge3\) this realizes \(r=1\), and the resulting defect is \((e^{a_p}-1-a_p)/(ep)\), summable. The prime 2 has a finite defect. This proves (5), with \(C_G=C_*-\lim_z D_z\). Under full rational independence of the reciprocal logarithms, \(G\) is the full product and \(D_z=0\).

Put \(P(u)=\nu((u,\infty))\). The following bounds use **different** numbers of logarithms:
$$
\liminf_{u\to\infty}\big[\log_2(1/P(u))-eu\big]\ge-eC_G,\qquad
\limsup_{u\to\infty}\big[\log_3(1/P(u))-eu\big]\le-eC_G.
\tag{6}
$$
Under rational independence of all \(1/\log p\), the second expression in (6) actually tends to \(-eC_*\).

For the unconditional upper bound on \(P(u)\), fix \(\epsilon>0\) and choose \(z\) by \(\log\log z=e(u-C_G-\epsilon)\). For large \(u\), \(\max_G S_z\le u-3\epsilon/4\) by (5), so \(S>u\) forces the tail over \(p>z\) to exceed its mean by at least \(\epsilon/2\). The variance bound following (4) and Chebyshev give \(P(u)\ll_\epsilon 1/z\), proving the first statement in (6) as \(\epsilon\downarrow0\). If all coordinates are independent, their centered tails instead give \(P(u)\le\exp(-c_\epsilon z)\). Indeed each centered summand has absolute value \(O(1/z)\), and the total variance is \(O(1/z)\). At \(\lambda=\alpha z\) with \(\alpha>0\) small, \(e^v\le1+v+O(v^2)\) for \(|v|\le1\) bounds the log moment generating function by \(O(\alpha^2 z)\); Markov gives the estimate on choosing \(\alpha\) sufficiently small depending on \(\epsilon\). Independence applies first to finite sums and the upper bound on the moment passes to the infinite sum by Fatou. This gives the sharp conditional lower bound on the three-log expression. The independence condition follows, for example, from Schanuel's conjecture: rational independence of the prime logarithms follows from unique factorization, and Schanuel then makes every finite such list algebraically independent, precluding a reciprocal linear relation.

For the unconditional lower bound on \(P(u)\), choose \(z\) by \(\log\log z=e(u-C_G+\epsilon)\); the maximum of \(S_z\) is then greater than \(u+\epsilon/2\) for large \(u\). The periodic kernel is \(O(1/p)\)-Lipschitz in physical phase \(r\). Hence \(S_z\) stays above \(u\) throughout the sup-norm ball of some radius \(\rho\gg_\epsilon[\,\log z(1+\log\log z)\,]^{-1}\) about a maximizer in \(G_z\), in normalized circle coordinates. Such a ball has Haar mass at least \(\lceil 2/\rho\rceil^{-\pi(z)}\): partition the ambient torus into cubes of side at most \(\rho/2\), choose a cube of at least the reciprocal of their number in measure, translate it by the negative of one member, then translate to the desired center. Nonnegativity of the remaining prime terms now gives
$$
P(u)\ge \exp\{-\pi(z)\log\lceil 2/\rho\rceil\}>0 .
$$
Since \(\pi(z)\le z\) and \(\log\lceil 2/\rho\rceil=O_\epsilon(\log\log z)\), this yields \(\log_3(1/P(u))\le\log\log z+o(1)\) and the second statement of (6), including the matching conditional bound. This is a statement about the limiting law, not uniform tail estimates at growing \(u\) before taking the logarithmic limit in \(X\).

## 5. Pointwise recurrence and the coefficient in (1)

For large \(z\), take \(v=(\log\log z)^{-1/2}\) and \(M=\lceil(\log z)/v\rceil\). Simultaneous Dirichlet approximation, obtained by pigeonholing the multiples from 0 to \(M^{\pi(z)}\) in the standard partition of the torus, gives \(1\le q\le M^{\pi(z)}\) with
$$
\left\|q\frac{\log z}{\log p}\right\|_{\mathbb R/\mathbb Z}\le1/M
\qquad(p\le z).
$$
Take \(t=1+q\log z\) and \(x=e^t\). For \(3\le p\le z\) the phases \(r_p(t)\) are in \([1-v,1+v]\) without wrap for large \(z\). Taylor's theorem at the maximum of \(r e^{-r}\) gives \(K_p(r_p(t))\ge (1/e-O(v^2))/p\). Since \(x>z\), the nonnegative terms in (2) for these primes yield
$$
H(x)/x \ge \frac1e\log\log z-O(1).
$$
Also \(t\ge\log z\to\infty\) and \(\log t\le\pi(z)\log M+\log\log z+O(1)\le z\log M+\log\log z+O(1)\), so \(\log_4 x=\log_3 t\le\log\log z+o(1)\). This proves (1) along unbounded real \(x\). Rounding down to integers changes the normalized value by \(o(1)\): \(H\) is unchanged, and \(H(x)/x\le\log x/\log 2\) follows from \(f(n)/n\le\omega(n)\). This also changes \(\log_4 x\) by \(o(1)\).

## Finite checks (not used in the proof)

The two exact constructions of \(H(x)\), direct summation by \(n\) and rearrangement by prime-power layers, agreed at all \(599\) integer cutoffs \(2\le x\le600\). At each of \(45{,}443\) layers the difference from the corresponding harmonic integral was also compared to the absolute bound \(2\) at 40-digit precision. These are endpoint and normalization checks only, not checks of the asymptotic claims.
