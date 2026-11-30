# Exact bounded independence on opposite sides of semiprime recognition

For \(m\ge 3\), let \(C_m\) be the cube of \(m\)-bit integers with the leading and trailing bits fixed to \(1\). The \(h=m-2\) remaining bits are free. Write \(U_m\) for the uniform probability measure on \(C_m\), and set
\[
A_m=\{x\in C_m:x\text{ is prime}\},\qquad
B_m=\{x\in C_m:3\mid x\}.
\]
The two sets are disjoint for all sufficiently large \(m\).

**Theorem.** There is an absolute \(c>0\) such that, for all sufficiently large \(m\), both \(A_m\) and \(B_m\) support probability measures with precisely the same marginal distributions as \(U_m\) on every subset of at most \(d=\lfloor c\sqrt m\rfloor\) free bits. Each measure can assign strictly positive mass to every point of the corresponding set. Thus each measure is exactly \(d\)-wise independent and unbiased on the free bits, not just approximately unbiased.

Under \(x\mapsto 2x\), the first support consists of semiprimes and the second of non-semiprimes: \(x\in B_m\) is an odd composite, so \(\Omega(2x)\ge3\). Consequently the real polynomial threshold degree of ordinary binary semiprime recognition on \((m+1)\)-bit integers is \(\Omega(\sqrt m)\). The same lower bound holds on the promise consisting only of the two image sets, with the leading bit and the last two bits fixed; no bound on the coefficients or magnitude of the sign-representing polynomial is assumed. These are existence and recognition statements. They do not concern the balanced or odd-semiprime problem.

## 1. A low-degree moment-to-support lemma

Let \(U\) be the uniform measure on a Boolean cube, with Walsh characters \(w_S\). For a probability measure \(\mu\) with density \(g=d\mu/dU\), put
\[
\Delta_J(\mu)=\left(\sum_{1\le |S|\le J}|\widehat g(S)|^2\right)^{1/2},
\]
where the Fourier coefficients and norms below use normalized uniform measure. By Parseval and Cauchy–Schwarz, for every real polynomial \(P\) of degree at most \(J\) on the cube,
\[
|\mathbb E_\mu P-\mathbb E_U P|\le \Delta_J(\mu)\|P\|_{2,U}.
\tag{1}
\]
We always multilinearize on the cube, which does not increase degree.

Suppose \(\Delta=\Delta_{4d}(\mu)\le 10^{-2}7^{-2d}\) for an integer \(d\ge1\). Then no nonzero real polynomial \(P\) of mean zero and degree at most \(d\) is nonnegative throughout \({\rm supp}(\mu)\) or nonpositive throughout that support. To see this, suppose after changing sign if needed that \(P\ge0\) there, and normalize \(\|P\|_{2,U}=1\). The standard Bonami–Beckner inequality [2] gives \(\|P\|_{q,U}\le(q-1)^{d/2}\) for \(q\ge2\). Applying (1) to \(P\), \(P^2\), and \(P^4\), respectively, yields
\[
\begin{split}
0\le\mathbb E_\mu P &\le\Delta,\\
\mathbb E_\mu P^2 &\ge 1-\Delta\,3^d\ge \tfrac12,\\
\mathbb E_\mu P^4 &\le 3^{2d}+\Delta\,7^{2d}\le 2\cdot 3^{2d}.
\end{split}
\tag{2}
\]
On the other hand, Hölder interpolation between the first and fourth absolute moments gives
\[
\mathbb E_\mu P=\mathbb E_\mu |P|
\ge\frac{(\mathbb E_\mu P^2)^{3/2}}{(\mathbb E_\mu P^4)^{1/2}}
\ge \tfrac14\,3^{-d}>\Delta,
\]
a contradiction.

