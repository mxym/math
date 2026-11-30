# Selecting one separating auxiliary prime on a density-one set

This is a statement about **residue-class separation**, not an algorithm that recovers a factor. For an integer \(N\), it selects one small prime and certifies a restriction on the residue classes that the unknown factors can occupy. No factor, factor count, randomness, or zero hypothesis is supplied.

## Theorem

Let \(L=\lfloor\log_2N\rfloor+1\), \(M=8\lceil\log_2(L+1)\rceil\), and \(m=\prod_{r\le M,\ r\text{ prime}}r\). From \(N\) alone a deterministic computation of worst-case bit cost \(\operatorname{poly}(L)\) either returns failure or selects a prime \(\ell=\operatorname{poly}(L)\) with \(\ell\equiv1\pmod m\). On success, \(\ell\nmid N\) and the class of \(N\) in the order-\(m\) cyclic group
\[
Q_\ell=\mathbb F_\ell^*/(\mathbb F_\ell^*)^m
\]
has order exactly \(m\). Both properties can be verified without any factor of \(N\).

Here is the restriction forced by a successful certificate. Take the prime factors of \(N\) with multiplicity and group them by their classes in \(Q_\ell\); write the positive multiplicities of the occupied classes as \(b_1,\ldots,b_s\). Then
\[
\gcd(\gcd(b_1,\ldots,b_s),m)=1. \tag{1}
\]
In particular, if \(2\le\Omega(N)\le M\), where \(\Omega\) counts prime factors with multiplicity, then \(\gcd(b_1,\ldots,b_s)=1\) and at least two classes are occupied. The test does not need to know or verify \(\Omega(N)\); (1) itself holds on every success.

