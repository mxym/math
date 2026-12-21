# An explicit cutoff for the signed test on even composite ranks

Keep the symmetric central weight $W=w^2$, the normalization $M=M_w$, and the prime-pair mass $g_N$ of [Theorem 37](MovingRealShifts.md). For $n$ squarefree let
$$
 A(n)=\sum_{d\mid n}\mu(d)\left(1-2\frac{\log d}{\log n}\right)_+,
 \qquad
 Y_K=\frac1M\sum_{\substack{p+n=N,\ p\ {\rm prime}\\
       (n,N)=1,\ \mu^2(n)=1\\ 2\le\omega(n)\le K,\ 2\mid\omega(n)}}
      W(n/N)\frac{\log p}L A(n).
$$
Every complement counted by $Y_K$ is composite. Its weight has a sign. For example, on rank two $A=2\min(t_1,t_2)$ for normalized prime logarithms $t_i$ summing to one. In rank four $A=-4\min(\min_i t_i,(1/2-\max_i t_i)_+)$, as in [Theorem 23](EvenPairTail.md).

**Proposition 102.** Let $K\ge32$ be even. Put
$$
             E_K=12.15\cdot .943\,(8/9)^{K/2},\qquad
             B_K=4\,\frac{\pi^K}{(K+1)!}.
$$
Then
$$
              \limsup_{N\to\infty,\ 2\mid N}
               |g_N+Y_K-2| \le 2(E_K+B_K).                           \tag{1}
$$
The ordinary simplex integral of the composite test differs from **one** by at most $B_K$. For instance for all sufficiently large even $N$,
$$
 \begin{array}{c|c}
   K & \text{bounds on }g_N+Y_K\\ \hline
   64 & (1.4712,\ 2.5288)\\
   100 & (1.9365,\ 2.0635)\\
   128 & (1.9878,\ 2.0122)\\
   200 & (1.999824,\ 2.000176)
 \end{array}                                                        \tag{2}
$$
The constants in (1)–(2) use the elementary angular cap 4. The additional inputs for [the cap $3.446$](../angular_prime_first_composite/Proof.md) permit $1.723$ in place of $2$ on the right of (1).

In particular $\limsup Y_{100}\le1.9365$ would imply $\liminf g_N>0$ by the strict numerical reserve in (1). We have not obtained this upper bound. Section 4 gives a corresponding weighted variance involving only multipliers with an **odd** number of prime factors. The new point in the estimates is the explicit absolute tail at the first power of the positive-part kernel. The direct absolute Fourier bound of [Proposition 92, §2](PowerRanks.md) for higher powers loses summability at this power.

## 1. One coordinate removed before taking absolute values

Use $\lambda_k$ and $J$ of [Proposition 34](ProfileModels.md), and set
$$
 F(u)=(1-2u)_+,\qquad A(\mathbf t)=J_{\mathbf t}(F),\qquad
                     M_k=\int |A(\mathbf t)|\,d\lambda_k .
$$
For odd $k\ge3$ this score vanishes by pairing a subset with its complement and using that the alternating sum of an affine function is zero for $k\ge2$. For even $k=m+1\ge4$ let $x_1,\ldots,x_m,y>0$, $s=\sum_i x_i$, $T=s+y$, and set
$$
       G_{\mathbf x}(v)=\sum_{D\subseteq[m]}(-1)^{|D|}
                                  (v-\textstyle\sum_{i\in D}x_i)_+ .
$$
It is supported on $[0,s]$ and $G_{\mathbf x}(s-v)=-G_{\mathbf x}(v)$, since $m$ is odd and at least three. Removing the final coordinate therefore gives
$$
        A((\mathbf x,y)/T)=\frac4T G_{\mathbf x}((s+y)/2).
$$
Write $dP_m=(1/m!)\prod_i e^{-x_i}dx_i/x_i$. We claim
$$
 M_{m+1}=4\int dP_m(\mathbf x)\int_0^\infty e^{-y}
                                |G_{\mathbf x}((s+y)/2)|\,dy.        \tag{3}
$$
Indeed the measure on the simplex of total $T$ with denominator $(m+1)!\prod x_i\,y$ scales as $1/T$ under normalization to total 1. Integrate the normalized score there in absolute value against $T^2 e^{-T}dT$, which leaves $M_{m+1}$ unchanged since $\int T e^{-T}dT=1$ on the positive half-line. Use one factor $T$ as the sum of the coordinates before removing the last one. Each summand gives the same integral by symmetry, cancelling $m+1$ in the factorial and the denominator $y$. The other factor $T$ cancels $1/T$ in the score. This proves (3).

