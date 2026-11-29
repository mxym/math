# Beatty common divisors on a growing band of semiprimes

This note concerns distinct-prime products and counts exactly when a simple arithmetic function equals their smaller prime. Unlike the earlier [rough-index theorem at nearly square-root size](https://github.com/mxym/math/blob/6489b5453f702d31cbea94f072bd367e2629cb90/research/euclidean-tensor-geometry/theoretical-cryptography/beatty-common-divisors-square-root-scale.md), it proves both factors are prime on the counted set. The price is a smaller band and a sparse proportion even among the semiprimes in that band.

Put
\[
G(N)=\gcd(N,\lfloor\sqrt2\,N\rfloor).
\]
Fix \(0<\beta<1/5\), and let \(Y=X^\beta\). Define
\[
\mathcal S(X,Y)=
\{\,N=pq\in[X,2X):p,q\ {\rm prime},\quad Y<p\le2Y,\quad p<q\,\}.
\]
Then, as \(X\to\infty\),
\[
\begin{split}
\#\{N\in\mathcal S(X,Y):G(N)=p\}
 &\sim \frac{X}{2Y\log Y\log(X/Y)},\\
\#\mathcal S(X,Y)
 &\sim \frac{(\log 2) X}{\log Y\log(X/Y)}.                       \tag{1}
\end{split}
\]
In particular the proportion having \(G(N)=p\) is asymptotic to \(1/(2Y\log 2)\). For large enough \(X\), all the remaining semiprimes in this band have \(G(N)=1\).

## 1. Exact correspondence

For any positive integers \(p,q\), writing the integer and fractional parts of \(\sqrt2\,q\) shows that
\[
p\mid \lfloor\sqrt2\,p q\rfloor
\quad\Longleftrightarrow\quad
0\le\{\sqrt2\,q\}<1/p.                                         \tag{2}
\]
For completeness, the size cap \(G(N)^2<2\sqrt2\,N\) follows by writing \(N=G(N)t\), \(\lfloor\sqrt2\,N\rfloor=G(N)b\). Then
\[
\frac{1}{G(N)}>\sqrt2\,t-b
=\frac{2t^2-b^2}{\sqrt2\,t+b}
>\frac1{2\sqrt2\,t}.
\]
The numerator is a positive integer, and the denominator is strictly below \(2\sqrt2\,t\). Uniformly for \(N=pq\in\mathcal S(X,Y)\), \(q\gg X/Y\gg\sqrt X\) and hence \(q>G(N)\) for large \(X\). As \(N\) has only the two distinct prime factors \(p,q\), (2) now characterizes exactly \(G(N)=p\).

## 2. Prime rotation in a uniformly shrinking arc

Use [Vaughan, *On the distribution of αp modulo 1*, Corollary 2.2, equation (5)](https://doi.org/10.1112/S0025579300009025), with the [author-hosted full text](https://personal.science.psu.edu/rcv4/personal/Publications/on_the_distribution_of_p_modulo_1.pdf). For an interval of length \(\delta\) contained in \([0,1]\), it bounds the absolute deviation between the number of primes \(q\le T\) with \(\{\alpha q\}\) in that interval and \(\delta\pi(T)\). Given a reduced \(a/r\) with \(|\alpha-a/r|\le r^{-2}\), the bound is
\[
O_\varepsilon\left(
 \mathcal L^8\{Tr^{-1/2}+T^{3/4}+(\delta T r)^{1/2}\}
 + \delta^{2/5}T^{4/5}(Tr/\delta)^\varepsilon
\right),\qquad \mathcal L=\log(2Tr/\delta).
\]
We use this uniform interval estimate, not merely an assertion of density for a fixed interval or an infinite-subsequence approximation theorem.

For \(\alpha=\sqrt2\), the convergent denominators have bounded consecutive ratio (its continued fraction is \([1;2,2,\ldots]\)). Thus a convergent with \(r\asymp\sqrt T\) works for every \(T\). Let \(\xi=\beta/(1-\beta)<1/4\). In the application \(T=X/p\) or \(2X/p\) and \(\delta=1/p\), so \(\delta\asymp T^{-\xi}\) uniformly over \(Y<p\le2Y\). The first bracket contributes \(O(T^{3/4}\log^8 T)=o(\delta T/\log T)\). The exponent of \(T\) in the last term is
\[
4/5-2\xi/5+\varepsilon(3/2+\xi).
\]
Taking \(\varepsilon=1/100\), its difference from the desired main exponent \(1-\xi\) is at most \(-1/5+3/20+7/400<0\). The last term is therefore also \(o(\delta T/\log T)\), uniformly in the prime band. Subtract the estimates at the two \(T\) endpoints and apply the prime number theorem. Endpoint conventions cost at most two, which is negligible on this scale. We obtain
\[
\#\{q\ {\rm prime}:X/p\le q<2X/p,\ \{\sqrt2\,q\}<1/p\}
=(1+o(1))\frac{X}{p^2\log(X/p)}.                               \tag{3}
\]
Both the index interval and the shrinking fractional-part interval are essential here.

## 3. Sum over the smaller prime and account for bit cost

For sufficiently large \(X\), \(q>p\) uniformly in (3), so each \(N\) corresponds to a unique pair and there is no duplicate summation. Because \(\log(X/p)=\log(X/Y)+O(1)\) on the band, the first assertion of (1) follows from (3) and
\(\sum_{Y<p\le2Y}p^{-2}\sim1/(2Y\log Y)\) by the prime number theorem and partial summation. For the unrestricted count in this band drop the fractional-part constraint in (3), use the prime number theorem for \(q\), and sum \(X/(p\log(X/p))\); the corresponding prime sum is \(\sum_{Y<p\le2Y}p^{-1}\sim(\log 2)/\log Y\). This proves the second assertion.

The quantity \(G(N)\) is defined on the full binary input with no side information. The floor is the integer square root of \(2N^2\). On \(L\)-bit inputs integer square root and gcd take at most \(O(L^3)\) bit operations by elementary arithmetic. For the semiprimes counted in (1), \(G(N)\) equals one prime and the other is the exact quotient. The small prime itself has power size in \(N\), not logarithmic size. This is a distributional statement about a sparse subset of a specific **unbalanced** semiprime band, not a guarantee for arbitrary products of two primes, balanced products, or a worst-case complexity improvement.

The analytic prime-rotation estimate is classical and credited to Vaughan; the statement here is its use with the exact floor divisibility and a growing band of the smaller prime to obtain (1). It does not claim an improvement to prime equidistribution or literature-wide priority.
