# Exact arithmetic-progression capacity of almost-prime reciprocals

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

For a positive integer $d$ write $\Omega(d)$ for the number of prime factors counted with multiplicity, with $\Omega(1)=0$. For $r\ge 1$ set $\mathcal U_r=\{1/d:\Omega(d)=r\}$. All progressions below are nonconstant, and may be reversed to be increasing.

**Theorem.** The maximum length of an arithmetic progression in $\mathcal U_r$ is exactly $r+1$. Every extremizer is
$$
  \frac{p_0}{P},\frac{p_1}{P},\ldots,\frac{p_r}{P},\qquad
  P=\prod_{i=0}^r p_i,
$$
where $p_0,\ldots,p_r$ is an arithmetic progression of distinct primes. Conversely each such prime progression supplies an extremizer. In particular, all extremizing denominators are squarefree, although the ambient set allows prime powers. For instance $1/35,1/21,1/15$ realizes the maximum for $r=2$.

**Uniform asymptotic gap.** Let $n+1$ be the length, and let $n\to\infty$, allowing $r$ to vary. Each progression is either of the scaled prime-complement form $p_i/(CP)$ for a prime progression of length $n+1$ and $\Omega(C)=r-n$, or satisfies
$$
  \frac r n\ \ge\ 2-\log 2-o(1)
$$
uniformly in the second case. This is a lower bound on the gap; sharpness of $2-\log 2$ is not claimed.

## 1. Exact reduction and repetition count

Write the original arithmetic progression as $1/d_i$, $0\le i\le n$, set $L=\mathrm{lcm}(d_0,\ldots,d_n)$, and set $b_i=L/d_i=b_0+iD$, with $D>0$. Every prime dividing $L$ appears with maximal exponent in some $d_i$, so $\gcd_i b_i=1$, equivalently $\gcd(b_0,D)=1$. All $b_i$ have the same order $s=\Omega(L)-r$. Since they are distinct and $n\ge1$, $s\ge1$. The integer $\Lambda=\mathrm{lcm}(b_0,\ldots,b_n)$ divides $L$.

For each prime power let $c_{p,t}=\#\{i:p^t\mid b_i\}$ and define
$$
  R=\sum_{p,t\ge1}(c_{p,t}-1)_+=(n+1)s-\Omega(\Lambda).
$$
Here the index $p$ is prime and the equality subtracts one for each nonempty exponent level at that prime. It gives
$$
  r\ge ns-R. \tag{1}
$$
Call $p$ active if it divides any $b_i$. Such $p$ does not divide $D$, and the indices divisible by $p^t$ occupy one residue class modulo $p^t$. Therefore $(c_{p,t}-1)_+\le\lfloor n/p^t\rfloor$. This gives the usual crude bound $R\le\Omega(n!)$ by Legendre's formula. For $t=s$ there is at most one term divisible by $p^s$, since it would have to equal $p^s$. Levels $t>s$ are impossible. There are two additional constraints:
* If $p^{s+1}\le n+1$, then $p\mid D$. Otherwise one of the $n+1$ consecutive indices lands in the zero class modulo $p^{s+1}$, contradicting order $s$.
* If $p$ is active and $p^s\le n+1$, the same argument modulo $p^s$ shows that $p^s$ itself is a term. In particular, it is congruent to $b_0\pmod {D_0}$, where $D_0=\prod_{p^{s+1}\le n+1}p\mid D$.

We will show that the assumption $r\le n$ implies $s=1$. Under this assumption, (1) and the crude bound imply
$$
 s\le 1+\lfloor\Omega(n!)/n\rfloor. \tag{2}
$$

## 2. Analytic estimates for $n\ge1330$

Use $H(x)=\sum_{p\le x}1/p$. Rosser–Schoenfeld (1962), Theorem 5, gives $H(x)>\log\log x+B-1/(2\log^2x)$ for $x>1$, and $H(x)<\log\log x+B+1/(2\log^2x)$ for $x\ge286$, with $B=0.261497\ldots<0.27$. Also
$$
 \sum_p\frac1{p(p-1)}
 \le \frac12+\frac16+\frac1{20}+\frac1{42}+\sum_{m\ge11}\frac1{m(m-1)}
 <0.841.
