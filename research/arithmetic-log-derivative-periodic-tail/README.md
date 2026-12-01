# Periodic large-value law for the arithmetic logarithmic derivative

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

For $n\ge1$, write
$$
 \mathrm{ld}(n)=\frac{D(n)}n=\sum_{p}\frac{v_p(n)}p,
$$
where $D$ is the arithmetic derivative ($D(p)=1$, $D(ab)=aD(b)+bD(a)$). Let $A(x,u)=\#\{n\le x:2\,\mathrm{ld}(n)\ge u\}$. The factor 2 is convenient for the dyadic period. All counts include positive integers only.

**Theorem.** There is a positive bounded continuous 1-periodic function $H$, with every Fourier coefficient nonzero, such that
$$
 A(x,u)=x\,2^{-u}\bigl(H(u)+o(1)\bigr)
 \tag{1}
$$
as $u\to\infty$ and $x\,2^{-\lceil u\rceil}\to\infty$, with no restriction on their relative rates. Thus the leading constant is genuinely phase-dependent. With independent random variables
$$
 \mathbb P(V_p=k)=(1-1/p)p^{-k}\quad(k=0,1,\ldots),\qquad
 W=\sum_{p\ge3}\frac{2V_p}{p},
$$
one can write
$$
 H(u)=\mathbb E\bigl[2^W g(u-W)\bigr],\qquad
 g(t)=2^{\,t-\lceil t\rceil}.
 \tag{2}
$$
In the limiting natural-density distribution of $2\,\mathrm{ld}(n)$, the right tail has the same asymptotic, with exponentially small relative error: for each $0<\delta<\tfrac32\log3-\log2$,
$$
 \mathbb P(V_2+W\ge u)=2^{-u}\bigl(H(u)+O_\delta(e^{-\delta u})\bigr).
 \tag{3}
$$

The final bounded distance to the maximum has an exact, rather than continuous-asymptotic, law. Write $K=\lfloor\log_2 x\rfloor$, $\rho=x/2^K\in[1,2)$. For each $a\ge0$, and simultaneously all $\rho$, once $K\ge C(a+1)$ for an absolute constant $C$,
$$
 A(x,K-a)=\mathcal B_a(\rho):=
 \sum_{\substack{m\ {\rm odd}\\m\ge1}}
 \left[\lfloor a+2\,\mathrm{ld}(m)\rfloor-
        \max(0,\lceil\log_2(m/\rho)\rceil)+1\right]_+ .
 \tag{4}
$$
This is a finite sum and, for fixed $a$, is a step function of $\rho$. It includes the exact unique maximizer $2^K$ of $\mathrm{ld}$ on $[1,x]$. The overlap with (1) is
$$
 \mathcal B_a(\rho)=\rho\,2^a\bigl(H(-a)+o(1)\bigr)
 \quad (a\to\infty),
 \tag{5}
$$
uniformly on $1\le \rho<2$.

## 1. The odd-part distribution and moment control

For odd $m$, put $W(m)=2\,\mathrm{ld}(m)$. Let $\mu_X=(2/X)\sum_{m\le X,\ m\ {\rm odd}}\delta_{W(m)}$; its mass is $1+O(X^{-1})$ as $X\to\infty$. The finite-prime valuations under this measure converge to the independent geometric variables in (2): any fixed vector of exact valuations is a union of congruence classes, and conditional on oddness its limiting probabilities factor by the Chinese remainder theorem. This convergence extends to their finite weighted sum; truncating valuations of a finite set at a fixed integer and using the geometric tail proves the usual finite-prime tightness. Moreover for $Y\ge3$ and $X\ge1$,
$$
 \frac2X\sum_{\substack{m\le X\\m\ {\rm odd}}}
 \sum_{p>Y}\frac{2v_p(m)}p
 \ \le\ 4\sum_{p>Y}\frac{1}{p(p-1)}\ \longrightarrow\ 0 .
$$
Here $v_p(m)=\sum_{j\ge1}\mathbf1_{p^j\mid m}$, and the bound counts multiples without even requiring oddness. The analogous tail of the model converges in $L^1$, so $W<\infty$ a.s. and $\mu_X$ converges weakly to its law $\mu$. The full limiting distribution follows in the same manner by including $p=2$, or by first conditioning on bounded $v_2(n)$ and bounding the discarded fraction.

