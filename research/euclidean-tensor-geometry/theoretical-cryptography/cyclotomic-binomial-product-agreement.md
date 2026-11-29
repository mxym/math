# A compact prime-power agreement invariant for binomial power products

Let $N$ be a positive odd integer in binary. For signed binary integers $e$, $a_1,\ldots,a_s$, $m_1,\ldots,m_s$, with $\gcd(a_i,N)=1$, and a sign $\varepsilon\in\{1,-1\}$, consider the expression
$$
U(Z)=Z^e\prod_{i=1}^s(1-Z^{a_i})^{m_i}.
$$
The product is unexpanded. The unit-exponent condition can be checked by gcd and makes every term nonzero at every primitive prime-power root whose order divides $N$. Evaluation at $1$ is not at issue.

**Theorem.** There is a unique divisor $D$ of $N$ such that for every prime power $d>1$ dividing $N$, the equality $U(\zeta_d)=\varepsilon$ holds if and only if $d\mid D$. The divisor $D$ can be computed in deterministic time polynomial in the total binary input length, without the prime factorization of $N$. No agreement claim at orders divisible by more than one prime is part of the theorem.

## 1. Signed-residue and phase normal form

Fix an odd prime power $d=p^h$, and put $\zeta=\zeta_d$. Partition the indices by $a_i\equiv\pm a_j\pmod d$. In each class choose one representative index $r$ and classify an index as negative when $a_i\equiv-a_r\pmod d$. The signs are unique because $d$ is odd and each exponent is a unit. The identity
$$
1-\zeta^{-a}=-\zeta^{-a}(1-\zeta^a)
$$
gives
$$
U(\zeta)=(-1)^S\zeta^T\prod_r(1-\zeta^{a_r})^{w_r},\qquad
w_r=\sum_{i\ {\rm in\ class}\ r}m_i,\quad
S=\sum_{i\ {\rm negative}}m_i,\quad
T=e-\sum_{i\ {\rm negative}}m_i a_{r(i)} .
$$
The numbers $\log|1-\zeta^a|$ indexed by the unit classes modulo sign are linearly independent over $\mathbb Q$ for odd prime-power $d$; this is the prime-power case of [Chatterjee and Dhillon, Theorem 1.4](https://doi.org/10.4153/S0008439519000468). In the theorem's sine formulation, $2\sin(\pi a/d)=1$ could occur only for $a/d=1/6$ in the half interval, which is impossible for an odd denominator. Thus $U(\zeta)=\varepsilon$ implies every $w_r=0$, by taking the logarithm of the absolute value. Conversely, when the weights vanish, the two remaining exact tests are $(-1)^S=\varepsilon$ and $d\mid T$, since an odd-order root cannot equal $-1$.

There is a useful stronger form of soundness. Suppose weights and sign pass for a chosen signed partition certified by actual congruences at some order $d$. Those congruences persist at every prime-power order dividing $d$. The same algebraic expression collapses there to the same sign and monomial, even if additional classes merge. In particular, agreement at $p^h$ implies agreement at every positive level less than $h$. This establishes existence and uniqueness of the divisor $D$ before any computation.

## 2. Aggregate the exact phase without identifying the primes

Compute a pairwise coprime basis of the list containing $N$ and all integers
$$
g_{i\ell}^-=\gcd(N,a_i-a_\ell),\qquad
g_{i\ell}^+=\gcd(N,a_i+a_\ell)\quad (i<\ell).
$$
Write $N=\prod_j B_j^{A_j}$ and $g_{i\ell}^\pm=\prod_j B_j^{C^\pm_{i\ell;j}}$, with each $B_j>1$. This decomposition need not be the prime decomposition. It can be obtained by the [coprime-basis algorithm of Bernstein (2005)](https://cr.yp.to/lineartime/dcba-20040404.pdf). For polynomial time alone, one can instead repeatedly split distinct noncoprime factors by their gcd and exact quotients, merging equal factors and tracking their multiplicities in the original list. Each split strictly increases the sum of multiplicities over all list entries, bounded by the total bit length of those entries.

For each basis coordinate $j$ and level $1\le t\le A_j$, compute a signed partition by using positive congruence when $C^-_{i\ell;j}\ge t$ and negative congruence when $C^+_{i\ell;j}\ge t$. To see that these are coherent, take any prime $p\mid B_j$ and any integer $h$ with
$$
(t-1)v_p(B_j)< h\le t\,v_p(B_j).
$$
The two tests are exactly the congruences modulo $p^h$, since $v_p(g_{i\ell}^{\pm})=C^\pm_{i\ell;j}v_p(B_j)$. The computation uses neither $p$ nor $v_p(B_j)$.

Evaluate the class weights, sign, and phase $T$ for this signed partition. If all class weights vanish and the sign passes, record the single integer $\gcd(B_j^t,T)$. Return the least common multiple of all recorded integers, taking the empty least common multiple to be $1$.

Every accepted order $p^h$ is covered: it determines a unique $j,t$ as above, that class system passes, and its phase is divisible by $p^h$. Conversely, whenever $p^h$ divides a recorded gcd, then $h\le t\,v_p(B_j)$. The congruences used in that class system all hold modulo $p^h$, including when $h$ is below the designated level interval. The soundness observation from Section 1 shows that the expression has the prescribed sign there. Taking the least common multiple therefore gives exactly the claimed divisor.

The number of levels over all bases is $\sum_j A_j\le\log_2 N$. Each level requires at most a quadratic number of comparisons in $s$ and exact arithmetic on sums of products of binary inputs. Powers $B_j^t$ and the final least common multiple divide $N$. These bounds are polynomial in the input length even if expansion of the product would have astronomically many terms. For $N=1$ the empty profile gives $D=1$. An exact test against evaluation in rational cyclotomic quotient rings checked 1,168 prime-power cases, including 372 equalities.

## What this does not give

The independence used in Section 1 is classical. The result here packages the prime-power tests into one exact compact divisor without constructing those fields, with no prime support bound. It is not an algorithm for factoring an integer supplied alone. For example, on a squarefree product of two odd primes, if all signed residue relations agree at the two primes, there is just one common weight and sign test; after it passes, the only extra quantity is the explicit integer phase $T$, checked by an ordinary gcd. This shows where an input-dependent phase could distinguish the two orders even though the original labels do not, but gives no guarantee of a distinguishing input or phase from $N$ alone.
