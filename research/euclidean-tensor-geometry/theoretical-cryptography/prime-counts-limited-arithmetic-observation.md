# Prime counts after limited arithmetic observation

This note studies a restricted statistical observation problem for ordinary integers. It uses neither gcd-prefix moments nor their normalization. The observer is **not** given unrestricted access to the integer; the upper bound is therefore not a statement about the bit complexity of general integer factorization.

Let $X\to\infty$, put $L=\lceil\log_2(X+1)\rceil$ and $v=\log\log X$, and let $N$ be uniform in a public, finite arithmetic progression
$$
\mathcal A=\{a+j\,2^b:0\le j<M\}\subset[1,X],
\qquad
q=\frac{\log X}{\log M}=o(\sqrt v).                                  \tag{1}
$$
In particular, this includes fixing any high and low binary blocks while leaving a contiguous middle block of length $h$ with $h\sqrt{\log L}/L\to\infty$. A fixed positive fraction left unknown is more than sufficient.

Fix a positive integer $C$. Give the observer the full valuation panel
$$
Q=\prod_{p\le y}p^{\nu_p(N)},\qquad y=L^{C+3},
$$
or equivalently every $\nu_p(N)$ for $p\le y$. In addition, it can make adaptive queries of the form $\gcd(N,m)$, for **positive** integers $m$ of total query bit length at most $L^C$. This budget applies to every transcript. Computation from the visible data itself is unrestricted. Randomized observers use randomness independent of $N$.

**Theorem.** For either $\nu=\omega$, the count of distinct prime factors, or $\nu=\Omega$, the count with multiplicity, the best possible success probability for an error window of radius $c\sqrt v$ satisfies, for every fixed $c\ge0$,
$$
\sup_{\widehat\nu}\Pr\bigl(|\widehat\nu-\nu(N)|\le c\sqrt v\bigr)
=2\Phi(c)-1+o(1).                                                    \tag{2}
$$
Here $\Phi$ is the standard normal CDF and the supremum is over the described observers. The lower bound is attained asymptotically by the no-query estimate
$$
\widehat\nu=\nu(Q)+\log\log X-\log\log y.                              \tag{3}
$$
With full input $N$ the quantity (3) is itself computable to $O(1)$ rounding error in deterministic polynomial bit time by extracting the valuations up to $y$; its accuracy claim is distributional. The upper bound in (2) does not constrain an algorithm that inspects the other bits of $N$.

## 1. Uniform product model on the public progression

Take
$$
u=(\sqrt v/q)^{1/2},\qquad z=M^{1/u}.
$$
Then $u\to\infty$, $qu/\sqrt v\to0$, and $z>y$ for all sufficiently large $X$. The odd-prime valuation vector through $z$ is within $o(1)$ in total variation of independent geometric laws $\Pr(G_p=k)=(1-1/p)p^{-k}$. This statement also includes the needed two-adic coordinate in the following sense. If $2^b$ does not divide $a$, $\nu_2(N)$ is fixed. Otherwise $N/2^b$ ranges over $M$ consecutive positive integers; model all its prime valuations, including two, then add $b$ to its two-adic coordinate.

