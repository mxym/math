# Short-power divisor-sum transcripts for squarefree remainders

This is a deterministic **oracle-budget** result. It does not supply an implementation of the arithmetic oracle, an algorithm from the integer alone, or a worst-case improvement for arbitrary multiplicities. The logarithmic reconstruction is a specialization of Kedlaya's truncated Möbius inversion for cyclic resultants, with a different, common integer denominator for rounding and an explicit precision bound.

## 1. Statement

Write \(\sigma(x)\) for the sum of the positive divisors of \(x\). Let \(N\ge2\) be a binary integer of length \(L=\lfloor\log_2 N\rfloor+1\). Remove the full powers of all primes at most \(L\), leaving \(w\). There is a deterministic polynomial-bit-time procedure, outside its arithmetic oracle, with the following guarantees.

* The procedure always returns a verified complete prime factorization or abstains. It succeeds whenever \(w\) is squarefree, including \(w=1\).
* For \(L\ge5\), let \(T=\lfloor\log_2(L+1)\rfloor\) and \(K=\lceil 12L/T\rceil\). It uses at most \(K-1=O(L/\log L)\) predetermined normalized values \(\sigma(w^j)/w^j\), \(1\le j<K\), each as a dyadic approximation with \(O(L)\) bits and absolute error at most \(2^{-12L}\). Each ordinary divisor-sum argument \(w^j\) has \(O(L^2/\log L)\) binary digits.
* With the abundance predicate in place of ordinary divisor sums, Shunia's Theorem 1.2 supplies these approximations with \(O(L^2/\log L)\) adaptive Boolean queries, each at an integer of \(O(L^4/(\log L)^2)\) binary digits.
* The remainder condition holds on a set of natural density one. Among \(2\le N\le X\) the exceptional set has size \(O(X/\log X)\).

Small \(L\) and \(w=1\) require no queries. Removal of the small prime powers and formation of the query arguments are deterministic; no factor of \(w\), number of prime factors, or certificate of squarefreeness is given. No claim is made that there is an efficient test in advance of whether the stated sufficient condition holds.

## 2. Normalization and acquisition of the finite transcript

Put \(H=L+1\), \(R=\lfloor L/T\rfloor\), and \(\eta=2^{-12L}\). Assume \(L\ge5\) and \(w>1\). Repeated division by the primes up to \(L\) costs polynomially many bit operations, for example using trial primality for those small integers. Let the unknown prime-power components of \(w\) be \(q_i=p_i^{e_i}\) for \(i=1,\ldots,r\). Then \(r\le R\), \(p_i\ge H\), \(T\ge 2\), and \(H^K\ge2^{12L}\). Define \(S_j=\sigma(w^j)/w^j\), with \(S_0=1\). For every \(j\),
\[
 1\le S_j\le\prod_{i=1}^r (1-p_i^{-1})^{-1}
 \le \exp\!\left(\frac{r}{H-1}\right)\le e^{1/T}<2 .
\]
The second estimate uses \(-\log(1-1/p)\le 1/(p-1)\). Use approximations \(\widehat S_j\) of absolute error at most \(\eta\), clamped to \([1,2]\), with \(\widehat S_0=1\).

Set \(\Phi=\varphi(w)\). The exact Euler product holds also outside the squarefree case:
\[
 \frac{\Phi S_{m-1}}{w}
   =\prod_i \bigl(1-p_i^{-1}q_i^{-(m-1)}\bigr)=Q(m).
\]
At \(m=K\), \(0\le1-Q(K)\le r H^{-K}\le L\eta\). Thus
\[
 \left|\frac{w}{\widehat S_{K-1}}-\Phi\right|
 \le w\eta+\frac{w L\eta}{1-L\eta}<\frac12
\]
using \(S_{K-1},\widehat S_{K-1}\ge1\) and \(w<2^L\). Nearest integer gives the exact \(\Phi\) without a separate \(\varphi\)-oracle. Then \(\widehat Q(m)=\Phi\widehat S_{m-1}/w\) differs from \(Q(m)\) by at most \(\eta\). All true \(Q(m)\) belong to \([1/2,1]\), since \(Q(m)\ge1-r/H\). Clamping to this interval therefore preserves the error bound.

