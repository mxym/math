# The almost-all scale of the Erdős–Selfridge new-prime maximum

Author-checked research note, 1 December 2026.

**Abstract.** Write \(V_\ell(n)=\max_{k\ge\ell}\#\{p:p\mid n+k,\ p>k\}\), counting distinct primes and with \(\ell\) fixed. For every \(\epsilon>0\), almost every positive integer \(n\) satisfies
\[
(1-\epsilon)\sqrt{\frac{\log n}{\log\log n}}
\ \le V_\ell(n)\le\
(\sqrt2+\epsilon)\sqrt{\frac{\log n}{\log\log n}}. \tag{1}
\]
The lower bound uses a second moment over many shifts and growing products of primes in one logarithmic band. The upper bound uses prime-factorial moments and a deterministic truncation of shifts. At any fixed threshold \(r\ge2\), the additive large sieve also bounds the exception set by \(O_{r,\ell}(X^{1-1/(2r)}(\log X)^r)\). In particular, the almost-all order is larger than the \(\log\log n\) lower bound furnished by \(k=0\) and Hardy–Ramanujan. No claim is made for every sufficiently large \(n\), or for equality of the two constants.

## 1. Quantitative form and notation

For fixed \(\ell\ge0\), and fixed \(0<c_-<1\) and \(c_+>\sqrt2\), put
\[
W(X)=\sqrt{\frac{\log X}{\log\log X}},\qquad
D(X)=\sqrt{\log X\,\log\log X}.
\]
There is \(a=a(c_-,c_+)>0\) such that, for all sufficiently large \(X\), all but \(O_{\ell,c_-,c_+}(X e^{-aD(X)})\) integers \(n\le X\) have
\[
\lfloor c_- W(X)\rfloor\le V_\ell(n)<\lceil c_+ W(X)\rceil. \tag{2}
\]
The threshold may depend on \(\ell\). The prime-counting function is exactly the one in Erdős–Selfridge: a prime \(p\mid n+k\) divides an earlier \(n+i\), \(0\le i<k\), if and only if \(p\le k\).

## 2. A second moment in a logarithmic prime band

Take \(r=\lfloor c_-W(X)\rfloor\). Choose fixed \(t,\delta>0\) with
\[
c_-/2<t,\qquad 2c_-(1+\delta)t<1.
\]
Such choices exist because \(c_-^2<1\). Put \(y=\exp(tD(X))\), \(z=y^{1+\delta}\), and \(\mathcal P=\{p:y<p\le z\}\). Let the offsets \(k\) run over the consecutive integers in \([y/2,3y/4]\), a set \(\mathcal I\) of size \(H\asymp y\). All these offsets exceed \(\ell\) for large \(X\), and every prime of \(\mathcal P\) exceeds every offset and every nonzero difference of two offsets.

Let \(\mathcal D_r\) be the products of \(r\) distinct primes from \(\mathcal P\), and put
\[
S_j=\sum_{d\in \mathcal D_j}\frac1d \quad (S_0=1),\qquad
A=\sum_{p\in\mathcal P}\frac1p.
\]
By Mertens's theorem for primes, \(A=\log(1+\delta)+o(1)\); in particular it is bounded above and below by positive constants depending only on \(\delta\). For any \(j\), \(S_j\le A^j/j!\). In the needed lower direction,
\[
S_r=(1+o(1))\frac{A^r}{r!}. \tag{3}
\]
Indeed choose \(r\) independent primes with probabilities \(1/(Ap)\). The chance of any repeated draw is at most \(\binom r2/(Ay)\) by the union bound and the largest point probability, which is \(o(1)\). The total probability of all distinct draws is \(r!S_r/A^r\).

Take \(n\) uniform on \([1,N]\cap\mathbb Z\), where \(N=\lfloor X\rfloor\), and count
\[
Z(n)=\sum_{k\in\mathcal I}\ \sum_{d\in\mathcal D_r}\mathbf1_{d\mid n+k}.
\]
If \(Z(n)>0\) then \(V_\ell(n)\ge r\). Put \(\mu=H S_r\) and \(J=\#\mathcal D_r\). Counting one residue class modulo \(d\) gives
\[
\mathbb E Z=\mu+O(HJ/N)=\mu(1+O(z^r/N)), \tag{4}
\]
using \(J\le z^r S_r\). To count pairs, let the offsets be \(k,k'\) and moduli \(d,e\). If \((d,e)>1\) and \(k\ne k'\), no pair is possible: a common prime exceeds \(|k-k'|\). If \((d,e)=1\), the pair is one residue class modulo \(de\). If the offsets agree, it is one residue class modulo \([d,e]\). In each compatible case the count divided by \(N\) is \(1/[d,e]+O(1/N)\), with an absolute error. Hence
\[
\mathbb E Z^2
 \le \mu^2+H\sum_{d,e\in\mathcal D_r}\frac{(d,e)}{de}
       +O(H^2J^2/N). \tag{5}
\]
In this harmless upper bound the extra same-offset sum may also count coprime pairs.

For \(0\le j\le r\), group the extra sum by the number \(j\) of common primes in \(d,e\). Write \(d=gu,\ e=gv\), where \(g=(d,e)\) and \(g,u,v\) are pairwise coprime. Then \((d,e)/(de)=1/(guv)\). Dropping the mutual coprimality restrictions gives
\[
\sum_{\substack{d,e\in\mathcal D_r\\\omega((d,e))=j}}\frac{(d,e)}{de}
       \le S_j S_{r-j}^2.
\]
By (3) and the upper bounds on \(S_j\), we obtain
\[
\frac{1}{S_r^2}\sum_{d,e\in\mathcal D_r}\frac{(d,e)}{de}
 \ll \sum_{j=0}^r \binom rj^2 j!\,A^{-j}
 \le \exp\{r\log r+O_\delta(r)\}. \tag{6}
\]
The last step simply uses \(\binom rj\le2^r,\ j!\le r!\), and \(A^{-j}\le\max(1,A^{-r})\). This is valid with \(r\) growing.

From (4)–(6), the normalized variance is
\[
\frac{\operatorname{Var} Z}{(\mathbb E Z)^2}
 \ll
 H^{-1}\exp\{r\log r+O_\delta(r)\}+z^{2r}/N+z^r/N .
\]
Here \(r\log r=(c_-/2+o(1))D(X)\), \(\log H=tD(X)+O(1)\), and
\(2r\log z=(2c_-(1+\delta)t+o(1))\log X\). Both parameter inequalities are strict. The variance bound is therefore \(O(e^{-a_-D(X)})\) for some \(a_->0\), and Chebyshev bounds \(\Pr(Z=0)\) by the same quantity. This proves the lower half of (2). The proof in fact finds its positive offset in the single band \([y/2,3y/4]\), not among tiny \(k\).

## 3. First-moment upper bound and passage to individual scales

Take \(r=\lceil c_+W(X)\rceil\). If \(n\le X\) has any witness \(k\) with \(r\) distinct primes exceeding \(k\) in \(n+k\), then \(k^r<n+k\) for \(k\ge1\), hence \(k^r-k<X+1\). For large \(X\) and \(r\ge2\), this first rules out \(k\ge X\), because \(k^r-k\ge k^2-k\), and then implies \(k<(2X)^{1/r}\). The choice \(k=0\) is included in this latter bound. Every such \(n+k\) lies at most \(2X\).

For a fixed \(k\), the number of possible \(n\le X\) is at most
\[
\sum_{\substack{d\le2X\\ \mu^2(d)=1,\ \omega(d)=r}}\left\lfloor\frac{2X}{d}\right\rfloor
  \le\frac{2X}{r!}\left(\sum_{p\le2X}\frac1p\right)^r .
\]
Indeed, such \(n+k\) is a multiple of a squarefree product of \(r\) primes; dropping \(p>k\) and the cutoff on the divisor in the reciprocal sum only enlarges the bound. Using the whole initial segment \([1,2X]\) for the multiples avoids an additional \(+1\) per modulus. There are at most \(1+(2X)^{1/r}\) eligible offsets. By Mertens and Stirling the logarithm of the resulting upper bound divided by \(X\) is at most
\[
\left(\frac{1}{c_+}-\frac{c_+}{2}+o(1)\right)D(X),
\]
since \(r\log(\log\log X)=o(D(X))\). The coefficient is negative for \(c_+>\sqrt2\). This proves the upper half of (2).

For (1), take \(c_-\) strictly between \(1-\epsilon\) and 1 (if \(\epsilon\ge1\) the lower inequality is immediate), and \(c_+\) strictly between \(\sqrt2\) and \(\sqrt2+\epsilon\). On \(X/2<n\le X\), \(W(n)=(1+o(1))W(X)\) uniformly, so the difference between floors, ceilings and constants can be absorbed. Summing the corresponding exceptions over dyadic ranges, or first discarding \(o(X)\) small integers and then applying (2), gives natural density one. This does not imply an exact limiting normal-order constant between 1 and \(\sqrt2\).

## 4. A fixed-threshold power saving

For every fixed pair of integers \(r\ge2,\ \ell\ge0\),
\[
\#\{n\le X:V_\ell(n)<r\}\ll_{r,\ell} X^{1-1/(2r)}(\log X)^r. \tag{7}
\]
To prove this, separate the fixed \(r\) setting from §2's growing \(r\). Now take \(z=X^{1/(2r)},\ y=z/2\), the primes \(y<p\le z\), and the same definitions of \(\mathcal I,H,\mathcal D_r,S_j,\mu,Z\). The prime number theorem gives \(A=\sum_{y<p\le z}1/p\asymp_r1/\log X\). The collision comparison (3) remains valid, and the algebra in (6) gives the upper bound \(O_r((\log X)^r)\) instead of \(\exp(r\log r+O_\delta(r))\).

To control the error from large moduli, write \(e(u)=e^{2\pi i u}\) and \(K(u)=\sum_{k\in\mathcal I}e(ku)\). Expand
\[
Z(n)-\mu=\sum_{q>1}\ \sum_{\substack{1\le h<q\\(h,q)=1}}
 \left(\sum_{\substack{d\in\mathcal D_r\\q\mid d}}\frac1d\right)
 K(h/q)e(nh/q).
\]
This follows by expanding \(1_{d\mid n+k}\) into additive characters and collecting reduced fractions; only denominators dividing at least one \(d\) are present. Their maximum is at most \(Q=z^r=\sqrt X\), so distinct frequencies are at least \(Q^{-2}\) apart modulo one. The dual form of Montgomery–Vaughan's Theorem 1 yields, after division by \(N=\lfloor X\rfloor\), a factor \(1+Q^2/N=O(1)\) times the sum of squares of these coefficients. Each \(q\) that occurs satisfies \(q>y>H\), so Parseval gives \(\sum_{h=0}^{q-1}|K(h/q)|^2=qH\), since the consecutive offsets are distinct modulo \(q\). Thus
\[
\mathbb E |Z-\mu|^2
   \ll H\sum_{d,e\in\mathcal D_r}\frac1{de}
            \sum_{\substack{q\mid(d,e)\\q>1}}q
   \ll_r H\sum_{d,e\in\mathcal D_r}\frac{(d,e)}{de}.
\]
For the last step, \(\sum_{q\mid g}q/g=\prod_{p\mid g}(1+1/p)\le 2^r\) for the squarefree \(g=(d,e)\). Dividing by \(\mu^2=(HS_r)^2\), the overlap bound now gives \(O_r(H^{-1}(\log X)^r)\). If \(Z=0\), the squared deviation from \(\mu\) equals \(\mu^2\). Since \(H\asymp X^{1/(2r)}\), this proves (7) by Markov's inequality. It does not show that the exception set is finite, even when \(r\) is fixed.

## 5. References and finite checks

- P. Erdős and J. L. Selfridge, [*Some problems on the prime factors of consecutive integers*](https://doi.org/10.1215/ijm/1256054564), *Illinois J. Math.* 11 (1967), 428–430, p. 428, for the definitions and the exact all-integer result \(V_0(n)>1\) outside their finite exception set. The separate question of \(V_\ell(n)\to\infty\) for every sufficiently large \(n\), including even the first nontrivial uniform layers, is [Erdős Problem 889](https://www.erdosproblems.com/889).
- H. L. Montgomery and R. C. Vaughan, [*The large sieve*](https://doi.org/10.1112/S0025579300004708), *Mathematika* 20 (1973), 119–134, Theorem 1; only its standard additive dual inequality is used in §4.
- The lower bound from Hardy–Ramanujan with \(k=0\), a direct offset truncation and finite checks are already recorded in the [2026 working report](https://erdosproblemaday.com/report/889). The advance in the almost-all bound here is the growing-prime-band second moment, not the truncation or the observation of density-one divergence at logarithmic-logarithmic scale. The fixed-window large-factor and few-prime-factor questions have different quantifiers.

Finite checks are purely supplementary. For several small prime bands, \(1\le r\le4\) and \(N\in\{67,600\}\), exact enumeration on 192 parameter sets (64,032 start values total) compared the second moment obtained by squaring the indicator sum with the count of simultaneous congruences. Among 307,864 pairs of shifted conditions, 161,596 shared a prime at different offsets and were incompatible; every other pair was checked independently on multiples in the first progression. Exact rational cross multiplication checked the gcd-overlap decomposition over 26,685 modulus pairs. Direct factorization checked the truncation inequality on 2,847 instances with at least two counted primes. For the Fourier grouping in §4, periodic second moments were also computed from direct enumeration and independently from Ramanujan sums at all 696 reduced-denominator groups in 99 test settings (1,127,235 start values). Both gave the same rational energies. None of these tests is used in the proof.