Here are the details for application of the sieve input rather than an appeal to an unconditional Erdős–Kac limit. On the first progression, use only odd primes through $z$. On the consecutive progression use all primes through $z$. For each integer $d$ supported on the chosen primes, exact counting in a single residue class gives
$$
\big|\Pr(d\mid N)-1/d\big|\le 1/M                                   \tag{4}
$$
in the first case, and the same bound with $N/2^b$ in the second. Apply [Gorodetsky, *A Kubilius model for sieve-theoretic sequences*, Theorem 2.3](https://arxiv.org/pdf/2608.14190v1) with $g(d)=1/d$ on the selected prime monoid and zero outside, prime cutoff $z$, and theorem parameters $T=M^{1/4}$ and $S=M^{1/2}$. Its condition $S/T\ge z$ holds for large $X$. The local ratios $g(pd)/g(d)=1/p$ satisfy the dimension-one product bound (2.3) of that theorem by Mertens' product estimate; omitting two does not increase the product.

For the theorem's term $D_1$, the first sum is the probability that $\prod p^{G_p}>T$. It is $O(1/u)$ by Markov on its logarithm, because the mean is $\sum_{p\le z}\log p/(p-1)=O(\log z)$. The latter estimate follows, for example, by bounding the product of the primes in $(t,2t]$ by $\binom{2t}{t}$ at dyadic integer $t$. For $d\le T$, the argument of the sieve error $f$ in its second sum is $\log(S/d)/\log z\ge u/4$; that error tends uniformly to zero and the sum of the model masses is at most one. Finally $D_2=O(M^{-1/2}\log M)$ by (4): each bracket in $D_2$ is $O(\log M)$ since $2\omega(d)\le2\log_2 S$ and $\prod_{p\le z}(1+1/p)=O(\log z)$. There are at most $S$ terms. This supplies a uniform total variation error for the progression and does not condition on any particular rare valuation panel.

## 2. A polynomial-bit adaptive transcript adds asymptotically no data

Simulate the observer by answering its queries using $\gcd(Q,m)$ instead of $\gcd(N,m)$. On the first disagreement, a prime $p>y$ dividing $N$ divides one of the simulated queries. The total number of distinct prime divisors of all integers on any simulated query path is at most $L^C$, since the sum of the base-two logarithms of the queries is at most the total bit length and is at least the number of distinct primes in their product. We do not need to factor those integers to use this bound.

For $y<p\le z$, condition in the **independent model** on $Q$ and the observer's independent coins. The simulated path is then fixed, and its union probability of hitting such a divisor is at most $L^C/y$. Transfer this event to the actual distribution with the total variation error in §1. This treats the whole adaptive path at once, not each query with a new independence assertion.

Primes larger than $z$ need not be independent. Write $Q_{\rm odd}=Q/2^{\nu_2(N)}$. Equation (4) for odd prime powers gives
$$
\mathbf E\log Q_{\rm odd}
\le \sum_{p\le y}\frac{\log p}{p-1}+\frac{y\log X}{M}
=O(\log L).
$$
Thus $Q_{\rm odd}\le e^{v^2}$ with probability $1-o(1)$. The two-adic exponent has at most $L+1$ possibilities even if its numerical contribution to $Q$ is huge. After fixing the random coins, there are at most $(L+1)\lfloor e^{v^2}\rfloor$ possible simulated paths on these typical panels. For each candidate odd prime $p>z$ selected by any of them, the unconditional probability that $p\mid N$ is at most $1/z+1/M$, by the same residue count; primes greater than $X$ have probability zero. A union bound over all these paths is
$$
O\!\left((L+1)e^{v^2}L^C(1/z+1/M)\right)=o(1).
$$
Here $\log z=(\log X)/(qu)\gg(\log X)/\sqrt v$, far larger than $v^2+C\log L$. This part deliberately drops the condition that the candidate path is the one selected by the true $Q$. The bounds are uniform in the coins and the observer. It follows that the true and simulated transcripts agree with probability $1-o(1)$, including all outputs computed from them.

## 3. Conditional Gaussian uncertainty and the optimal window

Split
$$
\nu(N)=\nu(Q)+W+U,
$$
where $W$ counts primes in $(y,z]$ and $U$ counts those above $z$, with the indicated convention for multiplicity. We have the deterministic bound $0\le U\le \log X/\log z=qu=o(\sqrt v)$. In the model of §1, $W$ is independent of the entire $Q$. For $\omega$ it is a sum of independent Bernoulli variables of success probabilities $1/p$ on $(y,z]$; for $\Omega$ it is the corresponding sum of independent geometric variables. For both,
$$
\begin{aligned}
\mu&=\log\log z-\log\log y+O(1),\\
\sigma^2&=\log\log z-\log\log y+O(1)\sim v,\\
\mu&=\log\log X-\log\log y+o(\sqrt v).
\end{aligned}
$$
This uses Mertens' reciprocal-prime estimate and the convergence of $\sum_p p^{-2}$ for the difference from the geometric mean and variance. Also $\log\log z=v-\log(qu)$, and $\log(qu)=O(\log v)$, while $\log\log y=O(\log v)$. The third absolute centered moment of either local variable is $O(1/p)$, so independent-sum Berry–Esseen gives uniform normal approximation with error $O(1/\sqrt v)$.

Replace an arbitrary observer by the simulated one at probability cost $o(1)$. The difference $\widehat\nu-\nu(Q)$ now depends only on $Q$ and independent coins. If it succeeds, then $W$ lies in a possibly shifted interval of radius $(c+o(1))\sqrt v$ around this difference, since $U$ is small. Transfer $(Q,W)$ to the product model, condition on the center, and use the Gaussian fact that intervals of fixed length have maximal mass when centered at zero. The bound $2\Phi(c)-1+o(1)$ follows uniformly. Conversely (3) centers the sum at $\mu+o(\sqrt v)$, so its success follows by the same approximation and the deterministic bound on $U$; for $c=0$ only the upper limit zero is needed. Rounding the estimate by $O(1)$ does not change the conclusion.

## Scope and sources

The normal scale itself is classical [Erdős–Kac](https://combinatorica.hu/~p_erdos/1940-12.pdf). The stronger input here is the geometric **joint valuation** approximation, not an unconditional limit law for one scalar. The cited [published Gorodetsky paper](https://doi.org/10.1007/s10476-026-00178-w) is used under the explicit progression divisibility counts, followed by the two-range adaptive-transcript comparison. No priority claim for a wider observation model is made. In particular a typical-panel union bound is not a pointwise statement for every panel, and the upper bound does not apply when the observer is given all the bits of $N$, when it can query zero, or when its query lengths are not controlled. There is no algorithm to obtain the missing ordinary-input factorization from this result.

Finite arithmetic checks: 24,840 odd-divisibility progression comparisons, 10,764 two-adic coordinate checks, and 10,000 small adaptive simulation paths. These check elementary identities and not the asymptotic sieve or the normal limit.
