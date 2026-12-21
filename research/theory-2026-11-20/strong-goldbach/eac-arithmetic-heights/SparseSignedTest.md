# A one-sided signed test with an explicit allowance on composite rows

Use $N,L,I,S,G$ as in [Proposition 76](TwoExceptionalFactors.md). We use $\Lambda_*(p)=1_{p\ {\rm prime}}\log p$, and put
$$
       g_N=\frac{G}{S|I|},\qquad
       \langle B\rangle=\frac L{S|I|}\sum_{\substack{n\in I\\(n,N)=1}}
                              \Lambda_*(N-n)B(n).
$$
In particular this note uses a sharp central interval. Let $h=1/10000$ and $\gamma=1/2-h$. Use the spline $g$ of the [public Lean proof of the variation bound, commit 63a7753c](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation.lean), named `AquilaSpline.Fit.profile` there. We use the inequality from that proof as input without rebuilding its Lean project. The requisite statement is
$$
 \begin{split}
  &g(1-t)=-g(t),\qquad g(t)=1/2-t\quad(|t-1/2|\le h),\\
  &\operatorname{supp} g\subset[.01,.99],\qquad
    V(g):=\int |J_{\mathbf t}(g)|\,d\lambda(\mathbf t)<.999414938/2,
 \end{split}                                                       \tag{1}
$$
where $g$ is $C^1$ piecewise quadratic with finitely many pieces. The measure and alternating subset sum are those in [Proposition 34](ProfileModels.md), including the factor $1/k!$. Define
$$
 f(t)=(1/2-t-g(t))1_{t<1/2}\quad(0\le t\le1),\qquad
 H_f(n)=\sum_{d\mid n}\mu(d) f(\log d/L).
