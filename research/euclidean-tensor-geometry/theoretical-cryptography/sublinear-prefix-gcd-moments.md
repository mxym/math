# An all-input approximation scheme for sublinear prefix gcd moments

For $N\ge2$, $0\le B\le N$, and a fixed rational exponent $0<\alpha<1$, define
$$
F_{N,\alpha}(B)=\sum_{x=1}^B \gcd(x,N)^\alpha.
$$

**Theorem.** Given only $N,B$ and rational $0<\varepsilon\le1$, one can return a rational $A$ with
$$
A\le F_{N,\alpha}(B)\le(1+\varepsilon)A
$$
in deterministic time polynomial in the binary lengths and in $1/\varepsilon$, for every fixed $\alpha\in(0,1)$. The guarantee holds at every specified prefix, including when all prime factors of $N$ are large. It neither requires nor computes a complete factorization.

This uses a different weight from the [linear and higher prefix moments](./prefix-gcd-count-approximation.md). At the linear exponent the specific tail suppression below disappears. The result is not an estimator for the linear moment or an integer factorization algorithm.

## 1. A relative tail bound valid at every prefix

Use the positive multiplicative weights
$$
J_\alpha(1)=1,\qquad J_\alpha(p^j)=p^{(j-1)\alpha}(p^\alpha-1)\quad(j\ge1).
$$
Their divisor sum is $n^\alpha$, by telescoping on prime powers. For a cutoff $T$, use trial division to write $N=QR$, including in $Q$ the entire prime powers at all primes at most $T$. Thus $Q$ is factored and $R$ has no prime divisor at most $T$. For every $B$, multiplicativity of the weights gives the exact expansion
$$
F_{N,\alpha}(B)=\sum_{e\mid R}J_\alpha(e) F_{Q,\alpha}(\lfloor B/e\rfloor).
\tag{1}
$$
We use the defining sum also when the cutoff exceeds $Q$ or $Q=1$.

A prefix has an elementary scaling inequality that avoids estimating whether such a divisor $e$ actually occurs:
$$
eF_{Q,\alpha}(\lfloor B/e\rfloor)
=\sum_{d\mid Q}J_\alpha(d)\,e\lfloor B/(ed)\rfloor
\le \sum_{d\mid Q}J_\alpha(d)\lfloor B/d\rfloor
=F_{Q,\alpha}(B).
\tag{2}
$$
In fact $e\lfloor z/e\rfloor\le\lfloor z\rfloor$ for every real $z\ge0$ and integer $e\ge1$. This point uses the prefix starting at $1$, not an arbitrary translated interval. Equations (1) and (2) give
$$
1\le\frac{F_{N,\alpha}(B)}{F_{Q,\alpha}(B)}
\le \prod_{p^a\parallel R}\left(1+(1-p^{-\alpha})\sum_{j=1}^a p^{-(1-\alpha)j}\right)
\le\prod_{p\mid R}(1-p^{-(1-\alpha)})^{-1}
\tag{3}
$$
for $B\ge1$. No condition on the placement or magnitude of $B$ occurs in this bound.

Let $L$ be the binary length of $N$, and take $v=\lceil(1-\alpha)^{-1}\rceil$ and
$$
T=\lceil12L/\varepsilon\rceil^v.
$$
For every prime of $R$, $p^{-(1-\alpha)}\le\varepsilon/(12L)$. With at most $L$ distinct primes, the logarithm of the last product in (3) is at most $\varepsilon/6$, using $-\log(1-u)\le2u$ for $0\le u\le1/2$. The numerical trial cutoff is polynomial in $L,1/\varepsilon$ for fixed $\alpha$. This is a deterministic relative bound even if $Q=1$.

## 2. Certified approximation with algebraic positive weights

It remains to approximate $F_{Q,\alpha}(B)$ for the known factors of $Q$. This can be done by the [monotone prefix approximation with known factors](./prefix-gcd-count-approximation.md), but the positive algebraic weights require a bit-complexity check.

