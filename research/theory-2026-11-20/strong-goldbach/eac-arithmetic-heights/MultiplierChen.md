# A selective Chen lower bound for prime multipliers with coefficient up to the power 0.22

Let $N$ be an even integer, $L=\log N$, $I=[N/3,2N/3]$, $S=\mathfrak S(N)$ the ordinary binary singular series and $M=S|I|/L^2$, where $|I|=N/3$. For **every integer** $1\le a\le N^{.22}$ coprime to $N$ put
$$
      s_a=\log a/L,\qquad V(a)=\prod_{\ell\mid a}\frac{\ell-1}{\ell-2},
                 \qquad B_a=\frac{M V(a)}{a(1-s_a)}.
$$
The product is over prime divisors. All such $a$ are odd; they need not be squarefree or rough. Count by $R(a)$ the actual solutions
$$
       aq+r=N,\quad aq\in I,\quad (aq,N)=1,\quad q\ \text{prime},
$$
where $r$ is either prime or the product of **two distinct primes both at least $N^{.094}$**. Each $q$ counts once.

**Theorem 44 (unconditional).** For every fixed $A>0$ and all sufficiently large even $N$,
$$
    \sum_{\substack{a\le N^{.22}\\ (a,N)=1}}
          \left(\frac{B_a}{2000}-R(a)\right)_+\ll_A NL^{-A},
    \qquad
    \sum_{\substack{a\le N^{.20}\\ (a,N)=1}}
          \left(.045 B_a-R(a)\right)_+\ll_A NL^{-A}.                 \tag{1}
$$
In particular the multipliers for which $R(a)<B_a/4000$ have $\sum 1/a\ll_D L^{-D}$ for every fixed $D>0$. In every dyad $[Y,2Y]\subset[1,N^{.22}]$ there are $O_D(YL^{-D})$ exceptional multipliers. For any fixed $D$ there are no exceptions up to $L^D$ once $N$ is sufficiently large in terms of $D$. Also $R(1)\ge .29 M$ for all sufficiently large targets from the same calculation.

Unlike the predictions in [Theorems 41–43](AllPrimeMultipliers.md), (1) assumes nothing about parity saturation. It gives a **disjunction** for the true partner. At $a=1$ this is still a Chen-type result. Neither term of (1) separates the primes from the two-factor outputs. The threshold in $N$ is not effective here.

The ingredients include the classical Chen switch, dimension-one linear sieve, ordinary prime distribution and the multiplicative large sieve. Related calculations in this repository are [the broad semiprime source](../broad_semiprime_chen/Proof.md) and [the two-axis comparison](../two_axis_chen/Proof.md). Here the prime is multiplied by $a$ in the direct sieve, the coefficient is retained through the switch, and the actual switched progression has modulus $ad$. The available level for that second sieve decreases with $a$. We make no priority claim.

## 1. Weights and progression estimates

We prove the lower bound after summing with **arbitrary** $0\le b_a\le1$ on the specified coefficients. It is essential to retain these weights throughout the estimate. Use
$$
        \theta=.49999,\quad z=.094,\quad y=.353,\qquad
               D=N^\theta,\quad Z=N^z,\quad Y=N^y.
$$
Letters $p,\ell,u,v,w$ denoting factors in this proof stand for primes.

For $m\le D$, $(m,N)=1$, the count of $aq\in I$ with $aq\equiv N\bmod m$, $(aq,N)=1$, weighted by $b_a$ and summed over $a,q$, has main term
$$
             \frac1{\phi(m)}\sum_{(a,m)=1} b_a X_a,\qquad
                 X_a=\int_{I/a}\frac{dt}{\log t}
                     =(1+O(1/L))\frac{|I|}{a(1-s_a)L}.                \tag{2}
$$
The sum of absolute errors over $m$ is $O_A(NL^{-A})$, including after multiplication by any fixed divisor power.

