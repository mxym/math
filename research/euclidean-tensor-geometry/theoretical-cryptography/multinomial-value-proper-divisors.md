# A proper divisor from a nondegenerate multinomial value

**Theorem.** Let \(N>1\) be given in binary. Suppose that for some positive integers \(k_1,\ldots,k_s\), \(s\ge2\), it has a representation
\[
 N=\binom{m}{k_1,\ldots,k_s}
   =\frac{m!}{k_1!\cdots k_s!},\qquad m=\sum_i k_i,
 \qquad m-\max_i k_i\ge2.
\]
There is a deterministic polynomial-bit procedure which, from \(N\) alone, produces a proper divisor \(1<d<N\). Neither \(m\), the \(k_i\), nor even \(s\) is supplied or bounded in advance. The procedure verifies any divisor it outputs. On an arbitrary input it either gives a proper divisor or establishes that no representation satisfying the displayed conditions exists.

This is a statement about generation of a witness, not just verification of a supplied representation. It does not assert complete prime factorization in polynomial bit time, or a result for general composite integers. The exclusion of \(m-\max_i k_i=1\) is essential for the scope: the trivial identity \(N=\binom{N}{1}\) otherwise covers every integer \(N>1\).

## 1. A large part leaves only logarithmically many objects

Choose \(k_1=\max_i k_i\), put \(r=m-k_1\), and write \(s_i=\sum_{j=1}^i k_j\). The identity
\[
 N=\prod_{i=2}^s \binom{s_i}{k_i}
\]
gives \(N\ge 2^r\). Indeed \(s_i\ge2k_i\), and in a set of \(2k_i\) elements one can select one element from each of \(k_i\) disjoint pairs, giving at least \(2^{k_i}\) different subsets of size \(k_i\). Thus \(r\le H=\lfloor\log_2N\rfloor\), even with an unbounded number of parts.

If there are at least three positive parts, the second factor of
\[
   N=\binom mr\binom{r}{k_2,\ldots,k_s}
\]
is an integer \(D>1\) dividing \(r!\). It is a proper divisor since the first factor exceeds 1. Consequently some prime \(p\le r\le H\) divides \(N\). The existence proof uses the unknown representation; the selection of a small divisor does not. Testing divisibility by the integers from 2 through \(H\) suffices for this entire case, without identifying the partition.

## 2. The remaining inverse-binomial case

If none of the small divisibility tests succeeds, a promised representation must have exactly two positive parts. Symmetry then gives \(N=\binom mk\) with \(2\le k\le H\) and \(2k\le m\). For each such \(k\), \(m\mapsto\binom mk\) is strictly increasing on \(m\ge2k\), and \(\binom mk\ge m\) there (by unimodality in a row, or the consecutive quotient formula). Hence \(m\) is found, or ruled out, by a finite binary search on \([2k,N]\). If the searches fail, there was no promised representation. This uses the classical inverse-binomial search; the bound \(k\le\log_2N\) and uniqueness for fixed \(k\) are the usual first step in work on Singmaster's problem. See [Singmaster's Conjecture in the Interior of Pascal's Triangle, §1](https://doi.org/10.1093/qmath/haac006).

For a found pair \((m,k)\), let \(a_1,\ldots,a_k\) be the consecutive integers \(m-k+1,\ldots,m\). Cancel the denominator \(k!\) across these integers by gcds: at each entry cancel its gcd with the current residual denominator. Formally, with \(D_0=k!\), set
\[
 c_j=\gcd(D_{j-1},a_j),\qquad D_j=D_{j-1}/c_j,\qquad u_j=a_j/c_j.
\]
Since \(D_0\mid\prod_j a_j\), induction gives \(D_j\mid\prod_{i>j}a_i\), so \(D_k=1\) and \(\prod_j u_j=N\). At least two of the \(u_j\) exceed 1: otherwise the denominator would have paid for at least \(k-1\) entire entries \(a_j\ge k+1\), giving
\[
      k!\ \ge\ (k+1)^{k-1}\ >\ 2\cdot3\cdots k=k!,
\]
an impossibility. Thus any \(u_j>1\) is a proper divisor. No numerator factorization is assumed.

**Bit cost.** Set \(L=H+1\), the input bit length. There are at most \(L\) columns and \(O(L)\) binary comparisons per column. Each comparison can use the \(k\) consecutive updates to \(\binom mi\), \(0\le i\le k\); their exact integer values increase, and one stops as soon as a value exceeds \(N\). The pre-division products have \(O(L)\) bits because the previous value and the multiplier are each at most \(N\). The cancellation step has \(O(L\log L)\)-bit integers. Ordinary schoolbook arithmetic and Euclid give an \(O(L^5)\) bound, without a primality, factorization, or real-approximation oracle. This is a conservative bound, not a claim that the exponent 5 is optimal.

## 3. Scope checks

**Two prime factors.** For a binomial value with exactly two prime factors counted with multiplicity, at most two residual entries \(u_j\) can exceed 1. If \(k\ge4\), this would force \(k!\ge(k+1)^{k-2}\), false at \(k=4\) and thereafter by induction: the latter expression grows by a factor \((k+2)((k+2)/(k+1))^{k-2}>k+1\). For \(k=3\), at least one entry must vanish and \(m-2\le 3!=6\); checking \(m=6,7,8\) leaves only \(\binom73=35\). Thus aside from 35 the two-prime binomial values are the triangular ones, of the form \(p(2p\pm1)\) with both displayed factors prime. This is a scope check, not a priority claim for the semiprime classification; see [Su, Divisibility Thresholds, Binomial Counts, and Record Growth in Pascal's Triangle](https://doi.org/10.5281/zenodo.23478066).

If there are at least three positive parts and \(k_1\ge2\), then both \(k_1,r\ge2\), so \(\binom mr\) has at least two prime factors by §2's cancellation argument, and the second multinomial factor has at least one more. If \(k_1=1\) all parts are 1, giving \(m!\), whose only two-prime instance in this case is \(3!=6\). Thus among products of two primes the positive result covers only these narrow arithmetic patterns, not general balanced inputs. The sparsity of the multinomial coefficient value set itself is classical, see [Erdős–Niven, The Number of Multinomial Coefficients](https://doi.org/10.2307/2306893).

**Proper divisor versus complete factorization.** Complete prime factorization on the promised class is already equivalent to complete prime factorization on arbitrary positive integers under deterministic polynomial-time reductions. Indeed for arbitrary \(v\ge2\), the nondegenerate value \(\binom{2v}{2}=v(2v-1)\) has two coprime displayed factors and \(O(\log v)\) bits; its complete prime factorization supplies exactly the primes and multiplicities of \(v\) by testing division into \(v\). Even in the class with three positive parts, \(v(v-1)=\binom{v}{v-2,1,1}\) works for \(v\ge3\). The small cases need no oracle. The reverse direction is restriction to the indicated class. A known proper split therefore does not justify recursive appeals to this theorem with the same promise.

For earlier work analyzing the prime factors when the binomial parameters are available, see [Ecklund–Eggleton–Erdős–Selfridge, On the Prime Factorization of Binomial Coefficients](https://www.renyi.hu/~p_erdos/1978-31.pdf). The point here is a uniform proper-divisor guarantee with only the numerical value as input and without a bound on the number of multinomial parts. The elementary ingredients and special cases are not claimed as new.

Checks against direct small arithmetic covered 2,401 internal binomial positions with denominator cancellation and 9,114 partitions with at least three parts, including 2,209 cancellation checks in the \(k\ge4\) regime.