For continuity of $\mu$, take a finite set of odd primes and inspect an atom of the law of their partial sum. Clearing denominators shows that the sum determines $V_p\bmod p$ for each prime in the set, since $2\prod_{q\ne p}q$ is invertible modulo $p$. Thus each atom has mass at most the product over this set of
$$
 \max_{r\bmod p}\mathbb P(V_p\equiv r\bmod p)
 =\frac{1-1/p}{1-p^{-p}}.
$$
Along the sets of odd primes at most $Y$, this product tends to zero because $\sum_p1/p=\infty$ and $\prod_p(1-p^{-p})$ converges to a positive number. Convolving the independent tail cannot increase the maximal atom. Therefore $\mu$ has no atoms. Weak convergence to a continuous distribution and convergence of the total masses now give
$$
 \sup_{v\in\mathbb R}|\mu_X([v,\infty))-\mu([v,\infty))|\longrightarrow0 .
 \tag{6}
$$
For example, cut the line at finitely many quantiles, control both tails, and use monotonicity between the grid points. This also applies to inclusive tails, since all model endpoints are continuity points.

For $0<s<\tfrac32\log3$, write $e^{sW(m)}=\sum_{d\mid m}b_s(d)$ on odd $m$, where $b_s$ is multiplicative and $b_s(p^j)=e^{2sj/p}-e^{2s(j-1)/p}\ge0$. Consequently
$$
 \int e^{sv}\,d\mu_X(v)
 \le 2\sum_{d\ {\rm odd}}\frac{b_s(d)}d
 =2\prod_{p\ge3}\frac{1-1/p}{1-e^{2s/p}/p}<\infty,
 \qquad X\ge1 .
 \tag{7}
$$
The last equality sums geometric series; $p\log p$ is increasing, so each denominator is positive, and the factors differ from 1 by $O_s(p^{-2})$. The model has the same expectation without the leading 2 by independence and monotone convergence. In particular some $s>\log 2$ is permissible.

## 2. The moving threshold and its nonconstant periodic profile

Let $k=\lceil u\rceil$, $\theta=k-u\in[0,1)$, and $Q=x2^{-k}$. For large $u$ we have $k\ge1$. All $n$ divisible by $2^k$ qualify, and the remaining $n=2^{k-j}m$ with $m$ odd are partitioned by $1\le j\le k$. This gives the exact decomposition
$$
 \frac{A(x,u)}{Q}=\frac{\lfloor Q\rfloor}{Q}
  +\sum_{j=1}^k2^{j-1}\,\mu_{Q2^j}([j-\theta,\infty)).
 \tag{8}
$$
We may assume $Q\ge1$. From (7) for any fixed admissible $s>\log 2$, the weighted tail terms are bounded by $O_s(e^{-(s-\log 2)j})$ uniformly in $Q,j,\theta$, both for $\mu_{Q2^j}$ and for $\mu$. Truncate at a fixed $j$, apply (6) as $Q\to\infty$, then let the truncation grow. Thus (8) is
$$
 1+\sum_{j\ge1}2^{j-1}\mathbb P(W\ge j-\theta)+o(1)
 =\mathbb E 2^{\lfloor W+\theta\rfloor}+o(1).
$$
The error tends to zero jointly in $Q,u$ by this fixed-truncation argument and is uniform in $\theta$. Because $W+\theta\ge0$, the equality follows from $2^h=1+\sum_{j=1}^h2^{j-1}$ for integer $h\ge0$. The identity $\lceil u-W\rceil=k-\lfloor W+\theta\rfloor$ gives $2^{-\theta}\mathbb E 2^{\lfloor W+\theta\rfloor}=\mathbb E[2^Wg(u-W)]=H(u)$. Since $Q/(x2^{-u})=2^{-\theta}$, this proves (1).

The bounds $\frac12\mathbb E2^W\le H(u)\le\mathbb E2^W$ are immediate. As $u_j\to u$, the exceptional $W$ values where $g(u-W)$ jumps form a countable set, of probability zero; dominated convergence using $\mathbb E 2^W<\infty$ gives continuity. Conditional on $W$, the model probability in (3) is $2^{-\max(0,\lceil u-W\rceil)}$. If $W\le u$ this equals the integrand $2^{-u}2^Wg(u-W)$. The difference is bounded by $2^{-u}\mathbb E[2^W\mathbf1_{W>u}]$, at most $O_\delta(2^{-u}e^{-\delta u})$ by (7) at $s=\log2+\delta$. This is (3).