By the reflection of $G_{\mathbf x}$, its squared integral under the substitution $v=(s+y)/2$, $y>0$, is exactly its full squared integral on the line. Apply Cauchy with $\int_0^\infty e^{-2y}dy=1/2$, and Plancherel to $G_{\mathbf x}$, whose distributional second derivative has transform $\prod(1-e^{-iu x_i})$. Then
$$
 M_{m+1}\le 2\sqrt{2/\pi}\int
    \left(\int_0^\infty \prod_i(2-2\cos(u x_i))\,\frac{du}{u^4}
                                                    \right)^{1/2} dP_m .
                                                                    \tag{4}
$$
This retains the cancellation across the subset sums before the absolute majorization.

## 2. A geometric rate with explicit constant

Let $\alpha=3/2$ and $r=\min_i x_i$. Apply Cauchy in (4) with the two weights $r^\alpha,r^{-\alpha}$. This gives
$$
 M_{m+1}\le 2\sqrt{2/\pi}\sqrt{S_m R_m}
$$
where $S_m=\int r^\alpha dP_m$, and $R_m$ is the integral inside the square root in (4), integrated against $r^{-\alpha}dP_m$.

For $D(t)=\int_t^\infty e^{-v}dv/v$, selecting the least entry and putting $u=D(t)$ gives
$$
 S_m=\frac1{(m-1)!}\int_0^\infty t(u)^\alpha u^{m-1}du,\qquad
                          t(u)=D^{-1}(u).
$$
Set $c=e^{-\gamma_E}$. We have $D(t)\le\log(1+c/t)$. Indeed their difference vanishes at both endpoints by the expansion of $D$ at zero. Its derivative has the sign of $e^t-1-t/c$, negative and then positive since $c<1$. Thus $t(u)\le c/(e^u-1)$. Majorize $(1-e^{-u})^{-3/2}$ by $(1-e^{-u})^{-2}$ and integrate its series to obtain
$$
 S_m\le c^\alpha\sum_{j\ge0}\frac{j+1}{(j+\alpha)^m}
 \le .421\,\alpha^{-m}\left(1+\frac{4\cdot .75^m}{m-2}\right)
                   \qquad(m\ge3).                                  \tag{5}
$$
Here $c^\alpha<.421$ follows from $\gamma_E>.577$, for instance by subtracting $\log(10001)$ from the harmonic sum through 10000. The sum over $j\ge1$ is at most $\int_{1/2}^\infty (x+\alpha)^{1-m}dx$ by convexity.

For $R_m$, use $r^{-\alpha}\le\sum_i x_i^{-\alpha}$. Every unmarked integral is $\int_0^\infty(2-2\cos(ut)) e^{-t}dt/t=\log(1+u^2)$. For the marked one drop $e^{-t}$ to get the bound $B u^\alpha$, where
$$
 B=\int_0^\infty\frac{2-2\cos t}{t^{1+\alpha}}\,dt
    =\frac{\pi}{\Gamma(1+\alpha)\sin(\pi\alpha/2)} .
$$
Use the Laplace integral for $t^{-1-\alpha}$ and integrate the cosine first to obtain $2\int_0^\infty v^{\alpha-1}dv/(1+v^2)$ divided by $\Gamma(1+\alpha)$. With $u^2=e^v-1$ this yields
$$
 \begin{aligned}
 R_m &\le\frac B{(m-1)!}\int_0^\infty
                    u^{\alpha-4}\log^{m-1}(1+u^2)\,du\\
     &=\frac{B}{2(m-1)!}\int_0^\infty
       v^{m-1} e^{-3v/4}(1-e^{-v})^{-7/4}\,dv\\
&\le\frac B2(4/3)^m\left(1+\frac{1.8\cdot.6^m}{m-2}\right).
 \end{aligned}                                                      \tag{6}
$$
For the last inequality majorize $(1-e^{-v})^{-7/4}$ by $(1-e^{-v})^{-2}$ and expand the latter. The relative excess over 1 is at most
$$
 (3/4)^m\sum_{j\ge1}\frac{j+1}{(j+3/4)^m}
 \le (3/4)^m\frac{8}{7}\int_{1/2}^\infty (x+3/4)^{1-m}\,dx
 \le \frac{1.8\cdot .6^m}{m-2}
