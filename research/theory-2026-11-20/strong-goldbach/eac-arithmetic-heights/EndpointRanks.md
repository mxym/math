# All orders at the reflected endpoint and a forced pair of ranks two and three

Use the subsequence, $F$, $g$, $\rho$, $G$ and $C_N\to C$ of [Theorem 53](CubicEndpoint.md). Write $M=\mathfrak S(N)N\int W/L^2$, $L=\log N$, $t_p=\log p/L$. On the central unit pairs define
$$
  B_{i,j}(N)=\frac{1}{M}
   \sum_{\substack{n+r=N,\ (n,N)=1,\ \mu^2(nr)=1\\
                  (\omega(n),\omega(r))=(i,j)\ {\rm or}\ (j,i)}}
                  W(n/N)\prod_{p\mid nr}t_p .
$$
We count each ordered pair once. In particular $B_{1,2}=C_N$. The five-factor count $B_{2,3}$ contains only actual factorizations into two and three distinct primes, with no prime summand.

**Theorem 61.** Suppose $g=0$ and $\rho\le e^{-2+h}$ with $0<h\le.06$. Then
$$
          2-4.99h\le C\le 2+\frac{6.11h^2}{2(1-h)}.                   \tag{1}
$$
For $j\ge3$ put $m_j=(j-2)![z^j]e^z F(z)$. All $m_j$ are nonnegative. For $j\ge4$ set
$$
   U_j=6.11(1-(1-h)^{j-2})-1.12(j-2)h(1-h)^{j-3}.
$$
At every even $j\ge4$, $m_j\le U_j$, and at every odd $j\ge5$, $m_j\ge 2-U_j$. Also for every $x>0$ the limiting contribution $Q(x)$ of same-parity pairs to $F(x)$ satisfies
$$
       0\le Q(x)\le \frac{6.11}{2}x^2(1-e^{-hx})(1-e^{-(2-h)x}).       \tag{2}
$$
In particular at the largest permitted width we have simultaneously
$$
   1.7006\le C<2.01171,\qquad
                \liminf_N B_{2,3}(N)>.0061 .                         \tag{3}
$$
This separates the two possible rank patterns of total rank five. The argument bounding $B_{1,4}$ uses an unconditional upper sieve on actual prime sources. The theorem is conditional on the shift rate on the given sequence. The rate bound of Theorem 39 does not imply its hypothesis.

## 1. A continuous function with an affine continuation

For the reflected distribution $G$, define its fourth primitive $B$ supported on the nonnegative half-line by convolution with $t_+^3/6$. This is a distributional definition. For any smooth nonnegative probability density of $A$ in $(0,H)$, $H\le.06001$, equation (9) of [Theorem 54](DampedEndpoint.md) gives
$$
                        |\mathbb E B(A)|\le5.11H .
$$
The proof there bounded the integral for the truncated power before replacing it by a polynomial. Consequently $B$ on this interval has a locally bounded representative with $|B(t)|\le5.11t$ almost everywhere. One can also obtain continuity directly: on any compact subinterval below $.06001$ choose a fixed larger $H$ in that range and use the inverse integral in the same proof. The integrand after taking the limit is bounded by the integrable majorant in (9). More explicitly one may smooth in $A$, use the upper limit for the modulus of the finite arithmetic multiplier at each frequency, and then apply the resulting bound to differences of two translated smooth densities. The bound has the extra factor $|e^{(1+iv)\Delta/H}-1|$ for a translation by $\Delta$. Dominated convergence gives a modulus of continuity uniform in the smoothing radius on compact intervals. This argument works also with densities crossing 0, since the truncated power vanishes for $A<0$. In particular there is no distribution at 0 left out of the primitive.

By the support result in [Theorem 30](ShiftRigidity.md), $\operatorname{supp}G\subseteq[0,h]$. Its moments through degree three therefore give
$$
     B(t)=-t+c\quad(t>h),\qquad c=2-C .
$$
Define $P(t)=B(t)+t$ for $t\ge0$, so $P(t)=c$ for $t>h$. We will prove the improved upper bound
$$
                          c\le4.99h .                                \tag{4}
$$
In particular $P(t)\le6.11\min(t,h)$. This last inequality also follows using just Theorem 54.

## 2. Averaging the cubic above the support

Take $H=8h/7\le .0686$. By averaging $A$ uniformly over $[7H/8,H]$, the affine formula gives $\mathbb E B(A)=c-15H/16$. We give details of the adjustment of the sieve and the integral bound in Theorem 54. Smooth probability densities supported inside the interval and tending to the uniform density may be used first.

### 2.1. The short product with the larger cutoff

Use the notation of sections 1–2 of Theorem 54. At $H\le .0686$ replace the first cutoff on the positive divisor by $N^{.35}$ and the first Selberg exponent by $.32$. Keep the second cutoff $N^{.65}$ and second exponent $.14$. The two inverse survival factors in (5) there are respectively $<1.049$ and $<2.81$, by the same tilt $\exp(-\theta/H+1.60+o(1))$. The intermediate positive product ratio is at most $\exp(-.70/H+4.3+o(1))$.

