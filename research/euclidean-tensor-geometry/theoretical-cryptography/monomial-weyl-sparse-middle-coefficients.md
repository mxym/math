# Exact sparse middle coefficients for monomial Weyl diagonals

Let \(N\ge3\) be odd and binary, let \(d\ge1\) be fixed, and write
\[
 \Phi_N(y)=\det(yI-(MD)^d)=\prod_{x=0}^{N-1}(y-x^d)
       \quad\bmod N .
\]
For the sparse binary index \(j=2^k\le N\), denote \(C_j=[y^{N-j}]\Phi_N(y)\). A numeric window of length \(j\) can be exponentially long in the input size. Here an exact single-coefficient algorithm uses time polynomial in \(L=\operatorname{bitlength}(N)\) on a deterministically recognizable class, which includes almost all uniformly chosen \(L\)-bit odd inputs. No factorization of \(N\) is supplied.

The class is defined by elementary candidates and base-\(p\) digits below. The algorithm either returns the exact coefficient or explicitly reports that it does not meet the short-digit condition. This is not an arbitrary-index coefficient algorithm or a factoring algorithm.

## 1. Support selects a short list of possible primes

For an odd \(p^e\Vert N\), set \(g_p=\gcd(d,p-1)\), \(s_p=(p-1)/g_p\), \(h_p=g_p N/p\). The nonzero \(d\)-th powers form the subgroup of order \(s_p\) in \(\mathbb F_p^\times\), each value occurring \(g_p\) times. Thus the local base polynomial is \(y(y^{s_p}-1)^{g_p}\). By the coefficientwise prime-power lifting of [complete interval products](./polynomial-diagonal-weyl-windows.md),
\[
 \Phi_N(y)\equiv y^{N/p}(y^{s_p}-1)^{h_p}\pmod{p^e}.
\]
The local coefficient \(C_j\) is zero unless \(s_p\mid j\) and \(0<r=j/s_p\le h_p\); in that case it is \((-1)^r\binom{h_p}{r}\).

For \(j=2^k\), the necessary condition \(s_p\mid j\) implies \(p-1\mid d\,2^k\). Enumerate the divisors of \(d\,2^k\) by its fixed odd divisors and powers of two, and test \(p=1+\text{divisor}\) for divisibility into \(N\) and primality. This is only \(O_d(L)\) candidates. Deterministic polynomial-time primality testing and repeated division recover the exact powers of those primes that matter. All other primes can be left grouped into a single unresolved cofactor whose \(C_j\) residue is known to be zero. No general divisibility enumeration in a length-\(N\) interval is used.

## 2. Each retained prime power needs only a field binomial

The accepted \(r\) is a power of two, so \(p\nmid r\). Also \(v_p(h_p)=e-1\). The exact identity \(r\binom{h_p}{r}=h_p\binom{h_p-1}{r-1}\) gives
\[
 C_j\equiv
 p^{e-1} \left[
   (-1)^r\,(h_p/p^{e-1})\,(r^{-1}\bmod p)
   \binom{h_p-1}{r-1}
 \right]\pmod{p^e},
\]
where the bracket needs only its residue modulo \(p\). Put \(a_i,b_i\) for the base-\(p\) digits of \(h_p-1,r-1\), respectively. Then \(\binom{h_p-1}{r-1}\equiv\prod_i\binom{a_i}{b_i}\bmod p\): expand \((1+z)^{h_p-1}\bmod p\) using \((1+z)^{p^i}=1+z^{p^i}\). If any \(b_i>a_i\), the residue is zero.

Fix a cutoff \(B\ge2\). Otherwise, when \(\min(b_i,a_i-b_i)\le B\) at each digit, the digit binomials can be computed by at most \(B\) consecutive factors and inverses modulo \(p\), using symmetry if needed. Every \(p\le B\) automatically satisfies the condition. The recognizer approves when each actual relevant prime has either a zero Lucas digit or all its digit binomials are short. Recombine with CRT, using zero on the untested part. Total cost is \(\operatorname{poly}_d(L,B)\), so taking \(B=L^A\) for fixed \(A>0\) gives polynomial bit time. No binary-to-unary conversion of \(j\) or \(h_p\) is performed.

## 3. Simultaneous coverage for all these sparse indices