$$
by the midpoint bound for a convex function.

Since $B/\pi=4\sqrt{2}/(3\sqrt{\pi})<1.065$, (5)–(6) give
$$
       M_{m+1}\le c_m (8/9)^{m/2},\qquad
 c_m=\begin{cases}
 1.573 &m=5,\\
 1.417 &m=7,\\
 1.370 &m=9,\\
 1.353 &m=11,\\
 1.350 &m\ge13\text{ odd}.
 \end{cases}                                                       \tag{7}
$$
Indeed $c_m^2$ exceeds $4\cdot 1.065\cdot .421(1+4\cdot.75^m/(m-2))(1+1.8\cdot.6^m/(m-2))$. Summing (7) in steps of two gives $\sum_{k>K} M_k<E_K$ by $\sqrt{8/9}<.943$. All decimals in (2) can be checked by rational arithmetic using $\pi<22/7$.

## 3. Signed integrals and the prime source

For a fixed even $k\ge4$ the signed integral is
$$
 \int A\,d\lambda_k=\frac{(-1)^{k/2-1}2}{\pi k!}
             \int_0^\infty \left(2\arctan\frac1{2s}\right)^k ds.    \tag{8}
$$
Use the Fourier calculation of [Proposition 92, (4)–(5)](PowerRanks.md) with power one. At a **fixed** rank the absolute majorant there is integrable since $H(s)\ll 1+|\log s|$ at zero and $H(s)\le1/s$ at infinity. Bounding $2\arctan(1/(2s))$ by $\min(\pi,1/s)$ shows that (8) has absolute value at most $2\pi^{k-2}/((k-1)!(k-1))$. Summing this for $k>K$ in steps of two gives the bound $B_K$.

The full signed sum including rank one equals 2. One can see this directly in (8) by adding the signed series for even $k\ge2$. The same formula at rank two gives $2\log 2$ by integration by parts, also the integral of $2\min(t_1,t_2)$. Thus the composite sum is
$$
        \frac2\pi\int_0^\infty (1-\cos(2\arctan(1/(2s))))\,ds
                  =\frac4\pi\int_0^\infty\frac{ds}{1+4s^2}=1.
$$
We will also use
$$
                        \sum_{k\ge2} M_k<12 .                         \tag{9}
$$
In fact $M_2=2\log2<1.387$. At rank four the score is nonpositive. The change $u=2\arctan(1/(2s))$ and integration by parts give
$$
 M_4=\frac1{6\pi}\int_0^\pi u^3\cot(u/2)\,du
      \le \frac{\pi^2}9-\frac{\pi^4}{180}<.556.
$$
For the inequality use $x\cot x\le 1-x^2/3$ on $0<x\le\pi/2$, which follows by differentiating $(1-x^2/3)\sin x-x\cos x$. Add (7), bounding $(8/9)^{m/2}$ by $.943(8/9)^{(m-1)/2}$, to get (9).

On the prime source, [Theorem 41, (2)](AllPrimeMultipliers.md) at $a=1$ gives
$$
                   g_N+Y_\infty=2+o(1) .
$$
Indeed the rank-one output has prime weight $\log n/L=1+O(1/L)$, with bounded normalized mass by the upper sieve. The absolute tails for large rank and small least factor are uniform by (7) of the same theorem. To estimate their contribution with explicit constants we first impose an arbitrary fixed higher rank cutoff and a fixed positive lower cutoff for the normalized prime-factor logarithms. On the resulting compact sets the physical measure is bounded above in the limit by four times the simplex measure. This follows from [Theorem 47, (6)](FiniteFourPrime.md) and [Theorem 45, (4)](FourPrimeVariance.md) by marking every prime divisor $q\mid n$ with weight $\log q/L$ and recombining. The missing factor $\log n/L$ tends uniformly to 1, coordinate changes are $O(1/L)$, and the cutoff faces have measure zero. Apply this to the positive and negative parts separately. Now remove these two auxiliary cutoffs using the absolute tail just cited and (7) above. Each ordinary sign mass above $K$ is at most $(E_K+B_K)/2$ by (7)–(8), proving (1). The same proof permits a smaller angular cap whenever available on the fixed compact profiles.

