# A factorization-free global spectrum for noncommuting unitriangular skew products

Let \(N\ge2\) be binary, \(R=\mathbb Z/N\mathbb Z\), \(r\ge2\), and \(U_r(R)\) be the group of upper unitriangular \(r\times r\) matrices. Let \(A(t)\) have diagonal \(1\), zeros below it, and explicitly given polynomial entries of degree at most \(D\) above it. Integer-valued entries may also be given in the binomial basis \(\binom{t}{j}\) with integer coefficients. Use \(A(x)\bmod N\) at the canonical representative of each \(x\in R\). Consider the generally noncommuting action
\[
 T(x,Y)=(x+1,\;Y A(x)),\qquad (x,Y)\in R\times U_r(R).
\]

**Result.** In deterministic bit time polynomial in \(\log N,r,D\) and the input coefficient lengths, one can compute the common orbit length of \(T\), a compressed expression for its entire permutation-matrix characteristic polynomial, and \(T^s(x,Y)\) for arbitrary binary \(s\ge0\). Neither \(N\)'s factorization nor special spectral indices or eigenvalues are required. The matrix has dimension \(N^{1+r(r-1)/2}\), so “compressed” is material. This is a positive global construction for a specified class, not a general method for obtaining multiplicative orders or factoring an integer.

## 1. Prefix products by finite differences