## 3. Möbius truncation and integer rounding

Assume now that \(w\) is squarefree. In this case \(Q(m)=\prod_{p\mid w}(1-p^{-m})\). Define \(s_j=\sum_{p\mid w}p^{-j}\) and \(\ell_m=-\log Q(m)\). The logarithm expansion and Möbius inversion on multiples give
\[
 \ell_m=\sum_{k\ge1}\frac{s_{km}}{k},\qquad
 s_m=\sum_{k\ge1}\frac{\mu(k)\ell_{km}}{k}.
\]
Indeed the coefficient of \(s_{hm}\) in the double sum is \(h^{-1}\sum_{k\mid h}\mu(k)\); regrouping is justified by geometric decay since \(s_j\le rH^{-j}\).

Compute \(\widehat\ell_m\) for \(1\le m\le K\) to absolute error \(4\eta\) from the available data. The derivative of \(-\log\) on the clamped interval has absolute value at most 2. On that interval \(-\log v=\sum_{k\ge1}(1-v)^k/k\), whose tail after \(16L\) terms is at most \(2^{-16L}\). The needed partial sum uses rational operations, and rounding to a dyadic with denominator \(2^{12L}\) adds at most \(\eta\). The direct rational calculation has polynomial bit length: the base \(1-v\) has \(O(L)\) bits, the powers reach degree \(16L\), and the integer denominators \(1,\ldots,16L\) have a common multiple of bit length \(O(L\log L)\) even using their product.

For \(1\le m\le R\) form
\[
 \widehat s_m=\sum_{1\le k\le K/m}\frac{\mu(k)\widehat\ell_{km}}{k}.
\]
Here \(\ell_h\le 2rH^{-h}\), so the omitted tail is at most \(2r\sum_{h>K}H^{-h}\le4L\eta\). The error from the retained data is at most \(4K\eta\). In particular \( |\widehat s_m-s_m|\le 4(K+L)\eta<2^{-8L}\), for \(L\ge5\) using \(K\le 6L+1\). Computing \(\mu(k)\) here requires only trial division of integers \(k\le K\).

Use the truncated polynomial ring modulo \(X^{R+1}\) with the norm given by the sum of absolute coefficients. Its norm is submultiplicative. Put
\[
 D(X)=-\sum_{m=1}^R s_m X^m/m,\qquad
 \widehat D(X)=-\sum_{m=1}^R\widehat s_m X^m/m .
\]
Formal logarithms give \(\exp(D)=\prod_{p\mid w}(1-X/p)\) in this ring. The product has degree at most \(R\), so no coefficient is lost. We have \(\|D\|_1\le r/(H-1)\le1/2\) and \(\|\widehat D-D\|_1\le R\,2^{-8L}\le2^{-7L}\). Using commutativity and the exponential series yields
\[
 \|\exp(\widehat D)-\exp(D)\|_1
 \le e^{\|D\|_1}\bigl(e^{\|\widehat D-D\|_1}-1\bigr)
 \le4\,2^{-7L}.
\]
Consequently coefficientwise nearest-integer rounding of \(w\exp(\widehat D)\) returns the exact integer polynomial
\[
 F(X)=w\prod_{p\mid w}(1-X/p)=\prod_{p\mid w}(p-X).
\]
This common denominator \(w\) is the reason that linearly many precision bits suffice for every coefficient; it is not necessary to round each power sum to a denominator depending on its index.

