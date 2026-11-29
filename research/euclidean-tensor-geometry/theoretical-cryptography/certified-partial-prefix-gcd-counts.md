# Certified prefix gcd estimates without a full factorization

Write $G_{N,k}(B)=\sum_{1\le x\le B}\gcd(x,N)^k$, as in the [prefix-count equivalence](./prefix-gcd-count-approximation.md). Fix an integer $k\ge2$. We give an a posteriori error certificate that can be computed from $N,B$ in polynomial bit time after a specified small-prime cutoff. It extends the easy endpoint to genuine shorter prefixes. It does not supply a uniform estimate at all cutoffs.

Let $N\ge2$, $0\le B\le N$, $L$ the binary length of $N$, and $T\ge2L$ an integer. By trial division through $T$ write $N=QR$, with $Q$ the product of the full prime powers of $N$ at primes at most $T$. Thus the factorization of $Q$ is explicitly known and every prime of $R$ is greater than $T$. No factor of $R$ is required. Write
$$
S_{Q,k}(H)=\sum_{d\mid Q,\ d\le H}\frac{J_k(d)}d,
\qquad H=\left\lfloor\frac B{T+1}\right\rfloor,
$$
where $J_k$ is the Jordan weight. Define
$$
A=G_{Q,k}(B)+(R^k-1)G_{Q,k}(\lfloor B/R\rfloor).
\tag{1}
$$
Here $G_{Q,k}$ is extended by its defining sum to all nonnegative cutoffs, also when $Q=1$.

**Tail bound.** For $R>1$,
$$
0\le G_{N,k}(B)-A\le \frac{3L}{T}\,B R^{k-1}S_{Q,k}(H).
\tag{2}
$$
When $R=1$ the factorization is already known. In (1), the rough-part weight is retained exactly at multiples of $R$ and replaced by $1$ at other positions. Indeed, $\gcd(x,N)=\gcd(x,Q)\gcd(x,R)$, and for $x=Rz$ we have $\gcd(x,Q)=\gcd(z,Q)$.

