# Divisor capacity and a variable-index sparsity bound for Erdős #386

This author-checked companion to the [fixed-index theorem](https://github.com/mxym/math/blob/5468c7e7e649702b2cb1b4e97a2a8abc5d98f0a1/research/euclidean-tensor-geometry/theoretical-cryptography/erdos386-fixed-lower-index-polylogarithmic-rarity.md) gives a uniform bound when the lower binomial index can vary, as in [Erdős Problem #386](https://www.erdosproblems.com/386). The [StijnC forum comment of 24 August 2025](https://www.erdosproblems.com/forum/thread/386?order=newest) supplies the prior factorial-divisor imbalance observation; the new step here bounds how many positions of the numerator block can admit small parts in a common narrow interval.

## 1. Theorem

For absolute \(c,C>0\), a solution \(\binom nk=\prod_{a\le p\le b}p\) with \(n\ge256k,\ k\ge2,\ a\ge Ck^2\) and \(s=\pi(b)-\pi(a)+1\) satisfies \(s\log(b/a)>c\). Consequently for every sufficiently large solution with \(2\le k\le n/2\), both prime endpoints are
\[
 a,b\ll (k\log n/\log(k\log n))^{40/19}.
\]
The number of all solution pairs \(2\le k\le n/2,\ n\le X\), with \(k\) allowed to vary, is at most
\(\exp(O((\log X)^{2/3}(\log\log X)^{1/3}))=X^{o(1)}\).
In particular for every \(\epsilon>0\), every sufficiently large solution has all its prime factors below \(n^\epsilon\). None of these statements proves finiteness.

## 2. The divisor-capacity argument

Let \(\rho=33/32,\ c=\tfrac14\log\rho\). For \(n\ge256k\), log ratios of numerator factors \(n-i\) have absolute value \(<c\), because \(-\log(255/256)<\tfrac14\log(33/32)\). Suppose \(s\log(b/a)\le c\) and \(a>k\). Write
\(n-i=c_i a^{r_i}\exp(e_i)\),
where the \(c_i\) are positive integers dividing the numerator factors, with \(\prod_i c_i=k!\); the large prime sets partition the run, and \(0\le e_i\le c\). Thus all \(c_i a^{r_i}\) are within ratio \(e^{2c}<\rho\). Set \(r_*=\max_i r_i,\ I_*=\{i:r_i=r_*\}\). For any \(j\notin I_*\) and \(i\in I_*\), the ratio yields \(c_j\ge (a/\rho)c_i\ge a/\rho\).

For \(k\ge32\) assume \(a\ge k^2\). If at least \(\lfloor k/2\rfloor\) indices lie outside \(I_*\), then \(k!\ge(k^2/\rho)^{\lfloor k/2\rfloor}\). But \(k!\le k^k/2^{\lfloor k/2\rfloor}\) by grouping the first floor-half factors. Their logarithms contradict the preceding lower bound, since
\[
 (2\lfloor k/2\rfloor-k)\log k+
 \lfloor k/2\rfloor\log(2/\rho)
 \ge -\log k+(k-1)\log(2/\rho)/2>0
\]
for \(k\ge32\) (positive at 32 and increasing). Therefore \(|I_*|>\lceil k/2\rceil\). The minimum \(m\) of the \(c_i\)'s is \(\le k-1\) by their product, and is attained in \(I_*\) since outside each \(c_j\ge k^2/\rho>k\). For \(i\in I_*\), \(m\le c_i\le\rho m\). If \(m=1\) or 2, this narrow band contains only \(m\). If \(m=1\), an even \(n-i\) is excluded since all run primes exceed 2, so there are at most \(\lceil k/2\rceil\) such indices. If \(m=2\), all are even, giving the same bound. If \(m\ge3\), a given \(c\) divides at most \(k/c+1\) positions in the block of \(k\) consecutive integers. Thus
\[
 |I_*|\le(1+m/32)(1+k/m)
 \le 1+k/3+k/16<k/2
\]
for \(k\ge32\). Again a contradiction. This majority-capacity use of each \(c_i\mid n-i\) replaces the prior assumption \(a\gg k!\), and does not assume all \(r_i\) coincide.

For \(2\le k<32\), take \(C\) large enough that \(a\ge Ck^2\) entails \(a\ge e^2 k!\). The fixed-index proof of the minimum span works uniformly: unequal \(r_i,r_j\) would imply a log ratio of numerator factors at least \(2-c\), while if all \(r_i\) coincide then the distinct \(c_i\)'s (Bertrand) have two logs separated by \(\log(k/(k-1))>2c\), since \(\min c_i\le k-1\). This completes the absolute inequality.

## 3. Uniform prime endpoints

Let \(Z=k\log n\) for \(n\ge256k\). If \(a\ge C k^2\) and \(a\) is above the BHP fixed threshold, use the quantitative [Baker–Harman–Pintz prime-count lower bound, p. 562](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf), \(\pi(u+u^{21/40})-\pi(u)\gg u^{21/40}/\log u\) for all sufficiently large \(u\), as in the fixed-index proof. If \(b>a+a^{21/40}\), \(s\gg a^{21/40}/\log a\gg a^{19/40}\); otherwise \(s\log(b/a)>c\) gives the same. Thus \(a^{19/40}\log a\ll Z\) since \(s\log a\le Z\). Invert directly, separating \(a\le Z/\log Z\) and its complement in which \(\log a\gg\log Z\). If \(a<C k^2\), this is already \(O((Z/\log Z)^{40/19})\) because \(\log Z\le 2\log n\), \(Z/\log Z\ge k/2\), and \(40/19>2\). Likewise a bounded BHP initial range is absorbed. For \(b\ge2a\), PNT in \((b/2,b]\) gives \(b\ll Z\), otherwise \(b<2a\); both \(Z\) and \(a\) are \(O((Z/\log Z)^{40/19})\) after adjusting constants.

## 4. Counting all pairs

Granville–Ramaré, [*Explicit bounds on exponential sums and the scarcity of squarefree binomial coefficients*](https://dms.umontreal.ca/~andrew/PDF/ramare.pdf), Mathematika 43 (1996), Theorem 2, states that for sufficiently large \(n\), if \(\binom nk\) is squarefree then \(\min(k,n-k)<\exp(\tau(\log n)^{2/3}(\log\log n)^{1/3})\) for an absolute \(\tau\). Every candidate is squarefree, and in the half triangle this gives \(n\ge256k\) uniformly for sufficiently large \(n\). More explicitly, there is a fixed \(n_0\) such that all solutions with \(n\ge n_0\) satisfy \(n\ge256k\), because the displayed bound is \(o(n)\). All \(n<n_0\) contribute at most \(n_0^2\) pairs, an absolute constant; no exact list of these small cases is needed. For \(n\le X\) outside this fixed initial set write \(K=\exp(\tau(\log X)^{2/3}(\log\log X)^{1/3})\). There are at most \(K\) indices, at most \(O((K\log X)^{40/19})\) integer first endpoints, and at most \(K\log X/\log 2\) possible values of \(s\) at each \((k,a)\). These determine \(b\) and then at most one \(n\) by monotonicity. The product of those three crude bounds is \(\exp(O((\log X)^{2/3}(\log\log X)^{1/3}))\). The endpoint bound and the same theorem also give the smoothness consequence. No average endpoint density or polylogarithmic bound for varying \(k\) is asserted, and an \(X^{o(1)}\) upper bound does not prove finiteness. For comparison, the separate [prime-free edge reduction](https://erdosproblemaday.com/report/386) also uses the Granville–Ramaré range, but concerns prime-free intervals near \(n\) rather than the endpoints of the binomial's prime support.

As a finite check of the constants, \((256/255)^4<33/32\) was checked by exact integer arithmetic. For all 129,389 pairs \(32\le k\le512,\ 3\le m<k\), direct enumeration of the cutoff band size \(1+\lfloor m/32\rfloor\) and the maximum multiplicity \(1+\lfloor(k-1)/m\rfloor\) confirmed that their product is \(<k/2\). These checks are not needed for the analytic inequalities.
