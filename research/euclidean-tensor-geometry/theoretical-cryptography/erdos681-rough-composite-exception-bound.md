# Rough composite witnesses in short windows: a quantitative almost-all result for Erdős #681

1 December 2026. This is an upper bound on the number of exceptions, not a proof that the exceptions are finite. Natural logarithms throughout.

See also the [larger polylogarithmic windows and stronger exceptional-set bounds](erdos681-polylogarithmic-window-exception-bound.md). The present note retains the shorter witness window.

## 1. Statement and direct references

For integers \(m\ge2\), write \(P^-(m)\) for the least prime factor. Put
\[
E(X)=\#\{1\le n\le X:\text{ no integer }k\ge1\text{ has } n+k\text{ composite and }P^-(n+k)>k^2\}.
\]
There is an absolute \(c>0\) such that, for all sufficiently large \(X\),
\[
 E(X)\ll X\exp\!\left[-\,c\frac{(\log X)^{1/4}}{(\log\log X)^2}\right]. \tag{1}
\]
In particular this implies \(E(X)\ll_\epsilon X\exp[-c_\epsilon(\log X)^{1/4-\epsilon}]\) for every fixed \(0<\epsilon<1/4\). More locally, take \(H=\lfloor\sqrt{(\log X)/16}\rfloor\). Apart from
\[
 \ll X\exp\!\left[-\,c\frac{\sqrt H}{(\log H)^2}\right] \tag{2}
\]
integers \(X\le n<2X\), at least \(c_1H/(\log H)^2\) offsets \(1\le k\le H\) give a composite with \(P^-(n+k)>H^2\), for another absolute \(c_1>0\). For any fixed \(0<\delta<1/2\), the corresponding witness count strengthens to \(\gg_\delta H/\log H\) with exception bound \(O_\delta(X\exp[-c_\delta H^\delta/\log H])\).