Let \(v(x)=(w_S(x))_{1\le |S|\le d}\). The usual convex-hull characterization of supports of bounded-wise independent laws is in Austrin–Håstad [3, Theorem 3.2]; we use the strict interior form to obtain weights positive on the full support. If \(0\) were not in the interior of the convex hull of the \(v(x)\) for \(x\in{\rm supp}(\mu)\), a separating or supporting hyperplane (also covering the case of a lower-dimensional hull) would give a nonzero zero-mean polynomial \(\sum_{1\le |S|\le d} a_S w_S(x)\) of one sign on the support. Hence \(0\) is in the interior. It is therefore a convex combination with positive weight on every support point: if \(\bar v\) is the barycenter under the uniform distribution on the support, take \(\varepsilon>0\) small enough that \(-\varepsilon\bar v/(1-\varepsilon)\) lies in the hull, and add weight \(\varepsilon\) on that uniform distribution to a representation of the latter point with weight \(1-\varepsilon\). The resulting probability measure \(\nu\) on the same support has \(\mathbb E_\nu w_S=0\) for all nonempty \(S\) of size at most \(d\). Walsh expansion of the indicator of any fixed pattern on at most \(d\) coordinates shows that these conditions are equivalent to the stated uniform marginals. In particular, the support-restricted conclusion is not obtained by adding mass at points outside the support.

## 2. A low-degree estimate on the prime support

