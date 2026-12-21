# Damping and a longer endpoint interval for the prime-semiprime statistic

Use $C_N,C,g,G$ of [Theorem 53](CubicEndpoint.md). In particular $C_N$ counts $p+qr=N$, $q<r$, with prime weights and both orientations. The measure used to normalize the central pairs is $M=SN\int W/L^2$. Here $G$ denotes a distribution, the pushforward of the discrepancy by $s=2-t$.

**Theorem 54.** If $0<h\le.06$ and $\rho\le e^{-2+h}$ on the convergent subsequence of Theorem 30, then
$$
                 |C+g-2+h(1-g)|\ \le\ 5.11h.                       \tag{1}
$$
Thus if $g=0$ one has $2-6.11h\le C\le2+4.11h$. In particular either $\rho>e^{-1.94}$ or
$$
                  C\ge1.6334,\qquad
                  \liminf_N C_N[.025]\ge1.4334                      \tag{2}
$$
on that exceptional subsequence. At the former width $.01$ the lower bound for $C$ is now $1.9389$. This extends the width and reduces the loss of Theorem 53. The comparison of Theorem 39 still permits rates above $e^{-1.94}$.

We use exponential damping in the integral for a cubic truncated power. Prime weights greater than 1 then increase the local count by at most $e^{-t}$ at normalized size $t$, while weights smaller than 1 can be kept in the upper sieve. The order of averaging over the latter weights and choosing the sieve coefficients matters.

## 1. A damped product on the original integer pairs

Allow $0<H\le .06001$, $Y=N^H$. For real $v$ put
$$
 \begin{split}
   g_\ell&=|1-\exp(-(1+iv)\log\ell/(HL))|,\\
   U(v)&=\frac1M\sum_{\substack{n+r=N\\(n,N)=1}}
             W(n/N)\prod_{\ell\mid nr,\,\ell\le Y}g_\ell,\qquad
   J(v)=\int_0^1|1-e^{-(1+iv)t}|\,\frac{dt}t.
 \end{split}
$$
Prime indices are denoted by $\ell$. We show
$$
       \limsup_N U(v)\le\frac{1.04}{H^2}e^{2J(v)-2\gamma_E},
               \qquad U(v)\ll_{H,w}(1+|v|)^4.                      \tag{3}
$$
Define $u_\ell=(1-g_\ell)_+$, $b_\ell=(g_\ell-1)_+$ for $\ell\nmid N$. Both are at most $\ell^{-1/(HL)}$, and $u_\ell b_\ell=0$. At primes of $N$ through $Y$ set $u_\ell=1$, $b_\ell=0$ and drop the unit condition at larger primes for this upper bound. The local factor on divisibility by $\ell$ is now $(1-u_\ell)(1+b_\ell)$. Write $\nu_\ell=1$ on primes of $N$ and 2 otherwise. The two model products are
$$
    V_-=\prod_{\ell\le Y}(1-\nu_\ell u_\ell/\ell),
            \qquad V_+=\prod_{\ell\le Y}(1+2b_\ell/\ell).
$$

Expand the positive part as a sum over squarefree $d\mid nr$ supported on $b_\ell>0$, with coefficient $b(d)=\prod_{\ell\mid d}b_\ell$. Fix one of the $2^{\omega(d)}$ progressions obtained by assigning each prime of $d$ to one side. Every prime with $u_\ell>0$ is coprime to $d$. To implement the negative factors, activate each such prime independently with probability $u_\ell$ and require that no active prime divide $nr$. The probability is exactly the product of the negative factors.