$$
From (2) and $\Omega(n!)/n\le\sum_{p\le n}1/(p-1)$ it follows that $s<\log\log n+2.13$ in this range.

Suppose first that $s\ge3$ and put $y=n^{1/(s+1)}$. Then $y>4$: for $n\ge1330$, $\log n/(\log\log n+3.13)$ is increasing (differentiate as a function of $\log n$), and at $1330$ it exceeds $7.19/5.11>\log 4$. Active $p$ satisfy $p>y$ by the first constraint in §1. Hence
$$
 \begin{aligned}
 R/n&\le\sum_{y<p\le n}1/(p-1)\\
 &\le\log(s+1)+\frac{1}{2\log^2 n}
             +\frac{1}{2\log^2 y}+\frac{1}{\lfloor y\rfloor}\\
 &<\log(s+1)+0.53<s-1 .
 \end{aligned}
$$
The last inequality follows at $s=3$ from $2-\log4>0.61$ and then by monotonicity. The last error in the second line bounds the telescoping sum over integers strictly larger than $y$. This contradicts $R\ge n(s-1)$ from (1).

For $s=2$ let $x=(n+1)^{1/3}\ge11$. We have $D\ge D_0>x^3$. Indeed, for $x$ in $[11,13),[13,17),[17,41)$, respectively, $D_0$ is at least $2310>13^3$, $30030>17^3$, or $510510>41^3$. For $x\ge41$ use Rosser–Schoenfeld (3.16): $\vartheta(x)>x(1-1/\log x)>0.7x>3\log x$, and $\log D_0=\vartheta(x)$. If active $p\le\sqrt{n+1}$, the term $p^2$ is at most $n+1<D$, so it can only be $b_0$. Thus there is at most one such active prime, and it exceeds $x$. Only level $t=1$ contributes to the repetition count. Consequently
$$
 R/n
 \le 1/11+\sum_{\sqrt n<p\le n}1/p
 < 1/11+\log2+0.01+0.039<1.
$$
This again contradicts (1) with $r\le n$.

## 3. Exact finite certificate for $1\le n\le1329$

Only the $s$ in (2) and $s\ge2$ need consideration. Put
$$
 w_p=\sum_{1\le t<s,\ p^t\le n}\lfloor n/p^t\rfloor .
$$
Use the fact that all active prime powers $p^s\le n+1$ occupy one common residue class modulo $D_0$. This gives the exact, finite upper bound
$$
 R\le B_{n,s}:=
  \sum_{\substack{p\le n\\p^s>n+1}}w_p
  +\max_{0\le j<D_0}
   \sum_{\substack{p\le n\\ p^s\le n+1<p^{s+1}\\ p^s\equiv j\bmod D_0}}w_p.
 \tag{3}
$$
The first sum only contains primes with $p^{s+1}>n+1$ automatically. The maximum is zero if no prime qualifies for the second sum. Prime powers with $p>n$ cannot repeat and contribute no weight.

Here is a bounded integer-arithmetic certificate, included so that the finite argument is independently reproducible. Trial division up to $\lfloor\sqrt{p}\rfloor$ produces $217$ primes $p\le1329$. The loops are inclusive, and an empty sum or empty bucket maximum is zero.

    for n = 1,...,1329:
        for each prime p <= n:
            v[p] = list of floor(n/p^j) for j=1,... while p^j <= n
        h = 1 + floor(sum_{p <= n} sum(v[p])/n)
        for s = 2,...,h:
            D0 = product of primes p <= n with p^(s+1) <= n+1
            free = 0; bucket = integer map defaulting to 0
            for each prime p <= n with p^(s+1) > n+1:
                w = sum of the first min(s-1,length(v[p])) entries of v[p]
                if p^s > n+1: free += w
                else: bucket[p^s mod D0] += w
            report s, n, free + max(0, bucket values) - (s-1)*n

The primality and loop endpoints require no further table: for $s\ge2$, primes $p^{s+1}\le n+1$ necessarily satisfy $p\le n$. The following aggregates were independently reproduced with integer arithmetic in Python and in JavaScript:

