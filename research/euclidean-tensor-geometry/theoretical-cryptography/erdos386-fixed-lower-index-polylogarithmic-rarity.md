# Polylogarithmic rarity for fixed lower index in Erdős #386

The fixed lower index is essential throughout. This does not prove finiteness even for \(k=2\), and does not treat the problem's variable-\(k\) quantifier.

## 1. Results and nearby literature

Fix \(k\ge2\). For \(n\ge2k\), call \(n\) a solution at \(k\) if
\[
 \binom nk=\prod_{a\le p\le b}p,
 \qquad a\le b\text{ primes}.
\]
Write \(s=\pi(b)-\pi(a)+1\) and use natural logarithms. As \(n\to\infty\) through any such solutions, with \(L_n=\log n\), their endpoints and length satisfy
\[
 a,b\ll_k (L_n/\log L_n)^{40/19},\qquad
 b\ll_k a+L_n,\qquad
 s\sim \frac{kL_n}{\log\max(a,L_n)}. \tag{1}
\]
In particular their lengths grow on the order of \(\log n/\log\log n\), even when the first prime stays small. Separately, writing \(L=\log X\), \(M=L/\log L\), one has
\[
 \#\{n\le X:\ n\text{ is a solution at }k\}\ll_k M^3,\qquad
 \#\{X\le n\le2X:\ n\text{ is a solution at }k\}\ll_k M^2.
 \tag{2}
\]
More specifically, among solutions with \(n\le X\), the number of distinct first primes \(a>C_kL^2/\log L\) is \(O_k(M^{188/95})\), with \(188/95<2\). No assertion is made that this latter set is empty or that almost all actual solutions avoid it.

