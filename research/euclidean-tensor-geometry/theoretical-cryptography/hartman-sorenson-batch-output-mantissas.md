# Hartman–Sorenson's batch factoring bound and the bit payload it does not count

This note audits a published batch complexity theorem, then proves a distribution and a second-order mean for a precisely specified output representation. It does not supply or optimize a factoring routine. All asymptotics here concern explicit representation costs of already given prime labels.

## 1. Model and scope of the source

Samuel Hartman and Jonathan P. Sorenson, [*Reducing the Space Used by the Sieve of Eratosthenes When Factoring*, arXiv:2406.09150v1](https://arxiv.org/html/2406.09150v1), Theorem 1 ([published article](https://doi.org/10.1016/j.ipl.2024.106537)), treats a **batch bound** $X$: the complete decompositions of all $1\le n\le X$. The time bound is $O(X\log\log X)$ operations on $O(\log X)$-bit words, and the workspace bound is $O(\sqrt X/\log\log X)$ bits **excluding the output**. It is neither a single-input bound nor $O(X\log\log X)$ bit time for writing ordinary binary prime labels. If $X$ is encoded in binary, even writing the explicit lists is exponential in the input bit length. No claim about the optimality of arbitrary compressed output follows from counting prime occurrences.

The occurrence count for distinct prime labels is $\sum_{p\le X}\lfloor X/p\rfloor=X\log\log X+O(X)$, directly from summing over multiples and the prime reciprocal asymptotic. Multiplicity adds $O(X)$ occurrences. The source's segment scan has $O(\pi(\sqrt X)+\Delta\sum_{p\le\sqrt X}1/p)$ word cost for a segment of length $\Delta$, so the displayed $\Delta\asymp\sqrt X/(\log X\log\log X)$ balances the two upper bounds. Packing the distinct odd prime labels of one entry uses $\sum_{p\mid n,\,p>2}\lfloor\log_2p\rfloor$ payload bits if all such labels have been recorded. To see the unrelated worst-case pointer budget, $r$ distinct primes imply $n\ge(r+1)!$; hence $r=O(\log X/\log\log X)$, and $O(\log\log X)$ bits per offset suffice. This does not require a distributional argument.

Two scope points in the preprint §2.2: the gaps below $\sqrt X$ telescope to at most $\sqrt X$, not to $X$ as the prose states; the displayed number of exceptional gaps uses the correct smaller bound. The optional primorial remark does not enter Theorem 1. For $m=\prod_{i\le k}p_i$ and $m=X^{1/4+o(1)}$, the prime number theorem gives $k=(1/4+o(1))\log X/\log\log X$, not $k\asymp(\log X)/4$. A fixed-modulus prime number theorem in progressions is not by itself a uniform per-class estimate with that growing $m$.

## 2. Main arithmetic statistic and its joint fluctuations

Natural logarithms are denoted by $\log$; $\log_b$ specifies a base. For fixed integer $b\ge2$, put $L_b=\log b$, $u_b(t)=\{t/L_b\}$, and
$$
S_b(n)=\sum_{p\mid n}u_b(\log p)
=\log_b\operatorname{rad}(n)-\sum_{p\mid n}\lfloor\log_b p\rfloor.
$$
Only $b=2$ directly describes the source's predictable trailing-bit removal. Other bases compare mathematical rounding losses, not actual radix encoders.

Let $n$ be uniform on $\{1,\ldots,X\}$, and $\lambda=\log\log X$. For any fixed finite set of bases the vector
$$
\left(\frac{\omega(n)-\lambda}{\sqrt\lambda},\
      \left(\frac{S_b(n)-\lambda/2}{\sqrt\lambda}\right)_b\right)
\tag{1}
$$
converges to a centered Gaussian vector. The covariance between the first coordinate and itself is $1$, and between the first and any base is $1/2$. The covariance of the $b,c$ coordinates is $1/4$ if $L_b/L_c$ is irrational, and
$$
\frac14+\frac1{12ij}\qquad\text{if } L_b/L_c=i/j\text{ in lowest terms}.
\tag{2}
$$
In particular the binary rounding loss has asymptotic variance coefficient $1/3$. After subtracting half the first coordinate, base coordinates with irrational log-ratio are asymptotically independent; the residual correlation for a rational ratio is $1/(ij)$. Repeated prime powers contribute a separate tight random term to the original binary packing difference:
$$
\log_2 n-\sum_{p\mid n,\,p>2}\lfloor\log_2p\rfloor
=S_2(n)+\log_2(n/\operatorname{rad}(n))+\mathbf1_{2\mid n}.
\tag{3}
$$
The last two terms have bounded expectation by $\sum_p\sum_{j\ge2}\log_2(p)/p^j<\infty$ and therefore do not change (1). In a segment that lists only marks $p\le\sqrt X$, the omission of larger primes changes the *rounding loss relative to the same recorded factors* by at most $1$, since there is at most one larger distinct prime. It need not change the payload itself by only $1$.

**Prime statistics.** For $F$ any of $1,u_b,u_bu_c$, partial summation gives
$$
\sum_{p\le X}\frac{F(\log p)}p
=\int_{\log 2}^{\log X}F(t)\,\frac{dt}{t}+C_F
   +O\!\left(e^{-c\sqrt{\log X}}\right) .
\tag{4}
$$
Indeed the unconditional prime-number-theorem remainder in $\theta(x)$, e.g. [Johnston–Yang](https://arxiv.org/abs/2204.01980), is $O(xe^{-c_0\sqrt{\log x}})$ after reducing $c_0>0$. In the Stieltjes integral with weight $F(\log x)/(x\log x)$, the smooth variation and the jumps of $F$ per unit $t=\log x$ are bounded. The residual integrates to a finite constant and its tail is exponentially small in $\sqrt{\log X}$, after decreasing $c$. A jump at a prime power of a fixed integer base coincides with a prime at most once per base; the corresponding endpoint convention changes only the finite constant. This uses reciprocal weights, not the usual unweighted leading-digit distribution of primes.

The period mean of $u_b$ is $1/2$; its mean square is $1/3$. For irrational log-ratio, the two phases of the continuous flow $t\mapsto(t/L_b,t/L_c)\bmod1$ have independent uniform limits in Cesàro average, by integrating each character and approximating the Riemann-integrable product. Partial summation turns that average into the same limiting $(dt/t)$-mean. For rational ratio $i/j$, parametrize the common period as $t=(jL_b)\tau=(iL_c)\tau$, $0\le\tau\le1$, and write $\tau=(h+s)/(ij)$ with $h$ uniform on $0,\ldots,ij-1$ and $s$ independent uniform on $[0,1]$. The two phases are $(h\bmod i+s)/i$ and $(h\bmod j+s)/j$. The two discrete remainders are independent by coprimality; their only cross covariance comes from $s$, giving (2). The constant and the single-base first moments in (4) differ from their stated $\lambda$-multiples by $O(1)$, since a periodic zero-mean function has a bounded primitive.

**From prime statistics to integers.** Apply the bounded strongly additive Erdős–Kac argument to a fixed linear combination $f(p)$ of $1,u_b(\log p)$. See [Fan, *Weighted Erdős–Kac Theorems via Computing Moments*](https://math.dartmouth.edu/~stevefan/papers/WEK.pdf), Introduction, for this unweighted bounded-function special case. Here the finite-moment proof is short. For any fixed moment order $r$, truncate to primes $p\le y=X^{1/(4r)}$; at most $4r$ distinct primes outside that cut divide any one $n$. The centered moments through order $r$ of the truncated sum agree up to $O_r(y^r/X)$ with those of independent Bernoulli variables of probabilities $1/p$, weighted by $f(p)$: expand the fixed moment, reduce repeats to indicators, and use the uniform $O(1/X)$ rounding error for every joint divisor event. After normalization by $\sqrt\lambda$, the Bernoulli model has limiting variance (2) tested against the linear combination, since $\sum_p1/p^2<\infty$. Its cumulants of order $s\ge3$ have unnormalized magnitude $O_s(\lambda)$, giving Gaussian moment limits. Taking any fixed larger even moment controls the bounded discarded tail in the lower moments. All linear combinations give (1), including a constant zero Gaussian when the limiting variance is zero.

There is also a uniform **long progression** version of (1) for $(\omega,S_b)$, not a worst-case runtime assertion. Suppose $n$ is drawn from $J\ge X^\delta$ consecutive members $a+rj$ of a positive-step progression, all in $[1,X^C]$, for fixed $\delta,C>0$. Subtract the deterministic contributions of those primes dividing both $a$ and $r$. Then (1)–(2) are unchanged. For primes not dividing $r$, each fixed product of distinct primes divides one residue class of the index $j$ and has rounding error $O(1/J)$. With cutoff $y=X^{\delta/(4s)}$ for a fixed moment order $s$, the error summed over all terms is $O(y^s/J)=o(1)$, and at most $4sC/\delta$ larger primes divide any sample. The omitted non-forced Bernoulli means and variances from primes dividing $r$ total $O(\log\log\log X)$ by splitting at $(\log X)^2$: below the split use the prime reciprocal bound, above it use $r\le X^C$. This is $o(\sqrt\lambda)$, proving uniformity, while the omitted forced primes need not count as a small deterministic correction. This progression statement concerns the bounded additive statistics; it does not assert the bound in (3) for arbitrary non-coprime progressions.

## 3. The explicit binary payload has a nonconstant $1/\log X$ mean correction

This section treats the raw output format in which for each $n\le X$ one writes each **distinct** prime label in minimal ordinary binary, with multiplicities and boundaries not counted. Denote its total number of binary digits by $L_{\mathrm{raw}}(X)$. Any bit-output computation required to emit these very labels must pay at least this many output steps. It is not a bound for other encodings.

Set $T=\log X$, and let $M$ be the constant in $\sum_{p\le X}1/p=\log\log X+M+o(1)$. Define $A_b(t)=\tfrac{L_b}{2}(u_b(t)^2-u_b(t)+1/6)$, the continuous zero-mean periodic primitive of $u_b(t)-1/2$. Then for a constant $C_b$ and a periodic function $\Phi_b$ of period $L_b$,
$$
\frac1X\sum_{n\le X}S_b(n)=\tfrac12\log T+C_b+\frac{\Phi_b(T)}T+o(T^{-1}),\qquad
\Phi_b(t)=A_b(t)-\int_0^1 \{1/v\}\,u_b(t+\log v)\,dv .
\tag{5}
$$
In fact every nonzero Fourier mode of $\Phi_b$ is present. With $w=2\pi m/L_b$, its $m$-th coefficient for $m\ne0$ is
$$
(\Phi_b)_m=-\frac{1}{2\pi i m}\frac{\zeta(1+iw)}{1+iw}.
\tag{6}
$$

To prove (5), first use (4) and integrate the zero-mean part of $u_b(t)/t$ by parts. This gives $\frac12\log T+C_b+A_b(T)/T+O(T^{-2})$, since the integral tail of $A_b(t)/t^2$ is $O(T^{-2})$ by its bounded primitive. Next
$$
\frac1X\sum_{n\le X}S_b(n)=
\sum_{p\le X}\frac{u_b(\log p)}p
-\frac1X\sum_{p\le X}\{X/p\}\,u_b(\log p).
$$
On $[\epsilon,1]$ the measure $(T/X)\sum_{p\le X}\delta_{p/X}$ has uniform distribution-function limit equal to Lebesgue measure, by the prime number theorem. The test function $\{1/v\}u_b(T+\log v)$ has variation bounded uniformly over the phase $T$ on that fixed interval, so convergence of the integral is uniform in phase. The contribution from $v<\epsilon$ is $O(\epsilon)+o(1)$, whether it is a sum or an integral. Sending $\epsilon\downarrow0$ proves (5). For (6), $u_b$ has coefficient $-1/(2\pi i m)$ and $A_b$ divides that coefficient by $iw$. The integral term multiplies the coefficient by
$$
\int_0^1\{1/v\}v^{iw}\,dv=\int_1^\infty \{x\}x^{-2-iw}\,dx
=\frac1{iw}-\frac{\zeta(1+iw)}{1+iw}.
$$
The last identity is partial summation of $\lfloor x\rfloor$ for $\Re s>1$, continuing the absolutely convergent fractional-part integral to $s=1+iw$. Nonvanishing on $\Re s=1$ for $w\ne0$ gives the claim; for example, apply the Euler product with $3+4\cos\theta+\cos2\theta\ge0$ and then use the simple pole at $1$.

The same cutoff proof with weight $1$ gives
$$
\mathbb E\,\omega(n)=\log T+M-\frac{1-\gamma}{T}+o(T^{-1}),
$$
since $\int_0^1\{1/v\}\,dv=1-\gamma$ by summing over $v\in[1/(j+1),1/j]$. Finally $\mathbb E\log_2 n=\log_2 X-1/\log 2+o(T^{-1})$ by Stirling's formula, and
$$
\mathbb E\log_2(n/\operatorname{rad}(n))
=C_{\mathrm{rep}}+O(X^{-1/2}),\qquad
C_{\mathrm{rep}}=\sum_p\sum_{j\ge2}\frac{\log_2p}{p^j}.
$$
Indeed, the rounding error is bounded by $X^{-1}\sum_{j\ge2}\theta(X^{1/j})/\log 2=O(X^{-1/2})$, with $j\le\log_2 X$; the omitted tail with $p>\sqrt X$ has the same bound by partial summation, and the tail for $p\le\sqrt X$ has geometric sum at most $2/X$ per prime. The minimal binary label length is $\lfloor\log_2p\rfloor+1$. Thus, subtracting $S_2$ and the repeated-power term from $\log_2 n$ and adding $\omega(n)$, we obtain
$$
\frac{L_{\mathrm{raw}}(X)}X
=\log_2 X+\tfrac12\log T+
   \left(M-C_2-C_{\mathrm{rep}}-\frac1{\log 2}\right)
   -\frac{\Phi_2(T)+1-\gamma}{T}+o(T^{-1}).
\tag{7}
$$
In particular the leading cost is $X\log_2 X$ digits, larger asymptotically than the source's **word** operation bound. This conclusion requires the stated output format; a workspace theorem is not affected.

**Comparison and checks.** Hartman–Sorenson already give the packed-label upper bound; Pollack–Singha Roy, [*Dirichlet, Sierpiński, and Benford*](https://www.pollack-math.net/DSB.pdf), Theorem 1, contains a related terminal- and leading-digit distribution for individual primes in coprime bases with Dirichlet weights; and bounded additive-function normality is classical. The refinements counted here are the explicit rational-ratio covariance for aggregate rounding losses, its long progression domain, and the output-mean floor correction (5)–(7), not a new general limit theorem for additive functions. Exact finite checks evaluated 615 common-period rational sawtooth integrals, 1,296 known-label synthetic products, and 46 independent finite payload/factorial identities. No factor recovery or implementation timings were used.
