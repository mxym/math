# Which signed upper bound can actually hold?

**Correction to the proposed use of the composite sum.** In [Proposition 91](FloorWindow.md) test 5, the comparison with $.11384387$ is correct. A uniform upper bound $.1138$ for the composite sum $B^c$ is impossible. The full sum $B$ has a different mean. This distinction also applies to the earlier tests in [Proposition 88](SpectralWindow.md) and [Proposition 77](SparseSignedTest.md).

Keep $I_N=[N/3,2N/3]$, $W_N=\mathfrak S(N)|I_N|$, $L_N=\log N$, $g_N=G(N)/W_N$, and the prime bracket of Proposition 91. The averages in this note are
$$
 \mathbb E_X F=
 \frac{\sum_{X<N\le2X,\ 2\mid N} W_N F(N)}
      {\sum_{X<N\le2X,\ 2\mid N} W_N}.
$$
All weights $W_N$ are positive. Write $B=\langle\mu H_f\rangle$ for the full sum, $B^c$ for its restriction to composites with least factor above $N^{r_N}$, $r_N>0$ tending to zero. Define another sum using only squarefree composites of even rank,
$$
 C=\left\langle
    1_{\{P^-(n)>N^{r_N},\ \mu(n)=1\}} H_f(n)
 \right\rangle .
$$
Here $n>1$ throughout. For the tests in Proposition 91,
$$
 \mathbb E_X g_N\to 1,\qquad
 \mathbb E_X B\to0,\qquad \mathbb E_X B^c\to 1/2,\qquad
 \mathbb E_X C\to1/2. \tag{1}
$$
For the first three limits one may also use the tests of Propositions 77 and 88. In particular the uniform upper bound $.1138$ is ruled out for $B^c$ even without assuming any version of Goldbach. The bound $\limsup B\le .1138$ remains open. A different sufficient bound using only composites is $\limsup C\le .5569$ for test 5. It is also open.

## 1. The two elementary main terms

Let $C_2=\prod_{\ell>2}(1-1/(\ell-1)^2)$ over primes, and let $h$ be multiplicative, supported on odd squarefree integers with $h(\ell)=1/(\ell-2)$ for odd primes. For even $N$,
$\mathfrak S(N)=2C_2\sum_{d\mid N}h(d)$. Hence
$$
 \lim_{Y\to\infty}Y^{-1}\sum_{N\le Y,\ 2\mid N}\mathfrak S(N)
 = C_2\sum_{d\ge1}h(d)/d=1 .
$$
Indeed the count for odd $d$ is $\lfloor Y/(2d)\rfloor$ and the absolutely convergent Euler product cancels $C_2$. Partial summation gives
$$
             \sum_{X<N\le2X,\ 2\mid N}W_N\sim \int_X^{2X}t\,dt/3=X^2/2.
$$
On summing $G(N)$ over these same targets, we count ordered primes $p,q$ with $X<p+q\le2X$ and $p/2\le q\le 2p$, weighted by $\log p\log q$. They are automatically odd for large $X$. The prime number theorem in each variable gives the area of this polygon up to $o(X^2)$, by approximating the scaled polygon with a fixed fine rectangular mesh and then taking the mesh size to zero. The area is the same $X^2/2$ by slicing at $p+q=t$. This proves the first limit of (1).

## 2. Cancellation for the full test on average

Here are details for a direct first-moment proof. Expand $n=dk$ and write $N=p+dk$ with $p$ prime. Dropping the condition $(n,N)=1$ costs $O(X\log^2 X)$ in the unnormalized sum over $N$. Indeed $p\mid n$ requires $n=p$ or $2p$ and the latter is excluded by parity. Since $n$ is odd,
$$
           \mu(d)\mu(dk)=\mu^2(d)1_{(k,d)=1}\mu(k).
$$
Fix $p$ and odd $d\le(2X)^\gamma$. Then $X<p+dk\le2X$ and $p/2\le dk\le2p$ cut out an interval of $k\asymp X/d$ with $(k,2d)=1$. The remaining weight
$$
          \log(p+dk)\,f\!\left(\frac{\log d}{\log(p+dk)}\right)
$$
has supremum and total variation $O_f(\log X)$. This uses the zero extension at the cutoff, so the bound is uniform in $p,d$.

For any fixed $\gamma<1$ and $A>0$, uniformly for $Y\asymp X/d$, $d\le(2X)^\gamma$,
$$
                 \sum_{k\le Y,\ (k,2d)=1}\mu(k)
                 \ll_{A,\gamma} (X/d)(\log X)^{-A}. \tag{2}
$$
Convolve $\mu$ with the indicator of integers supported on primes dividing $2d$. For convolution index $v\le \sqrt Y$ use the classical prime number theorem bound for the Mertens function with any log saving. The reciprocal sum of the indices is at most $\prod_{\ell\mid 2d}(1-\ell^{-1})^{-1}\ll\log X$ by Mertens' product bound. Above $\sqrt Y$ the trivial estimate gives
$$
 Y^{3/4}\prod_{\ell\mid 2d}(1-\ell^{-1/2})^{-1}=Y^{3/4}X^{o(1)}.
$$
For the last step each factor is at most $\ell^\eta$ above a fixed threshold depending on any $\eta>0$. This proves (2). Partial summation, followed by $\sum_{d\le(2X)^\gamma}1/d\ll\log X$ and $\sum_{p\le2X}\log p\ll X$, proves $\mathbb E_X B\to0$.

## 3. Why the thresholds differ

By the [small-factor estimate](SparseSignedTest.md#1-small-factors-for-c1-quadratic-splines), deleting factors below the moving cutoff costs $o(1)$. Central primes have $\mu H_f=-1/2$ exactly, so
$$
 B^c=B+g_N/2+o(1).
$$
Here replacing $L_N$ by $\log n$ uses the elementary upper sieve for prime pairs. This proves the third limit of (1). For an uncut composite sum the same limit follows without any small-factor estimate, even by averaging the $O(1/L_N)$ relative change in the prime term.

For squarefree $n$, the indicator of $\mu(n)=1$ is $(1+\mu(n))/2$. Nonsquarefree terms are negligible by the same small-factor estimate followed by counting repeated large prime factors. Since $\langle H_f\rangle=1+o(1)$, we get
$$
             2C=1+B+o(1).
$$
This proves the last limit of (1). Combining with Proposition 91, test 5, gives
$$
             \liminf(g_N+2C)\ge1.11384387 .
$$
Consequently $\limsup C\le .5569$ would give $\liminf g_N\ge .00004387$. The new threshold for $C$ is **above** its mean. The identity shows that establishing this bound would be as difficult as obtaining the corresponding bound for the full test. An average cannot exclude individual exceptional targets.