The stopped last prime lies in $(N^{1/(k+1)},N^{1/k}]$ with $k\ge14$. For $14\le k\le20$, $1/(Hk)>.7$ and $1/(H(k+1))>.69$. Thus at $t=k\log\ell/L$ the positive coefficient is at most $e^{-.7t}$. The increase in log mass from $d_0^{3k/L}$ is at most
$$
           2\int_0^1(e^{2.3t}-e^{-.7t})\,dt/t+o(1)<10.7.
$$
The continuation factor has log at most $.56(k+1)$ by $1.35\log(1+e^{-.69})<.56$. For $21\le k\le28$ the bounds $12.1$ and $.65(k+1)$ of Theorem 54 still apply. For $k\ge29$ use $17$ and $.95(k+1)$ as there. The sum of the intermediate and stopped ratios, before the second sieve factor, is bounded by
$$
 e^{-.70/.0686+4.3}
 +2e^{-1.39\cdot14+10.7+.56}
 +2e^{-1.30\cdot21+12.1+.65}
 +2e^{-29+18}<.0034.
$$
The factors 2 bound the respective geometric sums. The floor exponents are at most $.35+.64=.99$ and $.65+.0686+.28=.9986$. Thus (3) of Theorem 54 holds with $1.06$ in place of $1.04$ since $1.049+2.81(.0034)<1.06$.

### 2.2. The averaged integral

Put $w=1+iv$. The bound on the multiplier from averaging, divided by $e$, becomes
$$
              D(v)=\left|\frac{8(1-e^{-w/8})}{w}\right|
                   \le\min(1,16/|w|).
$$
This follows on taking the limit of smooth densities by dominated convergence, with the unaveraged integral as majorant. The bound for $|\mathbb E B(A)|/H$ is now
$$
         \frac{1.06}{\pi}\int_0^\infty
            \frac{e^{1-2\gamma_E+2J(v)}D(v)}{(1+v^2)^2}\,dv
                         \ \le\ 3.427965.                            \tag{5}
$$
Here $J$ is exactly the integral of Theorem 54. The [directed calculation](check_averaged_cubic.py) gives upper bounds $3.089675$ and $.144254$ for the two parts before multiplication by $1.06$, retaining the rational values before rounding. The tail starts at $14\pi$ with $D(v)\le16/v$, so the tail bound in that theorem gains the factor $16(3-8/\pi)/((14\pi)(4-8/\pi))$. The finite part extends up to 44 on bins of width $1/64$. The function $D$ is $1/16$-Lipschitz by its integral formula, and $\cos(v/8)$ in the squared numerator is bounded below by its Taylor polynomial through degree 26 on that interval, since the omitted terms alternate with decreasing moduli.

For clarity the rational estimate of $J(v)$ uses the same step and roundoff budget as [the earlier calculation](check_damped_endpoint.py), now with the trapezoidal error bound. For $f(t)=(1-e^{-wt})/t$, $|f|\ge 1-e^{-1}$ on $[0,1]$, $|f'|\le|w|^2/2$ and $|f''|\le|w|^3/3$. Thus the second derivative of $|f|$ has modulus at most $|w|^4$, by $|f''|+|f'|^2/|f|$. On $m$ equal subintervals the right sum plus $|w|/(2m)$ dominates the trapezoidal sum, whose error is at most $|w|^4/(12m^2)$. All exponential, square root and step roundings in the script are outward. Equation (5) gives $c/h\le(15/16+3.427965)8/7<4.99$, proving (4).

## 3. Recovering every Taylor coefficient

On the positive half-line subtract the affine continuation in $B$. Four distributional derivatives, or the Laplace transform followed by analytic continuation, give
$$
       G(e^{zs})=-z^2-cz^3+z^4\int_0^h(P(t)-c)e^{zt}\,dt .
$$
Indeed the transform at $-z$ of $-t_++c\,{\bf1}_{t>0}$, multiplied by $z^4$, gives the indicated polynomial for $\Re z<0$. Since $G(e^{zs})=e^{2z}(F(z)-z^2)$,
$$
 e^z F(z)=z^2(e^z-e^{-z})-cz^3e^{-z}
                 +z^4\int_0^h(P(t)-c)e^{-(1-t)z}\,dt .               \tag{6}
$$
On the physical side for squarefree $nr$ the corresponding factors in $e^zF_N(z)$ are
$$
      e^{(1-(T_n+T_r)/2)z}\prod_{p\mid nr} 2\sinh(t_p z/2).