For \(N\) uniform among odd integers in \([2^{L-1},2^L)\), the probability that the algorithm declines **any** of the queries \(j=2^k\le N\) is
\[
                    O_d(B^{-1}+L\,2^{-L}) .
\]
In fact decline requires that \(N\) have some divisor prime \(p>B\) of the form \(p=1+b\,2^u\), where \(b\) is an odd divisor of \(d\), \(u\le L+v_2(d)\). This single list covers all \(k\), even if the choice of \(k\) depends on \(N\). For every fixed \(b\), the reciprocal sum over \(p>B\) of this form is \(O(1/B)\) by comparison with a geometric series. There are only \(O_d(L)\) candidates; each odd \(p\) divides at most a fraction \(1/p+O(2^{-L})\) of the interval's odd integers. A union bound proves the claim. This includes many zero outputs, and on uniformly chosen balanced prime factors the sparse coefficients typically vanish since the candidate prime list is very small.

There are also nonzero middle coefficients in an infinite family. Take \(d=1\) and \(N=7\cdot3^e\). Let \(j=2^k\) be the largest power of two at most \(2\cdot3^{e-1}\), so \(N/21<j\le2N/21\). Only \(p=3\) can contribute. With \(r=j/2\le3^{e-1}\), the low \(e-1\) base-3 digits of \(h_3-1=7\cdot3^{e-1}-1\) are all \(2\); the upper digits of \(r-1\) are zero. Hence the Lucas value is \((-1)^{r-1}\bmod3\), giving
\[
             C_j\equiv -7\cdot3^{e-1}r^{-1}\pmod{3^e},
        \qquad C_j\equiv0\pmod7 .
\]
The result is nonzero for all \(e\ge1\). This example illustrates genuine access far from either end; it is not evidence of improved factoring on rough integers.

**Checks and scope.** 9,416 sparse coefficients for odd dimensions through 245 and \(1\le d\le11\) were checked against direct products. With an intentionally tiny cutoff \(B=3\), every one of the 9,377 approved runs agreed and 39 honestly declined; 2,855 approved values were nonzero. The infinite-family formula was additionally tested through \(e=10\). For a general binary index, neither the short divisor list nor the unit condition \(p\nmid r\) is automatic; even on the sparse index a wide Lucas digit is not handled by the above proof.

## 4. An unconditional doubly sparse case for rough inputs

Set \(d=1\), and take \(j=2^k\) where \(k\) itself is a positive power of two. An actual candidate is then \(p=1+2^u\) with \(u\) a power of two: if \(u\) had any odd factor greater than one then \(2^u+1\) would factor by the sum-of-odd-powers identity. The condition \(u\le k\) implies \(u\mid k\), so
\[
                     r=(p-1)^q,\qquad q=k/u-1 .
\]
Every base-\(p\) digit \(b_i\) of \(r-1\) is within \(2^q+2\) of zero or \(p-1\) provided \(2^q+2<p\). Indeed expand \((p-1)^q-1\) as a polynomial in \(p\). Its coefficients have absolute values at most \(2^q+1\). Normalize from low degree upwards; each signed carry is either \(-1\) or \(0\), so each normalized digit is near an edge by the same bound. If \(a_i\ge b_i\), a digit near zero gives a small \(b_i\) and a digit near \(p-1\) gives a small \(a_i-b_i\). The short-Lucas condition follows.

In particular take an odd input all of whose prime factors satisfy \(p\ge N^{1/3}\), including a balanced semiprime. At any actual candidate with \(u\ge4\), \(2^k\le N\le(1+2^u)^3\) yields \(k\le3u\). Since \(k/u\) is a power of two this gives \(q=0\) or \(1\), so \(r=1\) or \(p-1\) and the edge digits are immediate. The small \(p=3,5\) are handled directly. Thus all such doubly sparse queries are approved deterministically on every input of this promised family, not merely on average. The algorithm itself still only tests its relevant digit conditions; it does not need to recognize the global roughness promise. More generally any candidate \(p\ge 2^{L/\log_2 L}\) satisfies \(q\le\log_2 L\) for sufficiently large \(L\), giving a cutoff \(O(L)\) for those large candidates.

For a small squarefree nonzero example, \(N=17\cdot67=1139\), \(k=8\), \(j=256\). Only \(17\) contributes, with \(r=16\) and \(h_p-1=66\) having digits \(15,3\) in base \(17\). Thus \(C_{256}\equiv1\bmod17\), \(C_{256}\equiv0\bmod67\), giving \(1072\bmod1139\), also verified by the direct product. A separate signed-carry check covered 994 emitted digits.
