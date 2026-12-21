# A rigidity statement at the endpoint of the real shifts

Use $I,L,S,U_N,w,M_w$ and the weighted central unit bracket $[\, ,\,]$ of [the three-shift calculation](ThreeRealShifts.md). For complex $z$ use the **bilinear** bracket (no conjugation) and define
$$
 F_N(z)=\frac{[Z_z,Z_z]}{M_w},\qquad
 Z_z(n)=\prod_{p\mid n}\left(1-\exp(-z\log p/L)\right).
$$
This note treats a single shift in both legs. All assertions about limits below are unconditional. Use first a sequence of even targets tending to infinity, then extract a subsequence along which $F_N$ converges locally uniformly on the complex plane to $F$. Existence is proved below. The large integer $k$ in the next display is sent to infinity **after** taking the limit in $N$.

**Theorem 30.** Every such limit has a double zero or higher at zero and satisfies
$$
 \lim_N\frac{G_w(N)}{M_w}=\frac{F''(0)}2,\qquad
 \rho=\limsup_{k\to\infty}\left|F(k)/k^2-1\right|^{1/k}\le e^{-1}.
                                                                    \tag{1}
$$
If $\rho\le e^{-2}$ then, for a real constant $-1\le c\le1$,
$$
                         F(z)=z^2(1+c e^{-2z}).                     \tag{2}
$$
In particular $\rho<e^{-2}$ forces the full asymptotic $G_w/M_w\to1$ on the subsequence. If $G_w/M_w\to0$, there are exactly two alternatives:
* $\rho>e^{-2}$. For some $\delta>0$ and infinitely many positive integers $k$ the relative discrepancy $|F(k)/k^2-1|$ exceeds $\exp(-(2-\delta)k)$.
* The entire function is $F(z)=z^2(1-e^{-2z})$.

**Theorem 31.** The second alternative is equivalent to the following property. For **every fixed** $\sigma>0$, among the same central unit pairs $n+r=N$ with $n,r$ squarefree and $P^-(nr)>N^\sigma$, the weighted count of pairs with
$$
                         \omega(n)\equiv\omega(r)\pmod2
$$
is $o(M_w)$ on the subsequence. The weights in this count are just $w(n/N)w(r/N)$. No rank weights or primes are inserted. In particular it would suffice to have this smallness for all $\sigma$ in a sequence decreasing to zero.

The second alternative forces much more than absence of prime pairs. For example for every fixed $x>0$ the opposite-parity part of $[Z_x,Z_x]$ must account for $x^2(1-e^{-2x}) M_w+o(M_w)$. Nevertheless the two alternatives have **not** been excluded. In particular the upper rate $e^{-1}$ in (1) is not the strict rate $<e^{-2}$.

## 1. A Fourier bound below cubic growth

Let $g_p\in[0,2]$ for each prime $p\le N$. On a central unit pair, $n,r$ are coprime. We claim the uniform estimate
$$
       \sum_{n+r=N}^{\rm central,\ unit}
          \prod_{p\mid nr}g_p
              \ll U_N\exp\left(2\sum_{p\le N}\frac{g_p}{p}\right).   \tag{3}
