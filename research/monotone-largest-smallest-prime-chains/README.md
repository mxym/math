# Monotone chains with decreasing prime factors

Research note, December 2026. Unconditional and internally checked; not externally refereed. The largest-prime result narrows both sides of a known interval, but does not establish the existence or value of an asymptotic constant.

For \(n\ge2\), let \(P^+(n)\) and \(P^-(n)\) be its largest and smallest prime factors. Let \(g^\pm(X)\) be the longest length of a chain of strictly increasing integers \(2\le n_1<\cdots<n_t\le X\) on which \(P^\pm(n_i)\) is strictly decreasing, respectively. The same conclusions hold with \(n_t<X\), by changing the permitted integer endpoint by at most one.

**Theorem.**
\[
g^-(X)\asymp \frac{\sqrt X}{\log X},                                      \tag{1}
\]
and the lower bound in (1) holds within the squarefree semiprimes with the two primes in disjoint fixed-ratio intervals. Also
\[
2 < \liminf_{X\to\infty}\frac{g^+(X)}{\sqrt{X/\log X}}
  \le \limsup_{X\to\infty}\frac{g^+(X)}{\sqrt{X/\log X}}
  < 2\sqrt2.                                                             \tag{2}
\]

## 1. Sources and the gap inputs

In [*On Erdős problem #648*](https://arxiv.org/abs/2503.22691), Proc. Amer. Math. Soc. 153 (2025), 3315–3317, Stijn Cambie proved the order of \(g^+(X)\), with non-strict outer bounds \(2\) and \(2\sqrt2\) in (2). Remark 2 anticipates strictness and asks for the asymptotic constant. The proofs below retain his cofactor comparison and his choice of the least acceptable multiple for a fixed descending prime list. The new arguments use small consecutive gaps for a positive total saving in that construction and a positive total forced cost near saturation of the upper bound.

For the smallest-prime version, [Noah Lebowitz-Lockard, *Increasing sequences with decreasing prime factors*](https://nntdm.net/papers/nntdm-31/NNTDM-31-3-635-638.pdf), Notes Number Theory Discrete Math. 31 (2025), 635–638, proves an upper bound \((2+o(1))\sqrt X/\log X\) (Theorem 1.3), a lower bound of order \(\sqrt X/(\log X)^2\) under a conjectural maximum-gap bound (Theorem 1.4), and notes an unconditional lower bound \(\gg X^{0.19}\) from a construction of Pollack–Pomerance–Treviño (p. 637). His final remarks suggest replacing pointwise gap bounds by information about most gaps. Section 2 below bounds the cumulative movement of the least-prime construction by charging a subset of gaps' total length. It needs neither a maximum-gap bound nor an asymptotic law for gaps.

Write \(p'\) for the successor of a prime \(p\) in the full prime sequence and \(\Delta=p'-p\). We use the prime number theorem and these two consequences of [Goldston–Pintz–Yıldırım, *Positive proportion of small gaps between consecutive primes*](https://arxiv.org/abs/1103.3986):

1. For each fixed \(\eta>0\) and all sufficiently large \(V\), there are \(\gg_\eta V/\log V\) gaps with both endpoints in \([V,2V]\) and \(0<\Delta\le\eta\log p\). For the **local** form, use (6.1)–(6.2) with \(\nu=1\) and \(h=\eta\log V\) in the proof of Theorem 1, which gives \(Q_1(V,h)\gg_\eta V\) for the number of starts in this dyadic block. Then (5.6) gives the desired count of gaps starting there, with an \(o(V)\) endpoint error before division by \(h\). At most one of these consecutive gaps can have its right endpoint past \(2V\). One can first take an integer block endpoint and then pass to general \(V\) by rounding. It suffices to use \(0<\eta<1/10\) throughout this note.
2. For a sufficiently small fixed \(\eta_0>0\), the number of gaps with \(p\le2V\) and \(\Delta\le\eta_0\log p\) is at most \(C\eta_0 V/\log V\) for all sufficiently large \(V\), with an absolute \(C\). This is the upper estimate in their Theorem 2, or the elementary upper-bound sieve for prime pairs summed over the small differences. We only use fixed parameters.

In particular, for any fixed \(0<\eta<1/10\) there are constants \(\eta_0\in(0,\eta)\), \(c_\eta>0\) such that every sufficiently large dyadic block \([V,2V]\) has at least \(c_\eta V/\log V\) consecutive prime gaps satisfying
\[
\eta_0\log p<\Delta\le\eta\log p,                                          \tag{3}
\]
with both endpoints in the block. Take \(\eta_0\) sufficiently small relative to the constant in item 1, and subtract item 2. All such constants are fixed before the main variable tends to infinity.

## 2. The smallest-prime lower bound by charging gap length

We first record a slightly weaker gap input sufficient for this part. For each large \(Y\), the block \([2Y,4Y]\) has a family of internal consecutive prime gaps, of lengths at most \(10\log Y\), whose **total length** is at least \(c_0Y\) for some absolute \(c_0>0\). This follows immediately from (3). In fact item 1 above is not needed for this part: the prime number theorem gives \((2+o(1))Y/\log Y\) internal gaps. At most \(2Y/(10\log Y)\) of them have length greater than \(10\log Y\), because the gap intervals are disjoint. Item 2, applied with a sufficiently small fixed parameter, discards at most half of the remaining count as too short. Every surviving gap then has length at least a fixed positive multiple of \(\log Y\).

Choose \(0<\varepsilon<\min(1/10,c_0/50)\), fixed. Take \(Y=\sqrt X/3\) and write \(p_1>\cdots>p_r\) for all primes in \([Y,(1+\varepsilon)Y]\). Then \(r\sim\varepsilon Y/\log Y\). Choose a prime \(q_1\in(3Y/2,2Y)\), which exists for all large \(Y\) by the prime number theorem. For each \(i<r\), put
\[
s_i=q_i p_i/p_{i+1},\qquad q_{i+1}=\min\{q:q\text{ prime},\ q>s_i\}.
\]
These choices give \(q_{i+1}>q_i\) and \(p_{i+1}q_{i+1}>p_iq_i\); all \(q_i>p_i\).

We show that none of the \(q_i\) exceeds \(4Y\). Otherwise let \(q_{j+1}\) be the first to do so, so \(q_i\le4Y\) for \(i\le j\). The disjoint successive intervals \([q_i,q_{i+1}]\) for \(1\le i\le j\), apart from shared endpoints, cover the entire chosen family of gaps in \([2Y,4Y]\). Split each at \(s_i\). The length of the first part satisfies
\[
s_i-q_i=q_i\frac{p_i-p_{i+1}}{p_{i+1}}\le4(p_i-p_{i+1}).
\]
The open second part \((s_i,q_{i+1})\) has no prime, so its intersection with the union of chosen gaps has measure at most \(10\log Y\). It lies inside a single consecutive prime gap, possibly starting exactly at its left endpoint. This argument does not bound the length of the second part itself, and remains valid for the crossing step even if that part is very long.

Summing the contributions to the covered **chosen** gap length gives
\[
c_0Y\le 4(p_1-p_{j+1})+10j\log Y
     \le 4\varepsilon Y+10r\log Y
     \le 24\varepsilon Y
\]
for large \(Y\), a contradiction. Hence \(q_i\le4Y\) throughout. Now \(n_i=p_iq_i\) lies below \(X\), since \(4(1+\varepsilon)Y^2<X\). The products are squarefree, their least prime factors are precisely the strictly decreasing \(p_i\), and they are strictly increasing. Their count \(r\gg\sqrt X/\log X\) proves the lower bound in (1).

For completeness, the upper bound of Lebowitz-Lockard is immediate. No term except possibly the first can be prime: a later prime with a smaller least prime factor would itself be smaller than the preceding integer. Thus \(P^-(n_i)\le\sqrt X\) for \(i>1\), and these are distinct. It follows that \(g^-(X)\le1+\pi(\sqrt X)\).

## 3. A strict lower constant for largest prime factors

Put \(\eta=1/100\), and use (3) with fixed \(\eta_0,c_\eta>0\). For the moment let \(Y=(1+\varepsilon)\sqrt{X\log X}\) with \(0<\varepsilon\le1/10\) fixed, to be made sufficiently small. Take all primes \(p_1>\cdots>p_r\) in \((\sqrt X,Y]\). Starting at \(b_0=0\), let \(b_i\) be the least positive multiple of \(p_i\) greater than \(b_{i-1}\); at this stage no assumption is made that \(b_i\le X\). Write \(u_i=b_i/p_i\). Then \(b_i-b_{i-1}\le p_i\), and the \(u_i\) are strictly increasing because \(b_i\) increase and \(p_i\) decrease.

For any consecutive full-sequence gap with \(p_i,p_{i+1}\in[Y/3,2Y/3]\) satisfying (3) (using the smaller endpoint \(p_{i+1}\)), both primes occur in our list and are consecutive in it. By the prime number theorem and partial summation,
\[
u_i\le \frac{\sum_{p\le Y}p}{p_i}\le\frac{Y^2}{p_i\log Y},\qquad
u_i\ge i\ge \pi(Y)-\pi(2Y/3)\ge\frac{Y}{4\log Y}
\]
for large \(X\). Thus
\[
0<\frac{u_i(p_i-p_{i+1})}{p_{i+1}}
\le 9\eta<1 .
\]
The next least multiple is exactly \((u_i+1)p_{i+1}\). In this step the saving against the a priori increment bound \(p_{i+1}\) is
\[
p_{i+1}-(b_{i+1}-b_i)=u_i(p_i-p_{i+1})\ge \frac{\eta_0Y}{8}
\]
for large \(X\). The dyadic block \([Y/3,2Y/3]\) contributes \(\gg Y/\log Y\) such steps. Therefore for some fixed \(d\in(0,1/10)\), independent of \(\varepsilon\),
\[
b_r\le \sum_{p\le Y}p-d\,\frac{Y^2}{\log Y}
\le (1-d)\,\frac{Y^2}{2\log Y}
\]
for large \(X\). The second inequality uses the asymptotic \(\sum_{p\le Y}p\sim Y^2/(2\log Y)\), allowing an error smaller than the saving. Choose \(\varepsilon>0\) so that \((1-d)(1+\varepsilon)^2<1\). It follows that \(b_r<X\). Since every \(p_i>\sqrt X\), the prime \(p_i\mid b_i\) is the largest prime factor of \(b_i\). The number of retained primes is
\[
r=\pi(Y)-\pi(\sqrt X)\sim2(1+\varepsilon)\sqrt{X/\log X}.
\]
This proves the first strict inequality in (2).

## 4. A strict upper constant for largest prime factors

Write \(H=\sqrt{X/\log X}\) and \(R=\sqrt{X\log X/2}\), so \(R H=X/\sqrt2\) and \(\pi(R)\sim\sqrt2 H\). In any permitted largest-prime chain put \(p_i=P^+(n_i)\), \(u_i=n_i/p_i\). The \(p_i\) strictly decrease and the integer cofactors \(u_i\) strictly increase. The standard upper bound follows by splitting off terms with \(p_i\le R\) and observing that those with \(p_i>R\) have \(u_i<X/R\):
\[
t\le\pi(R)+X/R=(2\sqrt2+o(1))H.
\]

Suppose for a contradiction that there is a sequence of chains, as \(X\to\infty\) on a subsequence, with \(t/H\to2\sqrt2\). Set \(k=\lfloor t/2\rfloor\). Then \(u_k\ge k\sim\sqrt2 H\), so \(p_k\le X/u_k\le(1+o(1))R\). There are \(t-k+1\) distinct selected primes at most \(p_k\), so \(\pi(p_k)\ge t-k+1\sim\sqrt2 H\). By the prime number theorem this also forces \(p_k\ge(1-o(1))R\): for any fixed \(\delta>0\), \(\pi((1-\delta)R)\sim(1-\delta)\sqrt2 H\). Consequently
\[
p_k\sim R,\qquad n_k\sim X,\qquad \pi(p_k)-(t-k+1)=o(H).                   \tag{4}
\]
In particular only \(o(H)\) primes up to \(p_k\) fail to appear in the tail \(p_k,\ldots,p_t\).

Take the fixed dyadic block \([R/3,2R/3]\), wholly below \(p_k\) for large \(X\). Item 1 with \(\eta=1/100\) gives \(\gg H\) small gaps with both endpoints in this block, since \(R/\log R\asymp H\). Deleting a missing prime destroys at most two of these consecutive gaps, so \(\gg H\) have both endpoints in the chain's tail. Both endpoints must then be adjacent in that tail, since no other prime lies between them. If the two successive tail primes are \(p_i>p_{i+1}\), the corresponding increment is
\[
\begin{split}
n_{i+1}-n_i
 &=p_{i+1}(u_{i+1}-u_i)-u_i(p_i-p_{i+1})\\
 &\ge p_{i+1}-\frac{X}{p_i}\eta\log R
 \ge \tfrac12 p_{i+1}\ge R/6 .
\end{split}
\]
For the penultimate inequality, \(p_i,p_{i+1}\ge R/3\) and
\(9\eta X\log R/R^2=9\eta(1+o(1))<1/2\). The increments are on distinct chain steps and all other chain increments are positive. Summing over the surviving small gaps forces \(n_t-n_k\gg HR\asymp X\), contradicting \(n_k\sim X\) and \(n_t\le X\). Hence no subsequence realizes the non-strict constant \(2\sqrt2\); this proves the last strict inequality in (2).

## Scope

The separation in (2) concerns both limiting envelopes, with fixed positive improvements; the proof does not require that the envelopes coincide. In (1) the gain is the unconditional order of growth for the smallest prime factor, including for a two-prime family. Neither argument asserts a limiting normalized distribution of prime gaps, and the smallest-prime proof does not need a lower bound for the number of arbitrarily small normalized gaps.