For \(L\)-bit integers, the fraction of failures is
\(O(\exp(-c(\log L)^2))\) with an absolute \(c>0\).
Also \(\Omega(N)>M\) holds for \(O(L^{-4})\) of the block. Thus for a density-one set of composites a single selected prime certifies that two prime factors belong to distinct classes. Among balanced products of two distinct primes the exceptional fraction for this separation is \(O(\exp(-c'(\log L)^2))\) as well.

Neither the class counts \(b_i\) nor their memberships are outputs. In particular this does **not** give a proper divisor, a polynomial-time factoring result, an application to a specific system, or any bound on the time to recover class members from \(N\).

## 1. Selectivity from one observable order

Since \(\ell\equiv1\pmod m\), the quotient has order \(m\). For a nonzero residue \(N\bmod\ell\), the class has order \(m\) precisely when
\[
N^{(\ell-1)/r}\not\equiv1\pmod\ell
\quad\text{for every prime }r\le M. \tag{2}
\]
For example, writing \(N=g^a\) for a generator \(g\) shows the test excludes exactly divisibility of \(a\) by any \(r\mid m\). Finding a generator is not part of the test. Group the unknown prime factors by their classes \(c_i\) in this quotient. The class of \(N\) is the product of the \(c_i^{b_i}\). If a divisor \(d\) of \(m\) and of all the \(b_i\) were greater than \(1\), this product would be a \(d\)-th power and have order at most \(m/d\); this proves (1). When \(2\le\Omega(N)\le M\), every prime divisor of a nontrivial common multiplicity would be at most \(M\), so no such common divisor exists. One occupied class would have multiplicity \(\Omega(N)>1\), a contradiction.

## 2. Deterministic construction and worst-case bit cost

Set \(K=M^3\), and take a prime \(h\) between \(K\) and \(2K\), found by enumeration and trial division (Bertrand's postulate). Since \(h>M\), we have \(\gcd(h,m)=1\). For \(j=1,\ldots,K\) use the Chinese remainder theorem to specify
\[
 a_j\equiv1\pmod m,\qquad a_j\equiv j\pmod h.
\]
These are unit classes modulo \(mh\). Find the first prime \(\ell_j\) in each by enumerating its positive candidates; the primes are pairwise distinct because of their different residues modulo \(h\). The effective [least-prime bound of Linnik, as in Xylouris, introduction](https://www.impan.pl/shop/publication/transaction/download/product/83078) bounds each \(\ell_j\) by \(C(mh)^A\) for absolute fixed \(C,A\). This step does not assume a zero hypothesis. An explicit value of the exponent is not required, since enumeration can stop at the first prime and the theorem supplies the uniform bound.

The elementary Chebyshev estimate \(\sum_{r\le M,\ r\ {\rm prime}}\log r=O(M)\) follows by bounding the product of primes in each dyadic interval \((z,2z]\) by \(\binom{2z}{z}\) at integer powers of two. Hence \(m=\exp(O(M))=L^{O(1)}\), as are the numerical bounds on \(\ell_j\). Each prime search and primality check is bit-polynomial in \(L\) even by trial division; these are searches for auxiliary primes, **not** trials for a divisor of \(N\). The number of classes is \(K=(\log L)^{O(1)}\). Test (2) on the resulting primes and return the first success, or failure if none passes. Reduction of \(N\) and modular powers have polynomial bit cost. This proves the claimed worst-case cost including construction rather than assuming any list of auxiliary primes is given.

## 3. Natural density, including balanced two-prime inputs

In the full residue set modulo a selected \(\ell_j\), the fraction of residues meeting the test is
\[
 \rho_j=\frac{\ell_j-1}{\ell_j}\frac{\varphi(m)}m\ge\frac1{2M}.
\]
Indeed all order-\(m\) classes have the same number of lifts, and
\(\prod_{r\le M,\ r\ {\rm prime}}(1-1/r)\ge\prod_{u=2}^{M}(1-1/u)=1/M\).
The tests across different primes are independent for uniform residues modulo \(P=\prod_j\ell_j\), by CRT. The fraction of residues in a full period on which all tests fail is therefore at most \(\exp(-K/(2M))=\exp(-M^2/2)\). The list depends only on \(L\). In the interval \([2^{L-1},2^L)\) the additional fraction from an incomplete period is at most \(P/2^{L-1}\); here \(\log P=O(K\log L)=O((\log L)^4)=o(L)\). Combining the two proves the stated block error.

For completeness one can bound the large-\(\Omega\) exception with elementary positive moments. With \(z=3/2\), write \(z^{\Omega}=1*g\) under Dirichlet convolution, where \(g(r^i)=(z-1)z^{i-1}\ge0\) for prime powers \(r^i\), and \(g\) is multiplicative. Then
\[
\sum_{n\le X}z^{\Omega(n)}
\le X\prod_{r\le X,\ r\ \mathrm{prime}}\left(1+\frac{z-1}{r-z}\right).
\]
The log of the product is at most \((z-1)\sum_{r\le X}1/r+O(1)\). Even without the precise Mertens estimate,
\(\sum_{r\le X}1/r\le\log\log X+\log\log\log X+O(1)\):
take \(s=1+(\log X\log\log X)^{-1}\), bound the sum by \(e^{1/\log\log X}\sum_r r^{-s}\), and use \(\sum_r r^{-s}\le\log\zeta(s)\le\log(1+1/(s-1))\). Markov's inequality at \(X=2^L\) bounds the dyadic-block exceptional fraction by \(O(L^{1/2}(\log L)^{1/2}(3/2)^{-M})=O(L^{-4})\), as claimed. This is consistent with the classical [Hardy–Ramanujan normal order](https://ramanujan.sirinudi.org/Volumes/published/ram35.html).

For balanced products \(pq\) of distinct primes in the dyadic block, \(\Omega(N)=2\) and the \(\Omega\) exception is absent. There are \(\gg2^L/L^2\) such products: the prime number theorem gives \(\gg2^{L/2}/L\) primes in \([0.8\cdot2^{L/2},0.9\cdot2^{L/2}]\), and any pair is within the block and has ratio less than \(2\). Unique factorization counts different unordered pairs separately. Thus the bound for CRT failures on *all* integers remains superpolynomially small as a fraction of these balanced products. No equidistribution of their prime factors modulo a growing auxiliary prime is assumed. The dyadic-block estimates also imply the indicated natural-density statements by summing blocks.

## 4. Scope and checks

The construction gives one actually chosen, publicly checkable prime, valid for all hypothetical factor counts up to \(M\), not one unchosen index per unknown prime count. It is not a polynomial-time algorithm for finding a prime with this property on **every** input; for example a perfect power can be incompatible with (2). No step finds the individual factor labels. The inference from distinct classes to an actual split is not known here. No multiplicative-group computation modulo \(N\) is made. All tests (2) take place in the small prime fields \(\mathbb F_{\ell_j}\).

For an arithmetic example using the scaled parameter \(M=3\), \(N=12\) and \(\ell=31\) satisfy (2) with \(m=6\). Under the map \(x\mapsto x^5\) in \(\mathbb F_{31}^*\), the labels of its factors \(2,2,3\) are \(1,1,26\); the counts \(2,1\) have gcd one. In exact synthetic checks, the joint CRT count was verified over all \(1{,}729\) cells for \(m=6\) and \(\ell=7,13,19\) (585 failures); another \(19{,}995\) scaled checks with \(2\le N\le4{,}000\) and \(M\in\{2,3,5,7,11\}\) gave \(14{,}379\) certificates whose label-count consequence was checked with independently known test factorizations. The asymptotic proof does not depend on these finite examples.

Linnik's theorem, the classical positive-moment bounds for prime-factor counts, and the group-theoretic implication in §1 are standard ingredients. The point is simultaneous small-prime selection for all small hypothetical factor counts together with a rigorous natural-density and bit-cost guarantee. The earlier [conditional short-period multiplier menu](schoof-multiplier-sparse-period-menu.md) uses different quadratic characters and a short-period promise; no such factoring inference is asserted here. This note is an intermediate result, not a solution of integer factorization.
