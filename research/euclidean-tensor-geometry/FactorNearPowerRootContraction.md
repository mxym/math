# Integer-root contraction for an unbalanced near-power promise

This note concerns an expressly restricted family of products of two odd primes. Both primes grow as positive powers of the product, their ratio tends to infinity, and no shifts or factor residues are given to the reconstruction. The input is a single integer. The family is sparse, and no general-input factorization result is asserted.

## Promise and result

Use the constants
\[
u=\frac4{13},\quad v=\frac9{13},\quad
\theta=\frac{21}{40},\quad \Delta=1-\theta,\quad
\rho=\frac{41}{80}.
\]
Given \(N\), set \(n=\lfloor\log_2 N\rfloor\) and \(Y=2^n\). Two choices of exponent are considered separately: a fixed integer \(k\ge7\), or, for \(n\ge2\),
\[
k=k(n)=\max\!\left(7,\left\lfloor\frac{n}{\lfloor\log_2 n\rfloor^2}\right\rfloor\right).
\]
The promise is that \(N=pq\), with distinct odd primes, and there are positive integers \(a,b\) and centers \(A=a^k\), \(B=b^k\) such that
\[
\frac{11}{10}Y^u\le A\le\frac65Y^u,\qquad
\frac{11}{10}Y^v\le B\le\frac65Y^v,
\]
\[
A^\rho<p-A\le A^\theta,\qquad B^\rho<q-B\le B^\theta.
\tag{1}
\]
In particular \(p\asymp N^u\), \(q\asymp N^v\); neither is polylogarithmic in \(N\), and they are not a close prime pair. The stricter positive lower shift distinguishes this family from the same-center small shifts of square-root size; the reconstruction only needs the upper shift bounds and nonnegative shifts.

For either choice of \(k\), the family contains
\[
\asymp \frac{Y^{\theta+1/k}}{k^2(\log Y)^2}
\tag{2}
\]
distinct products in every sufficiently large dyadic window \([Y,2Y)\). The counting constants are uniform in \(k\) as long as \(k\ge7\) and \(Y^{u/k}/k\) tends to infinity. On this promise a deterministic finite procedure takes \(N\) alone and returns its prime factors in \(N^{1/(5k)}\operatorname{poly}(n)\) bit operations using a classical factoring theorem on a smaller integer. An elementary version using division instead takes \(N^{1/(2k)}\operatorname{poly}(n)\). For the displayed growing \(k(n)\) both bounds are \(\exp(O((\log\log N)^2))\).

## Two uniform rounding identities

Write \(p=A(1+x)\), \(q=B(1+y)\) with \(0\le x\le A^{-\Delta}\), \(0\le y\le B^{-\Delta}\). Their product gives \(N=(ab)^k(1+r)\) with \(r=x+y+xy=O(Y^{-u\Delta})\) and a constant independent of \(k\). By concavity,
\[
0\le N^{1/k}-ab
\le \frac{ab}{k}\,r
=O\!\left(\frac{Y^{1/k-u\Delta}}{k}\right)
=O(Y^{-3/910})
\]
uniformly for \(k\ge7\), since \(u\Delta=19/130\) and \(1/7-19/130=-3/910\). The estimate uses \(ab\le((6/5)^2Y)^{1/k}\). Thus for large \(Y\) the exact integer \(M=\lfloor N^{1/k}\rfloor\) equals \(ab\). In the other direction, the larger prime's center gives
\[
0\le \frac{N}{b^k}-p=p\,y
=O(Y^{u-v\Delta})=O(Y^{-11/520}).
\]
This yields \(\lfloor N/b^k\rfloor=p\). The asymmetry is essential to this second estimate: the analogous bound using the smaller prime's center to estimate \(q\) need not be less than one.