| $s$ | Tested pairs | Largest reported value | $n$ attaining it |
|---|---:|---:|---|
| $2$ | $1326$ | $0$ | $6$ |
| $3$ | $1298$ | $-31$ | $32,33$ |
| $\ge4$ | $0$ | — | — |

By (1) and (3) every pair except $(n,s)=(6,2)$ is now excluded. At that pair $R\ge6$ would force $R=6$, through maximal contributions $3,2,1$ from $p=2,3,5$ respectively (levels $t\ge2$ contribute zero, and no other prime can repeat). To contribute $3$, the prime $2$ must divide four of the seven terms, necessarily at $0,2,4,6$; to contribute $2$, the prime $3$ must divide the terms at $0,3,6$. Then $6\mid b_0,b_6$. Since both have order $2$, both equal $6$, a contradiction.

## 4. Exact value, all extremizers, and gap

The only possibility under $r\le n$ is $s=1$. The $b_i$ are then distinct primes, $\Lambda=\prod_i b_i$, and $\Omega(L)=r+1\ge n+1$ implies $r\ge n$. For $r=n$, divisibility and equality of order force $L=\Lambda$, giving exactly the stated extremizers. Green–Tao supplies prime progressions of every fixed finite length, so the upper bound is attained for all $r\ge1$. For $s=1$ and general $r$, take $C=L/\Lambda$; then $\Omega(C)=r-n$ and the scaled form follows. Conversely any such scaled form has $s=1$: if $d_i=CP/p_i$, then for $n\ge1$ the lcm is $CP$.

For the asymptotic gap, it suffices to consider $r/n\le2$; the bound is automatic otherwise. The crude repetition bound and (1) give $s\le \log\log n+O(1)$ uniformly. Let $x=(n+1)^{1/(s+1)}$, $y=(n+1)^{1/s}$. Since $x/\log n\to\infty$ uniformly in this range of $s$, $\log D\ge\vartheta(x)\gg x$ and $D>n+1$ for all sufficiently large $n$. Hence at most one active prime $p\le y$, because it would give $b_0=p^s$. Its total repetition contribution divided by $n$ is at most $1/(p-1)\le 1/(x-1)=o(1)$ uniformly. All other primes give
$$
 R/n\le o(1)+\sum_{y<p\le n}\frac1{p-1}\le \log s+o(1).
$$
Here $y\to\infty$ uniformly, the reciprocal-prime errors and the integer telescoping tail are uniform, and $\log n/\log y\le s$. The increasing function $s-\log s$ for $s\ge2$, together with (1), gives the gap.

## 5. Scope and primary-source check

- The primitive-arithmetic-progression bound $R\le\Omega(n!)$ is related to the standard product/lcm/factorial divisibility of [Farhi, C. R. Math. 341 (2005), 469–474](https://www.numdam.org/item/10.1016/j.crma.2005.09.019.pdf), and the p-adic occurrence-count approach in [Hong–Qian, Proc. Edinburgh Math. Soc. (2011)](https://doi.org/10.1017/S0013091509000431). The raw identity and crude bound are not the contribution. The fixed-order forcing of small primes into the common difference, then small prime powers into the start or a common residue class, is the extra argument.
- The explicit estimates are [Rosser–Schoenfeld (1962), printed p. 70, (3.16)–(3.18)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf); for the constant $B$, see also [Crișan–Erban, arXiv:2006.16491](https://arxiv.org/abs/2006.16491). The existence theorem used only for lower-bound attainability is [Green–Tao, Ann. of Math. 167 (2008)](https://arxiv.org/abs/math/0404188).
- [Steve Fan, Harmonic Sums in Arithmetic Progressions](https://math.dartmouth.edu/~stevefan/papers/Harmonic%20Sums%20in%20Arithmetic%20Progressions.pdf) reviews Erdős's result about the sum of reciprocals when the denominators themselves are an arithmetic progression. Here the reciprocals themselves are an arithmetic progression. Direct arithmetic progressions of squarefree integers, e.g. the distinct problem appearing in [Erdős, Some of my Favorite Problems and Results](https://static.renyi.hu/~p_erdos/1985-32.pdf), are not this statement.
- Targeted searches for reciprocal progressions of semiprimes, fixed-order almost primes and bounded prime-factor counts did not locate the exact capacity/classification above. This is not an exhaustive novelty check.