For the upper bound, expand $\gcd(x,Q)^k$ in positive Jordan weights over divisors of $x$ and $Q$. At positions not divisible by $R$, the excess $\gcd(x,R)^k-1$ expands using only divisors $1<e<R$ of $R$. Summing also over the positions divisible by $R$ can only enlarge this excess bound. All $e>1$ in the expansion are greater than $T$, so a term with $d\mid Q$ contributes only if $d\le H$. Bounding $\lfloor B/(de)\rfloor\le B/(de)$, the resulting upper bound is
$$
B S_{Q,k}(H)\sum_{1<e<R,\ e\mid R}J_k(e)/e.
\tag{3}
$$
For the last sum, use
$$
\sum_{e\mid R,\ e<R} J_k(e)/e
=\frac{G_{R,k}(R)-J_k(R)}R.
$$
The normalized endpoint product in the [earlier note](./prefix-gcd-count-approximation.md#4-the-full-endpoint-is-easier-for-powers-at-least-two) gives
$G_{R,k}(R)/R^k\le e^{L/T}$. Also
$J_k(R)/R^k=\prod_{p\mid R}(1-p^{-k})\ge1-L/T^k$.
Since $L/T\le1/2$, the difference is at most $2L/T+L/T^k\le3L/T$. Substituting into (3) proves (2).

## A checkable polynomial-time condition

For rational $0<\varepsilon\le1$, compute an estimate $A_-$ with
$A_-\le A\le(1+\varepsilon/2)A_-$ and an estimate $S_+$ with
$S_{Q,k}(H)\le S_+\le(1+\varepsilon/2)S_{Q,k}(H)$.
These estimates use only the known factors of $Q$:
- For $G_{Q,k}$ use the cumulative-weight compression and floor approximation from the earlier note. Cutoffs above $Q$ are handled by the full-period sum and the residual prefix; the period sum can be computed exactly from the known prime powers. The sum (1) uses only nonnegative coefficients.
- For $S_{Q,k}$ use the same cumulative compression on the **integer** weights $QJ_k(d)/d$, which factor over the known prime powers. For $p^a\parallel Q$ and exponent $j$ in $d$, the local weight is $p^{a-j}J_k(p^j)$. The total weight is at most $Q^{k+1}$, so the number of retained breakpoints remains polynomial. An underestimate for the integer-weight sum divided by $Q$, then multiplied by $1+\varepsilon/2$, is a valid $S_+$.

Return $A_-$ as certified whenever
$$
\frac{3L}{T} B R^{k-1}S_+\le(\varepsilon/2)A_-.
\tag{4}
$$
Then $A_-\le G_{N,k}(B)\le(1+\varepsilon)A_-$ by (2). The test is an exact rational comparison. Its bit cost is polynomial in $L$, the **numerical value** of $T$, and $1/\varepsilon$ (and in the encoding length of the accuracy parameter). In particular the cost is polynomial in $L$ and $1/\varepsilon$ when $T$ is chosen polynomially in them. If (4) fails, nothing about the target approximation is claimed.

As a concrete all-parameter promise, fix an integer $C\ge1$ and suppose there is a divisor $a\le L^C$ of $N$ with $B\ge N/a$. This premise is itself polynomial-time checkable by enumerating the possible $a$. Choose
$$
T=\left\lceil 32 L^{Ck+2}/\varepsilon\right\rceil .
$$
Then (4) always holds unless $R=1$, in which case the factored-input approximation already applies. In fact $a\mid Q$, so the single position $N/a$ is a multiple of $R$ counted with weight $(N/a)^k$ in (1). Thus $A_-\ge(2/3)(N/a)^k$. On the other hand,
$$
S_{Q,k}(H)\le G_{Q,k}(Q)/Q
\le Q^{k-1}\prod_{p\mid Q}(1+1/p)
\le Q^{k-1}(1+\log Q).
$$
The last inequality follows by expanding the product and comparing with the harmonic sum through $Q$. Since $B\le N$ and $1+\log Q\le2L$, the left side of (4) is at most $(9L^2/T)N^k$, at most $(\varepsilon/2)A_-$ for the indicated $T$. This includes every even $N$ at every $B\ge N/2$, with no promise on the bit length or factorization of its unfactored part. It also includes the endpoint $a=1$.

## Remaining gap for variable prefixes

Without a known retained contribution, the omission in (1) can be arbitrarily large. If $N=pq$ with distinct $q>p>T$, then $Q=1$ and at $B=p$ the estimate (1) is just $p$, whereas the true value is $p-1+p^k$. Thus a valid full-period truncation is not a valid relative prefix truncation.

The general approximation problem for these powers also stays equivalent to classical factorization even at polynomial-in-bit-length error factors. More precisely, fix an integer $D\ge1$. An estimate $A'$ on arbitrary variable prefixes satisfying
$$
G_{N,k}(B)/L^D\le A'\le G_{N,k}(B)
$$
would suffice for the same deterministic polynomial-time Turing reduction. This is because small prime divisors up to $2L^D$ can be handled directly in polynomial bit time. After their exclusion, the least prime $p$ is greater than $2L^D$, and for $B\ge p$ the earlier gap proof gives $G_{N,k}(B)\ge B(1+p/2)$, using $(p^k-1)/(2p-1)\ge p/2$. For $B<p$ the sum is exactly $B$. The uniform threshold therefore still separates these two cases. The reverse reduction follows from the earlier factored-input approximation; this equivalence does not provide such an unfactored-input estimate. At $D=0$ the requested count is exact: the forward implication still holds, but the reverse implication does not follow from the approximation scheme.

The integer bounds were separately checked in 27,424 finite tail cases, 94 certificate checks on long prefixes (including large known parts), and 124,749 first-nonunit quadratic gap checks. These tests are arithmetic checks only and are not used by the proofs.
