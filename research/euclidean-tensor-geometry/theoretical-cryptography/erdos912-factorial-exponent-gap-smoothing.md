# An almost-everywhere reduction of factorial exponent counts to individual prime gaps

Research note, 1 December 2026. Author checked. Let \(h(n)\) count the distinct positive prime exponents in \(n!\), and for each prime \(p\) let \(p^+\) be the following prime. Define the convergent, deterministic gap sum
\[
 B(x)=\sum_{p}\min\left(1,\frac{x(p^+-p)}{pp^+}\right).
\]
There is an absolute \(C\) such that all but \(O(X^{13/16}(\log X)^{9/2})\) integers \(X\le n\le2X\) satisfy
\[
 |h(n)-B(n)|\le C X^{7/16}/\sqrt{\log X}.
 \tag{1}
\]
This estimate is unconditional. If, in addition, the empirical distribution over primes \(p\le x\) of \(g_p=(p^+-p)/\log p\) has a weak probability limit \(\nu\), then for a density-one set of \(n\)
\[
 \frac{h(n)}{\sqrt{n/\log n}}\longrightarrow 2\sqrt2\int_0^\infty \sqrt g\,d\nu(g).
 \tag{2}
\]
For a mean-one exponential limit this is \(\sqrt{2\pi}\). The proof does not assume a joint law of adjacent prime gaps, a Poisson occupancy law in the intervals \( (n/(j+1),n/j]\), or an unproved uniform prime number theorem at that scale. It does not prove the pointwise asymptotic in [Erdős Problem 912](https://www.erdosproblems.com/912), nor does it prove the weak convergence hypothesis.

The comparison \(h(n)\asymp\sqrt{n/\log n}\) comes from [Erdős and Selfridge, §I of Erdős's 1982 paper](https://renyi.hu/~p_erdos/1982-08.pdf). The exact floor-set identity is [Heyman and Miraj, proof of Theorem 2](https://arxiv.org/html/2309.16072v4#S3) and is recalled below. The exponential-model constant was already predicted from an occupancy interpretation, e.g. [Sawin's 2022 argument](https://mathoverflow.net/questions/413332/distinct-exponents-in-the-factorization-of-the-factorial-a-problem-of-erd%C5%91s/413344) and [Tao on the problem's discussion thread](https://www.erdosproblems.com/forum/thread/912). [Banks, *On ratios of consecutive prime gaps*, equation (1)](https://math.colgate.edu/~integers/x50/x50.pdf) formulates the marginal prime-gap law and discusses Gallagher's conditional work. The new reduction concerns actual integers and the unconditional error in (1), with only a marginal gap law needed for (2).

The separate [step-count note](./erdos912-factorial-exponent-matching-variation.md) proves matching unconditional bounds for the number of one-step changes.

## 1. Exact drop identity

Write \(e_n(p)=\sum_{j\ge1}\lfloor n/p^j\rfloor\). For \(p>\sqrt n\) this equals \(\lfloor n/p\rfloor\). The exponents for primes \(p\le\sqrt n\) are distinct and strictly larger than the first exponent above \(\sqrt n\). In fact, the corresponding floor quotients already have this separation: for \(u=\lfloor\sqrt n\rfloor\), the values \(\lfloor n/j\rfloor\) decrease strictly for \(1\le j\le u+1\). For \(1\le j<u\), the real difference \(n/(j(j+1))\) is at least one. For \(j=u\), split at \(n=u(u+1)\). The floor pair is respectively at least \(u\) versus at most \(u-1\), or at least \(u+1\) versus at most \(u\). The higher Legendre terms are themselves nonincreasing as \(p\) increases. Consequently the cardinality \(h(n)\) can be counted using just floor quotients, as asserted by Heyman and Miraj.

These floor quotients are nonincreasing along the primes and are eventually zero. Thus the count of distinct positive ones is exactly the count of strict drops along consecutive primes (including the last drop to zero). Put
\[
 D_p=(p^+-p)/(pp^+)=1/p-1/p^+,\qquad
 \tau_p=1/D_p .
\]
If \(nD_p\ge1\), the floor difference is positive and contributes one. If \(nD_p<1\), the difference is \(0\) or \(1\), and equals \(nD_p+\{n/p^+\}-\{n/p\}\). Therefore, for all \(n\ge1\),
\[
 h(n)-B(n)=
 \sum_{\substack{p\ {\rm prime}\\n<\tau_p}}(\{n/p^+\}-\{n/p\}).
 \tag{3}
\]
The defining sum \(B(n)\) converges since \(\sum_p D_p=1/2\) by telescoping. The series in (3) also converges: beyond \(p>n\) all the summands equal \(-n D_p\). At equality \(nD_p=1\) the two terms already agree, so the strict inequality in (3) is correct.

## 2. Unconditional mean-square comparison on a truncated band

Let \(Y=\sqrt{X\log X}\), \(K=\sqrt{X/\log X}\), \(\gamma=1/16\), and take \(P_0=YX^{-\gamma}\), \(P_1=YX^\gamma\). For \(X\le n\le2X\), the part with \(p<P_0\) contributes \(O(\pi(P_0))=O(KX^{-\gamma})\) to the difference in (3), since each drop and each term of \(B(n)\) is between zero and one. For the part with \(p>P_1\), both the drops and the terms of \(B(n)\) sum to at most \(n/P_1=O(KX^{-\gamma})\). For the drops, compare each indicator with the nonnegative integer floor difference, then telescope. For \(B(n)\), compare with \(nD_p\) and telescope. The prime number theorem or Chebyshev's bound suffices for the stated \(\pi(P_0)\) estimate, since \(\log P_0\asymp\log X\).

For \(p\) in the remaining band set
\[
 A_p(n)=\{n/p\}-(p-1)/(2p),\qquad E_p(n)=A_{p^+}(n)-A_p(n).
\]
The removed means contribute at most \(\tfrac12\sum_p D_p=1/4\), even for any irregular subset of the primes. Sort the \(m\) prime pairs in the band by \(\tau_p\) in nonincreasing order, ties arbitrary. For each \(n\), the retained terms in (3) form a prefix of this fixed order. We will bound the largest of all such prefix sums in mean square.

Each \(A_p(n)\) is a centered function of \(n\bmod p\) with a Fourier expansion in \(e(an/p)\), \(1\le a<p\). By Parseval, the coefficients have squared norm at most one. All denominators involved are prime and at most \(2P_1+O(1)\), by Bertrand's postulate for the last successor. Reduced frequencies from distinct denominators are distinct, and their spacing on the circle is \(\gg P_1^{-2}\). For any block \(I\) of \(b\) pairs, summing \(E_p(n)\) over \(I\) gives a linear combination of at most \(2b\) different \(A_p(n)\)'s with coefficients in \(\{-1,0,1\}\). Indeed, any prime occurs at most once as a left endpoint and once as a right endpoint, with opposite signs. Thus the Fourier coefficient norm squared for the block is at most \(2b\).

Here a simple separated-frequency bound suffices, without the sharp large-sieve constant. For \(J\) frequencies at least \(\delta\) apart on the circle, expanding the square and bounding the geometric series gives
\[
 \sum_{X\le n\le2X}\left|\sum_{\theta}c_\theta e(n\theta)\right|^2
 \ll (X+\delta^{-1}\log(2J))\sum_\theta |c_\theta|^2.
\]
For clarity, for each fixed \(\theta\), the row sum of the off-diagonal kernels \(\min(2X,\|\theta-\phi\|^{-1})\) is \(O(\delta^{-1}\log(2J))\): the successive distances in either circular direction are at least \(j\delta\). Apply \(2|c_\theta c_\phi|\le |c_\theta|^2+|c_\phi|^2\). Here \(J=O(P_1^2)\), so the block sum has mean-square total \(O((X+P_1^2\log(2P_1))b)\) on the integer \(n\)-interval.

Pad the list of pairs with zeros to the next power of two. Every prefix is a union of at most one dyadic block at each scale. Cauchy–Schwarz bounds its square by the number of scales times the sum of the squared block sums; replacing used blocks by all dyadic blocks gives a pointwise upper bound for the maximum. At each scale the nonzero block sizes add to \(m\). Thus
\[
 \sum_{X\le n\le2X}\max_{j\le m}\left|\sum_{i\le j}E_{p_i}(n)\right|^2
 \ll (\log(2m))^2 (X+P_1^2\log(2P_1))m
 \ll X^{1+3\gamma}K(\log X)^4.
 \tag{4}
\]
Used here is \(m\ll P_1/\log P_1\ll KX^\gamma\). Empty prime lists can simply be omitted. Markov's inequality applied at error \(KX^{-\gamma}\) gives at most
\[
 O\!\left(X^{1+5\gamma}(\log X)^4/K\right)
 = O\!\left(X^{13/16}(\log X)^{9/2}\right)
\]
exceptions. Add the deterministic tails and the bounded mean correction to obtain (1). Summing dyadically gives an exceptional set of natural density zero on which no approximation is asserted.

## 3. Transfer of a marginal prime-gap law

Assume the weak limit \(\nu\) stated above. For large \(x\) again write \(Y=\sqrt{x\log x}\), \(K=\sqrt{x/\log x}\). Fix \(0<\eta<1<B_0\), and first restrict \(B(x)\) to \(\eta Y\le p\le B_0Y\). As above the two tails have bounds \(O(\eta K)\) and \(O(K/B_0)\) with absolute implied constants in the limit (and the tails are nonnegative).

On the fixed band, \(u=p/Y\) and \(g=g_p\) give
\[
 \frac{x(p^+-p)}{pp^+}
 =\frac{g}{u^2}\,\frac{\log p}{\log x}\,\frac p{p^+}.
\]
The prime number theorem implies \(p^+/p\to1\) uniformly as the minimum prime in the band tends to infinity: for each fixed \(\epsilon>0\), \((t,(1+\epsilon)t]\) contains a prime for every sufficiently large \(t\). Also \(\log p/\log x\to1/2\) uniformly on the band. After clipping at \(1\), the summand is uniformly \(o(1)\) away from \(f(u,g)=\min(1,g/(2u^2))\), even for large \(g\). This is bounded and continuous in \(g\) and uniformly Lipschitz in \(u\) on the band (the derivative on the unclipped part is bounded by \(2/u\)). The empirical weak limit for all primes up to \(t\), by taking differences of those prime sums at fixed multiples of \(Y\), gives the same law for every fixed interval in \(u\), with prime weight \((Y/\log Y)\,du\). A Riemann partition in \(u\) and \(Y/\log Y\sim2K\) now give the normalized band limit
\[
 2\int_\eta^{B_0}\int_0^\infty f(u,g)\,d\nu(g)\,du .
\]
By the unconditional tail estimates, we can send \(\eta\downarrow0\) and \(B_0\uparrow\infty\), and by Tonelli the resulting limit equals \(2\sqrt2\int\sqrt g\,d\nu(g)\), since \(\int_0^\infty\min(1,g/(2u^2))\,du=\sqrt{2g}\). This proves the asserted asymptotic for \(B(x)\), with a finite constant by the same tail bounds. The constant is positive: otherwise \(\nu\) is a point mass at zero and (1) would contradict the unconditional Erdős–Selfridge lower bound for \(h(n)\). Finally (1) transfers the limit to \(h(n)\) outside a single density-zero set. If \(\nu\) is mean-one exponential, \(\int\sqrt g\,d\nu(g)=\Gamma(3/2)=\sqrt\pi/2\).

## Finite checks (not used by the proof)

Direct Legendre valuation sets and floor-quotient sets give equal cardinalities on all \(1\le n\le3500\). On 581 of these \(n\) (all \(n\le500\) and then multiples of 37), exact rational summation checked (3), with the infinite tail telescoped beyond the first prime \(>n\); the centered-mean correction also lay in \([0,1/4]\) in every case.
