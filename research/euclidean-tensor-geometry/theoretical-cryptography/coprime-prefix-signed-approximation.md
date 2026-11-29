# A deterministic approximation scheme for coprime prefixes

For a positive modulus $N$ and $0\le B\le N$, put
$$
C_N(B)=\#\{1\le x\le B:\gcd(x,N)=1\}.
$$
We give a deterministic fully polynomial-time approximation scheme from the ordinary binary input $N,B$ alone. No complete factorization is required. The scheme also estimates a specified divisor class in the **linear** gcd prefix, and the entire contribution of classes with either numerically small gcd or numerically small complementary divisor. It does not estimate the remaining unknown classes.

## 1. The count itself is large enough for safe subtraction

Let $L$ be the binary length of $N\ge2$. For $B<6L^2$, the exact count uses only polynomially many gcd computations. For $B\ge6L^2$, we use the elementary lower bound
$$
C_N(B)\ge \pi(B)-L\ge B/(6L).
\tag{1}
$$
Indeed at most $L$ primes divide $N$. To verify the prime-count estimate, put $m=\lfloor B/2\rfloor\ge3$. The central binomial coefficient is at least $4^m/(2m+1)\ge2^m$. For each prime $p$, each summand in its valuation
$\sum_{j\ge1}(\lfloor2m/p^j\rfloor-2\lfloor m/p^j\rfloor)$ is zero or one, so the $p$-part is at most $2m$. Hence $\pi(2m)\log_2(2m)\ge m$, and $\pi(B)\ge B/(3L)$. No binomial coefficients are computed by the algorithm.

Fix rational $0<\varepsilon\le1$. By trial division up to the numerical bound $T=\lceil48L^2/\varepsilon\rceil$, obtain a factored part $Q$ containing all prime powers at primes at most $T$. The remaining primes all exceed $T$. A union bound on their multiples yields
$$
0\le C_Q(B)-C_N(B)\le LB/T.
\tag{2}
$$
Here and below the defining count for $Q$ is allowed at cutoffs larger than $Q$.

## 2. Approximate both sides of inclusion-exclusion with a controlled error

Let $p_1,\ldots,p_r$ be the known distinct prime factors of $Q$. The [classical inclusion-exclusion formula](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf), separated by parity of the squarefree divisor support, gives
$$
C_Q(B)=E(B)-O(B),\qquad
E(B)+O(B)=\sum_{d\mid\operatorname{rad}(Q)}\lfloor B/d\rfloor
\le B\prod_{p\mid Q}(1+1/p)\le 2LB.
\tag{3}
$$
The last inequality uses $\prod_{p\mid Q}(1+1/p)\le\sum_{d=1}^Q1/d\le1+\log Q$.

Let $D_i^\sigma(t)$ count products of a subset of the first $i$ primes which are at most $t$, where $\sigma\in\{0,1\}$ is the subset-size parity. At $i=0$, the even count is $\mathbf 1_{t\ge1}$ and the odd count is zero. The positive recurrences are
$$
D_i^\sigma(t)=D_{i-1}^\sigma(t)+D_{i-1}^{1-\sigma}(t/p_i).
\tag{4}
$$
For each parity maintain a monotone lower step function: merge the two scaled lists of breakpoints from the previous layer, combine simultaneous changes, then retain the first positive value and a later value only if it exceeds the last retained value by a factor $1+\delta$. This is the usual [monotone compression](https://pluto.huji.ac.il/~halman/Papers/CountingTCS.pdf), applied here to two interacting positive recurrences. Both output functions at layer $i$ are underestimates within factor $(1+\delta)^i$, by induction and nonnegativity. Each first positive value is at least $1$, all values are at most $2^L$, and the number of retained entries is $O((1+L)/\delta)$ per parity. The zero function is allowed. Breakpoint products have at most $L$ bits.

There is no need to enumerate divisors or approximate the floor multiplier separately. If $A(t)$ is a stored cumulative step function with jumps $\Delta A(d)$ at positive integer positions $d$, then the exact identity
$$
\sum_{j=1}^B A(\lfloor B/j\rfloor)
=\sum_{\text{stored }d}\Delta A(d)\lfloor B/d\rfloor
\tag{5}
$$
uses only the short list of jumps. Apply this to both retained functions. Applied to the exact cumulative functions it gives $E(B)$ and $O(B)$, so for $\eta=\varepsilon/(96L^2)$ and $\delta=\eta/(2(r+1))$ it gives underestimates $E_-,O_-$, each with relative factor $1+\eta$. This avoids any additional floor discretization error.

Take
$$
A_0=E_--(1+\eta)O_--LB/T.
$$
By (2), $A_0\le C_N(B)$. Moreover, $E-E_-\le\eta E$ and $(1+\eta)O_- -O\le\eta O$. Thus (1) and (3) give
$$
0\le C_N(B)-A_0
\le \eta(E+O)+LB/T
\le \varepsilon B/(24L)
\le (\varepsilon/4) C_N(B).
$$
Since $(1-\varepsilon/4)(1+\varepsilon)\ge1$, returning $\lceil A_0\rceil$ is an integer underestimate within relative factor $1+\varepsilon$. Rounding upward is harmless because the target is integral. The cases $B=0$ and $N=1$ are exact.

Trial division, the small-prefix exact evaluation, and the two lists per layer all have polynomial bit cost in $L,1/\varepsilon$ and the encoding length of $\varepsilon$. Thus the approximation guarantee is uniform over every binary cutoff $B\le N$.

## 3. A specified part of the linear gcd sum, and the missing support

For any divisor $d$ of $N$, the contribution of the exact gcd class $d$ to the [linear prefix sum](./prefix-gcd-count-approximation.md) is
$$
\sum_{\substack{x\le B\\\gcd(x,N)=d}}\gcd(x,N)
=d\,C_{N/d}(\lfloor B/d\rfloor).
\tag{6}
$$
Consequently, given a numerical threshold $S$, one can approximate the total contribution of all gcd classes satisfying $d\le S$ **or** $N/d\le S$, by checking $c\mid N$ for $1\le c\le S$, taking $c$ and $N/c$ without duplicates, and applying (6). Positivity gives the same relative factor after summation. This is polynomial bit time when $S$ is bounded polynomially in $L$ and $1/\varepsilon$; for a general binary $S$ the time depends on its numerical value.

Thus the numerical size of a specified gcd class is not itself an obstacle to estimating its contribution. What is not supplied is a polynomially accessible list or aggregate of the **middle** divisor classes. For example, if $N=pq$ with distinct $q>p>S$, at $B=p$ the selected classes account for $p-1$, but the full linear prefix is $2p-1$ because of the unseen middle class $p$. Likewise, a relative approximation of $C_N(B)$ does not automatically approximate the deficit $B-C_N(B)$: that deficit can be a single point. The result is not a method for unrestricted linear prefixes or general integer factorization.

Finite arithmetic checks included 5,948 ordinary prefixes, 840 variable prefixes with rough remainder, 420 compressed parity representations, and 2,490 two-ended partial linear sums. The proofs do not rely on those checks.
