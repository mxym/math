# A Dirichlet-weight certificate for genuinely short gcd prefixes

Let $N\ge2$, let $L$ be its binary length, and write
$G_{N,k}(B)=\sum_{1\le x\le B}\gcd(x,N)^k$ with a fixed integer $k\ge1$.
The [earlier sufficient condition](./certified-partial-prefix-gcd-counts.md) often relied on an integer in the prefix divisible by the entire rough part of $N$. Here no such point is required. We give a checkable positive estimate from $N,B$ and show that it applies to some prefixes of size $\exp(\Theta(\sqrt L))$ even with an unfactored cofactor of size $\exp(\Theta(L))$.

The certificate is valid for every input on which it succeeds. It is not a guarantee of success for every requested $B$ and does not give a general integer factorization algorithm.

## 1. A tail bound using a weighted divisor sum of the known part

Choose a square cutoff $T\ge16L^2$. By trial division up to $T$, write $N=QR$, where all prime powers at primes at most $T$ are included in $Q$. The complete factorization of $Q$ is known and no factor of $R$ is used. Extend $G_{Q,k}$ by its defining sum beyond $Q$ if needed, and allow $Q=1$.

Define the explicit value
$$
K_Q=\sum_{d\mid Q}\frac{J_k(d)}{d^{k+1/2}}
=\prod_{p^a\parallel Q}\left(1+(1-p^{-k})\sum_{j=1}^a p^{-j/2}\right),
\qquad h=k+\tfrac12,
\tag{1}
$$
where $J_k$ is the positive Jordan weight. Then for any $1\le B\le N$,
$$
0\le G_{N,k}(B)-G_{Q,k}(B)
\le \frac{4L}{\sqrt T}\,B^h K_Q.
\tag{2}
$$

To prove it, expand $\gcd(x,R)^k=\sum_{e\mid R,\,e\mid x}J_k(e)$, and use $\gcd(ez,Q)=\gcd(z,Q)$ for $e\mid R$. This yields the exact positive sum
$$
G_{N,k}(B)=\sum_{e\mid R}J_k(e)G_{Q,k}(\lfloor B/e\rfloor).
\tag{3}
$$
For each $e$, expanding the inner sum over the divisors of $Q$ gives
$$
G_{Q,k}(\lfloor B/e\rfloor)=\sum_{d\mid Q}J_k(d)\lfloor B/(ed)\rfloor
\le (B/e)^h K_Q,
$$
since $\lfloor u\rfloor\le u^h$ for every real $u\ge0$ and $h\ge1$. As $J_k(e)\le e^k$, the contribution of $e>1$ in (3) is at most
$B^hK_Q\sum_{e\mid R,e>1}e^{-1/2}$. The latter divisor sum is at most
$$
\prod_{p\mid R}(1-p^{-1/2})^{-1}-1
\le e^{2L/\sqrt T}-1\le 4L/\sqrt T .
$$
Here there are at most $L$ distinct primes in $R$, all greater than $T$; also $2L/\sqrt T\le1/2$. This proves (2). It is the weighted cutoff bound rather than subtraction of two complete periods that is useful when $B<R$.

## 2. A checkable relative estimate and a guaranteed dyadic success

Fix rational $0<\varepsilon\le1$. Obtain a lower estimate $A_-$ for $G_{Q,k}(B)$ satisfying $G_{Q,k}(B)\le(1+\varepsilon/2)A_-$ by the [known-factor approximation scheme](./prefix-gcd-count-approximation.md). For $B>Q$, use complete periods plus a residual prefix, computing the full-period sum from the known prime powers. Obtain a rational upper estimate $\Lambda_+$ of $B^h K_Q$ within the same factor $1+\varepsilon/2$. The product (1) allows this with outward rational rounding. In detail, its at most $L$ local factors are each at least one, and there are at most $L$ prime-power terms in total. Upper bounds for reciprocal square roots are obtained from positive rounded-down square roots by integer square root at a rational fixed-point scale, with the required precision polynomial in $L$ and the encoding of $\varepsilon$. Using relative error $O(\varepsilon/L)$ in each factor, and in $\sqrt B$, suffices; all involved magnitudes have polynomial bit length for fixed $k$.

