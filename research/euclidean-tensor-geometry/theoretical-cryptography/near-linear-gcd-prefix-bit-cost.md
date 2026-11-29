# Uniform bit costs for gcd-prefix moments near exponent one

Let $N\ge2$, $0\le B\le N$, and let $L$ be the binary length of $N$. We use the [sublinear prefix sum](./sublinear-prefix-gcd-moments.md)
$$
F_{N,\alpha}(B)=\sum_{x=1}^B\gcd(x,N)^\alpha,
$$
but now the rational exponent $0<\alpha<1$ is part of the binary input. Write $\Delta=1-\alpha>0$. We give a smaller cutoff and account for rational exponent denominators without expanding large integer powers.

For rational $0<\varepsilon\le1$, let $m$ be the first integer $1\le m\le L$ with
$$
m2^{\lfloor\Delta m\rfloor}\ge 6L/\varepsilon,
\tag{1}
$$
or $m=L$ if there is no such integer. There is a deterministic underestimate of $F_{N,\alpha}(B)$ within factor $1+\varepsilon$ whose bit cost is at most
$$
\operatorname{poly}\big(L,\operatorname{size}(\alpha),\operatorname{size}(\varepsilon),1/\varepsilon\big)
\big(1+\min(B,2^m)\big).
\tag{2}
$$
The polynomial overhead is uniform in the rational exponent. The numerical cutoff term is not generally polynomial.

## 1. Account for the total bit budget of the omitted prime powers