Use **one common set of Selberg coefficients** for every outcome of this randomization. For each outcome the square of the divisor sum on the active divisors of $nr$ majorizes survival, provided $\lambda_1=1$. In expectation the coefficient on $(k,l)$ gains $\prod_{\ell\mid[k,l]}u_\ell$, so the expected main quadratic form has multiplicative densities $r_\ell=\nu_\ell u_\ell/\ell$ on the primes with $u_\ell>0$. Take the optimizing coefficients for *this* quadratic form, fixed before activation. As in [Theorem 53, section 2](CubicEndpoint.md#2-a-short-product-estimate), they have $|\lambda_k|\le3^{\omega(k)}$, and for support $k\le D=N^\theta$ the upper bound on a single progression is
$$
       \frac{N\int W}d V_- (1-P_\theta)^{-1}
                        +O_w(N^{2\theta+o(1)}),                      \tag{4}
$$
where $P_\theta$ is the proportion of the full product $\prod(1+r_\ell/(1-r_\ell))$ beyond $D$. The errors only use $0\le u_\ell\le1$.

For fixed $H$, tilting by $k^{1/(HL)}$ gives uniformly in $v$
$$
 P_\theta\le\exp\left(-\theta/H+
                  2\int_0^1(1-e^{-t})\frac{dt}t+o(1)\right).
$$
Indeed use $u_\ell\le e^{-t}$ off $N$ with $t=\log\ell/(HL)$. The exceptional primes of $N$ contribute $O_H((1+\log L)/L)$ to the exponent by $\sum_{\ell\mid N}(\log\ell)/\ell\ll1+\log L$. The integral with factor 2 is less than $1.60$. Hence for large $N$
$$
             (1-P_{.30})^{-1}<1.036,\qquad
             (1-P_{.14})^{-1}<2.                                   \tag{5}
$$

## 2. Controlling the positive expansion

For $d\le N^{.39}$ use (4) at $\theta=.30$. Its main contribution after summing is at most $1.036 N\int W\, V_-V_+$. For $N^{.39}<d\le N^{.65}$ use $\theta=.14$. The fraction of the positive product in this part is at most
$$
       \exp\left(-.78/H+2\int_0^1(e^t-e^{-t})\frac{dt}t+o(1)\right)
             \le\exp(-.78/.06001+4.3),
$$
by a tilt of $d^{2/(HL)}$ and $b_\ell\le e^{-t}$.

For a term of the expansion with $d>N^{.65}$ stop its selected primes in increasing order at the first product $d_0>N^{.65}$. Now $d_0\le N^{.71001}$. Let the last prime be in $(N^{1/(j+1)},N^{1/j}]$ with $j\ge16$. As in Theorem 53 one has $j=o(L)$ uniformly. Once the stopped product is prescribed, the sum over all possible continuations is bounded on each actual row by
$$
      \prod_{\substack{\ell\mid nr\\P^+(d_0)<\ell\le Y}}(1+b_\ell)
         \le\left(1+e^{-1/(H(j+1))}\right)^{1.35(j+1)}.              \tag{6}
$$
Only primes after the last selected prime are included in this product, so the exponent follows from $nr/d_0\le N^{1.35}$.

Use (4) at $\theta=.14$ on the stopped progression. Insert $1\le e^{-1.95j} d_0^{3j/L}$. For $16\le j\le29$ we have $1/(H(j+1))>1/2$ and $b_\ell\le e^{-t/2}$ at $t=j\log\ell/L$. The increase in the logarithm of the positive product from this tilt is bounded by
$$
           2\int_0^1(e^{5t/2}-e^{-t/2})\frac{dt}t+o(1)<12.1 .
$$
For $j\ge30$ use $b_\ell\le1$ and $2\int_0^1(e^{3t}-1)\,dt/t+o(1)<17$. Uniformity again follows from $N^{1/j}\to\infty$. In (6) the logarithm is at most $.65(j+1)$ in the first range and $.95(j+1)$ in the second. Combining these costs bounds the sum of the tail ratios, before the factor 2 in (5), by
$$
       e^{-.78/.06001+4.3}+
       \sum_{j\ge16}e^{-1.30j+12.1+.65}+
       \sum_{j\ge30}e^{-j+18} < .001 .                               \tag{7}
$$
The floor errors are $O_w(N^{.991+o(1)})$ before normalization since $.39+.60=.99$ and $.71001+.28<.991$; assignments and continuations in (6) cost only $N^{o(1)}$.

This proves an upper bound of $1.04 N\int W\,V_-V_+$ up to a power-saving error. The combined product is
$$
  \prod_{\ell\le Y}(1-\nu_\ell/\ell)
        \prod_{\substack{\ell\le Y\\\ell\nmid N}}
                        (1+2g_\ell/(\ell-2)).
$$
Mertens and prime harmonic summation as in Theorem 53 prove (3), using $g_\ell\le\min(2,(1+|v|)\log\ell/(HL))$ also for the polynomial majorant.

## 3. A cubic truncated power

For $h<H\le .06001$ use the test $\Phi_A(s)=(A-s)_+^3/6$ averaged over a smooth probability density of $A$ supported strictly in $(h,H)$. It is smooth after averaging and may be cut off at negative arguments away from $[0,2]$. It vanishes near $s=2$. On a neighborhood of the entire support $[0,h]$ of $G$ its average is a cubic polynomial. Thus by (2) of Theorem 53 its value against $G$ is
$$
                     \mathbb E[A](g-1)-(C+g-2).                    \tag{8}
$$
Fourier inversion of $e^{-t}t_+^3/6$, with argument $t=(A-s)/H$, gives before averaging
$$
          \Phi_A(s)=\frac{H^3}{2\pi}
                   \int_{\mathbb R}\frac{e^{(1+iv)(A-s)/H}}{(1+iv)^4}dv .
$$
As in the complementary-divisor calculation of Theorem 53 the finite sum at $N$ uses $s=2-\log(\operatorname{rad}(nr))/L+\log d/L$ for $d\mid\operatorname{rad}(nr)$. Before inversion discard terms involving a prime larger than $Y$ in $d$, since their test value is zero. The exponential of the initial nonnegative shift has modulus at most 1. Summing over the other divisors inside the integral produces exactly the absolute factors $g_\ell$ of section 1. The multiplier $\mathbb E[e^{(1+iv)A/H}]$ is bounded by $e$ and decays rapidly with $v$ at fixed smoothing, permitting the upper limit in $N$ by (3). Consequently the absolute value in (8) is at most
$$
        H\,\frac{1.04}{\pi}\int_0^\infty
          \frac{\exp(1-2\gamma_E+2J(v))}{(1+v^2)^2}\,dv <5.11H.     \tag{9}
$$
The numerical bound follows below. Taking $H\downarrow h$ proves (1). Equation (2) follows with the same $8b$ deletion bound from Theorem 53.

## 4. Directed estimate for the damped integral

Define $D(t)=2|\sin(t/2)|$, with mean $4/\pi$, and $I(v)=\int_0^v D(t)\,dt/t$. The primitive from zero of $D-4/\pi$ has absolute value at most $.92$ by the calculation in Theorem 53. The triangle inequality applied to $1-e^{-t}+e^{-t}(1-e^{-ivt})$ gives
$$
 J(v)\le I(v)+\int_0^1\frac{1-e^{-t}}t(1-D(vt))\,dt
                 \le I(v)-.2+.92/v .
$$
For the second bound use $\int_0^1(1-e^{-t})\,dt/t\ge3/4$, $(4/\pi-1)3/4>.2$, and integrate by parts against the decreasing function $(1-e^{-t})/t$ with initial value 1. Over each complete period starting at a positive multiple of $2\pi$, the integral of $(D(t)-4/\pi)/t$ is nonpositive: its primitive from that multiple is nonpositive on the first half and the negative of its reflection on the second half, and the weight after integration by parts is $1/t^2$.

Put $T=14\pi$. Since $I(2\pi)<3.72$, for $v\ge T$ we have
$$
       J(v)\le J_0+\frac4\pi\log(v/T),\qquad
       J_0=3.72+\frac4\pi\log 7+\frac{1.84}T-.2 .
$$
Indeed a partial last range starting at $T$ costs at most $.92/T$ beyond the mean, and the previous bound for $J$ costs at most another $.92/T$. Since $\gamma_E>.57$, the tail of (9) without $1.04H$ is at most
$$
          \frac{e^{2J_0-.14}}{\pi T^3(3-8/\pi)}<1.272747.
$$

The [integer and rational certificate](check_damped_endpoint.py) bounds the remaining integral by extending the finite interval to $[0,44]$. Use bins of width $1/32$. At each midpoint $v$ estimate $J(v)$ from above and add $1/64$ since $J$ is 1-Lipschitz. Use the left endpoint in the denominator. To enclose the $t$ integral computing $J(v)$ use a right-hand sum with $m=512+\lceil12(1+v^2)\rceil$ equal parts. Its error is at most $(1+v^2)/(4m)$, since
$$
             (1-e^{-wt})/t=w\int_0^1 e^{-wtx}dx
$$
has derivative of modulus at most $|w|^2/2$ for $w=1-iv$. Conjugation does not change $J$.

For exact rounding control, let $S_0=10^{16}$. The code takes the degree-eight Taylor polynomial at $-w/m$ to form the complex step, rounding each part to a multiple of $1/S_0$. Since $|w|/m\le .01$, the step has error below $2/S_0$. Repeated multiplication with rounding of both coordinates has error at most $6k/S_0$ at step $k\le m$ by induction, using the exact step modulus at most 1, rounding error at most $\sqrt2/S_0$, and $m<25000$. The right sum has terms $|1-e^{-wk/m}|/k$, so adding $6/S_0$ at every step after the upward integer square root and division is sufficient. The exponential bounds for the outer integral use rational Taylor estimates with positive geometric tails. The finite part before the factor 1.04 is at most $3.637175$, giving a combined coefficient less than $5.11$. The same script checks the elementary exponential bounds in (5)–(7). $\square$

The rate condition in (1) is substantive. Without it the test in (8) can miss a contribution from $s>A$. The integral estimate alone does not bound the whole cubic coefficient in that case.