With the Fourier convention $\widehat H(j)=\int_0^1H(u)e^{-2\pi iju}du$, Fubini and integer periodicity give
$$
 \widehat H(j)=\frac{1}{2(\log 2-2\pi i j)}
 \prod_{p\ge3}
 \frac{1-1/p}{1-p^{-1}\exp((2\log2-4\pi i j)/p)} .
 \tag{9}
$$
Indeed $\widehat g(j)=1/[2(\log 2-2\pi i j)]$, using $g(t)=2^{t-1}$ for $0<t<1$. The expectation of $2^W e^{-2\pi i jW}$ factors by independence and dominated convergence using (7). Each factor in (9) is nonzero, and for each fixed $j$ the factors differ from 1 by $O_j(p^{-2})$. Hence $\widehat H(j)\ne0$ for every integer $j$. In particular the phase variation cannot be replaced by a constant and its fundamental period is 1.

## 3. Exact boundary count and matching

For odd $m$, $W(m)=2\sum_{p\mid m}v_p(m)/p\le b\log_2 m$, with $b=2/(3\log_2 3)<1$, since $p\log_2 p$ is increasing for $p\ge3$. Decompose $n=2^{K-j}m$. Its constraints are $0\le j\le K$, $m\le \rho 2^j$, and $j\le a+W(m)$. If the latter two constraints can hold for any $j\ge0$, even ignoring $j\le K$, then
$$
 \log_2 m-1\le j\le a+b\log_2 m,\qquad
 \log_2 m\le (a+1)/(1-b).
$$
Thus the odd parts form a finite set depending only on $a$, and $j\le a+b(a+1)/(1-b)<C(a+1)$ for some absolute $C$. Therefore for $K\ge C(a+1)$ the condition $j\le K$ does not bind. Counting all allowed integers $j$ gives (4), including the endpoints when $n=x$ or $2\,\mathrm{ld}(n)=K-a$. For every $x\ge1$, not just this large-$K$ range, $2\,\mathrm{ld}(n)\le\lfloor\log_2 n\rfloor$, with strict inequality unless $n$ is a power of 2: any odd prime factor contributes $2/p<\lfloor\log_2 p\rfloor$ and $\sum_p v_p(n)\lfloor\log_2 p\rfloor\le\lfloor\log_2 n\rfloor$. This gives the unique maximizer statement including $x\in[1,2)$.

To obtain (5), choose integer $K=K(a)\ge C(a+1)$ with $K(a)-a\to\infty$, and take $u=K-a$ and $x=\rho2^K$. Then $Q=\rho2^{\lfloor a\rfloor}\to\infty$ uniformly in $\rho$, and $x2^{-u}=\rho2^a$. The uniformity in (1) and integer periodicity of $H$ give (5).

A separate finite spot check evaluated the dyadic split and boundary sum by exact rational inequalities against direct counts for 444 choices of dyadic block, interval endpoint, and integer or quarter-integer deficit. The asymptotic proof does not depend on that check.

## 4. Primary-source comparison and scope

- [Barbeau, Remarks on an Arithmetic Derivative, CMB 4 (1961), 117–122](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/remarks-on-an-arithmetic-derivative/1FD7F09AD3972692FC97BB23A21D0BD8) treats the derivative and its classical pointwise bounds. The basic logarithmic derivative identity and its role in pointwise upper bounds are not new.
- The weak limiting distribution fits [Erdős–Wintner, Additive Arithmetical Functions and Statistical Independence, AJM 61 (1939), 713–721](https://www.renyi.hu/~p_erdos/1939-01.pdf); [Tenenbaum–Verwee, Effective Erdős–Wintner theorems](https://arxiv.org/abs/2002.07475) provides neighboring general quantitative distribution results. The note proves the needed weak convergence and continuity directly and uses it only after the dyadic split; an absolute CDF error alone does not give a relative tail estimate for an event of mass $2^{-u}$.
- [Radziwiłł, On large deviations of additive functions](https://www.math.mcgill.ca/radziwill/bsc.pdf) concerns different large-deviation regimes for additive functions. A targeted search for the normalized arithmetic derivative, large-value tail, and periodic or 2-power corrections did not locate the phase-resolved interior law and exact terminal count together. No exhaustive priority claim; neither a claim about derivative 2-cycles nor one about the distribution conditional on a fixed value of $\Omega(n)$ is made.