## 4. An absolutely bounded variance and a four-prime formulation

Use the multipliers, completion weights $c_a(q)$, normalized counts $X_a$, and lists $\mathbf t(a)$ of [Theorem 45](FourPrimeVariance.md). On multipliers $a>1$ with $\mu(a)=-1$ write $A_a=A(\mathbf t(a))$ and
$$
       v_a=\min(1,T|A_a|),\qquad
       V(T)=\sum_{\substack{a\in\mathcal A_\eta\\\mu(a)=-1}}
                                  \frac{v_a}{a}(X_a-1)^2 ,
$$
for fixed $T>0$. Set $v_a=0$ elsewhere. We use $o_*(1)$ for an error whose limsup in absolute value as $N$ grows goes to zero as $\eta$ decreases to zero. Then
$$
 \sum_a v_a/a\le 12T+o_*(1),\qquad
                V(T)\ge\frac{(1-g_N)^2}{1+12/T}-o_*(1).             \tag{10}
$$
For example if $g_N\to0$, taking $T=120$ forces a lower limit at least $10/11$ in a statistic of reference weight at most $1440$, without a divergent subtraction.

Indeed marking all prime factors, Theorem 41 gives $\sum_{a>1} A_a(X_a-1)/a=1-g_N+o_*(1)$, with zero terms understood at even $\omega(a)$. The ordinary harmonic statement follows by (8), (9) and the simplex rule, and the arithmetic one by the uniform tails used in Section 3. By (6) of Theorem 45, $\int A^2d\lambda=2$, of which one unit is the prime atom. The identity applies to the ramp by completion in the derivative norm and uniform convergence on each truncated simplex. Thus
$$
 \sum_{v_a>0}\frac{A_a^2}{av_a}
 \le\sum_{a>1}\frac{A_a^2+|A_a|/T}{a}\le1+12/T+o_*(1).
$$
Cauchy gives (10). The upper bound $V(T)\le108T+o_*(1)$ follows from (9), Theorem 47, (6) and the individual bound $X_a\ll_\eta1$. This crude upper bound is far above the lower bound needed to exclude $g_N\to0$.

For a version using only products of true two-prime counts, choose
$$
 f(u)=\begin{cases}\min(u,1/4-u)&0\le u\le1/4,\\0&u>1/4,\end{cases}
 \qquad U_b=4 J_{\mathbf t(b)}(f)^2,\qquad
                     D=\sum_b U_b X_b/b .
$$
Then $U_1=0$ and $D=1+o_*(1)$ by the squared first moment of [Theorem 47, §2](FiniteFourPrime.md#2-the-weighted-first-moment-at-the-exact-quarter), since $4\int f'^2=1$. The piecewise linear test follows by the same derivative approximation there. At fixed $T$ we can replace 1 by $D$ in $V(T)$ at cost $o_*(1)$ by (10) and the upper bound. The resulting statistic is
$$
 \frac1{M^2}\sum_{b,c>1}
     \left(\sum_{a>1}\frac{v_a}a
         (a\mathbf1_{a=b}-U_b)(a\mathbf1_{a=c}-U_c)\right)
                         \sum_{q,q'}c_b(q)c_c(q').                    \tag{11}
$$
All multiplier indices are restricted to $\mathcal A_\eta$. In (11) the inner sum can be restricted to **four distinct primes** $q,q',p=N-bq,p'=N-cq'$ at cost $o_\eta(1)$. First the coefficient of a diagonal $b=c$ is $O_\eta(b)$, and repetitions on that diagonal cost $O_\eta(N^{1-\eta}/M)$ by bounded weights and total normalized mass at fixed $\eta$. For $b\ne c$ the signed coefficient is $O_\eta(1)$. The shared-$p$ cases have $O_\eta(N)$ choices by counting prime divisors of $N-p$ above $N^\eta$. The shared-$q$ cases cost $O(\sum_{q>N^\eta}(N/q)^2)=O(N^{2-\eta})$ before normalization. Cross equalities $q=p'$ or $p=q'$ are impossible since $b,c\ge3$ and $p,p'\ge N/3$. Thus (10) holds for (11) after restriction, with no prime-pair count at multiplier 1 entering the statistic. The coefficients have both signs. A bound below $10/11$ at $T=120$ for its iterated upper limit remains open.
