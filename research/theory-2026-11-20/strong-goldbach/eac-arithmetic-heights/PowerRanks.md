# A fixed-target discrepancy on at most four prime factors

There is a comparison that uses **only composite complements** and for which the desired bound is compatible with averaging. It has no small-prime cutoff and no hypothesis on zeros. We obtain it by a direct first moment and a bound for the high ranks, independent of the numerical variation bounds of [Proposition 91](FloorWindow.md). Its relation to the full signed test is given below.

Keep $I=[N/3,2N/3]$, $L=\log N$, $S=\mathfrak S(N)$, $W_N=S|I|$ and
$$
 g_N=\frac1{W_N}\sum_{\substack{p+q=N,\ p\in I\\p,q\ \mathrm{prime}}}
                      \log p\log q.
$$
For each prime $p$ with $n=N-p\in I$, $(n,N)=1$, $n$ squarefree, form the list $\mathbf t=(\log \ell/\log n)_{\ell\mid n}$ over its prime factors. Its rank is $k=\omega(n)$ and its coordinates sum to one. Define $P_r(u)=(1-2u)_+^r$ for integers $r\ge2$ and
$$
     J_{r,k}(\mathbf t)=\sum_{D\subseteq[k]}(-1)^{|D|}
                       P_r\left(\sum_{i\in D}t_i\right).
$$
Let
$$
 Y_r(N)=\frac{L}{W_N}\sum_{\substack{p\ \mathrm{as\ above}\\2\le k\le r+1}}
                        (\log p)\,J_{r,k}(\mathbf t),\qquad
 M_r=\sum_{k=2}^{r+1}\int J_{r,k}\,d\lambda_k,\qquad D_r=Y_r-M_r,
$$
where $d\lambda_k=dt_1\cdots dt_{k-1}/(k!\prod_i t_i)$ on the positive simplex. Only the ranks in this definition enter the arithmetic statistic. They all have nonnegative weights.

**Proposition 92.** For every sufficiently large even $N$,
$$
 \begin{split}
             g_N+Y_3(N)&>5.96584,\\
        .92929 < g_N+D_3(N)&<1.14648,\\
        .999985 < g_N+D_8(N)&<1.000042 .
 \end{split}                                                        \tag{1}
$$
The numbers in (1) use the elementary angular upper constant 4. In particular a bound $\limsup Y_3(N)\le5.9658$ would suffice for $g_N$ to have a positive lower limit. The upper bound is open. The reference $M_3$ lies between $5$ and $5.03924$. The comparison for $D_8$ involves ranks through nine, with a much smaller absolute error.

For $Y_3$, the weights can be read without summing over subsets. On a product of two distinct primes put $x=\min t_i$. On a product of four primes let $p_{\mathbf t}$ be the density of a sum of independent uniforms on $[-t_i/2,t_i/2]$. The three weights are
$$
   1-(1-2x)^3,\qquad
   24t_1t_2t_3,\qquad
   48t_1t_2t_3t_4 p_{\mathbf t}(0).
$$
The repository already has [the quadratic comparison](../QuadraticLowDegreeReduction.md) for the whole interval and [the central cubic comparison](../cubic_lowrank_gate/Proof.md) with lower bound $5.9415$ and the exact value of $M_3$. We use the density derivative observation of [the coupled quadratic weight](../coupled_product/Proof.md), give one calculation for all the powers, improve the cubic lower bound, and exploit cancellation between two frequencies at rank seven in Section 5. In particular the resulting quadratic estimate allows pure logarithmic products on both surviving composite ranks.

## 1. Fixed-target first moment

With the prime bracket $\langle H\rangle=L\sum_{n\in I,\ (n,N)=1}\Lambda_*(N-n)H(n)/W_N$ of [Proposition 77](SparseSignedTest.md), we have
$$
        \left\langle 1_{\mu^2(n)=1}J_{r,\omega(n)}(\mathbf t)\right\rangle
                    =2r+o(1).                                      \tag{2}
$$
We give the limiting steps because the cutoff is exactly $1/2$ and the list uses $\log n$.