$$
All Taylor coefficients are nonnegative. The same nonnegativity holds with radical logarithms on the nonsquarefree rows. At every fixed order the nonsquarefree contribution vanishes in the limit by the absolute bounds of Theorem 20 as in Theorem 53. Indeed by nonnegativity it is bounded at that order by the value at $z=1$. In the squarefree product the leading exponential may be omitted with error $o(1)$ in any fixed coefficient by centrality and the same bound at $z=1$. Thus $m_j\ge0$, and total rank $k$ contributes only if $k\le j$ and $k\equiv j\bmod2$.

For $j\ge4$ set
$$
             D_j=(j-2)(j-3)\int_0^1P(t)(1-t)^{j-4}\,dt.
$$
By (6) and $P(t)=c$ for $t>h$ we get
$$
            m_j=1+(-1)^j(-1+D_j).
$$
The upper bound $P(t)\le6.11t$ below $h$ and $P(t)=c\le4.99h$ above $h$ gives $D_j\le U_j$ by elementary integration. Also
$$
          0\le m_4=D_4\le 6.11h^2+2(1-h)c,
$$
which gives the upper bound in (1).

For the same-parity part the reflection argument of [Theorem 31](ShiftRigidity.md) gives $Q(x)=(F(x)+e^{-2x}F(-x))/2$. Equivalently by (6),
$$
          Q(x)=\frac{x^4}{2}\int_0^2
                          P(\min(t,2-t))e^{-xt}\,dt .
$$
Bound the integrand's first factor by $6.11\min(t,h,2-t)$. The latter tent with its flat central part, without the constant, is the convolution of the indicators of $[0,h]$ and $[0,2-h]$. This proves (2).

## 4. Isolating the contribution with two factors and three factors

Let $\nu_N$ denote the positive measure of total mass $C_N$ assigning to a prime-semiprime row its weight in $C_N$ at the smaller semiprime angle $u=\log q/L\in[0,1/2]$. Pass to any further subsequence on which $\nu_N$ converges weakly to $\nu$. The small-prime estimate of [Theorem 53](CubicEndpoint.md) gives $\nu([0,b])\le8b$ by first enlarging the interval slightly. At $b=1/2$ this follows also from (1). Therefore
$$
 \int u(1-u)\,d\nu\ \ge\ I(C),\qquad
       I(C)=8\int_0^{C/8}u(1-u)\,du .
$$
This is integration against an increasing function on the interval, with the most concentrated permitted initial mass.

In the coefficient $m_5$, rank three contributes $\tfrac14\sum_{p\mid nr}t_p^2$ times the leading log product. The multiplier tends uniformly there to $(1-u(1-u))/2$. Rank five contributes six times the leading product. Consequently
$$
  6\liminf_N (B_{1,4}(N)+B_{2,3}(N))
        \ge m_5-C/2+I(C)/2 .                                         \tag{7}
$$
This uses all possible weak limit measures in the preceding bound.

We also have the unconditional estimate
$$
                    \limsup_N B_{1,4}(N)\le 1/18 .                    \tag{8}
$$
To see this restrict first to factors $>N^\delta$ for fixed small $\delta$. With the rank-four integer written as $aq$ in all four ways, use the notation $X_a$ of [Theorem 47](FiniteFourPrime.md). The sum for one orientation equals
$$
             \frac14\sum_{\substack{a\in\mathcal A_\delta\\\omega(a)=3}}
                              \frac{X_a}{a}\prod_{p\mid a}t_p
$$
on the restricted range. The prime complement is central. By (6) of that theorem replace $X_a$ by 4 for an upper bound with $o_\delta(1)$ error. By prime harmonic summation the remaining sum after cancellation of the factors 4 has upper limit at most
$$
                 \frac1{3!}\int_{\substack{x_i\ge0\\\sum x_i\le1}}
                           dx_1dx_2dx_3=\frac1{36}.
$$
The removed small factors cost $O_w(\delta)$ by the rank and small-factor estimate of Theorem 20, since at fixed rank the log product is bounded by a constant times $Z_1(n)Z_1(r)$. Now double and let $\delta$ decrease to zero.

To evaluate (7) use $h_0=.06$, $c_0=4.99h_0=.2994$ and $C_0=2-c_0$. On $[0,h_0]$ we have $P(t)\le6.11t$ even for $t>h$ by (4). Thus
$$
       m_5\ge 2-6.11(3h_0^2-2h_0^3)-3(1-h_0)^2 c .
$$
Subtracting $C/2=(2-c)/2$ still leaves a decreasing affine function of $c$, and $I(C)\ge I(C_0)$. Hence
$$
 \liminf_N B_{2,3}(N)
 \ \ge\
 \frac{1-6.11(3h_0^2-2h_0^3)-(3(1-h_0)^2-1/2)c_0+I(C_0)/2}{6}
                 -\frac1{18}>.0061 .
$$
This proves (3). $\square$

The proof also shows $\limsup_N B_{2,2}(N)\le U_4/2$ by the nonnegativity of the rank-four contributions to $m_4$. The count in (3) has opposite rank parities. Its positivity is compatible with the absence of all same-parity rows.