$$
Here is a short proof retaining coefficient 2 in the exponential. Choose a sufficiently large absolute integer $J$. Look at the primes $\le N^{1/J}$ of $nr$ in increasing order, and stop when their product $d$ first reaches $N^{1/10}$. If this never happens, prescribe all these primes, use $d$ for their product, and sieve the rest to $N^{1/J}$. For each assignment to $n$ or $r$, the sieve of [Theorem 20, section 3](BothComposite.md#3-uniform-sieve-after-fixing-some-factors) gives
$$
       \ll U_N\,\frac{j^2}{d}
                   \prod_{p\mid d}(1-\nu_p/p)^{-1}                 \tag{4}
$$
when sieving to $N^{1/j}$, $j\ge J$, and $d\le N^{1/5}$. As there, $\nu_p=1$ for $p\mid N$ and 2 otherwise. This follows with the displayed exact omitted factors instead of bounding each by 3. The Selberg weight level is $N^{A_1/j}$ with a fixed $A_1$, and $J$ is chosen so $4A_1/J<1/2$. Thus the rounding error is absorbed. If the sieve limit is below 2, trivial counting suffices. In the no-stop case take $j=J$. The omitted large factors cost at most $2^{2J}$, and the $2^{\omega(d)}$ possible assignments give a total harmonic upper product
$$
       \prod_{p\le N^{1/J}}\left(1+\frac{2g_p}{p-\nu_p}\right)
                    \ll \exp\left(2\sum_{p\le N}\frac{g_p}p\right).
$$

In the stopped case let the last selected prime lie in $(N^{1/(j+1)},N^{1/j}]$, $j\ge J$. We have $N^{1/10}\le d\le N^{1/10+1/J}$ and every remaining prime exceeds $N^{1/(j+1)}$, costing at most $2^{2(j+1)}$. Use (4) with $j+1$ in place of $j$. In the harmonic sum for $d$ insert
$$
                      1\le e^{-B j/10}\,d^{B j/L}
$$
with a fixed $B>20\log 2$. Since $p\le N^{1/j}$ on $d$, the weighted Euler product changes by at most a factor depending only on $B$. Indeed $p^{Bj/L}-1\ll_B j\log p/L$ and $\sum_{p\le N^{1/j}}(\log p)/p\ll L/j$. The sum of $(j+1)^2 2^{2(j+1)}e^{-Bj/10}$ converges. This proves (3).

Apply (3) to $g_p=|1-e^{-iy\log p/L}|$. By $g_p\le\min(2,|y|\log p/L)$ and Mertens,
$$
  |F_N(iy)|\ll_w (1+|y|)^4 .
$$
For each fixed real $y$, the prime sum in (3) tends to
$$
         \int_0^{|y|}\frac{2|\sin(v/2)|}v\,dv
             \le \frac4\pi\log(2+|y|)+O(1).
$$
The convergence follows by prime partial summation away from $\log p/L=0$, then the linear bound near zero. The integral estimate uses the mean of the periodic numerator, with bounded primitive after removing its mean. Consequently **every limit** satisfies
$$
                    |F(iy)|\ll_w(1+|y|)^{8/\pi},
                    \qquad 8/\pi<3 .                                \tag{5}
$$
This strict inequality will remove a potential third derivative at the middle of the support.

## 2. The limiting distribution and the empty interval

On smooth functions of a real variable define
$$
 T_N(\varphi)=\frac1{M_w}
       \sum_{n+r=N}^{\rm central,\ unit} w(n/N)w(r/N)
       \sum_{d\mid n,\ e\mid r}\mu(d)\mu(e)\,
                      \varphi\big(\log(de)/L\big).
$$
Its support is contained in $[0,2]$, and $T_N(e^{-zt})=F_N(z)$ where $t$ denotes the test variable. The uniform fourth-power bound on the imaginary axis and ordinary Fourier inversion give a uniform bound by a fixed $C^6$ norm on $[-1,3]$ after multiplying tests by a smooth cutoff equal to one on a neighborhood of $[0,2]$. Indeed use six integrations by parts in the Fourier integral for $|y|>1$. Every sequence has a subsequence converging on tests to a real distribution $T$ of finite order with this support, by diagonal extraction on a countable dense set followed by the uniform bound. The exponential series converges in that norm uniformly on compact $z$-sets. Hence $F_N\to F=T(e^{-zt})$ locally uniformly. The distribution is uniquely specified by $F$ by Fourier inversion.

We have $T_N(1)=T_N(t)=0$ since both factors exceed 1. Also
$$
             T_N(t^2/2)=\frac{[\Lambda/L,\Lambda/L]}{M_w}
                        =G_w/M_w+o(1) .
$$
For the last equality, proper prime powers are negligible by counting, and the prime weights are $1+O(1/L)$ on the central interval. The number of unit prime pairs is $O(U_N)$ by (4) with $d=1$. This proves the first part of (1).

The key support restriction is
$$
                       T=\delta_0''+R,\qquad
                       {\rm supp}\, R\subset[1,2].                  \tag{6}
$$
Here $\delta_s$ is point mass at $s$ and $\delta_s''(\varphi)=\varphi''(s)$. To prove it take $\varphi$ compactly supported in $(-\infty,1-\epsilon)$ for some $\epsilon>0$. The only contributing pairs $d,e$ have $de<N^{1-\epsilon}$ and $(de,N)=(d,e)=1$. Weighted CRT on $n\in I$ gives the main density $\phi(N)/(Nde)$ with $O_w(\tau(N))$ rounding per divisor pair. After division by $M_w$ the total rounding is $o(1)$. Hence
$$
 T_N(\varphi)=
 \frac{L^2\phi(N)}{N S}
    \sum_{(j,N)=1}\frac{\mu(j)2^{\omega(j)}}j
                        \varphi(\log j/L)+o(1).                      \tag{7}
$$
Put $\psi(t)=e^t\varphi(t)$ and use the convention $\psi(t)=\int\widehat\psi(y)e^{iyt}\,dy/(2\pi)$. At $s=(1-iy)/L$ the Fourier multiplier in (7) is
$$
 \frac{L^2}{\zeta(1+s)^2}\frac1S
  \prod_{p\mid N}\frac{1-1/p}{(1-p^{-1-s})^2}
  \prod_{p\nmid N}\frac{1-2p^{-1-s}}{(1-p^{-1-s})^2}.                \tag{8}
$$
At $s=0$ the two products together equal $S$. For fixed $y$ their quotient by $S$ tends to 1 since the logarithmic derivatives are $O(1+\log L)$ as in [the double product calculation](ThreeRealShifts.md#3-exponentially-accurate-treatment-of-the-large-shifts). For every real $y$ this quotient is bounded in absolute value, using $N/\phi(N)\ll S$ and $|1-2x|/|1-x|^2\le1+|x/(1-x)|^2$ with $x=p^{-1-s}$. Near zero $1/\zeta(1+s)=O(|s|)$, while outside a fixed small disk $1/|\zeta(1+s)|\le\zeta(1+1/L)\ll L$ and $L\ll1+|y|$. Thus (8) is bounded by $O((1+|y|)^4)$ and tends to $(1-iy)^2$. Integrating gives $\varphi''(0)$ and proves (6). This step does not require an estimate for primes in long progressions.

## 3. Reading the large positive shifts

For clarity we give the support argument explicitly even though the limiting distribution need not be a measure. Push $R$ forward by $t\mapsto x=e^{-t}$, obtaining $V$ supported in $[e^{-2},e^{-1}]$. Its moments at integers $k\ge0$ are
$$
                   m_k=V(x^k)=F(k)-k^2 .
$$
The finite-order norm on any fixed neighborhood of the support gives $\limsup |m_k|^{1/k}\le e^{-1}$. Dividing by $k^2$ does not affect that rate for $k\ge1$.

If the rate is at most $r$, then $V$ vanishes on $(r,\infty)$. To see this form $C(\xi)=V((\xi-x)^{-1})$ off the support. Its Laurent expansion $\sum_{k\ge0} m_k \xi^{-k-1}$ agrees for $|\xi|>e^{-1}$ by convergence with derivatives near the support. The expansion continues it to $|\xi|>r$ from both the upper and lower half-planes. For a smooth test $\phi_1$ compactly supported in $(r,\infty)$, integrate
$$
    \frac{C(u-i\epsilon)-C(u+i\epsilon)}{2\pi i}\phi_1(u)\,du
$$
over the real line. The integral tends to zero by the common continuation and also tends to $V(\phi_1)$ by the Poisson approximate identity, which converges with every fixed number of derivatives. This proves the assertion.

In particular if $\rho\le e^{-2}$, $R$ is supported at 2. A distribution of finite order supported at a single point is a finite linear combination of derivatives of point mass. Indeed if a test has all jets through the order of the distribution vanishing there, multiply it by a smooth cutoff shrinking to that point. The norm through this order goes to zero by Taylor's theorem and the support condition leaves its value unchanged. Thus
$$
                          F(z)=z^2+e^{-2z}P(z)
$$
for a polynomial $P$. By (5) its degree is at most 2. Vanishing of $F,F'$ at zero gives $P(z)=cz^2$ with $c$ real.

## 4. The sign reversal and the converse

For fixed positive real $x$, the limits are unchanged by deleting nonsquarefree pairs, by the absolute square estimate of [Theorem 20](BothComposite.md) applied to the fixed smooth kernels $e^{\pm xt}$. The absolute estimates there use only derivative bounds. On squarefree numbers
$$
              Z_{-x}(n)=(-1)^{\omega(n)}e^{x T_n} Z_x(n),
                        \qquad T_n=1+O(1/L).
$$
Thus $|e^{-2x}F(-x)|\le F(x)$. For (2) this gives $|c|\le1$ by letting $x\to+\infty$. If $\rho<e^{-2}$ the distribution $R$ must vanish, and if $G_w/M_w\to0$ then $c=-1$. This completes Theorem 30.

Let $C_N(x)$ be the part of $[Z_x,Z_x]/M_w$ with both entries squarefree and the ranks of the same parity. Then
$$
                  2\lim_N C_N(x)=F(x)+e^{-2x} F(-x).                \tag{9}
$$
For the second alternative in Theorem 30 this is zero. Each term in $C_N(x)$ is nonnegative, and on $P^-(nr)>N^\sigma$ its factor $Z_x(n)Z_x(r)$ is bounded below by $(1-e^{-x\sigma})^{2/\sigma}$ for $0<\sigma<1$. This proves one direction of Theorem 31. Conversely, if the indicated weighted count is negligible for every fixed $\sigma>0$, then $C_N(x)\to0$ since the discarded small-factor contribution has limsup $O_{w,x}(\sigma)$ by the absolute small-factor estimate of Theorem 20. Hence $F(z)+e^{-2z}F(-z)=0$ identically by analytic continuation.

Let $\iota(t)=2-t$ and use the pushforward $\iota_*$. Uniqueness of Fourier transforms gives $T+\iota_* T=0$. By (6) the distribution
$$
                      T-\delta_0''+\delta_2''
$$
is supported on $[1,2]$ and is antisymmetric under $\iota$, so it is supported at 1. Its transform is $e^{-z}P_1(z)$ where $P_1$ is odd. By (5) its degree is at most 2, so only a linear term is possible. But $F'(0)=0$ and the two endpoint terms have zero first derivative there. Hence $P_1=0$. This proves the converse, including the removal of the possible contribution at the midpoint.

## 5. Which estimate would suffice

For example a **strict** bound
$$
 \limsup_{k\to\infty} e^{2k}
   \limsup_{\substack{N\to\infty\\2\mid N}}
      \left|\frac{[Z_k,Z_k]}{k^2 M_w}-1\right|<1                     \tag{10}
$$
would imply a positive lower limit for $G_w/M_w$ by Theorem 30 and subsequence compactness. Every shift tested in (10) can be large, positive and integral. Neither the strict inequality nor even finiteness on this scale is established here. Replacing the strict inequality by a non-strict one retains the second alternative. The result for each fixed limit does not allow the use of estimates valid only for $k$ growing with $N$.