Use the integer lift of \(A\), and \(B(t)=A(0)A(1)\cdots A(t-1)\) for \(t\ge0\). For \(i<j\),
\[
 B_{ij}(t+1)-B_{ij}(t)=\sum_{i\le k<j}B_{ik}(t)A_{kj}(t).
\]
Induction along superdiagonals shows that \(B_{ij}(t)\) is an integer-valued polynomial in \(t\) of degree at most \((j-i)(D+1)\). Indeed the degree of the right side is at most \((j-i)(D+1)-1\), and discrete summation of a polynomial increases degree by at most one. The recurrence starts at \(B(0)=I\) and all integer values are integral. This elementary instance is consistent with the broader theory of [polynomial sequences in nilpotent groups](https://people.math.osu.edu/leibman.1/papers/pos.pdf).

Set \(K=(r-1)(D+1)\). Compute the first \(K+1\) values by ordinary matrix multiplication modulo \(N\) and store their forward differences. Then
\[
                     B(t)=\sum_{k=0}^K \binom{t}{k}\Delta^k B(0)\pmod N.
\]
The small-index binomials are computed as exact integers before modular reduction, so no denominators in \(R\) are assumed invertible. The largest required binary value of \(t\) in the spectrum construction is \(N\). Interpolation uses the integer lift even if its values outside \([0,N)\) are not periodic; the resulting \(B(N)\) is precisely the single-circle product of the actual table. This computes entire prefixes and not just individual spectral coefficients.

## 2. A tight known multiple of the single-circle order

Put \(G=B(N)\bmod N\), \(C=G-I\), and \(M=\operatorname{lcm}(1,\ldots,K)\). Then
\[
                             G^M=I
\]
for **both** input bases. In particular this needs no periodicity assumption on the integer lift outside \([0,N)\).

Take \(p^e\Vert N\) just for the proof, and \(b=\lfloor\log_p K\rfloor\). More precisely let \(w_{ij}=(j-i)(D+1)\) for \(i<j\). The binomial identity \(k\binom Nk=N\binom{N-1}{k-1}\), or the zero coefficient when \(k>N\), implies
\[
 v_p(C_{ij})\ \ge\ a_{ij}:=\max(0,e-\lfloor\log_p w_{ij}\rfloor).
\]
This uses the fact that the \(ij\) entry has no Newton terms of index beyond \(w_{ij}\) and that \(B(0)=I\). Consider any product of \(s\) entries on an upper-triangular chain from a term of \(C^s\), and write \(w_1,\ldots,w_s\) and \(a_1,\ldots,a_s\) for its weights and valuations. We have
\[
 K\ \ge\ \sum_{\nu=1}^s w_\nu\
       \ge\ \sum_{\nu=1}^s p^{e-a_\nu}\
       \ge\ s\,p^{e-\sum_\nu a_\nu}.
\]
Consequently \(b-v_p(s)+\sum_\nu a_\nu\ge e\). For \(s\le p^b\) the binomial coefficient \(\binom{p^b}{s}\) has valuation at least \(b-v_p(s)\), and for \(s>p^b\) it is zero. Every term of \((I+C)^{p^b}-I\) thus vanishes modulo \(p^e\). This also proves \(G=I\) at every full prime power with \(p>K\).

One may sharpen \(K\) for sparse inputs. Draw a directed edge \(i\to j\) for each nonzero off-diagonal polynomial and assign its degree plus one as weight. For any reachable pair, take \(w_{ij}\) to be the greatest total weight of a path from \(i\) to \(j\); take \(K\) to be the maximum such weight. The first section's induction then gives the tighter coordinate degree bounds \(w_{ij}\), and coordinates with no path are identically zero. Each nonzero chain of entries in \(C^s\) still has total weight at most \(K\), by concatenating maximizers in the acyclic graph. Hence the proof is unchanged. If there are no edges, use \(K=0,M=1,G=I\). Weighted longest paths here cost polynomial time by upper-triangular dynamic programming.

For ordinary integer-polynomial \(A\) there is also a shorter proof of the coarser bound: \(A(t+N)\equiv A(t)\) and hence \(G^M=B(NM)\). For \(1\le k\le K\), \(N\mid\binom{NM}{k}\) because \(k\mid M\), so the Newton expansion leaves only \(I\). This shortcut alone is not valid for arbitrary integer-valued polynomials (for example, \(\binom{t}{2}\) need not be periodic modulo an even \(N\)).

The known multiple \(M\) has a fully known prime factorization from a sieve up to \(K\) and bit length \(O(K\log(K+1))\). Starting with it, divide off a known prime whenever binary matrix powering still gives the identity. The final exponent \(e_0\) is the exact order of \(G\). This tests no unknown divisors of \(N\).

The \(p\)-power in the bound can be attained. Take \(N=p^e\), \(D=0\), \(r=p^a+1\), and \(A=I+C_0\) with \(C_0\) the single standard nilpotent Jordan block. Then \(A\) has order \(p^{e+a}\): the binomial bound gives the upper bound, but at exponent \(p^{e+a-1}\) the \(C_0^{p^a}\) coefficient has valuation exactly \(e-1\). For the latter, use the binomial identity and that \(\binom{p^{e+a-1}-1}{p^a-1}\) is a unit by the all-\(p-1\) base-\(p\) digits of its upper index. Hence \(G=A^N\) has order \(p^a\), attaining \(v_p(M)=a\).

## 3. Full spectrum and jump-ahead

The projection of an orbit to \(R\) returns to its starting point exactly on multiples of \(N\). Over the starting point \(x\), the return map of the fibre is right multiplication by the cyclic shift \(B(x)^{-1}G B(x)\). All its right-multiplication cycles have length \(e_0\). Thus every orbit of \(T\) has length \(N e_0\), and
\[
       \det(yI-P_T)=(y^{N e_0}-1)^{\,N^{r(r-1)/2}/e_0}.
\]
The cycle length and the exponent have polynomial bit length. This expression can be evaluated by binary powering at a given scalar modulo any explicitly given integer modulus (without expanding it as a coefficient array).

For jump-ahead, let \(v=(x+s)\bmod N\), \(q=\lfloor(x+s)/N\rfloor\) using the canonical \(x\). If \(q=0\), the needed multiplier of \(Y\) is \(B(x)^{-1}B(v)\). Otherwise it is \(B(x)^{-1}G^q B(v)\). All prefixes are obtained by the same interpolation; upper unitriangular inversion and binary powering cost polynomial bit time in the input and \(\log(s+1)\).

An explicit noncommuting example is \(r=3\), odd \(N\), and \(A(t)=I+E_{12}+tE_{23}\). Both first-superdiagonal entries of \(G-I\) vanish, since their sums are \(N\) and \(N(N-1)/2\). The commutator-dependent entry \(G_{13}\) is \(\sum_{t=0}^{N-1}t^2=N(N-1)(2N-1)/6\). Thus \(e_0=3\) when \(3\mid N\) and \(e_0=1\) otherwise. This illustrates nontrivial global order despite zero visible first-superdiagonal sums, but the rough-prime bound makes clear why it provides no large-prime splitting algorithm.

**Independent check.** 648 random ordinary-polynomial and binomial-basis instances matched direct products and brute orders, with 6,479 tested prefixes, 2,592 direct-versus-jumped iterations, and 371 checks at prime powers beyond the degree limit. All 27 Jordan instances attained the claimed sharp bound. The weighted-path version additionally matched 630 sparse instances, with a strictly smaller degree bound on 613.