It follows that the positive divisor list of \(M\) includes a witness \(b\) whose associated quotient identifies a true nontrivial factor. Integer root, powering and quotient rounding can all be done by exact integer arithmetic in time polynomial in \(n\) per operation or candidate; there is no real-number precision assumption. To obtain the stronger time bound, factor \(M\) using [Harvey–Hittmeir, *A log-log speedup for exponent one-fifth deterministic integer factorisation*](https://doi.org/10.1090/mcom/3708), whose time is \(M^{1/5}\operatorname{poly}(\log M)\). Enumerating the divisors from the complete factorization takes \(\tau(M)\operatorname{poly}(\log M)\) operations, where for each fixed \(\eta>0\) the elementary bound \(\tau(M)=O_\eta(M^\eta)\) applies. Taking a fixed \(\eta<1/5\) and \(M\le N^{1/k}\) proves the stated time. For the elementary alternative, divisors up to \(\sqrt M\) and their complementary divisors give the whole list in \(M^{1/2}\operatorname{poly}(n)\) time. When \(k=k(n)\), the bit length of \(M\) is \(O(n/k)=O((\log n)^2)\).

The procedure does not need to decide whether the promise holds. It checks a proposed factor is strictly between \(1\) and \(N\) and divides \(N\), with primality checks if a certified pair of primes is desired. The guarantee of finding such a pair applies only under (1). Outside the promise it may fail to find a factor; this failure is not a primality certificate or a promise-membership decision.

## Unconditional supply with uniform constants

Fix an integer \(n\) first and form \(Y=2^n\) and \(k\). For each \(\lambda\in\{u,v\}\), the bases whose \(k\)-th powers are permitted centers form an interval of length
\[
Y^{\lambda/k}\left((6/5)^{1/k}-(11/10)^{1/k}\right)
\asymp Y^{\lambda/k}/k .
\]
The constants in the comparison are uniform for \(k\ge7\) by the mean-value theorem applied to the exponential. The integer count differs from this length by at most two. It has the asserted order when \(Y^{u/k}/k\to\infty\). This is immediate for fixed \(k\); for \(k(n)\), put \(\ell=\lfloor\log_2 n\rfloor\). Eventually \(k=\lfloor n/\ell^2\rfloor\), giving the lower bound \(Y^{u/k}/k\ge 2^{u\ell^2}/n\to\infty\).

For each large center \(W=c^k\), count primes between \(W+W^\rho\) and \(W+W^\theta\). [Baker–Harman–Pintz, *The difference between consecutive primes, II*](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf), p. 561, proves the forward-interval quantitative lower bound of \((9/100)W^\theta/\log W\) on the number of primes in \((W,W+W^\theta]\) for sufficiently large \(W\). At most \(W^\rho+1=o(W^\theta/\log W)\) integers are dropped at the lower end. [Montgomery–Vaughan, *The large sieve*, Theorem 2, (1.10)](https://doi.org/10.1112/S0025579300004708) with modulus one gives the upper bound \(2 W^\theta/\log(W^\theta)\). Thus each retained prime interval has \(\asymp W^\theta/\log W\) primes with absolute constants. The estimates are uniform in the permitted centers and do not apply a fixed-\(k\) asymptotic with \(k\) replaced formally by \(k(n)\): the threshold of the prime theorem applies to \(W\), which is at least \((11/10)Y^u\) throughout the construction.

For neighboring bases \(c,c+1\), the gap of their centers is at least \(kc^{k-1}\), exceeding \(c^{k\theta}\) whenever \(k\ge7\) and \(c\ge2\), because \(k(1-\theta)-1>0\). Hence the prime intervals counted at each of the two scales are pairwise disjoint. Multiplying the base count by the prime count per center gives, at the scale \(\lambda\), exactly order \(Y^{\lambda/k+\lambda\theta}/(k\log Y)\) possible primes. The two scales are disjoint for large \(n\), so different ordered choices give different products by uniqueness of prime factorization. Their products have \(N/Y\ge(11/10)^2>1\) and \(N/Y\le(6/5)^2(1+O(Y^{-u\Delta}))<2\), uniformly. Thus the input's bit-length parameter really is the \(n\) fixed at the start, so the varying exponent is self-consistent. Multiplying the two counts proves (2).

For growing \(k(n)\) the count in (2) is \(Y^{\theta+o(1)}\), not a positive proportion of two-prime products from the corresponding factor-size boxes. The quasi-polynomial time in input length is a promise result on that sparse family only.

## Arithmetic audit and earlier work

A finite exact-integer audit used the lower, middle and upper integer bases in both center intervals, and the five respective offset multiples \(0,1/4,2/4,3/4,1\) of the maximum allowed upper shift, rounded down to an integer. It verified the two rounding identities, nonoverlap of neighboring intervals, and the input bit-length window in 1,800 synthetic cases over \((n,k)=(256,7),(512,7),(1024,7),(1024,10),(2048,7),(2048,16),(4096,7),(4096,28)\). The inputs for this arithmetic check are not assumed prime. The theorem's prime supply is proved separately above.

Near-power factor shape and comparisons of an aggregate power with \(\sqrt N\) have earlier literature. For example, [Ghafar–Ariffin–Asbullah (2019), Algorithm 1](https://qsj-waf.upm.edu.my/fullpaper/2019-August-13%28S%29/Ghafar%2C%20A.%20H.%20A.-111-125.pdf) takes both shifts and the exponent as inputs; [Ruzai et al. (2022), §3](https://www.mdpi.com/2073-8994/14/9/1898) and [Payne et al. (2026), Theorem 2 and Algorithm 1](https://doi.org/10.3934/math.2026201) analyze comparable bases and smaller shifts, with the displayed algorithms again using the shifts. This note does not claim priority for near-power proximity, for the general factoring theorem used on \(M\), or for the elementary asymptotic ingredients. Its scope is the unbalanced, shift-free contraction through an exactly rounded integer \(k\)-th root, with a uniform unconditional prime count including one varying exponent regime.