First use $\log N$ as denominator for the divisor sum $H_f(n)=\sum_{d\mid n}\mu(d) f(\log d/L)$ and take $f(u)=(1-u/b)_+^r$ with $.49<b<1/2$ fixed. The prime Bombieri–Vinogradov theorem and the hinge evaluation in [the first moment calculation](SparseSignedTest.md#2-the-comparison) give $\langle H_f\rangle=-f'(0)+o(1)=r/b+o(1)$. In decomposing into linear hinges the integral can meet zero. To justify that endpoint, one may first replace $f$ by a function agreeing with its affine tangent near zero. Explicitly put $f_\delta=f-\chi(u/\delta)(f(u)-f(0)-u f'(0))$ with a smooth cutoff $\chi$ equal to 1 near zero and supported in $[-1,1]$. Now $df_\delta'$ is supported on a compact subinterval of $(0,1/2)$.

For these approximants, for $P_r$ itself, and for the rescaling that replaces $L$ by $\log n$, the [small-factor bound](SparseSignedTest.md#1-small-factors-for-c1-quadratic-splines) is uniform for fixed $r$. Indeed after a fixed smooth cutoff on the negative side the extensions have uniformly bounded second derivative of bounded variation, with uniformly bounded total variation. On the interval of length $\delta$ the third derivative of the correction is $O_r(1/\delta)$ by Taylor's theorem. The only Fourier input there is a common $O_r((1+|\xi|)^{-3})$ bound, valid also for the rescaling depending on $n$ because the absolute Fourier bound is taken before summing. Thus the part with least factor at most $N^\sigma$ costs $O_r(\sqrt{\sigma})$. On the remainder the rank is bounded, square factors have negligible mass by counting square multiples, and the rough mass in the prime bracket is $O_\sigma(1)$ by the upper sieve. We may take $\delta\downarrow0$, $b\uparrow 1/2$ there by uniform convergence. Changing the denominator costs $O_{r,\sigma}(1/L)$ there as well. Finally send $\sigma$ to zero, obtaining (2).

The rank-one term of (2) is $g_N+o(1)$ by the elementary upper bound for prime pairs. A central prime with $(n,N)>1$ could only give the diagonal among the prime pairs and costs $o(1)$. For the ordinary simplex reference we also have
$$
                   \sum_{k\ge1}\int J_{r,k}\,d\lambda_k=2r.          \tag{3}
$$
This is the first identity of [Theorem 45, Section 2](FourPrimeVariance.md#2-norm-of-the-test) extended by Fourier inversion as in Proposition 77. The absolute estimates below give convergence independently. At each fixed rank $k\ge2$ on $\min t_i\ge\sigma$ we use [the prime-product upper sieve (35)](../CenteredMarkerHighRows.md#2-fixed-target-reference-and-upper-sieve-for-prime-products) with both endpoints of the central third, giving at most $4\,d\lambda_k$ for the limiting prime measure. This will be used separately on the positive and negative parts, with at most $1/\sigma$ ranks before removing the floor.

## 2. Exact signs and integrating the whole tail

Applying the fundamental theorem of calculus $k$ times, for $k\le r$ we obtain
$$
 J_{r,k}=2^k\frac{r!}{(r-k)!}
      \int_{0\le u_i\le t_i}\left(1-2\sum_i u_i\right)_+^{r-k}d\mathbf u
$$
with the zeroth power meaning the indicator of positivity. For $k=r$ the integral equals $\prod t_i/2$ by reflection. For $k\ge r+1$, differentiating the truncated power further gives
$$
       J_{r,k}=2^r r!\left(\prod_i t_i\right)p_{\mathbf t}^{(k-r-1)}(0).
                                                               \tag{4}
$$
For example this follows by first smoothing the truncated power and passing to the limit in the resulting convolution. The density of the centered sum of $k$ uniforms is $C^{k-2}$ by iterated integration, enough for (4). It is even and has a maximum at zero since convolution preserves symmetric unimodality, by decomposing the functions into positive superpositions of centered interval indicators. Thus rank $r+1$ has nonnegative score, rank $r+3$ has nonpositive score and every rank $r+2,r+4,\ldots$ has zero score.

For $k=r+1+2j$, $j\ge0$, Fourier inversion of (4) gives
$$
 J_{r,k}(\mathbf t)=\frac{(-1)^j2^r r!}{\pi}\int_0^\infty
               \prod_i 2\sin(\xi t_i/2)\ \frac{d\xi}{\xi^{r+1}} .
$$
The product regularizes zero and $r>0$ handles infinity. Set
$$
 H(s)=\int_0^\infty 2|\sin(u/2)|e^{-su}\frac{du}u,\qquad
 U(s)=2\arctan(1/(2s)),\qquad
 I_{r,k}(F)=\frac{2^r r}{\pi k!}\int_0^\infty s^{r-1}F(s)^k\,ds.
$$
Then
$$
 \int |J_{r,k}|\,d\lambda_k\le I_{r,k}(H),\qquad
 \int J_{r,k}\,d\lambda_k=(-1)^j I_{r,k}(U).                       \tag{5}
$$
Indeed let $u_i=\xi t_i$ for all $i$ at once. The Jacobian gives
$d\xi\,dt_1\cdots dt_{k-1}/(\xi\prod t_i)=\prod du_i/u_i$.
The remaining power $\xi^{-r}=(\sum u_i)^{-r}$ is the integral of $s^{r-1}e^{-s\sum u_i}/(r-1)!$ on the positive axis. This separates every coordinate. Tonelli applies first with absolute values. For the signed expression the same single-coordinate integral without absolute values equals $U(s)$ by integrating the elementary Laplace transform of cosine.

To justify convergence and bound the tail, summing the integrals over the periods of $|\sin(u/2)|$ gives
$$
 H(s)\le1/s,\qquad -H'(s)=\frac{\coth(\pi s)}{s^2+1/4}\le\frac4{\pi s}.
$$
The last inequality follows from $\coth x\le 1/x+x/3$ by the power series of $\sinh,\cosh$ and $\pi^2<12$. Thus $H(s)\le1+(4/\pi)\log(1/s)$ below 1. Since $r>4/\pi$, even the exponential majorant for the rank sum is integrable there against $s^{r-1}ds$. At infinity the first retained power $k>r$ suffices. This proves (5) and the required absolute convergence.

## 3. Uniform discrepancy bounds

Put
$$
 A_r=\sum_{j\ge0} I_{r,r+5+2j}(H),\qquad
 b_r=I_{r,r+3}(U),\qquad c_r=I_{r,r+5}(U).
$$
The ordinary signed mass from $r+5$ onward is a number $d_r\in[0,c_r]$, by the alternating series in (5). Indeed $U(s)\le\pi$ gives ratio at most $\pi^2/((k+1)(k+2))$ between successive magnitudes. Its positive and negative masses are at most $(A_r+d_r)/2$ and $(A_r-d_r)/2$ respectively. Rank $r+3$ adds exactly $b_r$ to the negative mass. These are bounds for the whole simplices, hence apply for the corresponding nonnegative parts on every floor.

By (2) and the angular upper constant 4 this proves
$$
   2r-2(A_r+c_r)-o(1)\le g_N+Y_r
               \le 2r+4b_r+2A_r+o(1).
$$
More precisely one can use $d_r$ in place of $c_r$ on the left and subtract $2d_r$ on the right. By (3), $M_r=2r-1+b_r-d_r$. Subtracting this exact reference gives
$$
 1-b_r-2A_r-c_r-o(1)\ \le\ g_N+D_r\
              \le\ 1+3b_r+2A_r+o(1).                                \tag{6}
$$
Neither estimate assumes that the target lacks a prime pair. For example $Y_2$ includes only products of two or three primes, and the same estimates give $g_N+Y_2>3.48954$ and $g_N+D_2>.36314$ for sufficiently large targets.

The [interval certificate](check_power_ranks.py) gives the following strict upper bounds in units of $10^{-9}$. Each column is rounded separately.

| $r$ | $A_r$ | $b_r$ | $c_r$ | $2(A_r+c_r)$ | $b_r+2A_r+c_r$ | $3b_r+2A_r$ |
|---|---|---|---|---|---|---|
| 2 | 238780506 | 142847380 | 16446116 | 510453243 | 636854507 | 906103151 |
| 3 | 14392018 | 39229911 | 2687571 | 34159176 | 70701516 | 146473766 |
| 4 | 1434624 | 9706336 | 428086 | 3725419 | 13003669 | 31988254 |
| 5 | 165075 | 2165534 | 65128 | 460405 | 2560811 | 6826750 |
| 6 | 19766 | 438130 | 9390 | 58311 | 487050 | 1353919 |
| 7 | 2361 | 80918 | 1280 | 7280 | 86918 | 247472 |
| 8 | 276 | 13730 | 165 | 881 | 14446 | 41741 |

For reproducibility the mesh uses $s=e^{j/4096}$ from $e^{-20}$ through $e^5$ and 144-bit Arb enclosures. From the right endpoint, accumulate an upper bound for $H$ by integrating $-H'$ with its left endpoint on each panel. Use $H,U$ at the left endpoint with the exact integral of $s^{r-1}$ there. The parity tail of the exponential series for $H$ is computed by subtracting the lower powers from $\cosh$ or $\sinh$. Above $s_1=e^5$ use $H,U\le 1/s$, with the series starting at $k=r+5$ bounded by its first term times $1/(1-s_1^{-2})$. Below $s_0=e^{-20}$ use $U\le\pi$ and
$$
 \int_0^{s_0} s^{r-1}\sum_{j\ge0}\frac{H(s)^{r+5+2j}}{(r+5+2j)!}\,ds
 \le \frac{s_0^r e^{H(s_0)}}{2(r-4/\pi)} .
$$
Here the series is bounded by $e^{H(s)}/2$, since in the even case at least the constant term has been removed. The logarithmic majorant anchored at $s_0$ gives the integral. This proves (1). $\square$

## 4. The reference really is an average, and the link to the full sum

For the positive weights of [the mean calculation](SignedMeans.md), $\mathbb E_X Y_r\to M_r$. Here is a direct verification. First fix $\sigma$ and restrict to $\min t_i\ge\sigma$. The ordinary integers $n$ in each fixed rank then have weighted prime-product density $d\lambda_k/\log X$ at scale $n\asymp X$. To see the normalization, insert $\sum_{\ell\mid n}\log\ell/\log n=1$. Fix the other $k-1$ prime factors, of product $a$, and sum the distinguished prime with its log weight by the prime number theorem. This gives $dn/(a\log X)$ on the $n$-axis. The other prime reciprocals give the measure $\prod_{i<k}dt_i/t_i$ divided by $(k-1)!$, the same as $kt_k\,d\lambda_k$ on symmetric tests. One may first use fixed exponent boxes and then refine them, because the residual prime scale is $\gg X^{\sigma/2}$ and boundaries have measure zero. Repeated primes among the products are negligible by counting square multiples. For fixed $n$ in the polygon of [Section 1 of that calculation](SignedMeans.md#1-the-two-elementary-main-terms), sum $\log p$ on the permitted interval by the prime number theorem with uniform absolute error $o(X)$. The $n$'s are odd, $L_N/\log X=1+o(1)$ and the nonunit rows have negligible total weight. The polygon has area $X^2/2$, which cancels the denominator of $\mathbb E_X$. Finally send $\sigma$ to zero using Section 1 and (5), or the elementary bound $|J_{r,k}|\ll_{r,k}\min t_i$ for each fixed rank (integrate by splitting according to the least coordinate). Thus $\mathbb E_X D_r\to0$.

In particular the proposed upper bound on $Y_3$ is above its mean. It would amount to controlling an individual upward deviation from that mean. This is different from the impossible uniform upper bound on the uncentered $B^c$ in the earlier test.

More explicitly, if $B_\gamma$ is the **full** signed test in [Proposition 91](FloorWindow.md), its two-sided estimate and (6) give
$$
 \limsup_{2\mid N,\ N\to\infty}|B_\gamma-D_r(N)|
   \le 1.723 V_*+\max(b_r+2A_r+c_r,3b_r+2A_r).
$$
There is also a version with arbitrarily small first term for exponents sufficiently close to $1/2$. In the construction of Proposition 91 replace $\epsilon$ by $\epsilon/\tau$ for any fixed $\tau\ge1$. All geometric support and floor bounds remain valid with the same upper constants. In (8) only the factor $\epsilon^{1/12}$ and the positive error term containing $\epsilon$ change. This gives $\gamma=1/2-j/(20000\tau)$ and replaces $V_*$ by $V_*\tau^{-1/12}$ for test $j$. For example for $j=4$, $\tau=2^{120}$ and $r=8$ the displayed upper limit is less than $.000882$. The order is to fix $\tau,r$ before letting $N$ grow. The direct comparison (1) does not need this change of scale.

## 5. Pairing frequencies at rank seven

The use of the absolute Fourier integrand in (5) loses cancellation, already at the first uncontrolled rank in the quadratic test. Recovering some of it lets us replace the piecewise quadratic weight on three primes by a product of their logarithms while retaining an upper target above its mean.

Take $r=2$, $k=7$. In the Fourier integral replace $F(\xi)=\prod_i2\sin(\xi t_i/2)$ by
$$
                     \tfrac12(F(\xi)+4F(\xi/2)).
$$
The integral with $d\xi/\xi^3$ is unchanged, and likewise with absolute values taken separately on the two summands. When the two summands have opposite signs the triangle bound loses $\min(|F(\xi)|,4|F(\xi/2)|)$. For $u_i=\xi t_i$ we have
$$
 F(\xi)=2^7 F(\xi/2)\prod_i\cos(u_i/4).
$$
Thus the opposite-sign region has an odd number of negative cosines outside the zero sets. There
$$
 \min(|F(\xi)|,4|F(\xi/2)|)\ \ge\ \prod_i h(u_i),\qquad
 h(u)=4|\sin(u/4)|\min(|\cos(u/4)|,3/5).
$$
Indeed $2^7(3/5)^7<4$. Write $H_\pm(s)=\int_{\pm\cos(u/4)>0} h(u)e^{-su}du/u$ on the positive axis. The change of scale of Section 2 now gives
$$
 \int |J_{2,7}|\,d\lambda_7\le I_{2,7}(H)-\mathcal R,\qquad
 \mathcal R=\frac8{\pi\,7!}\int_0^\infty s
            \sum_{i=1,3,5,7}\binom7i H_+(s)^{7-i}H_-(s)^i\,ds.
$$
The [lower integral certificate](check_rank_cancellation.py) gives $\mathcal R>.006511$. Here is how its lower sums work. On a quarter of the period $8\pi$ split $[0,2\pi]$ into 96 equal parts. For $0\le u\le 2\pi$ the integral of $h$ on each part is the drop of
$$
        16\int_0^{\cos(u/4)}\min(t,3/5)dt.
$$
For $-H_\pm'(s)$ insert the exponential at the **right** endpoint of each part. Write $f$ for the resulting sum on this first quarter and $h_1$ for the sum using the masses in reverse order. With $y=e^{-2\pi s}$ the two lower bounds on the negative derivatives are
$$
           (f+y^3 h_1)/(1-y^4),\qquad (yh_1+y^2 f)/(1-y^4)
$$
by periodicity. Accumulate from $s=e$ down to $e^{-9}$ at log step $1/512$, omitting the outer tails. On $[b,t]$ use the lower derivative estimates at $t$ times $t-b$ for the increments, and the previous lower bounds at $t$ times the exact weight integral $(t^2-b^2)/2$ for $\mathcal R$.

We may therefore use $A_2-.006511$ in all the upper estimates for the absolute tail. The signed integrals have not changed. With constant 4 this gives
$$
 \liminf(g_N+Y_2)\ \ge\ 4-2(.238780506-.006511+.016446116)
           =3.502568756 .                                         \tag{7}
$$
With the additional distribution inputs for [the angular constant 3.446](../angular_prime_first_composite/Proof.md), replace the 2 by $1.723$, giving a lower bound $>3.57146$.

## 6. A criterion using only products of logarithms

Define two nonnegative sums with no rank-one input
$$
 T_j=\frac{L}{W_N}\sum_{\substack{p\ \mathrm{as\ above}\\ k=j}}
                 (\log p)\, j!\prod_{i=1}^j t_i
        \qquad(j=2,3).
$$
The factorial is for ordered factors. These are the two and three fold Dirichlet convolutions of the prime-only log weight on squarefree inputs, divided by $(\log n)^j$ inside the bracket. In particular their weighted means tend to 1 and $1/2$ by Section 4.

For rank two $J_{2,2}=4t_1t_2$. At rank three, write $x\le y\le z$ for the coordinates, $s_2=x^2+y^2+z^2$. We have
$$
         0\le J_{2,3}\le (22-12s_2)xyz\le18xyz.                     \tag{8}
$$
For $z\ge1/2$, the exact value is $8xy$. Then $s_2\le z^2+(1-z)^2$ and $10z+24z^2(1-z)\ge8$ by concavity on $[1/2,1]$. For $z\le1/2$, the exact value is $2-4s_2$. On this region $1/3\le s_2\le1/2$. At fixed $s_2$ the minimum product occurs for the two largest coordinates equal. Indeed writing the deviations from $1/3$ as $v_i$ the only variable term of the product is $v_1v_2v_3$. On the circle with zero sum and fixed squared norm, a minimum has two entries equal by Lagrange multipliers, and the choice with two positive equal deviations gives the smaller product. It stays feasible up to $s_2=1/2$. Substituting $y=z=(1-x)/2$, the difference between the middle upper bound and $2-4s_2$ becomes $x^2(2-x)(3x-1)^2/2\ge0$. This proves (8).

Consequently, for every sufficiently large even target,
$$
               g_N+2T_2+3T_3 >3.50256.                             \tag{9}
$$
A uniform $\limsup(2T_2+3T_3)\le 3.5025$ would suffice. The corresponding mean is $3.5$. One can instead use the sharper triple coefficient $22-12s_2$ from (8) inside the sum in place of 18. This changes the mean of the whole test to $2+(22-12/2)/12=10/3$, since the mean of $s_2$ on the uniform three-coordinate simplex is $1/2$. Neither uniform upper bound is proved. This is a reduction to actual central representations $N=p+qr$ and $N=p+qrs$, with $q,r,s$ distinct when present. It does not require a conjectural estimate for the number of representations with unrestricted coefficients.

## 7. A homogeneous second moment for the same tail

A stronger way of retaining cancellation leads to the particularly simple test $T_2+T_3$ below. Keep $k=r+1+2j\ge r+5$ and suppose $k>2r$, as holds for the ranks used here with $2\le r\le4$. Put
$$
 a=2r/k,\quad C_a=\frac{\pi}{a\sin(\pi a/2)},\qquad
 P=\Pr\{\max_i t_i\le1/2\}\quad
       \text{for }(t_i)\sim\operatorname{Dirichlet}(a,\ldots,a).
$$
We claim
$$
 \int |J_{r,k}|\,d\lambda_k \le
 \frac{2^{r+1}r!}{\pi k!}\left(
   \frac{P\, C_a^k}{\Gamma(2r)}
   \int_0^1\frac{(1-u^a)^k}{(1-u^2)^{r+1}}du\right)^{1/2}.           \tag{10}
$$

If a coordinate exceeds $1/2$, no subset containing it contributes. On all other subsets the polynomial part applies without a cutoff, and its difference of order $k-1>r$ is zero. Thus in Cauchy's inequality with weights $\prod t_i^{\pm a}$ the first squared factor is
$$
          \int_{\max t_i\le1/2}\prod t_i^a\,d\lambda_k
              =\frac{P\,\Gamma(a)^k}{k!\,\Gamma(2r)} .
$$
The other squared factor is $\int J_{r,k}^2\prod t_i^{-a}d\lambda_k$. Square the Fourier formula before taking absolute values. For the two frequencies $\xi,\eta$ put $v=\eta/\xi$ and $x_i=\xi t_i$. Now the remaining power of the common scale $\xi$ is exactly $\xi^{ak-2r}=1$. Consequently the second squared factor is
$$
 \frac1{k!}\left(\frac{2^r r!}{\pi}\right)^2
     \int_0^\infty K_a(v)^k\,\frac{dv}{v^{r+1}},\qquad
 K_a(v)=\int_0^\infty
       4\sin(x/2)\sin(vx/2)\,\frac{dx}{x^{1+a}}.
$$
This calculation is absolutely convergent. For $0<v\le1$ the integral of the absolute integrand of $K_a$ is $O_a(v^a)$ by bounding one sine by 1 and the other by $\min(1,vx)$. For $v\ge1$ interchange the two frequencies. Hence one may factor the signed integral. Cosine subtraction gives
$$
 K_a(v)=\frac{C_a}{2^a\Gamma(a)}
               \left((1+v)^a-|1-v|^a\right).
$$
Indeed insert $x^{-1-a}=\int_0^\infty t^a e^{-tx}dt/\Gamma(1+a)$ in each $1-\cos(bx)$ integral and use the beta integral. By $K_a(1/v)=v^{-a}K_a(v)$ the two sides of $v=1$ contribute equally. Substituting $v=(1-u)/(1+u)$ on the lower side proves (10).

Here are the details of the [homogeneous second-moment certificate](check_homogeneous_ranks.py). Since two coordinates cannot exceed $1/2$,
$$
 P=1-\frac{k\,\Gamma(2r)}{\Gamma(a)\Gamma(b)}
       \int_0^{1/2} x^{b-1}(1-x)^{a-1}dx,\qquad b=2r-a.
$$
Use the first 35 nonnegative terms of the series of $(1-x)^{a-1}$ for a lower bound on the integral. The integral in (10) is the positive series
$$
 \sum_{l\ge0}\binom{r+l}r\frac1{2l+1}
                    \prod_{i=1}^k\frac{ia}{2l+1+ia}.
$$
This follows by expanding the denominator and then integrating using $u^a$ as variable. For $l\ge J=300$ sum the upper bounds $(2l)^r k!a^k/(r!(2l)^{k+1})$ by integral comparison starting at $J-1$. For the first unused rank $K\ge36$ and beyond, (5) and the majorants of Section 2 give the upper tail
$$
 \frac{r\,2^r}{\pi}
 \left(\frac{2}{K!(K-r)}+
       e^{\pi r/4}\frac{(4/(\pi r))^K}{r-4/\pi}\right).
$$
For $s\ge1$ sum $s^{-k}/k!$. Below 1 put $s=e^{-t}$, use $H(s)\le(4/\pi)(t+\pi/4)$ and extend the resulting gamma integral down to $t=-\pi/4$. This bound includes both parities. Summing (10) up to $k<36$ and adding that tail allows the following replacements for the **absolute-mass upper bound** $A_r$ in Section 3. These bounds apply to $\sum_{k\ge r+5}\int |J_{r,k}|d\lambda_k$, not to the larger integrals with absolute values already inside the Fourier transform.

| $r$ | replacement for $A_r$ | resulting lower bound for $g_N+Y_r$ for sufficiently large $N$ |
|---|---|---|
| 2 | .113796 | 3.73951 |
| 3 | .008709 | 5.97720 |
| 4 | .000949 | 7.99724 |

The signed bounds $b_r,c_r$ are unchanged. In particular (6) now gives $g_N+D_3>.94066$ for all sufficiently large even $N$.

## 8. Equal coefficients for the two convolutions

With the same $T_2,T_3$ as above, we obtain
$$
               g_N+2(T_2+T_3)>3.04967                               \tag{11}
$$
for all sufficiently large even $N$. Thus $\limsup(T_2+T_3)\le1.5248$ suffices, while the mean is $1.5$. Another choice is $\limsup(2T_2+\tfrac83 T_3)\le3.6525$ with mean $10/3$. Both upper bounds are open.

To prove this, write $m=\int J_{2,3}\,d\lambda_3=4\log2-\pi^2/6$. For completeness (5) and integration by parts with $u=2\arctan(1/(2s))$ give
$$
  m=\frac1{2\pi}\int_0^\pi u^2\cot^2(u/2)\,du.
$$
Use $\cot^2=\csc^2-1$, integrate twice more, and use $\int_0^{\pi/2}\log\sin v\,dv=-(\pi/2)\log2$ by reflection and the double-angle formula.

For $\tfrac43\le l\le\tfrac83$, the excess of the triple weight $J_{2,3}$ above $6lxyz$ has positive part of integral
$$
 E_l=m-l/2+\frac{3l}{2}(1-z_0)^2+4(1-z_0)+4\log z_0,\qquad z_0=4/(3l).
$$
Indeed when $z\le1/2$,
$$
 J_{2,3}-16xyz=2(1-2z)(1-2x)(1-2y)\ge0 .
$$
For $z>1/2$, $J_{2,3}=8xy$. Hence the negative part is confined to $z>z_0$ and integrates to $\int_{z_0}^1(6l-8/z)(1-z)dz/2$ by distinguishing the largest coordinate. Add this to the signed integral. For $l=3$ use $E_l=0$ directly from (8).

The sieve upper constant 4 times $E_l$ bounds the cost of the weight change in the lower bound. By Section 7 we obtain
$$
 \liminf(g_N+2T_2+l T_3)\ \ge\
             4-4\left(E_l+\frac{.113796+.016446116}{2}\right).
$$
The right side exceeds $3.04967$, $3.55330$, $3.65258$ and $3.73951$ respectively for $l=2,5/2,8/3,3$. With the extra inputs for the angular constant $3.446$ the multiplier 4 outside the parentheses can be replaced by $3.446$, giving $>3.18129$ for $l=2$ and $>3.70070$ for $l=8/3$. Neither calculation bounds the actual $T_2+T_3$ from above at the required precision.

## 9. What the pointwise estimate gives in the other direction

There is a two-sided version of (11) with the same error in both directions. For all sufficiently large even $N$ one has
$$
         1.52608 < g_N/2+T_2+T_3 < 2.47392 .                       \tag{12}
$$
With the additional inputs for the angular constant $3.446$, the open interval in (12) shrinks to $(1.59172,2.40828)$.

In fact take $r=2$. On the union of all composite ranks define
$$
        R_k=J_{2,k}-1_{k=2}4t_1t_2-1_{k=3}12t_1t_2t_3 ,
$$
where only the indicated monomials are evaluated. It vanishes on **every even rank**, and its ordinary integral is zero by (3), since the three subtracted masses including the prime rank are $1,2,1$. We have
$$
        g_N+2T_2+2T_3=4-\langle R\rangle+o(1).
$$
It suffices to estimate the ordinary negative mass of $R$. On triples this is $B=5/3+4\log(2/3)$ by Section 8. On the remaining ranks the negative mass is bounded by $b_2+(.113796-d_2)/2$. Use the exact relation $d_2=b_2+1-m$ from (3). Consequently **both** signs have mass at most
$$
     H=B+\frac{.113796+.142847380+m-1}{2}<.23695526 .
$$
For angular upper constant $C$ this proves
$$
          \limsup |g_N/2+T_2+T_3-2|\le CH/2.
$$
All terms have negligible small-factor contributions by Sections 1 and 4. In particular the estimates apply to the full arithmetic sum. This also improves the sufficient upper bound on $\limsup (T_2+T_3)$ from $1.5248$ to $1.52608$ with the elementary sieve.

There is a precise obstruction to bringing the right endpoint below 2 using the above first moments and angular caps alone. In [the simultaneous comparison model](ProfileModels.md) take $h=0$ and fix the rank-one input in the first coordinate. The resulting measures for the complement are
$$
        d\nu_k=(1+(-1)^k)d\lambda_k .
$$
They satisfy the angular cap even at $C=2$. For every $r\ge2$ their integral of $J_r$ is exactly $2r$, because the signed-rank integral is $P_r'(1)=0$ by reflection and (3) in its test-function form. One can see the reflection directly by replacing a subset with its complement, which replaces $P_r(u)$ by $P_r(1-u)$ in the ordinary identity. Nevertheless the ranks give $g=0,T_2=2,T_3=0$. In particular closing the difference from $2.47392$ down to $2$ by sharper majorization would still leave the principal difficulty. This measure is an obstruction for the specified comparisons, with no assertion that it arises from any integer target.