If
$$
(4L/\sqrt T)\Lambda_+\le(\varepsilon/2)A_-,
\tag{4}
$$
then $A_-\le G_{N,k}(B)\le(1+\varepsilon)A_-$. All quantities used in (4) are rational. Its bit cost is polynomial in $L,1/\varepsilon$ and the numerical value of $T$. It does not enumerate divisors of $Q$ or of $R$.

Take in particular
$$
\sqrt T=\left\lceil 128\cdot 4^k,L(L+1)/\varepsilon\right\rceil .
\tag{5}
$$
This is a polynomial numerical cutoff for fixed $k$. Assign a positive weight $w_d=J_k(d)/d^h$ to each divisor of $Q$, total $K_Q$. Partition these divisors into dyadic bands: the band containing $1$ has cutoff $1$; the subsequent bands have $2^{j-1}<d\le2^j$ with cutoff optionally clipped at $Q$. There are at most $L+1$ bands. If a band with cutoff $B_0$ contains at least $K_Q/(2(L+1))$ of weight, then every divisor in that band is greater than or equal to $B_0/2$ and contributes at least $J_k(d)$. Consequently
$$
G_{Q,k}(B_0)\ge \frac{2^{-h} B_0^h K_Q}{2(L+1)}.
\tag{6}
$$
For any $B\in[B_0,\min(2B_0,N)]$, monotonicity preserves this lower bound. Then $\Lambda_+/A_-\le9\cdot 4^k(L+1)$, using the two factors $1+\varepsilon/2\le3/2$, (6), and $B/B_0\le2$. Equations (4) and (5) now guarantee certification. At least one band always has enough weight, and a passing cutoff can be found by testing at most $L+1$ dyadic cutoffs; the algorithm need not compute the weights of individual bands. This statement by itself permits a small cutoff, such as $1$.

## 3. Certified cutoffs far below the unknown cofactor

Consider inputs with $Q=\prod_{p\le Y}p$ and with $\log R=\Theta(Y)$, where every prime of $R$ exceeds the cutoff (5). The trial division then yields exactly this $Q$ for large $Y$. This class is nonempty with composite $R$ of two comparably large primes, by Bertrand's postulate in two disjoint intervals with endpoints exponential in $Y$. No construction or factorization of $R$ is required of the estimator. By the [prime number theorem](https://doi.org/10.1080/00029890.1997.11990704), $L=\Theta(Y)$.

Under the law $\Pr(d)=w_d/K_Q$ on divisors of this $Q$, the prime indicators are independent, and the inclusion probability at $p$ is
$$
u_p=\frac{(1-p^{-k})p^{-1/2}}{1+(1-p^{-k})p^{-1/2}}
=p^{-1/2}+O(p^{-1}).
$$
Thus the mean of $\log d$ is $(2+o(1))\sqrt Y$, by partial summation from $\sum_{p\le x}\log p\sim x$, and its variance is at most $O(\sqrt Y\log Y)$ by independence. Chebyshev's inequality puts at least half the mass at $\log d=\Theta(\sqrt Y)$, for example between half and three halves of the mean. At least one intersecting dyadic band has weight $K_Q/(2(L+1))$. Its cutoff satisfies $B_0=\exp(\Theta(\sqrt L))$ and $2B_0<R$ for large $Y$, so its entire factor-two interval is certified by (6). The scan can be limited to this logarithmic range, using the largest prime of the computed $Q$, which is asymptotic to $Y$.

The example proves that the test can succeed on genuinely short prefixes without any point containing the whole rough part. It does not supply a guarantee for variable arbitrary short cutoffs on rough inputs with $Q=1$, nor any way to turn a successful cutoff into an unconditional factorization. The count identity, positive Rankin bound, and prime-number estimates are standard tools; the statement is their explicit algorithmic error certificate and the verified short-prefix range.

Finite checks used outward rational enclosures on 4,900 tails and 706 dyadic certificates, including six short cases with primorial known part. None of the finite checks is needed for the proof.