The exponential is a finite rational sum to degree \(R\). A common denominator for the coefficients of \(\widehat D\) is
\[
 D_* = 2^{12L}\operatorname{lcm}(1,\dots,K)
                    \operatorname{lcm}(1,\dots,R).
\]
Its bit length is \(O(L+K\log(K+1)+R\log(R+1))=O(L)\), even using the product bound on the least common multiples. The finite exponential has common denominator \(R!D_*^R\); intermediate numerators also have polynomial bit length. For the latter claim even outside the promise, each \(\widehat\ell_m\) is bounded by a fixed constant after clamping, so the finite polynomial sums and products used here enlarge coefficient norms by at most \(\exp(O(R\log(L+2)))\). Direct rational polynomial arithmetic therefore suffices for deterministic bit-polynomial cost. Deterministic rational univariate polynomial factorization yields the candidate integer roots. Accept only if all factors are linear with positive integer prime roots and the product of these primes, with multiplicities, is \(w\). A deterministic primality test and multiplication perform this validation; merging the removed small prime powers returns a verified factorization of \(N\). Outside the promise the squarefree logarithmic identity may fail, and the procedure need not succeed.

## 4. Query costs, coverage, and comparison with prior results

The construction uses precisely the listed \(j\)'s if it requests exact ordinary divisor sums. Such queries are nonadaptive, since \(w\) and the indices are computed before the answers. Exact \(\sigma(w^j)\) has \(O(jL)\) bits, but only the stated normalized dyadic approximation is used. To obtain it from a divisor-sum comparison oracle, a bisection step comparing \(\sigma(x)/x\), for \(x=w^j\), with \(h/2^{12L}\) is precisely the integer comparison \(\sigma(x)\ge\lceil hx/2^{12L}\rceil\). The \(O(L)\) comparisons per index produce the dyadic approximation. Shunia's Theorem 1.2 converts each one to an abundance decision at argument bit length \(O((\log x)^2)\), giving the claimed bounds. This step does not assume any efficient abundance decision procedure.

If the sufficient condition fails, some prime \(p>L\) has \(p^2\mid N\). For \(N>\sqrt X\), \(L>\tfrac12\log_2 X\). The number of such \(N\le X\) is therefore at most
\[
 \sqrt X + X\sum_{k>\frac12\log_2 X}k^{-2}=O(X/\log X).
\]
Coverage here is density on **original inputs** to the reduction. It says nothing about substituting a partial arithmetic decision procedure that succeeds on a density-one set of its own query inputs.

* [Shunia, arXiv:2611.34242v1, Theorem 1.2, Theorem 3.1 and Corollary 5.1](https://arxiv.org/abs/2611.34242v1): the comparison reduction and large-exponent normalization are taken from this work. Corollary 5.1 gives a full-input deterministic reduction after small-prime removal using \(O(L/\log L)\) ordinary divisor sums at exponents \(O((L/\log L)^2)\); its stated abundance bounds are \(O(L^4/(\log L)^3)\) queries of \(O(L^6/(\log L)^4)\) binary digits. The difference here is the lower budget on the squarefree-remainder subclass. The general reconstruction and its worst-case guarantee are not replaced.
* [Kedlaya, arXiv:math/0411623v3, §8, pp. 11–13](https://arxiv.org/pdf/math/0411623v3): the logarithm, truncated Möbius inversion and Newton–Girard reconstruction are already used for normalized cyclic resultants of Weil polynomials. The arithmetic specialization above uses reciprocals of ordinary primes, the denominator \(w\), and noisy normalized ordinary divisor-sum data; it does not claim a new general cyclic-resultant inversion method.
* [Lenstra–Lenstra–Lovász, Factoring polynomials with rational coefficients](https://doi.org/10.1007/BF01457454) and [Agrawal–Kayal–Saxena, PRIMES is in P](https://doi.org/10.4007/annals.2004.160.781) supply the exact polynomial and primality subroutines.

### Finite self-check

For an internal arithmetic check, 162 fixed synthetic prime products were tested, including 41 with an added small-prime part 12 stripped at the start. The test generated the input values from the small Euler factors, truncated them to dyadics, estimated \(\Phi\), and checked the reciprocal power sums against the direct exact sums. The rational Newton recurrence then produced the same rounded coefficients as multiplication of the corresponding linear factors. These tests check normalization, signs, index shifts, and rounding; they do not furnish the oracle, test real-world objects, or establish the asymptotic theorem.