$$
In particular $f$ vanishes for $t\ge\gamma$. The starting comparison is due to [Aquila, Section 9.2, (20)–(21)](https://hexagonmath.org/2612.00985v2). We combine it with the [angular upper bound for composite rows](../angular_prime_first_composite/Proof.md), using its distribution inputs. We also give a direct small-factor estimate for this regularity class, and a restriction in the **ordinary moduli** of the signed test below.

**Proposition 77.** With (1) and the stated angular bound, take any $r_N>0$ tending to zero, and define
$$
 B_{\rm comp}=\left\langle
      1_{\{n\ {\rm composite},\, P^-(n)>N^{r_N}\}}\mu(n)H_f(n)
                              \right\rangle .
$$
Then
$$
      \limsup_{N\to\infty}\left|\frac{g_N}{2}-1+B_{\rm comp}\right|
                   \le 3.446\cdot.999414938/4
                   = .860995969087 .                              \tag{2}
$$
All limits are over even integers. In particular $g_N\to0$ requires
$$
                 \liminf B_{\rm comp}\ge .139004030913.
$$
The uniform upper bound $.139+o(1)$ for $B_{\rm comp}$ is [impossible by its weighted mean](SignedMeans.md). One can instead seek the bound for $\langle\mu H_f\rangle$ on all targets, or for $B_{\rm comp}$ only along a hypothetical sequence with $g_N=0$. For instance $r_N=1/\log L$ is permitted. For that choice the statistic uses at most $\log L$ prime factors of $n$, all larger than $N^{1/\log L}$, and none of the counted $n$ can be prime. The comparison itself needs no zero hypothesis.

## 1. Small factors for $C^1$ quadratic splines

Let $F$ be such a spline on $[0,1]$ and $H_F$ its divisor sum. Extend $F$ to a compactly supported $C^1$ piecewise polynomial on the real line, matching value and slope at the endpoints. Its Fourier transform is $O_F((1+|y|)^{-3})$ by bounded variation of the second derivative. The estimate we use is
$$
  \left\langle 1_{P^-(n)\le N^\rho}|H_F(n)|\right\rangle
                      \ll_F \rho^{1/2}\qquad(0<\rho<1).              \tag{3}
$$

Indeed put $G_y(p)=|1-e^{iy\log p/L}|$ and $G_y(n)=\prod_{p\mid n}G_y(p)$. For any prime weights $0\le b_p\le2$ the proof of (3) in [Theorem 30](ShiftRigidity.md#1-a-fourier-bound-below-cubic-growth) gives
$$
 \left\langle\prod_{p\mid n}b_p\right\rangle
                \ll\exp\left(\sum_{p\le N}b_p/p\right).
$$
To see the single coefficient in this exponent, in the stopping argument on $n(N-n)$ no selected small prime can divide the central prime $N-n$. Thus each selected prime has only one assignment. The multiplicative correction $(1-\nu_p/p)^{-1}$ then costs a bounded factor in the product, since $\nu_p\le2$ and $\sum p^{-2}<\infty$. The tail of the stopped process still converges with the same fixed large Rankin exponent. Inserting the requirement $P^-(n)\le N^\rho$ gains a factor
$$
                \ll \min(1,\rho |y|)
$$
for $b_p=G_y(p)$. In detail, if the least factor is among the selected primes, distinguish it in the Euler product, with additional sum bounded by $O(\sum_{p\le N^\rho} G_y(p)/p)\ll \rho |y|$. The stopped products with tilt $p^{Bj/L}$ have this same bound times $e^B$, since the selected primes are $\le N^{1/j}$. If the least factor is above the initial cut $N^{1/J}$, then $\rho\ge1/J$ and we use $G_y(p)\le\min(2,|y|)$ on one of the boundedly many remaining primes. This latter bound also handles $|y|<1$.

Uniformly in $N,y$ we have
$$
        \sum_{p\le N}G_y(p)/p\le (7/5)\log(2+|y|)+O(1).              \tag{4}
$$
For $|y|\ge L^2$ use $2\log L+O(1)$. Otherwise split at $\log p=(\log L)^4$. Below the split the sum is $O(1)$ for $|y|\le L^{1/2}$ by the linear bound, and $O(\log\log L)$ otherwise by Mertens. Above it the prime number theorem with classical exponential remainder and partial summation give the integral of $2|\sin(v/2)|/v$ up to $|y|$, starting at the corresponding lower endpoint, with error $O(1)$. The remainder absorbs the total variation $O(1+|y|)$ on the interval. The periodic numerator has mean $4/\pi<7/5$, leaving room for the small-prime range. This proves (4). Thus Fourier inversion bounds the left side of (3) by a constant times
$$
      \int_{\mathbb R}(1+|y|)^{-3+7/5}\min(1,\rho |y|)\,dy
                                         \ll \rho^{1/2}.
$$
Terms with a repeated prime factor above a fixed $N^\rho$ are negligible by counting its square multiples and using the bounded number of distinct prime factors on the rough set. Formula (3) therefore permits removal of nonsquarefree terms in the limiting unsigned averages as well.

## 2. The comparison

By prime Bombieri–Vinogradov and the principal evaluation for the linear hinge,
$$
                   \langle H_f\rangle=1+o(1).
$$
For clarity, $f(t)=\int (x-t)_+\,df'(x)$ on $[0,1]$, with a measure of mass $1$ supported inside $(0,1/2)$. Integrate the scalar evaluation in Aquila (22), or use the [unconditional Möbius convolution calculation in Theorem 23](EvenPairTail.md) with the log cut taken on that compact interval. For the latter, the correcting indices can be cut at $N$ to a power smaller than half the left endpoint, so the elementary Möbius PNT estimates apply uniformly.

At the level of functions on $[0,1]$,
$$
                 1/2-t=f(t)-f(1-t)+g(t).
$$
The divisor sum of $1/2-t$ on $n>1$ is $\Lambda(n)/L$. For squarefree $n$ the reflected divisor sum is $\mu(n)H_f(n)+o(1)$ in the weighted average. Indeed for fixed $\rho>0$ on $P^-(n)>N^\rho$ the true reflection has total $\log n/L=1+O(1/L)$ and costs $O_\rho(1/L)$ per input by Lipschitz continuity. The rough count is bounded in the normalization by the upper sieve. Then use (3) on both splines and let $\rho$ decrease. The same argument for nonsquarefree terms and higher powers gives
$$
                      g_N=1-\langle\mu H_f\rangle+
                                    \langle H_g\rangle+o(1).         \tag{5}
$$

For fixed $\rho$, on the squarefree part with all factors above $N^\rho$, apply the angular upper bound separately to the two nonnegative parts of $J(g)$. The rank-one value vanishes since $g(0)=g(1)=0$. Every subsequential limiting angular measure at each remaining rank is bounded by $3.446$ times $\lambda_k$, using the ordinary prime number theorem on the source products. The difference between $\log p$ and $L$ on the central interval is negligible for fixed floor. Now apply (3). By the first-moment identity of [Theorem 45](FourPrimeVariance.md), $\int J(g)\,d\lambda=-g'(0)=0$. This extends to $g$ by Fourier inversion, since the absolute integral for a frequency $y$ is $O((1+|y|)^{4/\pi}(1+\log(2+|y|)))$ by choosing a largest coordinate and using the same periodic-mean estimate. Summing over its $k$ possible positions and bounding its reciprocal by $k$ costs at most the displayed logarithmic factor after the factorial sum. This bound is integrable against the Fourier decay. Hence the positive and negative integrals are both $V(g)/2$. We obtain
$$
                 \limsup|\langle H_g\rangle|\le3.446 V(g)/2.
$$
Finally $\mu(n)H_f(n)=-1/2$ on central primes. Removing them from its average gives $\langle\mu H_f\rangle=B_{\rm comp}-g_N/2+o(1)$ by (3) and the upper sieve on prime pairs. This proves (2). $\square$

## 3. Testing the original progressions on a sparse set

For this part additionally use the zero hypothesis and analytic inputs of Proposition 76. Write
$$
 A_d=\sum_{\substack{n\in I,\ d\mid n\\(n,N)=1}}\Lambda_*(N-n)\mu(n),
 \qquad
 A_d^{\rm miss}=\sum_{\substack{n\in I,\ d\mid n\\(n,N)=1,\ n/d\in\mathcal E}}
                                      \Lambda_*(N-n)\mu(n).
$$
For any fixed $0<\theta<1/2$, take the exceptional set $\mathcal E$ of Proposition 76 with this $\theta$ and sufficiently large fixed band parameters. It includes 1. Put
$$
  B_{\mathcal E}(A)=\frac L{S|I|}
         \sum_{\substack{d\le N^\gamma,\ d\in\mathcal E\\(d,N)=1}}
                    \mu(d) f(\log d/L) A_d .
$$

**Proposition 78.** With the additional inputs, the following comparison holds for either $T=A$ or $T=A^{\rm miss}$:
$$
             \limsup_{2\mid N,\ N\to\infty}
                       |g_N-1+B_{\mathcal E}(T)|
                                \le .860995969087.                  \tag{6}
$$
One can replace $A_d$ in this assertion by $A_d-A_1/\phi(d)$. In particular signed estimates through $N^{.4999}$ are needed only on the indicated exceptional moduli. For $N^b<Q\le N^{.4999}$ with any fixed $b>0$, at most $Q L^{-\theta+o(1)}$ moduli in the dyad are used and
$$
       \sum_{\substack{Q<d\le 2Q,\ d\le N^\gamma\\
                       d\in\mathcal E,\ \mu^2(d)=1,\ (d,N)=1}}
                                      |A_d|\ll_b N L^{-2\theta+o(1)}. \tag{7}
$$
The restriction to exceptional $d$ is essential to this last exponent. Taking $\theta$ near $1/2$ gives nearly a full logarithm in the unnormalized sum, while a sufficient absolute-value scale on each dyad including the smaller ones would be $o(SN/L^2)$. In the composite-only test in part 2 the term at $d=1$ has already been altered. Formula (6) retains the original term at $d=1$.

### Proof of the restriction

We prove the two assertions
$$
 \sum_{\substack{d\le N^\gamma\\d\notin\mathcal E}}
              \mu(d) f(\log d/L) A_d \ll NL^{-4},\qquad
 \sum_{\substack{d\le N^\gamma\\d\in\mathcal E}}
              \mu^2(d)|A_d-A_d^{\rm miss}| \ll NL^{-4}.              \tag{8}
$$
In the first sum the modulus coefficient is prescribed. The second permits arbitrary phases on $d$. Put $n=d\kappa$, $v=N-n\in I$. On squarefree $d$,
$$
             \mu(n)=\mu(d)\mu(\kappa)1_{(\kappa,d)=1}.
$$
Apply the rough Vaughan decomposition of [Proposition 76, part 2](TwoExceptionalFactors.md#2-removing-one-typical-factor-on-either-side) to the prime variable $v$, with the same cutoffs. Here the long variable carrying Möbius in Type I is $\kappa$, since $d\le N^\gamma$.

In those Type I sums one may leave any bounded coefficient on squarefree $d$ in place. For the second sum expand the typical condition on $\kappa$ by inclusion-exclusion on the missed bands, using Bonferroni as in Proposition 76. For the first sum there is no mask on $\kappa$. After removing the roughness on $v$ by the same truncation as there, the conditions are $u\mid\kappa$, $[h,b]\mid v$, where $h\le N^{2\eta}$ and $b,u\le N^{o(1)}$. Put $\kappa=u j$. The additional restriction $(\kappa,d)=1$ costs only the principal character modulo $d$ attached to the character sum on $j$, after checking $(u,d)=1$. Its conductor is allowed in K, Lemma B.2, since the total modulus is bounded by a fixed power of $N$. The resulting upper bound is
$$
              N^{\beta_2+\gamma(1-\beta_2)+2\eta+\epsilon'+o(1)}
$$
by summation over $d\le N^\gamma$. This saves a power for small enough $\eta,\epsilon'$.

For Type II, ignore $w=N-v$ divisible by the square of any mark at the cost in Proposition 76. In the first sum the typical variable is $d=a'j$. On extracting $a'$ by the Ramaré pattern rule, the coefficient on $y=w/a'$ is
$$
    \sum_{j\kappa=y} g_J(j)\mu^2(j)\mu(\kappa)1_{(j,\kappa)=1}
                                  f((\log w-\log\kappa)/L).
$$
The omitted square condition ensures $(a',j\kappa)=1$ in the original terms. The cutoff is included in $f$ with no jump. The dependence on $w$ here is harmless: express $f((\log w-\log\kappa)/L)$ by its value at $w=N/3$ and an integral of $f'((\log x-\log\kappa)/L)/(Lx)$ from $N/3$ to $w$, using a bounded $C^1$ extension if necessary. Thus the only extra restriction on $v$ is an interval, and the additional coefficient is bounded after removing $1/(Lx)$. In the second sum take arbitrary $|b_d|\le1$ on exceptional squarefree $d\le N^\gamma$. The typical variable is now $\kappa=a'j$, leaving the coefficient
$$
             (-1)^k\sum_{dj=y} b_d\mu(d)\mu(j)
                         1_{(d,j)=1}g_J(j).
$$
Both coefficients are bounded by $O_f(\tau(y))$. The truncation and bilinear estimate of Proposition 76 prove (8). Notice that the second assertion does not require $\mu(d)$ cancellation. Equations (5) and (8) prove (6).

### Centering and size

For the centering correction we need
$$
 \left|\sum_{\substack{d\in\mathcal E\\(d,N)=1}}
                 \frac{\mu(d)}{\phi(d)} f(\log d/L)\right|
                                \le S L^{\theta-1+o(1)} .           \tag{9}
$$
As in Proposition 76, part 1, expand $1_{\mathcal E}$ into $(\log L)^{O(1)}$ avoidance conditions. For each forbidden set $\mathcal P$ the derivative at zero of the restricted series equals
$$
                       S\prod_{\ell\in\mathcal P}
                                      (1-1/(\ell-1))^{-1}
                        \ll S L^\theta.
$$
The value at zero remains zero. Integrate the resulting hinge evaluations against $df'$. Their cutoff exponents lie in $[.01,\gamma]$, so the convolution proof there applies with $N\le X^{101}$ instead of $X^3$ and a smaller fixed internal exponent in K, Lemma B.2. This proves (9). Also $A_1\ll N L^{-\theta'+o(1)}$ for each $\theta<\theta'<1/2$: apply the proof of the second estimate in (8) with $d=1$ and a **different** set of bands with exponent $\theta'$, then use the elementary upper sieve (5) in Proposition 76 for the missed part. Thus the centering correction in (6) is $o(1)$.

For (7) use (8) and sieve $\kappa$ at fixed $d$. Exactly as for (5) of Proposition 76, the bound for $|A_d^{\rm miss}|$ is $O((N/d)L^{-\theta+o(1)})$ since $N/d\ge N^{1-\gamma}$ and $d/\phi(d)\ll\log L$. The estimate for the number of exceptional moduli is (8) of Proposition 75. Multiplication proves (7). $\square$

In particular it would be sufficient, with the indicated inputs, to prove $\limsup B_{\mathcal E}(A)\le .139$ at this one endpoint. The estimate (7) does not reach that signed assertion.
