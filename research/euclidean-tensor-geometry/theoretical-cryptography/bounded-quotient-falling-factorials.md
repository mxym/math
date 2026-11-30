# Proper divisors from bounded unknown quotients of consecutive products

Write \(L=\lfloor\log_2 N\rfloor+1\) and
\(F_k(n)=n(n-1)\cdots(n-k+1)\). Fix a positive integer \(C\).
Consider the following class, specified by the numerical input \(N>1\):
\[
  2\le k\le L,\quad k\le n<N,\quad
  N\mid F_k(n),\quad 1\le F_k(n)/N\le L^{Ck}                 \tag{1}
\]
for at least one pair of integers \(k,n\).

**Theorem.** There is a deterministic algorithm of bit complexity
polynomial in \(L\), with \(C\) fixed, to list all witnessing pairs
\((k,n)\) for (1). If the list is nonempty, a proper divisor of \(N\)
can be obtained and verified in polynomial bit time. Neither \(k,n\)
nor the quotient is given. This is a promise on the numerical input,
not a general integer factorization algorithm, and it does not
promise a complete prime factorization.

The difference from looking for a known scaled falling factorial is
that the quotient is arbitrary. Its allowed numerical range can be
exponential in the bit length, so enumerating the quotients is not
a polynomial-time method in the class as stated.

## Proof

For a witness the lowest member of the product is positive and
\[
 (n-k+1)^k\le F_k(n)\le N L^{Ck},
 \qquad n\le k-1+L^C N^{1/k}.                              \tag{2}
\]
Enumerate \(2\le k\le L\) and take the exact integer \(k\)-th root
\(R=\lfloor N^{1/k}\rfloor\). The search interval from (2) is contained
in \([k,\,k-1+L^C(R+1)]\); it can also be intersected with \(n<N\).
If \(R<8\), the interval has polynomial numerical length and direct
testing suffices. Otherwise set \(B=\lfloor R/4\rfloor\). Then
\(N^{1/k}/8\le B\le N^{1/k}/4\). Cover the search interval by
\(O(L^C+L)\) consecutive windows of \(B\) integers.

For a left endpoint \(u\), put \(n=u+x\) in the monic degree-\(k\)
polynomial \(F_k(u+x)\) modulo \(N\), and look for the roots
\(0\le x<B\). Invoke the univariate modular small-root theorem of
Coppersmith (Theorem 1 in the 1997 paper, or the univariate
modular result in his 2001 survey). The stated sufficient radius is
\(\frac12N^{1/k-\epsilon}\) with time polynomial in
\(\log N,k,1/\epsilon\). Taking \(\epsilon=1/(2L)\) makes this
radius strictly greater than \(N^{1/k}/4\), since \(N<2^L\).
In particular the invocation works uniformly even when \(k\) grows
with \(L\). It supplies all roots in the window, and candidates are
tested against all of (1) by exact integer arithmetic.

The number of windows is polynomial. Computing \(R\) and the
endpoints uses integer arithmetic. The shifts have \(O(L+\log L)\)
bits; coefficients of the shifted product before reduction have
\(O(k(L+\log L))\) bits by multiplying the \(k\) linear factors.
Each verification uses products with \(O(L^2)\) bits. These facts,
\(k\le L\), and \(1/\epsilon=2L\) give the claimed bit complexity,
without a factorization oracle or enumeration of the quotients.

Finally, if \(N\mid F_k(n)\), at least one entry \(n-j\) is not
coprime to \(N\). Each of these entries is in \([1,N-1]\), so any
nonunit gcd with \(N\) is strictly between 1 and \(N\).
This is an integer witness, not just a modular compatibility
test for the whole product. These gcds need not be prime.

## Coverage and comparison

### A genuine extension beyond multinomial inputs