P. Erdős asks the all-sufficiently-large-\(n\) question in §2, printed p. 74 of [Some unconventional problems in number theory](https://www.renyi.hu/~p_erdos/1979-23.pdf#page=4), Acta Math. Acad. Sci. Hungar. 33 (1979), 71–80, with the composite restriction and the strict square threshold. He also asks there about every fixed power. The problem is [#681 in Bloom's list](https://www.erdosproblems.com/681). Do not confuse it with #680 (no compositeness requirement but threshold \(k^2+1\)) or with the \(k>1\) convention in some computed sequences. The [0kwas and janjarosz05 preprint, iis:2611.00180v2](https://isitsolved.com/journal/b225edb7a7f1) has rigorous power-saving bounds for #680 only; its §1a states the elementary \(O(X/\log X)\) bound for #681, from \(n+1\) being prime at any positive exception. Its clock estimates for #681 are heuristic. [Version 3](https://isitsolved.com/journal/2611.00180/erdos-680-and-681-exceptions-to-680-up-to-x-number) is advertised on v2; its directly linked page returned a cache miss in this check. The visible review associated with v3 explicitly says it reviewed v2 and discusses the #680 power saving. No broad priority claim is made on that basis.

In the [Erdős #681 discussion, 3 March 2026](https://www.erdosproblems.com/forum/thread/681?embed=1), Przemek Chojecki had already discussed the route of finding rough integers in a short window and subtracting the primes, including an almost-all assertion for starts one less than a prime. The contribution here is the explicit exceptional-set bound and its proof, not priority for the almost-all observation or for the rough-minus-prime idea.

The random-thinning martingale has a close antecedent in [Banks, Ford and Tao, Large prime gaps and probabilistic models](https://arxiv.org/abs/1908.08613), equations (1.11)–(1.12) for the deterministic interval-sieve minimum and Lemma 5.3 for their normalized, Azuma-controlled exposure martingale. The use here is a finite exact CRT transfer at cutoff \(H^2\), with a conditional variance bound for Freedman and an auxiliary large-tuple upper sieve to remove all primes from the witness guarantee. It does not draw conclusions about actual prime gaps from a probabilistic model.

The two external inequality inputs are [Iwaniec, On the error term in the linear sieve](https://matwbn.icm.edu.pl/ksiazki/aa/aa19/aa1911.pdf), Acta Arith. 19 (1971), 1–30, Corollary (1.4) and the proof of Theorem 2, and [Freedman, On tail probabilities for martingales](https://doi.org/10.1214/aop/1176996452), Ann. Probab. 3 (1975), 100–118, Theorem (1.6); for the exact scalar Bernstein form below see also [Tropp, Theorem 1.1](https://tropp.caltech.edu/papers/Tro11-Freedmans-Inequality.pdf). Prime number theorem and Mertens estimates are used in standard elementary consequences. The uniform upper bound in §4 is supplied in full, rather than invoking any fixed-dimension asymptotic when the dimension grows.

## 2. Every small-prime configuration has an initial reservoir

Let \(L>0\) be a sufficiently large fixed absolute constant and \(y=e^{-L}\sqrt H\). Specify the residue \(n\bmod p\) arbitrarily and separately for each \(p<y\). This gives the same condition on \(k\) as for an actual integer translate \(u+k\), \(1\le k\le H\), by CRT (take \(u\) nonnegative). For each \(d\ge1\) the count of these \(H\) consecutive integers divisible by \(d\) differs from \(H/d\) by at most one, independent of \(u\). In particular Iwaniec's Corollary (1.4) (with its variables length \(H\), sifting level \(y\), and excluded-prime index \(1\)) implies
\[
 R:=\#\{1\le k\le H:p\nmid u+k\text{ for every }p<y\}
 \ \ge\
 H \prod_{p<y}(1-1/p)
 \left(\frac{2e^\gamma\log(s-1)}{s}-\frac{C_0}{\log H}\right),\qquad
 s=\frac{\log H}{\log y},
 \tag{3}
\]
for \(2\le s\le4\), with absolute \(C_0\). The paper's \(f(s)\) is \(s-2e^\gamma\log(s-1)\) on this range, giving the displayed form; specifically, the proof of its Theorem 2 specializes (1.4) to consecutive integers. Here
\(s-2=4L/(\log H-2L)\). For large \(H\), we have \(\log(s-1)\ge(s-2)/2\) and \(s\le3\). Choose \(L\) to make the first term in parentheses at least \((C_0+1)/\log H\). The Mertens product is \(\asymp1/\log H\), and thus uniformly in every configuration \(R\gg H/(\log H)^2\).

Alternatively, for the fixed-\(\delta\) claim let \(\delta_1=\max(\delta,1/3)<1/2\) and apply (3) with \(H^{\delta_1}\), where \(s\in(2,3]\) is fixed. The surviving set for \(p<H^\delta\) is at least as large, so \(R\gg_\delta H/\log H\) for \(y=H^\delta\). This alternative is not needed for (1).

## 3. Exposing the remaining independent prime coordinates

Let \(P=\prod_{p\le H^2}p\). The prime number theorem in the form \(\vartheta(v)\le2v\) for sufficiently large \(v\) gives \(P\le X^{1/8}\) with the above choice of \(H\). If \(n\) is uniform modulo \(P\), the residues \(n\bmod p\) are independent and uniform. Condition on any configuration at \(p<y\); let \(J\) be the \(R\) surviving offsets. Let \(Z\) count the offsets left after exposing all \(y\le p\le H^2\). The conditional mean is
\[
 \mu=R\prod_{y\le p\le H^2}(1-1/p)\asymp R,
\]
where the product tends to \(1/4\) in the endpoint choice \(y=e^{-L}\sqrt H\) and to \(\delta/2\) for the fixed-\(\delta\) choice. Independence is by prime coordinate only; different offsets are typically dependent.

Let \(J'\subseteq J\) be the surviving set just before revealing the next prime \(p\). The common future survival factor \(w_p=\prod_{p<q\le H^2}(1-1/q)\) is deterministic. With \(B_p=w_p\sum_{k\in J'}\mathbf1_{n+k\equiv0\bmod p}\), the increment of the Doob martingale for \(Z\) is
\[
  \Delta_p=-B_p+\mathbb E(B_p\mid\text{previous coordinates}).
\]
Indeed the conditional expectation just after revealing \(p\) is \(w_p|J'|-B_p\), and the expectation of that expression with respect to the uniform coordinate \(n\bmod p\) gives its previous value. A residue class modulo \(p\) contains at most \(b_p=\lceil H/p\rceil\) of the offsets; thus \(0\le B_p\le b_p\) and \(|\Delta_p|\le b_p\). Also \(\mathbb E(B_p\mid\text{previous})=w_p|J'|/p\le R/p\). Its conditional variance is at most the conditional second moment of \(B_p\), at most \(b_pR/p\). Consequently, \(\max_p|\Delta_p|\le2H/y\) and, deterministically, the sum of conditional variances is
\[
 \le R\left(2H\sum_{p\ge y}\frac1{p^2}+\sum_{H<p\le H^2}\frac1p\right)\ll RH/y.
\]
Here comparison with the sum over all integers handles \(p^{-2}\), and the bounded reciprocal sum in the second term follows from Mertens. These bounds hold after each arbitrary small-prime condition, including the rarest configuration.

Apply the one-sided Freedman inequality to the negative martingale at \(t=\mu/2\), with conditional quadratic variation at most \(V\ll RH/y\) and differences bounded above by \(M\le2H/y\). The tail is bounded by
\[
 \exp\!\left[-\frac{t^2}{2(V+Mt/3)}\right]\le \exp(-c R y/H).
 \tag{4}
\]
For \(y=e^{-L}\sqrt H\), (3) gives \(\exp[-c\sqrt H/(\log H)^2]\), and the threshold \(Z\ge\mu/2\) implies \(Z\gg H/(\log H)^2\). For fixed \(\delta\) the corresponding exponents and thresholds are \(c_\delta H^\delta/\log H\) and \(\gg_\delta H/\log H\). Average over the small-prime configurations. Every class of \(n\bmod P\) has \(X/P+O(1)\) representatives in \([X,2X)\), so the count of deficient \(n\) in that interval is bounded by \(X\) times the deficient proportion plus \(O(P)\). The latter is negligible in (2) and in the fixed-\(\delta\) variant. This transfer does not condition on \(n+1\) being prime.

## 4. Few of these offsets can be prime outside an even smaller exceptional set

A growing-dimensional upper bound is needed to remove possible primes from the rough offsets. For the endpoint take \(r=\lfloor \sqrt H\rfloor\); for the fixed-\(\delta\) statement use \(r=\lfloor H^\delta\rfloor\). Fix any \(r\) distinct \(k\)'s in \(\{1,\ldots,H\}\), and put \(z=X^{1/(10^5r)}\). For sufficiently large \(X\), \(H<z<X\), all primes \(H<p\le z\) have \(p>2r\), and these primes have exactly \(r\) distinct forbidden residues \(-k\bmod p\). If all \(n+k\) are prime, then \(n\) avoids all the forbidden residues, since \(n+k\ge X>z\). In the independent residue model the survival proportion is
\[
 V_0=\prod_{H<p\le z}(1-r/p)\le
 \exp\left(-r\sum_{H<p\le z}\frac1p\right)
 \le \left(\frac{C r\log H}{\log X}\right)^r. \tag{5}
\]
The last step uses \(\sum_{p\le U}1/p=\log\log U+O(1)\); the constant \(10^5\) is incorporated in \(C\).

We now give the arithmetic transfer without the huge full period through \(z\). Partition these primes into disjoint blocks \((z^{2^{-b-1}},z^{2^{-b}}]\cap(H,z]\), \(b=0,1,\ldots\), ignoring empty blocks. Each local probability sum \(\sum_{p\text{ in block}}r/p\le2r\) for all sufficiently large \(H\). To check this also for the last clipped block, its top is at most \(H^2\); in every nonclipped block the upper endpoint is the square of the lower. The sharper Mertens form \(\sum_{p\le u}p^{-1}=\log\log u+B+o(1)\) gives \(\sum_{v<p\le v^2}p^{-1}\le2\) uniformly once \(v\ge H\); the comparison for the last block uses \(v=H\). As \(r/p<1/2\), each block survival probability \(V_b\) is at least \(e^{-4r}\).

In block \(b\) use inclusion–exclusion up to the even order \(\ell_b=100r+2b\) in the forbidden-prime indicators. Denote the resulting polynomial on the indicators by \(U_b\). The even Bonferroni inequality is pointwise: \(U_b\) is at least the survival indicator and, in particular, nonnegative. Its expected value in the independent residue model differs above \(V_b\) by at most the elementary symmetric sum of the probabilities \(r/p\) of order \(\ell_b+1\), by the adjacent odd Bonferroni truncation. Dividing by \(V_b\), that error is at most
\[
 \eta_b=e^{4r}\frac{(2r)^{\ell_b+1}}{(\ell_b+1)!}
   \ \le\ e^{4r}(2er/(\ell_b+1))^{\ell_b+1}.
\]
Since \(2e/100<1/16\), one has \(\sum_{b\ge0}\eta_b<\log 2\) for every \(r\ge1\) (bound each summand by \(e^{4r}16^{-100r-2b-1}\)). Hence the product \(\prod_bU_b\) pointwise upper bounds the desired simultaneous indicator and has model mean at most \(V_0\exp(\sum_b\eta_b)\le2V_0\).

In the product expansion a monomial is identified by a squarefree modulus \(d\), with signed coefficient of absolute value one: blocks are disjoint, so each subset contributing to that modulus is unique. Because at most \(\ell_b\) primes of size \(\le z^{2^{-b}}\) occur in any block,
\[
 \log d\le(\log z)\sum_{b\ge0}(100r+2b)2^{-b}
       =(200r+4)\log z<(\log X)/16.
\]
The monomial tests \(n\) against \(r^{\omega(d)}\) CRT classes, each of which contributes \(X/d+O(1)\) in \([X,2X)\), with absolute unit error. For every prime divisor \(p\mid d\), \(p>H\) and \(r\le\sqrt H<p^{1/2}\). Therefore \(r^{\omega(d)}\le\sqrt d\), including \(d=1\). Summing absolute rounding errors over all contributing moduli, bounded by all \(d\le X^{1/16}\), gives \(O(X^{3/32})\), in particular \(O(X^{1/8})\) uniformly as \(r\) grows. In the main term, \(r^{\omega(d)}/d\) is precisely the independent model expectation of the monomial. This proves
\[
 \#\{X\le n<2X:\text{ all of the specified }n+k\text{ are prime}\}
 \ll X(C r\log H/\log X)^r+X^{1/8}. \tag{6}
\]
No assumption about distribution of primes in a growing set of progressions is used.

There are at most \(H^r\) choices of offsets. By (6), the number of \(n\) with at least \(r\) prime values in the whole window is at most
\[
 \ll X(CHr\log H/\log X)^r+X^{1/8}H^r.
\]
Now \(H\asymp\sqrt{\log X}\), \(r\le\sqrt H\), so the base \(CHr\log H/\log X\) is \(O(\log H/\sqrt H)\), eventually at most \(H^{-1/3}\). Also \(r\log H=o(\log X)\). This gives \(O(Xe^{-cr\log H}+X^{1/8+o(1)})\), smaller than the deficient-rough-window bound in either parameter choice.

## 5. Conclusion and audit boundary

Delete the two exceptional sets. Then \(Z\) is at least the asserted multiple of \(H/(\log H)^2\) (or \(H/\log H\) for fixed \(\delta\)), and fewer than \(r\) of the integers in the whole window are prime. Since \(r\le\sqrt H=o(H/(\log H)^2)\), a positive multiple of the asserted order remains composite. Each such \(n+k\) avoids every prime \(p\le H^2\) and has \(1\le k\le H\), hence \(P^-(n+k)>H^2\ge k^2\). The upper bound (2) follows. For cumulative (1), decompose \((\sqrt X,X]\) into dyadic ranges, possibly overcounting its last partial range by its containing dyadic range. Their left endpoints have \(\log\) comparable to \(\log X\), and their lengths sum to \(O(X)\). At most \(\sqrt X\) further exceptions lie below. Insert \(H\asymp\sqrt{\log X}\) into (2). Constants in (1) are absolute; there is no theorem here about finite exceptions or a universal guarantee for individual \(n\).

Audit boundaries: the small-prime lower count is uniform over all CRT configurations, not just typical ones; conditioning does not leave different offsets independent; the use of \(R\) rather than \(H\) in the Doob variance is essential for the endpoint logarithmic denominator shown here. The period \(P\) is only used through \(H^2\). The growing-dimension upper sieve in §4 is an explicit block inclusion–exclusion *upper sieve*, not a claim of a uniform fixed-dimension prime-tuple theorem. Its full residue period through \(z\) is never transferred; the rounding cost is carried only over the bounded monomial moduli. The result uses the exact original composite requirement and does not identify or enumerate exceptions.