Here are details for the full coefficient range and sharp interval. For $a\le N^{.00001}$ use the ordinary maximal prime Bombieri–Vinogradov theorem at length $\asymp N/a$ with class $N\bar a\bmod m$ if $(a,m)=1$. The strict margin is $\theta<.5(1-.00001)$. Divide by the prime logarithm by partial summation and sum with harmonic loss. For larger $a$, use the large sieve proof of [Theorem 41, section 1](AllPrimeMultipliers.md#1-convolution-in-full-scale-progressions) on dyads of both factors with $aq\asymp N$. The first length is at least a fixed positive power, and $q\gg N^{.78}$. The coefficient on $a$ need only be bounded, and the prime coefficient here is 1. To separate $aq\in I$, use the truncated Perron formula at the half-integer endpoints with real part $1/L$ and height $N^5$. The pointwise error is $O(N^{-4})$ and the integral weight costs $O(L)$. At the small conductors one must avoid the large Perron height in Siegel–Walfisz. Before applying Perron, separate the terms in (4) there by conductor. For $f\le L^H$ keep $a$ fixed and sum the actual prime variable on its sharp interval with the primitive character, removing primes dividing $Nr$ as there. The large conductors use Perron and the large sieve, which is uniform in the twist. The reduced-class principal gives (2) by the ordinary prime number theorem since $q>D$. Deleting $q\mid N$ costs $O(N^{.22}L)$ rows before divisor multiplicities. The individual discrepancy is $O(NL/m)$ since $q>\sqrt N$ gives at most one representation of each source integer, so Cauchy absorbs the stated divisor powers.

We also use progression distribution for the sequence $\mathcal T$ of actual triples
$$
      r=uvw\in N-I,\quad Z\le u<Y\le v<w,\qquad (r,N)=1 .
$$
Let $T$ be its size. Then
$$
   \sum_{\substack{m\le D\\(m,N)=1}}\tau(m)^j
     \left|\#\{r\in\mathcal T:r\equiv N\bmod m\}
                         -T/\phi(m)\right|\ll_{A,j} NL^{-A}            \tag{3}
$$
for fixed $j$. For completeness, split the three prime variables into boxes of relative width $L^{-C}$ aligned at the fixed cuts. In full boxes group the first two as a divisor-bounded sequence and leave the last prime as the Siegel–Walfisz factor. Both lengths are polynomial, so use the argument for (2) with no Perron integral. The ungrouped coprimality masks split between the three factors. Boundaries in the product give $O(NL^{-C}+1)$ integers with bounded multiplicities, and the seam $v=w(1+O(L^{-C}))$ has $O(N L^{1-C}+N^{.7})$ triples even by integer counting. Indeed at each $u\ll N^{1-2y}$ there are $O((N/u)L^{-C}+\sqrt{N/u})$ possibilities. Summing their physical errors costs at most a fixed divisor power of $N-r$ per row, and Cauchy with the fixed divisor moments suffices. The number of full boxes is a fixed log power, so use stronger precision for those. Finally one may replace the reduced principal by $T/\phi(m)$: at each $r$ the discarded moduli are multiples of one of three primes $\ge Z$. Their weighted harmonic cost is $O_j(L^{O_j(1)}/Z)$ by the divisor moments. This proves (3).

The ordinary volume upper bound is
$$
      T\le (I_*+o(1)) |I|/L,\qquad
          I_*=\int_z^{1-2y}\frac{\log((1-y-t)/y)}{t(1-t)}\,dt.         \tag{4}
$$
Indeed when $t=\log u/L$ and $v$ has exponent $b$, ordering gives $y\le b\le(1-t)/2$, whence $t\le1-2y<y$. Count the last prime by the ordinary prime number theorem on the whole interval $(N-I)/(uv)$, dropping the final ordering constraint. Prime Mertens on the remaining compact domain gives inner integral $\int_y^{(1-t)/2} db/[b(1-t-b)]$, yielding (4).

## 2. Retaining all coefficient weights in the switch

Within the $b_a$-weighted source of (2) let $T_0$ count $r=N-aq$ with $P^-(r)\ge Z$, let $T_1$ count the same rows once for each distinct prime divisor in $[Z,Y)$, and $T_2$ count the rows with $r\in\mathcal T$. Then
$$
           \sum_a b_a R(a)\ge T_0-\tfrac12 T_1-\tfrac12 T_2
                                      -O(N^{1-z+o(1)}).              \tag{5}
$$
A rough squareful $r$ has a square divisor $\ell^2$ with $\ell\ge Z$, so the number of such integers is $O(N/Z+\sqrt N)$. There is at most one choice of $q>\sqrt N$ dividing $N-r$. For squarefree $r$ with at least three factors, $Y^3>N$ forces at least one small mark. Two marks suffice for removal. If there is just one then the two other factors are $\ge Y$ and a fourth is impossible. This is exactly a switched triple. On ranks one and two the right side weights do not exceed one.

Use the dimension-one [linear sieve](https://doi.org/10.1090/coll/057) in its Rosser weight form, with a signed remainder as in [Theorem 14.8 of these notes](https://www.suzuyu1729.com/notes/NagoyaSeminar2022/RosserIwaniec.pdf#page=98). The upper and lower weights for the direct sums are common weights at fixed level and sifting limit, supported on squarefree divisors, of modulus at most 1. In particular they can be applied before taking the $a$-sum in (2), with their principal inequalities evaluated separately for each density. The relevant densities at odd primes are bounded by $1/(\ell-1)$, the density at 2 is zero, and the dimension-one upper product hypothesis is uniform by Mertens. All level ratios below range over fixed compact subsets of $[1,\infty)$.

For $T_0$ apply the lower weights at $D$ with sifting limit $Z$. For $T_1$ fix a mark $u\in[Z,Y)$ and take the upper weights at $D/u$ with the same limit. The physical modulus $ud$ has at most $\tau(ud)$ such choices. By (2) the direct density at fixed $a$ is $1/(\ell-1)$ off $aN$, zero on $aN$. Thus
$$
      \prod_{\ell<Z,\ \ell\nmid aN}(1-1/(\ell-1))
             =(1+o(1))\frac{e^{-\gamma_E}}{zL}S V(a).
$$
Here $\gamma_E$ is Euler's constant and the tails from primes of $aN$ beyond $Z$ are uniformly negligible. In the marked upper sum one can include all marking primes in the positive upper main term. Hence, for the usual lower and upper functions $f,F$,
$$
 T_0-T_1/2\ \ge\ (c_{\rm dir}-o(1))\sum_a b_a B_a-O_A(NL^{-A}),
 \quad
 c_{\rm dir}=\frac{e^{-\gamma_E}}z
       \left[f(\theta/z)-\frac12\int_z^y
                            F((\theta-t)/z)\frac{dt}t\right].          \tag{6}
$$
The uniform relative error is on the selected mass itself.

For $T_2$ retain $b_a$ and require the triple to satisfy $r\equiv N\bmod a$. A prime $q=(N-r)/a$ is automatically free of prime divisors below $N^{1/5}$. Upper sieve that condition at level $D/a$. For $d$ squarefree with $(d,N)=1$ the modulus on $r$ is the **product** $ad$, including prime powers when $d$ meets $a$. Since $(r,N)=1$, no prime of $N$ can divide $q$. Formula (3) applies with multiplicity at most $\tau(ad)$ and gives principal $T/\phi(a)$ with local density
$$
       g_a(\ell)=
       \begin{cases}
          0 &\ell\mid N,\\
          1/\ell&\ell\mid a,\\
          1/(\ell-1)&\ell\nmid aN .
       \end{cases}
$$
The correction at $\ell\mid a$, including the initial $1/\phi(a)$, relative to $1/a$ times the usual survival product, is
$$
             \frac{\ell}{\ell-1}\frac{1-1/\ell}{1-1/(\ell-1)}
                           =\frac{\ell-1}{\ell-2}.
$$
Primes dividing $a$ beyond the sifting limit change the product by $1+o(1)$ uniformly. This gives exactly $V(a)$ even for a prime power in $a$. Since $1<5(\theta-s_a)<3$, use $F(v)=2e^{\gamma_E}/v$ on this range. By (4),
$$
       T_2/2\le \sum_a b_a B_a
                          \left(I_*\frac{1-s_a}{\theta-s_a}+o(1)\right)
                               +O_A(NL^{-A}).                         \tag{7}
$$
The factor $(1-s_a)/(\theta-s_a)$ increases with $s_a$. It accounts both for the decreasing size of $q$ and for the loss of level in the switched sum.

## 3. A directed evaluation

Put $s=\theta/z$. The delay equations $(v f(v))'=F(v-1)$ above 2, $(vF(v))'=f(v-1)$ above 3, with $f=0$ up to 2 and $vF(v)=2e^{\gamma_E}$ for $1\le v\le3$, give
$$
 \begin{split}
  e^{-\gamma_E}F(v)
    &=\frac2v\left(1+{\bf1}_{v>3}\int_2^{v-1}
                               \frac{\log(t-1)}t\,dt\right)
                                                &&(1\le v\le5),\\
  e^{-\gamma_E} f(s)
    &=\frac2s\left(\log(s-1)+\int_2^{s-2}\frac{\log(v-1)}v
                               \log\frac{s-1}{v+1}\,dv\right)
                                                &&(4<s\le6).
 \end{split}
$$
Here $5<s<6$ and $1<(\theta-y)/z<3$. In the additional integral in the marked term the outer exponent runs from $z$ to $\theta-z(v+1)\le y$ for $2\le v\le s-2$. Exchange the integrals in (6) to obtain
$$
 c_{\rm dir}=\frac1\theta\left(
       \log((s-1)(\theta/y-1))-
         \int_2^{s-2}\frac{\log(v-1)}v
               \log\frac{(v+1)(s-v-1)}{s-1}\,dv\right).
$$
[The rational certificate](check_multiplier_chen.py) uses 512 equal panels in each integral. For midpoint quadrature on $[a,b]$ with panel width $h$ the absolute remainder is at most $(b-a)h^2\|f''\|_\infty/24$, by integrating Taylor's formula with remainder. The second derivative bound 100 suffices in the direct integral: on $2\le v\le s-2<4$ the factors $\log(v-1)$, $1/v$, and $\log((v+1)(s-v-1)/(s-1))$ and their first two derivatives are bounded by 2 in modulus. For the last factor use $s-v-1\ge1$ and $(v+1)(s-v-1)\le s^2/4$. In (4) write $1/[t(1-t)]=1/t+1/(1-t)$; its first three bounds are $13,130,2800$ on $[.094,.294]$. For $\log((1-y-t)/y)$ use $1,3,9$. The product rule gives a second derivative bound below 10000.

All logarithms in the certificate have arguments $1\le x\le3$. For $u=(x-1)/(x+1)$, retaining powers up through $u^{27}$ in $2\operatorname{arctanh}u$ leaves a nonnegative remainder at most $2u^{29}/(29(1-u^2))$. Rounding is outward in rational arithmetic. Running `python3 -B -O check_multiplier_chen.py` gives
$$
 \begin{array}{c|c}
 c_{\rm dir} \text{ lower bound}& 1.057498465397449\\
 I_* \text{ upper bound}& .379397314028057\\ \hline
 s_a & \text{lower bound for } c_{\rm dir}-I_*(1-s_a)/(\theta-s_a)\\
 .22 & .000568200238391\\
 .20 & .045738569326094\\
 0 & .298688661145249
 \end{array}
$$
The fixed positive margins absorb the uniform $o(1)$ terms of (6) and (7). Apply (5) with $b_a$ the indicator of the positive deficits in each assertion of (1), and separately with only $a=1$. The exceptional-mass consequence follows by $V(a)\ge1$ and the absolute positive lower bound for $S$. This completes the proof.