The earlier repository theorem for nondegenerate multinomial values
([fixed proof](https://github.com/mxym/math/blob/5a0ebd1fe0eb89031e2595aced5496379dc8dd08/research/euclidean-tensor-geometry/theoretical-cryptography/multinomial-value-proper-divisors.md))
already needs no supplied representation and is simpler on its
own class. It proves that \(k=n-\max_i a_i\le L-1\), that a value
with at least three positive parts has a prime divisor at most
\(L-1\), and that the remaining binomial case is solved by monotone
inversion. We do not count an alternative proof of that theorem
as an improvement.

For a nondegenerate multinomial the quotient \(F_k(n)/N\) is
\(\prod_{i\ne i_{\max}}a_i!\le k!\le L^k\).
A nondegenerate multinomial has \(N>n\): with at least three
parts, separate any one positive part leaving at least two, so the
binomial factor is at least \(n\) and the residual multinomial is at
least 2; with two parts, the smaller is at least 2, and
\(N\ge\binom n2>n\). Thus it falls under (1) already at \(C=1\). Conversely, (1) does
not assume that the quotient is a product of factorials. In
particular consider
\[
                  N=\frac{n(n-1)}6,\qquad n\equiv3\pmod{36}.
                                                               \tag{3}
\]
For large \(n\), (1) holds with \(k=2\) and quotient 6.

For every fixed \(A\ge1\), there are
\(\gg_A Y/(\log\log Y)^2\) different values of (3) with
\(Y\le n<2Y\), whose prime divisors all exceed \(L^A\), and
which are not nondegenerate multinomial values. Here \(L\) always
means the bit length of the value. The count is among the specified
one-parameter family, not a positive-density claim among all
integers or all semiprimes.

To verify the count, choose \(z=(10\log Y)^A\), with \(\log\)
natural, so \(z\ge L^A\) for large \(Y\). On the progression
\(n\equiv3\pmod{36}\), \(n(n-1)\) has exactly one factor of 2 and
one factor of 3. For each prime \(3<\ell\le z\), exclude
\(n\equiv0,1\pmod\ell\). The surviving count is
\[
 (1+o(1))\frac{Y}{36}\prod_{3<\ell\le z}(1-2/\ell)
             \asymp_A \frac{Y}{(\log\log Y)^2}.             \tag{4}
\]
For clarity, use upper and lower Bonferroni truncations at consecutive
orders of size \(200\log\log z\). For a chosen set of \(j\) primes,
CRT gives the expected main term with error at most \(2^j\).
Summed errors are \(\exp(O(\log z\,\log\log z))=Y^{o(1)}\).
Write \(\mu=\sum_{3<\ell\le z}2/\ell=2\log\log z+O(1)\) by
Mertens. The tail in the main term is bounded by
\(\sum_{j>R}\mu^j/j!\) for truncation order \(R\), which by the
factorial bound is \(o((\log z)^{-2})\) at these orders.
The product itself is \(\asymp(\log z)^{-2}\), again by Mertens
and convergence of \(\sum_\ell\ell^{-2}\). This proves (4).

Every value in (4) excludes an old multinomial with at least
three positive parts, by the small-prime consequence above.
All binomial values at most \(Y^2\) with
\(3\le k\le n/2\) number \(O(Y^{2/3}(\log Y)^2)\):
necessarily \(k=O(\log Y)\) and
\(n\le k-1+(k!Y^2)^{1/k}\le k-1+kY^{2/k}\).
The remaining possible overlap, with \(\binom m2\), would give
\((2n-1)^2-3(2m-1)^2=-2\).
In a dyadic interval \([B,2B)\) for \(v=2m-1\), the distinct
rationals \(u/v=(2n-1)/(2m-1)=\sqrt{3-2/v^2}\) lie in an interval
of length \(O(B^{-2})\); any two distinct such fractions are separated
by at least \(1/(4B^2)\). Thus there are only \(O(1)\) per dyadic
interval, and \(O(\log Y)\) overall. Both exceptional counts are
negligible in (4). The map in (3) is injective for positive \(n\),
so this proves the stated coverage claim.

### No generic balanced-semiprime coverage

For distinct primes \(p,q\in[Y,2Y]\), let \(N=pq\). For sufficiently
large \(Y\), (2) bounds \(n<Y\) when \(k\ge3\), so no such witness
can account for a prime factor of \(N\). When \(k=2\),
the two primes must divide different entries of the coprime
pair \(n,n-1\), since \(n<N\). Hence, up to exchanging \(p,q\),
there are positive integers \(\alpha,\beta=O(L^C)\) such that
\(\alpha p-\beta q=1\). For given \(\alpha,\beta,p\) there is at
most one \(q\). The number of covered prime pairs is therefore
\(O_C(Y L^{2C}/\log Y)\) by the prime number theorem, against
\(\asymp Y^2/(\log Y)^2\) total. This restricted structure is
not a route to general balanced-semiprime factoring by itself.

## Attribution and scope

The arithmetic small-root tool is classical:
[D. Coppersmith, Theorem 1, J. Cryptology 10 (1997), p. 243](https://doi.org/10.1007/S001459900030)
and [*Finding Small Solutions to Small Degree Polynomials*, §1](https://cr.yp.to/bib/2001/coppersmith.pdf).
The repository's [rough polynomial progression inverse theorem](https://github.com/mxym/math/blob/c05ae55e57d17377ea433972a6668588b11a5f54/research/euclidean-tensor-geometry/theoretical-cryptography/rough-polynomial-progression-inverse.md)
addresses exact product values of an arithmetic progression with a fixed
polynomial, roughness, and a separate size condition; it does not
supply a bounded arbitrary quotient to (1). The contribution here
is the arbitrary-quotient class and its scope comparison, not a new
small-root theorem or a claim of priority for any fixed example.
This is paper-level abstract integer arithmetic only.