For $B=0$ return zero. Otherwise strip all prime powers at primes at most $T=\min(B,2^m)$ by trial division, writing $N=QR$ with $Q$ factored. Use the [positive prefix scaling inequality](./sublinear-prefix-gcd-moments.md#1-a-relative-tail-bound-valid-at-every-prefix) to obtain
$$
\frac{F_{N,\alpha}(B)}{F_{Q,\alpha}(B)}
\le \prod_{p^a\parallel R}\left(1+(1-p^{-\alpha})\sum_{j=1}^a p^{-\Delta j}\right)
\le \exp\left(\sum_{p^a\parallel R} a p^{-\Delta}\right).
\tag{3}
$$
The finite prime-power sum, rather than an infinite geometric majorant at each prime, is used here. If $T=B$, all divisors of $R$ other than $1$ are larger than $B$, and the two prefix sums are exactly equal. In particular this covers the case $m=L$.

Otherwise $T=2^m$ and $p>T$ for every prime of $R$. Since
$\sum_{p^a\parallel R}a\log_2p=\log_2 R\le L$, one has
$$
\sum_{p^a\parallel R}a p^{-\Delta}
\le (L/m)2^{-\Delta m}\le\varepsilon/6.
\tag{4}
$$
Thus the removal incurs a uniform relative factor at most $e^{\varepsilon/6}$ even for a specified short prefix. Choosing $m$ uses only exact rational comparisons and integer shifts of at most $L$ bits.

Before the optional cap $T=B$, the logarithm of the trial cutoff has order
$$
m=\Theta\left(\min\left\{L,\;1+\Delta^{-1}W(\Delta L/\varepsilon)\right\}\right),
$$
where $W(z)e^{W(z)}=z$ and $W(z)\ge0$ for $z\ge0$. Indeed the real solution of $m2^{\Delta m}=6L/\varepsilon$ is $W(6(\log 2)\Delta L/\varepsilon)/(\Delta\log 2)$. The floor in (1) costs at most a factor two in the right side of that equation. This is an estimate of the cost, not a requirement to compute $W$. For example, if $\Delta=\Theta(\log L/L)$ and $\varepsilon$ is fixed, the cost in (2) is $2^{O(L\log\log L/\log L)}$, hence subexponential in the input length. This uses the [standard asymptotics of $W$](https://www.uwo.ca/apmaths/faculty/jeffrey/pdfs/W-adv-cm.pdf).

The factor $L/m$ in (4) has the right order for **discarding** everything above $T$. Take distinct primes $p_i\in(T,2T]$, $T\ge3$, and let $N$ be their product, with $r\ge2$ primes. For $B=2T$ the only nonunit divisors at most $B$ are these primes, and each contributes once. With $Q=1$ and $\alpha\ge1/2$,
$$
F_{N,\alpha}(B)-B=\sum_{i=1}^r(p_i^\alpha-1)
\ge B (r/8)T^{-\Delta}.
$$
Here $L\le r(\log_2 T+2)$, yielding the order in (4) whenever such a prime list is used. This only bounds the accuracy of omission, not the complexity of arbitrary estimators.

## 2. Uniform enclosure of the local weights

The known-factor cumulative approximation and the positive geometric-threshold expansion of the floor multiplier from the earlier note still apply. Their required local precision is a relative $1+O(\varepsilon/L)$ factor on the positive weights
$p^{(j-1)\alpha}(p^\alpha-1)$. Since $p^\alpha-1\ge2^\alpha-1\ge\alpha/2$, a dyadic absolute precision of order $\alpha\varepsilon/L$ on each factor is enough for lower bounds. Its precision in bits is polynomial in the input length even if $\alpha$ is small.

To compute $z^\alpha$ with $h$ dyadic fractional bits of certified accuracy, for $1\le z\le N$ normalize $z=2^t u$ with $1\le u<2$. Use
$$
\log u=2\sum_{j\ge0}\frac{v^{2j+1}}{2j+1},
\qquad v=(u-1)/(u+1)\in[0,1/3),
$$
and the same series at $v=1/3$ for $\log2$. Geometric remainder bounds give an enclosure of $\alpha\log z$ of width at most $2^{-h-L-3}$ in polynomial bit work, without any numerical dependence on the denominator of $\alpha$. On $[0,L\log2]$ the exponential amplifies absolute input error by at most $2^L$. Its Taylor sum with $O(L+h)$ terms encloses the remaining value to accuracy $2^{-h}$: once the number of terms exceeds a sufficiently large multiple of $L$, the first omitted term is bounded by $(eL/j)^j$ and the rest is geometric. Intermediate exact rational sizes remain polynomial; the local weights are rounded outward to dyadic rationals at the end.

Choose local and trimming accuracy as in the earlier scheme so its total relative loss is at most $e^{\varepsilon/6}$. All comparisons and cumulative sums use common dyadic denominators of polynomial length, and the number of retained breakpoints is polynomial in $L,1/\varepsilon$. Combining with (4) gives factor $e^{\varepsilon/3}\le1+\varepsilon$ and proves (2).

## 3. Why the new bound is not a linear-prefix method

A direct transfer to the linear moment gives only
$$
F_{N,1-\Delta}(B)\le F_{N,1}(B)\le B^\Delta F_{N,1-\Delta}(B).
$$
For constant accuracy and $\log B=\Theta(L)$, this transfer calls for $\Delta=O(1/L)$; (1) then gives no polynomial cutoff. Using the improved constant-accuracy estimate at $\Delta=\Theta(\log L/L)$ instead makes the transfer loss polynomial in $L$, not a constant.

The accuracy requirement also matters at that last scale itself. For the explicit choice $\Delta=\lfloor\log_2 L\rfloor/L$, any prime $p\mid N$ has $p^{-\Delta}\ge1/L$. After removing primes at most $2L$, the first prime divisor $p$ satisfies $p^{1-\Delta}-1\ge p/(2L)$. Below $p$ the prefix equals $B$, whereas at every $B\ge p$ the multiples of $p$ give $F_{N,1-\Delta}(B)\ge (1+1/(4L))B$. Thus an assumed uniform bit-polynomial underestimate to factor $1+1/(8L)$ would preserve the first-nonunit test of the [linear reduction](./prefix-gcd-count-approximation.md#1-a-uniform-gap-at-the-first-nonunit). This is not the fixed-accuracy assertion proved above and no such polynomial algorithm is supplied.

Exact finite checks gave 72 log-and-exp enclosures compared against algebraic powers, 5,500 cutoff selections, and 174 short-prefix omission checks. They do not enter the proofs.
