# Small prime-support witnesses in sparse subsets of the integers

Research note, 1 December 2026. Author checked. Write \(f(k,x)\) for the least \(r\) such that every \(A\subseteq[1,x]\) of size \(k\) contains more than \(r\) elements supported on one set of \(r\) primes, as in [Erdős Problem 983](https://www.erdosproblems.com/983). Here \(x\) and \(k\) are integers. Put \(L=\log\log x\). There are two conclusions.

1. For every fixed \(0<\alpha<1\) and fixed \(0<\epsilon<1\), uniformly for \(x/(\log x)^\alpha\le k\le(1-\epsilon)x\),
\[
 f(k,x)\asymp_{\alpha,\epsilon}L .
 \tag{1}
\]
In particular this gives the order throughout a range with \(k=o(x)\) and \(k/\pi(x)\to\infty\). If \(\log(x/k)=\alpha L+o(L)\) with fixed \(0<\alpha<1\), then \(\liminf f(k,x)/L\ge b_\alpha\), where \(b_\alpha>1\) solves \(b_\alpha\log b_\alpha-b_\alpha+1=\alpha\).
2. If \(\tau=\log(x/k)\to\infty\) and \(\tau=o(L)\), then
\[
 f(k,x)=L+(1+o(1))\sqrt{2L\tau}.
 \tag{2}
\]
In particular (2) is stronger than merely substituting a vanishing density into the order bound (1).

The product pigeonhole idea comes from [Erdős, *Some applications of graph theory to number theory* (1970), pp. 141–144, (24)–(31)](https://users.renyi.hu/~p_erdos/1970-20.pdf), treating \(k=cx\) for fixed \(c\). Here a tilted family of multipliers and a uniform lower-tail estimate for the small primes handle (1), while a different small-prime scale gives the moderate-deviation expansion (2). The [problem discussion](https://www.erdosproblems.com/forum/thread/983?order=oldest) reports additional results, including Liam Price's result at \(k=\pi(x)+1\), which is outside this range. The full linked Overleaf text of that work was not accessible for comparison here. No first-discovery claim is made, and neither (1) nor (2) reaches \(k\asymp\pi(x)\).

## 1. Two small-prime moment bounds

Let \(p_0\) be a fixed positive constant, let \(y\) tend to infinity, and put \(W=\log\log y\). Write \(P=\{p:p_0<p\le y\}\), \(\omega_P(a)=\#\{p\in P:p\mid a\}\), and \(\Omega_P(a)=\sum_{p\in P}v_p(a)\). Thus \(\Omega_P\) is completely additive even when factors share primes. Suppose \(W\log y=o(\log x)\), as will hold in both applications.

For fixed \(0<t<1\), and any fixed \(A_0>0\), one has
\[
 x^{-1}\sum_{a\le x}t^{\omega_P(a)}
 \ll_{t,p_0} e^{-(1-t)W}+O_{A_0,t,p_0}(e^{-A_0 W})+x^{-1+o(1)}.
 \tag{3}
\]
Indeed, expand the finite product \(\prod_{p\in P}(1-(1-t){\bf1}_{p\mid a})\) by the even Bonferroni upper truncation at the even integer \(J\asymp W\), whose constant can be arbitrarily large. This inequality follows by realizing the individual factors as absence probabilities for independent Bernoulli events, for each fixed \(a\). In the mean, replace \(\lfloor x/d\rfloor/x\) by \(1/d\) for each product of at most \(J\) tracked primes; the total absolute rounding error is at most \(x^{-1}(J+1)y^J=x^{-1+o(1)}\). On replacement, the even truncated product lies at most the next unsigned degree term above \(\prod_{p\in P}(1-(1-t)/p)\), again by Bonferroni. The next degree term is bounded by \((H^{J+1}/(J+1)!)\), with \(H=\sum_{p\in P}1/p=W+O_{p_0}(1)\). This is \(O(e^{-A_0W})\) for \(J/W\) large enough by Stirling. The full product is \(O_{t,p_0}(e^{-(1-t)W})\) by Mertens.

For fixed \(z>1\), take \(p_0>2z\). For any \(M\ge1\) we have
\[
 \sum_{m\le M}z^{\Omega_P(m)}\ll_{z,p_0} M e^{(z-1)W}.
 \tag{4}
\]
The divisor convolution expressing \(z^{\Omega_P(n)}\) has nonnegative terms, with local factors \(z^j-z^{j-1}\) for powers \(p^j\), \(p\in P\), and zero for powers of other primes. Use \(\lfloor M/d\rfloor\le M/d\) and sum the geometric series to bound its mean by
\(\prod_{p\in P}(1+(z-1)/(p-z))\ll e^{(z-1)W}\).
For \(\omega(a)\) over all primes we will also use
\[
 x^{-1}\sum_{a\le x} z^{\omega(a)}
 \le\prod_{p\le x}(1+(z-1)/p)
 \le \exp((z-1)(L+O(1))) \qquad(z\ge1).
 \tag{5}
\]
This follows from the nonnegative squarefree-divisor expansion. The last bound is uniform for bounded \(z\ge1\).

## 2. A multiplier count with a fixed exponential tilt

Let \(\theta>1\) be fixed, \(r=\lfloor\theta W\rfloor\), and take fixed \(p_0\) sufficiently large in terms of \(\theta\). For \(I(v)=v\log v-v+1\), the number of squarefree multipliers \(b\le y\) with exactly \(r\) primes, all in \(P\), is at least
\[
 y\exp(-I(\theta)W-O_{\theta,p_0}(\log(2W))).
 \tag{6}
\]
For a direct proof, first choose \(d\) as the product of \(r-1\) distinct primes in \((p_0,y^{1/(4r)}]\), giving \(d\le y^{1/4}\). Complete it by a prime \(q\in(y/(2d),y/d]\); \(q\) exceeds all the small selected primes for large \(y\), so no \(b=dq\) is counted twice. By the prime number theorem uniformly at arguments at least \(y^{3/4}\), each \(d\) has \(\gg y/(d\log y)\) completions.

Let \(H_*=\sum_{p_0<p\le y^{1/(4r)}}1/p=W-O_{\theta,p_0}(\log(2W))\). When sampling \(r-1\) primes with replacement and probabilities proportional to \(1/p\), the probability of any collision is at most
\[
 \binom{r-1}{2}H_*^{-2}\sum_{p>p_0}p^{-2}\le 1/2
\]
by choice of \(p_0\), for all sufficiently large \(y\). Hence the sum of \(1/d\) over the allowed products is at least \(H_*^{r-1}/(2(r-1)!)\). Substitution into the completion count and Stirling prove (6).

## 3. Fixed logarithmic density loss and the general witness argument

Take \(0<\alpha<\beta<1\), \(y=\exp((\log x)^\beta)\), \(W=\beta L\). Choose \(0<t<1\) and \(u>0\) so small that \(\beta(1-t)+u\log t>\alpha\); first choose \(t\) with \(\beta(1-t)>\alpha\). Fix \(\theta>1\) so large that \(u\log\theta>\alpha\), then take \(p_0\) large enough for both (4) and (6) at \(\theta\). The choices of \(t,u,\theta,\beta,p_0\) are constants, not varying with \(x,k\). Equation (3) and Markov show that the number of \(a\le x\) with \(\omega_P(a)<uL\) is \(o(x/(\log x)^\alpha)\). Equation (5) with \(z=2\) shows that the number with \(\omega(a)>6L\) is also \(o(x/(\log x)^\alpha)\), since \(6\log2-1>\alpha\). Thus any \(A\) in this regime has a subset \(A'\) of size at least \(k/2\) with both desired bounds.

Multiply the elements of \(A'\) by the multipliers in (6). Every product is at most \(xy\) and has \(\Omega_P\ge uL+r\). Applying (4) with \(z=\theta\), the number of possible product values is at most
\[
 \ll xy\,\exp(-I(\theta)W-uL\log\theta+O(1)).
\]
Here \(r=\theta W+O(1)\), and the additivity of \(\Omega_P\) gives the lower bound without imposing coprimality. The number of pairs is at least \(k y\exp(-I(\theta)W-O(\log(2W)))/2\), so some \(m\) has at least
\[
 \exp((u\log\theta-\alpha)L-O(\log(2L)))
\]
representations. Distinct pairs giving one product have distinct \(a\)'s, because \(b=m/a\) is determined. Every such \(a\) is supported on the primes of \(m\); and \(\omega(m)\le6L+r\) by any representation. The number of those \(a\)'s exceeds \(\lceil(6+\theta\beta)L\rceil\) for large \(x\). If necessary, pad the prime support to exactly \(\lceil(6+\theta\beta)L\rceil\) using arbitrary other primes. This gives the upper bound in (1) uniformly, even if the definition requires one common value of \(r\) for all \(A\).

For the lower bound in (1), by normal order of \(\omega(a)\), all but \(o(x)\) integers up to \(x\) have at least \(L/2\) distinct prime factors. Choose any \(k\) among them, possible since \(k\le(1-\epsilon)x\). No support of fewer than \(L/2\) primes includes even one of the chosen integers. For the strengthened lower bound when \(\log(x/k)=\alpha L+o(L)\), use the classical [Sathe–Selberg formula for \(\omega\), as stated by Hildebrand–Tenenbaum, (1.1)–(1.2)](https://tenenb.perso.math.cnrs.fr/PPP/pi_k%28x%29.pdf#page=1): for each fixed \(b>1\),
\(\#\{a\le x:\omega(a)=\lfloor bL\rfloor\}=x\exp(-I(b)L+O_b(\log L))\).
If \(b<b_\alpha\), this exceeds \(k\) for all sufficiently large \(x\). The same support argument, then \(b\uparrow b_\alpha\), proves the claim.

## 4. The moderate-deviation expansion

Assume \(\tau\to\infty\) and \(\tau=o(L)\), so \(k=xe^{-\tau}\). Fix any \(0<\xi<1\), and set \(a_+=L+(1+\xi)\sqrt{2L\tau}\). Equation (5) with \(z=a_+/L\) shows that the number of integers having \(\omega>a_+\) is at most \(x\exp(-(1+\xi)^2\tau+o(\tau))=o(k)\), using \(I(1+v)=v^2/2+O(v^3)\). For this argument retain \(O(1)\) uniformly in (5).

Set now \(W=100(\tau+\log L)\), \(y=\exp(e^W)\), take \(p_0=10\), and let \(P\) be as before. Then \(W=o(L)\) so \(W\log y=o(\log x)\), and \(W\to\infty\). Equation (3) with \(t=1/2\) gives \(o(k)\) elements with \(\omega_P<W/2\), because \(\tfrac12-\tfrac12\log2>0.15\). Thus \(A'\) of size at least \(k/2\) remains, with \(\omega(a)\le a_+\) and \(\Omega_P(a)\ge W/2\).

This time take all multipliers \(b\le y\) with \(0.9W\le\omega_P(b)\le1.1W\). By normal order of \(\omega(b)\), their number is \((1-o(1))y\), since \(b\le y\) has no prime \(>y\) and excluding primes at most \(10\) changes the count by at most four. Thus \(\omega(b)\le1.1W+4\), and \(\Omega_P(b)\ge0.9W\). The products \(ab\le xy\) all have \(\Omega_P\ge1.4W\). By (4) at \(z=1.4\), the total pool has size \(O(xy e^{-I(1.4)W})\), with \(I(1.4)>0.07\). Some product therefore has \(\gg \exp(I(1.4)W-\tau)\gg L^2\) distinct divisors from \(A'\); its prime support is at most \(a_++1.1W+4\). As in §3 we can pad to the common integer ceiling. Since \(W=o(\sqrt{L\tau})\), this proves
\(f(k,x)\le L+(1+\xi+o(1))\sqrt{2L\tau}\).

For the lower bound let \(a_-=L+(1-\xi)\sqrt{2L\tau}\). The Sathe–Selberg estimate cited above and Stirling give uniformly for integers \(j/L\to1\)
\[
 x^{-1}\#\{a\le x:\omega(a)=j\}
 \asymp L^{-1/2}\exp(-L I(j/L)).
\]
Sum this for \(\lceil a_-\rceil\le j\le\lceil a_-\rceil+\lfloor\sqrt{L/\tau}\rfloor\). For these \(j\), \(L I(j/L)=(1-\xi)^2\tau+o(\tau)\) uniformly, because the additional displacement changes the rate by \(O(1)\). The prefactor of the sum is of order \(\tau^{-1/2}=\exp(o(\tau))\). The resulting count is \(x\exp(-(1-\xi)^2\tau+o(\tau))>k\) for large \(x\). Choose the set from integers with \(\omega(a)\ge a_-\); no smaller prime support can contain one. Letting \(\xi\downarrow0\) proves (2).

## Finite checks (not used by the proof)

Exact rational checks of the even Bonferroni bounds and the next-term bound verified 144 small parameter combinations. The completely additive prime-power convolution underlying (4) was independently checked through 1999 with three tracked primes.