First use the full \(m\)-bit cube, indexed by the bits \(0,\ldots,m-1\), with normalized coefficients. We use Jean Bourgain's low-level von Mangoldt estimate, specifically the estimates in the proof of Proposition 2 of [1], rather than only the exponent given in the proposition's displayed statement. In the notation of [1], choose \(n=m\) and \(n_0=\lfloor\sqrt m\rfloor\). Then for some absolute \(c_0>0\),
\[
\sum_{\substack{|S|\le n_0\\ S\notin\{\varnothing,\{0\}\}}}
 |\widehat\Lambda(S)|^2 \ll e^{-c_0\sqrt m}.
\tag{3}
\]
Here are the parameter details. One may use an \(n_0+O(1)\) cutoff to absorb endpoints in (2.23) of [1]. It meets \(n_0<m^{4/7}(\log m)^{-2}\) for all sufficiently large \(m\). From (2.16), (2.30), and (2.31), take \(\log T\asymp m^{4/7}(\log m)^{-3/7}\) and \(\log B\) a sufficiently small constant multiple of that scale, so \(B<\sqrt T\); the first alternative \(m/\sqrt{n_0}\) in (2.31) is larger. The first term of (2.29), divided by \(2^m\), is at most
\[
\exp\big(O(\sqrt m\log m)-\tfrac12\log B\big).
\]
For its second term, the number of bad characters is at most \(\exp(O((\log T)^2/m))\) by (2.30), so the term is at most
\[
\exp\big(-c_1 m/n_0+O((\log T)^2/m+\log m)\big),\qquad (\log T)^2/m=o(\sqrt m).
\]
Both terms are \(O(e^{-c_2\sqrt m})\). Inequality (2.23) relates this normalized correlation for the truncation chosen in [1] to the sum of squares in (3), as in the proof of that proposition; (2.32) is the resulting exponential saving. This explains why the choice of a lower cutoff than the maximum permitted one yields the exponent in (3). If only the stated Proposition 2 exponent is used, all conclusions of this note instead follow with \(d\ge c' m^{3/7}\).

Now restrict to \(C_m\). For a nonempty \(S\) of free bits, put \(D=\{0,m-1\}\). The normalized coefficient on \(C_m\) is
\[
\mathbb E_{U_m}[\Lambda(x)w_S(x)]
 =\sum_{D'\subseteq D}(-1)^{|D'|}\widehat\Lambda(S\cup D').
\tag{4}
\]
This is because the density of \(U_m\) relative to the full cube is \((1-w_{\{0\}})(1-w_{\{m-1\}})\). None of the full-cube indices on the right is empty or \(\{0\}\). The sets \(S\cup D'\) are distinct as \((S,D')\) varies. Thus the sum of squares from (4) for \(1\le|S|\le n_0-2\) is bounded by four times (3).

Let \(\Lambda_{\rm p}(x)={\bf1}_{x\ {\rm prime}}\log x\). The discrepancy from \(\Lambda\) on \(C_m\) is supported on prime powers of exponent at least two. Even counting all perfect powers below \(2^m\) gives \(O(m2^{m/2})\) such values; their weights are \(O(m)\). The \(L^2(U_m)\) norm of the discrepancy is \(O(m^{3/2}2^{-m/4})\). Also \(\mathbb E_{U_m}\Lambda_{\rm p}\sim2\), by the prime number theorem in the dyadic interval, because every prime therein is odd. Therefore the log-prime-weighted measure \(\mu_A\) of density \(\Lambda_{\rm p}/\mathbb E_{U_m}\Lambda_{\rm p}\), with support exactly \(A_m\), satisfies
\[
\Delta_{n_0-2}(\mu_A) \ll e^{-c_3\sqrt m}
\tag{5}
\]
for an absolute \(c_3>0\).

## 3. A low-degree estimate on the divisible support

Take \(\mu_B\) uniform on \(B_m\), and \(\zeta=\exp(2\pi i/3)\). For \(r=1,2\) and a subset \(S\) of the free bit positions, averaging the additive phase \(\zeta^{rx}\) against \(w_S\) factors over the free bits. Apart from a unit factor from the two fixed bits, the \(j\)-th term is
\[
\frac{1+(-1)^{{\bf1}_{j\in S}}\zeta^{r2^j}}2.
\]
Since \(r2^j\not\equiv0\bmod 3\), this factor has magnitude \(1/2\) when \(j\notin S\), and \(\sqrt3/2\) otherwise. Together with \(1_{3\mid x}=(1+\zeta^x+\zeta^{2x})/3\), this gives \(\mathbb E_{U_m}1_{3\mid x}=1/3+O(2^{-h})\) and, for nonempty \(S\), absolute coefficient \(O(2^{-h}3^{|S|/2})\) for the normalized density of \(\mu_B\). In particular
\[
\Delta_{n_0-2}(\mu_B)^2\ll 4^{-h}\sum_{j\le n_0-2}\binom hj 3^j
 \le \exp(-c_4 m)
\tag{6}
\]
for all sufficiently large \(m\), because \(n_0=O(\sqrt m)\).

Choose \(c\) small enough that \(4d\le n_0-2\) and \(10^{-2}7^{-2d}\) exceeds both bounds for \(\Delta_{4d}\) in (5) and (6). The lemma gives the two claimed measures. Any degree-\(\le d\) sign polynomial for the promise \(2A_m\cup2B_m\) would have equal expected value under the two measures after the bit shift, since their degree-\(\le d\) moments are equal. A strict sign polynomial would give strictly opposite expected signs, a contradiction. A fixed tie convention for exact classification on the finite promise can be converted to a strict sign polynomial by adding an appropriately signed sufficiently small constant. This proves the threshold-degree lower bound.

## Sources and scope

1. Jean Bourgain, [Monotone Boolean functions capture their primes](https://arxiv.org/html/1211.6760), *J. Anal. Math.* 124 (2014), 297–306, Proposition 2 and (2.16), (2.23), (2.29)–(2.32). Its spectrum estimate is used here for exact support-restricted marginals rather than correlation with monotone events. Bourgain's [Prescribing the binary digits of primes](https://arxiv.org/abs/1105.3895) counts primes for each given digit pattern, which does not by itself give a single measure on primes satisfying all the pattern probabilities simultaneously.
2. Aline Bonami, [Étude des coefficients de Fourier des fonctions de \(L^p(G)\)](https://aif.centre-mersenne.org/articles/10.5802/aif.357/), *Ann. Inst. Fourier* 20 (1970), no. 2, 335–402; William Beckner, [Inequalities in Fourier analysis](https://annals.math.princeton.edu/1975/102-1/p11), *Ann. Math.* 102 (1975), 159–182.
3. Per Austrin and Johan Håstad, [Randomly supported independence and resistance](https://per.austrin.se/papers/indep_full.pdf), *SIAM J. Comput.* 40 (2011), 1–27, Theorem 3.2 and Section 4. They give the convex-hull characterization and apply it to random supports; here the supports are deterministic arithmetic sets and the small spectral error comes from a separate number-theoretic estimate.
4. Eric Allender, Michael Saks, and Igor Shparlinski, [A lower bound for primality](https://doi.org/10.1006/jcss.2000.1725), *J. Comput. Syst. Sci.* 62 (2001), 356–366, gives a circuit lower bound in \({\rm AC}^0[p]\), a different representation model. Erion Plaku and Igor Shparlinski, [On polynomial representations of Boolean functions related to some number theoretic problems](https://doi.org/10.1007/3-540-45294-X_26), FSTTCS 2001, gives threshold representation bounds for squarefreeness, a different predicate.

The focused literature check did not locate the exact full-support bounded-independence conclusion for the prime support or the stated promise threshold bound. No claim of novelty is made for the hypercontractive/convexity ingredients individually. The conclusion concerns unrestricted real sign degree, not ordinary exact or bounded-error approximation degree, and the measures are an existence result with no efficient sampling guarantee.