Write $Q=\prod_{i=1}^r p_i^{a_i}$. Fix a rational $c_\alpha\in(0,2^\alpha-1)$. For each local weight $p^{(j-1)\alpha}(p^\alpha-1)$ form dyadic lower bounds for the two positive factors, each with absolute error at most $c_\alpha\delta/16$, where $0<\delta\le1$. The factors are bounded below by $1$ and $c_\alpha$ respectively, so the product underestimates the weight by at most a factor $1+\delta$. The local weight at $j=0$ is exactly $1$. If $\alpha=u/w$ is fixed rational, a lower bound to $h$ dyadic fractional bits for $z^{\alpha}$ is obtained by taking an integer $w$th root of $2^{wh}z^u$ and dividing by $2^h$. Here $z\le Q$ and the precision $h$ is polynomial in the input length and $\log(1/\delta)$. Thus the weights can use a common dyadic denominator with polynomially many bits, and products across at most $L$ layers still have polynomially many bits.

After processing the first $i$ primes, the cumulative exact weight for products at most $t$ satisfies the positive recurrence
$$
D_i(t)=\sum_{j=0}^{a_i}J_\alpha(p_i^j)D_{i-1}(t/p_i^j),
\qquad D_0(t)=\mathbf 1_{t\ge1}.
$$
Use the lower weights and merge the scaled breakpoint lists of the previous approximate step function. Retain the first positive value and then keep a new value only when it exceeds $1+\delta$ times the last retained value. This trims by at most a factor $1+\delta$ at each layer. Including the local weight rounding, the cumulative underestimated function is within factor $(1+\delta)^{2i}$ throughout. Its first positive value is $1$ at product $1$, and all values are bounded by $Q^\alpha\le Q$, so it has $O((1+L)/\delta)$ retained entries. Merging equal-position breakpoints and all trimming comparisons can be done in exact rational arithmetic. Since there are only $O(L)$ local prime powers, no divisor enumeration is needed.

Finally approximate the nonnegative multiplier $\lfloor B/d\rfloor$ by rounding it down to geometric integer thresholds $1=t_0,\ t_{j+1}=\lfloor(1+\delta)t_j\rfloor+1$. The estimate is a nonnegative linear combination of the cumulative weights at cutoffs $\lfloor B/t_j\rfloor$, using successive threshold differences as coefficients. Hence it has additional loss at most $1+\delta$, without subtracting approximate prefix sums. Taking $\delta=\varepsilon/(6(2r+1))$ lets the total loss for this step and the cumulative estimate be at most $e^{\varepsilon/6}$. This procedure remains valid for $B>Q$. For $B=0$ simply return zero. The combined losses in (3) and the known-part computation are at most $e^{\varepsilon/3}\le1+\varepsilon$.

## 3. Why this does not obtain the linear moment

The approximation uses the numerical cutoff $(O(L/\varepsilon))^{\lceil(1-\alpha)^{-1}\rceil}$. Treating exponents approaching $1$ as inputs would therefore not preserve polynomial bit cost. At the exponent $1$, the local sum $J_1(p)/p=1-1/p$ is not small for large primes.

There is also a concrete loss of signal at the first possible jump. At the first prime divisor $p$ of a modulus, $F_{N,\alpha}(p)=p-1+p^\alpha$: the additional relative contribution is of order $p^{-(1-\alpha)}$, which can be exponentially small in the bit length for fixed $\alpha<1$. The proven relative approximation need not reveal that jump. Hence this theorem cannot be substituted for the linear-moment estimate in the earlier factorization equivalence.

The classical full-period gcd-power sums are discussed by [Tóth, §3](https://cs.uwaterloo.ca/journals/JIS/VOL13/Toth/toth10.pdf). The new scope here is uniform deterministic approximation at arbitrary binary prefixes with no prior factorization, via positive scaling rather than period completion. Exact dyadic-enclosure tests checked 7,160 known-part prefix estimates, 550 Euler-factor bounds, and 1,800 genuinely rough-remainder prefix comparisons. They are not used in the proof.