The question goes back to [Erdős and Graham, *Old and New Problems and Results in Combinatorial Number Theory*, p. 74, as indexed at Erdős #386](https://www.erdosproblems.com/386). The [StijnC comment, 24 August 2025](https://www.erdosproblems.com/forum/thread/386?order=newest) already observes the key \(k!\)-divisor imbalance, that the range of supporting primes must widen, and qualitative fixed-length finiteness, and sketches a counting heuristic. The contribution here is the quantitative inequality, its uniform endpoint bound, and the transfer from the sparse set of deficient short prime intervals to a fixed-\(k\) counting theorem. [Granville–Ramaré's squarefreeness restriction, Theorem 2](https://dms.umontreal.ca/~andrew/PDF/ramare.pdf) and the separate [two-interval prime-gap reduction](https://erdosproblemaday.com/report/386) constrain the size of \(k\) and the location of \(n\) for variable \(k\); they do not furnish the distribution asserted here.

## 2. A minimum relative span

Suppose first that \(a>k\). In
\[
 \prod_{i=0}^{k-1}(n-i)=k!\prod_{a\le p\le b}p
\]
every prime \(p>k\) belongs to exactly one numerator factor if it appears at all, and with exponent one. Thus \(n-i=c_i\prod_{p\in A_i}p\), where the \(A_i\)'s partition the interval of primes and \(\prod_i c_i=k!\). Set \(r_i=|A_i|\) and \(e_i=\sum_{p\in A_i}\log(p/a)\). Then
\[
 \log(n-i)=\log c_i+r_i\log a+e_i,\qquad
 0\le e_i\le s\log(b/a). \tag{3}
\]
The integers \(c_i\) are not all equal: a Bertrand prime \(k/2<p\le k\) has \(v_p(k!)=1\). Moreover \(\min_i c_i\le k-1\) because \(k!<k^k\), so two of their logarithms differ by \(\ge\log(k/(k-1))\).

Take \(\delta_k=\min(1/4,\tfrac12\log(k/(k-1)))\). For \(a\ge e^2k!\) and \(n\) sufficiently large in terms of \(k\), if \(s\log(b/a)<\delta_k\), subtracting (3) for a pair with unequal \(r_i,r_j\) would give
\[
 \left|\log\frac{n-i}{n-j}\right|
 \ge \log a-\log k!-\delta_k>1,
\]
which is impossible. Hence all \(r_i\) coincide. Subtracting for a pair with unequal \(c_i,c_j\) whose logarithms differ by at least \(2\delta_k\) now gives a difference of log numerator factors of at least \(\delta_k\), again impossible for large \(n\). Therefore
\[
 s\log(b/a)\ge\delta_k \tag{4}
\]
for all solutions with \(n,a\) above the specified \(k\)-dependent thresholds. This does not claim \(a\) itself must tend to infinity.

## 3. Uniform endpoint and run-length bounds

Use the quantitative prime count in the last page of [Baker–Harman–Pintz, *The difference between consecutive primes, II*](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf), p. 562: for all large \(u\) their proof gives
\[
 \pi(u+u^{21/40})-\pi(u)\ge \frac9{100}u^{21/40}/\log u .
\]
The numerical factor is immaterial. In particular, this is the count form of their conclusion, not merely their displayed Theorem 1's existence assertion.

If \(b>a+a^{21/40}\), consecutiveness yields \(s\gg a^{21/40}/\log a\gg a^{19/40}\), since \(21/40>19/40\). If \(b\le a+a^{21/40}\) and (4) applies, then \(\log(b/a)\le a^{-19/40}\) and \(s\ge\delta_k a^{19/40}\). In either case \(s\log a\le\log\binom nk\le kL_n\) implies
\[
 a\ll_k (L_n/\log L_n)^{40/19}. \tag{5}
\]
For the inversion, if \(a\le L_n\) it is immediate for large \(L_n\); otherwise \(\log a\ge\log L_n\) in \(a^{19/40}\log a\ll_k L_n\). Bounded \(a\) and bounded \(n\) can be absorbed into the implied constants.

If \(b\ge2a\), the support includes all primes in \((b/2,b]\), of total log-weight \(\gg b\) by the prime number theorem, and \(b\ll_k L_n\). If \(b<2a\) the alternate bound is immediate. This proves the endpoint bounds in (1).

For the run length, if \(a\le L_n/\log L_n\), then \(\vartheta(a^-)=o(L_n)\) and \(\pi(a^-)=o(L_n/\log L_n)\). The identities \(\vartheta(b)=\log\binom nk+\vartheta(a^-)\sim kL_n\) and \(s=\pi(b)-\pi(a^-)\), with the prime number theorem, give \(b\sim kL_n\) and \(s\sim kL_n/\log L_n\). Here \(\vartheta(a^-)\) and \(\pi(a^-)\) exclude \(a\). If \(a>L_n/\log L_n\), the interval \([a,b]\) and \(b\ll_k a+L_n\) imply
\[
 \log p=\log\max(a,L_n)+O_k(\log\log L_n)
 \qquad(a\le p\le b).
\]
Summing and using \(\log\binom nk\sim kL_n\) gives the other case of (1).

## 4. A short-interval exceptional-measure input

For \(\eta=9/20\), let \(E(Y)\) be the subset of \(x\in[Y,3Y]\) where
\(\sum_{x<m\le x+x^\eta}\Lambda(m)<x^\eta/2\), with \(\Lambda\) the von Mangoldt function. The estimate we need is
\[
 |E(Y)|\ll Y^{47/50}. \tag{6}
\]
To obtain it, use [Gafni–Tao, *On the number of exceptional intervals to the prime number theorem in short intervals*, Theorem 1.2, arXiv v1 numbering](https://arxiv.org/html/2505.24017v1). For clarity the source bounds exceptional **real-start measure** on \([Y,2Y]\) for any fixed relative discrepancy, by \(Y^{\mu(\eta)+\epsilon}\); the extension to \([Y,3Y]\) follows by covering with \([Y,2Y]\) and \([2Y,4Y]\). Let \(A(\sigma)\) be their zero-density exponent. The Riemann–von Mangoldt formula and the classical Ingham–Huxley estimates in their §3 give \(A(\sigma)\le12/5\) for \(0\le\sigma<1\), and \(A(\sigma)\le 3/(3\sigma-1)\le30/17<20/11\) for \(\sigma\ge9/10\). Choosing the slack in their Theorem 1.2 sufficiently small excludes the latter region, since \(1/(1-\eta)=20/11\). On the remaining range,
\[
 (1-\eta)(1-\sigma)A(\sigma)+2\sigma-1
 \le 1-\frac1{10}\left(2-\frac{11}{20}\frac{12}{5}\right)
 =233/250<47/50 .
\]
This proves (6) for the fixed discrepancy \(1/2\). The proof does not use the disputed preexisting exceptional estimate below exponent \(1/2\) discussed by Gafni–Tao.

## 5. Counting large and small first primes

Let \(n\le X\) and \(s\log a\le kL\). Set \(Y_0=C_k L^2/\log L\), \(Y_*=C'_k M^{40/19}\); the latter is an upper bound for all first primes by (5). For dyadic ranges \([Y,2Y)\) with \(Y=2^jY_0\le Y_*\), suppose a solution starts at \(a\) in that range. With \(W=64kL\), (4) gives
\[
 b-a\ge a\log(b/a)\ge \frac{\delta_k Y\log Y}{kL}>W
\]
for \(C_k\) large enough; the inequality is uniform for large \(X\), apart from finitely many \(k\)-dependent initial \(n\), none of which has \(a\ge Y_0\) eventually. Thus \((a,a+W]\) contains at most \(s\) primes, with weight at most \(kL\log(a+W)/\log a=(1+o_k(1))kL\). Prime powers \(p^j\) with \(j\ge2\) contribute weight at most
\[
 O\big((1+W/\sqrt Y)(\log Y)^2\big)=o_k(L).
\]
Indeed for each \(j\le \log(3Y)/\log 2\) the possible bases lie in an interval of length \(\le W/\sqrt Y\), by the derivative of \(v^{1/j}\) for \(v\ge Y\). Consequently
\(\sum_{a<m\le a+W}\Lambda(m)\le2kL\) for large \(X\).

Put \(h=Y^\eta\). Uniformly on these dyadic ranges, \(Y\ge Y_0\gg_k W\) and \(h=o(W)\), since \((40/19)(9/20)=18/19<1\) and \(Y\le Y_*\). For \(x\in[a,a+W-2h]\), one has \(h\le x^\eta\le(3Y)^\eta<2h\), and the short window lies in \((a,a+W]\). Each term \(\Lambda(m)\) contributes to its integral over \(x\) on a set of measure at most \(2h\). Hence
\[
 \int_{a}^{a+W-2h}\sum_{x<m\le x+x^\eta}\Lambda(m)\,dx
 \le 4hkL.
\]
The measure of \(x\) here for which the sum is at least \(x^\eta/2\ge h/2\) is at most \(8kL=W/8\). It follows that \(|[a,a+W]\cap E(Y)|\ge W/2\) for each such first prime \(a\).

Each \(x\) lies in at most \(\lfloor W\rfloor+1\) of the intervals \([a,a+W]\) with **distinct integer** starts \(a\), regardless of how many solutions share a given start. Integrating this multiplicity over \(E(Y)\) and using (6) shows there are \(O(Y^{47/50})\) such first primes in that range. The dyadic sum is dominated by its largest term, giving at most
\[
 O_k(Y_*^{47/50})=O_k(M^{188/95})
\]
distinct first primes above \(Y_0\). For each such \(a\), there are at most \(kL/\log a=O_k(M)\) possible run lengths, and each run determines one \(n\) at most by strict monotonicity of \(\binom nk\). This gives \(O_k(M^{283/95})=o(M^3)\) for this part of the cumulative count.

For \(a\le Y_0\), the same length bound gives at most
\[
 kL\sum_{a\le Y_0,\ a\text{ prime}}\frac1{\log a}
 \ll_k L Y_0/(\log Y_0)^2\ll_k M^3 .
\]
The prime sum estimate follows by bounding \(a\le \sqrt{Y_0}\) trivially and using \(\pi(Y_0)\ll Y_0/\log Y_0\) for the rest. This proves the first part of (2).

Finally apply the first-prime count with upper \(n\)-bound \(2X\). The small-\(a\) contribution to the number of distinct first primes is \(\pi(Y_0)\ll_k M^2\), the large-\(a\) contribution is \(O_k(M^{188/95})\). For \(X\le n\le2X\), the ratio of largest to smallest admissible binomial values is \(\le3^k\) for \(X\) large. At fixed \(a\), extending the prime run by one new prime increases its product by a factor at least \(2\). Thus at most \(1+\lfloor k\log_2 3\rfloor\) lengths can correspond to \(n\) in this interval. This proves the second part of (2).

## 6. Finite arithmetic cross-check

A numerator/denominator prime-exponent scan for \(2\le k\le8\), \(2k\le n\le 10{,}000\) covered 69,937 pairs. Independent intersection of exact binomial values with exact products of contiguous runs of primes at most \(10{,}000\) compared 40,331 run products under the respective binomial cutoffs. Both produced the same \((n,k,a,b,s)\):
\[
\begin{array}{r|r|r|r|r}
 n&k&a&b&s\\\hline
 4&2&2&3&2\\
 6&2&3&5&2\\
 15&2&3&7&3\\
 21&2&2&7&4\\
 715&2&3&17&6\\
 7&3&5&7&2\\
 10&4&2&7&4\\
 14&4&7&13&3\\
 15&6&5&13&4
\end{array}
\]
These are previously listed solutions. The finite comparisons do not enter the asymptotic proof.
