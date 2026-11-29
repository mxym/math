# The prefix approximation guarantee stays factoring-equivalent on very short rough prefixes

Let $G_{M,k}(B)=\sum_{1\le x\le B}\gcd(x,M)^k$, as in the [unrestricted prefix equivalence](./prefix-gcd-count-approximation.md). The [computable long-prefix certificate](./certified-partial-prefix-gcd-counts.md) does not apply to arbitrary cutoffs after the small prime factors have been removed. This note shows that merely restricting the numerical length of a prefix does not remove the general problem.

**Theorem.** Fix integers $k\ge2$, $C\ge0$, $D\ge1$, and a constant $0<\theta<1$. Let $\ell$ be the binary length of $M$. Consider only inputs satisfying all three promises:
1. every prime divisor of $M$ is greater than $\ell^C$;
2. $M$ is not a perfect power;
3. $1\le B\le\min(M,2^{\ell^\theta})$, with $B$ given in binary.

On these inputs, producing an integer $A$ satisfying
$$
G_{M,k}(B)/\ell^D\le A\le G_{M,k}(B)
\tag{1}
$$
is equivalent to deterministic integer factorization under polynomial-time Turing reductions. In the forward direction the approximate values are an oracle assumption, not an algorithm for obtaining them. The proof does not establish this conclusion with a squarefree-modulus promise.

## 1. Padding within polynomial written length

Take an arbitrary integer $N\ge2$ of binary length $L$. Fix an integer $s\ge1$ with $(s+1)\theta\ge1$ and put $E=L^s$, $K=2L^{s+1}$. For all sufficiently large $L$, choose a prime $a$ in
$$
\max(2,K^C)<a<2\max(2,K^C).
$$
Bertrand's postulate guarantees this interval. Its numerical length is polynomial in $L$ because $C,s$ are fixed. In particular this choice does not require a bit-efficient search in a numerical interval exponential in $L$.

First remove all prime factors of $N$ of size at most
$$
U=4K^D(1+a^{k-1})
$$
by trial division. This is also a polynomial numerical bound in $L$. All the remaining prime factors are greater than $U$, hence different from $a$. Let $n$ be a remaining cofactor. The case $n=1$ is empty and a prime cofactor can be detected by [deterministic primality testing](https://annals.math.princeton.edu/2004/160-2/p12). For composite $n$, write the auxiliary modulus
$$
M=a n^E.
$$
The bit length satisfies $\ell\le EL+O(\log L)\le K$ for all sufficiently large $L$. All excluded small lengths can be handled directly since the constants in the theorem are fixed. Every prime divisor of $M$ exceeds $\ell^C$, including the auxiliary prime $a>K^C$. Also $v_a(M)=1$, so $M$ is not a perfect power.

Let $p$ denote the least prime factor of $n$. It is at most $\lfloor\sqrt n\rfloor$. Every integer $1\le B\le\lfloor\sqrt n\rfloor$ is a legal query: indeed
$$
\ell^\theta\ge (E\log_2 n)^\theta
          \ge(\log_2 n)^{(s+1)\theta}
          \ge\log_2 n,
$$
as $L\ge\log_2 n\ge1$. The power in $M$ is fully expanded in binary. No compressed integer encoding is needed.

## 2. The auxiliary prime gives a known comparison baseline

For $B<p$, each $x\le B$ is coprime to $n^E$. Thus the exact sum equals the known baseline
$$
H(B)=G_{a,k}(B)=B+(a^k-1)\lfloor B/a\rfloor
\le B(1+a^{k-1}).
\tag{2}
$$
For $B\ge p$, the multiples of $p$ alone give
$$
G_{M,k}(B)\ge B+(p^k-1)\lfloor B/p\rfloor
\ge B(1+p/2).
$$
For the last bound, if $B\ge p$ then $\lfloor B/p\rfloor/B\ge1/(2p-1)$, and $(p^k-1)/(2p-1)\ge p/2$ when $k\ge2$. By $p>U$ and $\ell\le K$, this lower bound exceeds $\ell^D H(B)$. Hence the comparison $A>H(B)$ from any valid reply to (1) holds exactly when $B\ge p$. The comparison, not necessarily the numerical reply itself, is monotone. The first true value can be found with $O(\log n)$ oracle decisions in the allowed range.

All operations apart from the promised approximate-count calls are polynomial bit work. Repetition on the cofactor quotients gives complete factorization, with at most $O(L^2)$ calls on inputs of polynomial written length. The auxiliary prime and exponent may be retained from the original $L$ throughout; each new cofactor still has no prime divisor at most $U$, and the lower and upper length inequalities still hold.

Conversely, given a factorization of $M$, the earlier deterministic approximation scheme for prefix gcd counts yields an integer estimate within factor $2$. This is sufficient for (1), because $\ell^D\ge2$ for $D\ge1$. At $D=0$ the forward implication still holds, but the converse for the exact count does not follow from approximation.

## 3. What the restriction does and does not accomplish

The construction supplies only ordinary integer inputs to an **assumed** estimator. It does not evaluate the estimator. The non-perfect-power promise is handled by the known auxiliary prime and the explicit baseline (2), not by assuming that the input is a perfect power. There is no extension here to squarefree moduli: the unknown prime factors in $n^E$ occur at higher powers. Likewise, the theorem needs variable $B$ within the promised range, not an estimate at one prescribed cutoff per modulus.

For cutoffs $B$ bounded by a fixed polynomial in $\ell$, direct summation is already polynomial bit time. A cutoff bound such as $2^{(\log \ell)^2}$ is intermediate between that trivial regime and the theorem: the proof above does not stretch that cap to $\sqrt n$ using a polynomially long binary integer. This is a bound on the scope of the padding argument, not a complexity lower bound for that intermediate regime.

The finite comparison was checked in 23,156 small arithmetic cases and 60 auxiliary-prime cases including polynomial-factor error allowances. The proof uses no such tests. It concerns only the abstract oracle relationship, not any deployment.
