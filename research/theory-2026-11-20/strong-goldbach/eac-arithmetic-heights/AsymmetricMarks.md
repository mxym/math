# An asymmetric comparison and simultaneous prime multipliers

Use the central interval, unit condition, $W=w^2$, $L=\log N$, $T_r=(\log r)/L$ and $M=M_w$ of [Theorem 39](ReciprocalEnergy.md). The following comparison is unconditional. Its application to prime counts has an explicit error depending on same-parity rows.

**Theorem 58.** In (6) of Theorem 39, with the arbitrary array of mark coefficients $|\lambda_{a,b}|\le1$, one can use marks up to $N^{1/5}$ on each side and any fixed smooth compactly supported test in
$$
           \min(5x+8y,\,8x+5y)<7.                                   \tag{1}
$$
Here $x,y$ are the logarithms to base $N$ of the two **full** labels $ad,be$, whose residual coefficients are $\mu(d),\mu(e)$. The bound on the difference from the CRT model remains $O_A(NL^{-A})$ for every fixed $A$. Smooth dependence on $T_a,T_b$ is allowed with a fixed margin on the support. In particular in the joint limiting distribution the discrepancy vanishes wherever (1) holds.

For $\gamma,\kappa>0$ fixed use the mark pairs
$$
 (ab,N)=1,\quad \mu^2(ab)=1,\quad P^-(ab)>N^\gamma,\qquad
        \min(5T_a+8T_b,8T_a+5T_b)\le1-\kappa ,                        \tag{2}
$$
allowing $1$ in either coordinate. Use the true prime counts
$$
 C_{a,b}=\sum_{\substack{aq+bp=N,\ (aq,N)=1\\q,p\ {\rm prime}}}
                   W(aq/N)\frac{\log q\log p}{L^2}.
$$

**Corollary 59.** For each fixed $0<\tau<\gamma$,
$$
   \sum_{(2)}\left|C_{a,b}-(1-\mu(ab))\frac M{ab}\right|
       \ll_{\gamma,\kappa,w}\sqrt{M E_\tau(N)}+\tau M+o(M),           \tag{3}
$$
where $E_\tau(N)$ is the same-parity count of [Theorem 33](MarkedRigidity.md). The notation $\sum_{(2)}$ refers to the pairs in (2). The estimate becomes $o(M)$ in the saturated alternative, by taking successive limits. For example $a$ of exponent $.18$ and $b$ of exponent $.01$ fit with small fixed neighborhoods since $5(.18)+8(.01)=.98$. Their product exceeds $N^{2/13}$, the previous threshold in Corollary 40. The one-sided result of Theorem 41, when applicable, goes further on a single axis.

## 1. Preliminary reductions

The conforming main term in Theorem 58 is obtained by summing
$$
   \lambda_{a,b}\mu(d)\mu(e)\Phi(T_{ad},T_{be},T_a,T_b)
                        \frac{\phi(N)}{ad\,be}\int W
$$
on $(ad,be)=(ad\,be,N)=1$. The physical count replaces the last factor by the sum of $W(n/N)$ on central units with $ad\mid n$, $be\mid N-n$. Without marks the limiting main term is $\partial_x\partial_y\Phi(0,0)$ after normalization, as follows by the two independent zeta zeros of [Theorem 30](ShiftRigidity.md). More explicitly the product is $\prod_{p\nmid N}(1-p^{-1-z}-p^{-1-v})$ at $z=(1-it)/L,v=(1-iu)/L$. Dividing by $\zeta(1+z)^{-1}\zeta(1+v)^{-1}$ leaves local factors at $p\nmid N$ differing from 1 by $O(p^{-2})$ and at $p\mid N$ equal to $(1-p^{-1-z})^{-1}(1-p^{-1-v})^{-1}$. The normalization cancels the value of this correction at zero. The normalized correction is bounded on the inversion lines and tends to one at fixed frequencies by $\sum_{p\mid N}\log p/p\ll 1+\log L$. Fourier inversion with rapid decay now gives the asserted derivative.

Write $q\asymp Q$ for the shorter label and $r\asymp D$ for the longer, interchanging sides as needed. Put $\alpha=\log_N Q$, $\beta=\log_N D$, $\Gamma=\alpha+\beta$. Fix $0<\epsilon<.001$ small enough in terms of the support margin that
$$
                      8\alpha+5\beta\le7-\epsilon.                    \tag{4}
$$
Take $\xi=\epsilon/10^4$. The CRT rounding for $\Gamma<1-2\xi$ and the discard of $g>N^\xi$ after opening the unit condition by $g\mid N$ work exactly as in [Theorem 39, section 2](ReciprocalEnergy.md#2-reduction-to-the-blocks). The divisor bounds suffice since (1) is bounded on the positive quadrant. Thus take $Z=N/g$ with $g\le N^\xi$ and $\Gamma\ge1-2\xi$. Write $r=a d'$ for the long label after any interchange. The residual $d'$ has size $\gg N^{.299}$ since $\beta\ge\Gamma/2$. As in Theorem 39 the model here has arbitrary logarithmic saving by the harmonic Möbius PNT on $d'$ with primes of $Nq$ removed. At fixed $q,a$ the sum on marks of $q$ costs at most $\tau(q)$, even with the dependent array. We use $\tau(q)$ for the divisor function, distinct from the roughness exponent $\tau$.

## 2. Shorter label below $N^{.38}$

A larger short-modulus range is useful here. Fix $a$ and write the cofactor of the long label as $k$, so $d'k\asymp X=Z/a$, $k\asymp Z/D$. The class is $d' k\equiv Z\bar a\bmod q$, reduced since $(aZ,q)=1$. We keep $(d',N)=1$. Smooth weights separate on the dyads in $\log d',\log k$ at bounded Fourier cost with all fixed frequency moments, or by bounded variation in $d'$ when $k$ is fixed. In this range $\beta\ge .62-2\xi$ and $X\ge N^{.8-\xi}$.

If $Z/D\le N^{.01}$, fix $k$. For each eligible $k$ use the maximal-prefix Möbius Bombieri–Vinogradov bound as in [Theorem 32, section 2](BeyondProduct.md#2-small-moduli), at length $D/a\gg N^{.79-\xi}$. To open $(d',N)=1$ retain $N$-supported divisors up to $N^{.01}$, so the remaining length is still $\gg N^{.78-\xi}$, sufficient at $Q\le N^{.38}$. The harmonic tail for larger divisors has a power saving by the half moment, and their number is $N^{o(1)}$ as there. Nonunits $k\bmod q$ give no term. Sum over $O(Z/D)$ choices on a nonempty block.

If $Z/D>N^{.01}$ use the full convolution argument in [Theorem 41, section 1](AllPrimeMultipliers.md#1-convolution-in-full-scale-progressions) at scale $X$. Here the two lengths are $X_1\asymp D/a,X_2\asymp Z/D$, and the two coefficients, apart from separated twists, are $\mu(d'){\bf1}_{(d',N)=1}$ and $1$. For clarity, the principal character has arbitrary log saving after summing over $q$ by the same Möbius PNT with primes of $Nq$ removed. For nonprincipal conductors $f\le L^H$ the free variable $k$ sums to $O((1+|t|)f\tau(q))$ at twist $k^{it}$ by opening the coprimality to $q$, periodicity and partial summation. There are at most $O(L^{2H})$ such induced characters per modulus. Division by $\phi(q)$ and the sum over $q$ cost only logarithms, so $X_2\gg N^{.01}$ suffices. For a larger dyadic conductor $F$ the large sieve bound at each fixed quotient of the modulus by the conductor, apart from logarithmic and harmonic factors, is
$$
           \ll X\left(F^{-1}+X_1^{-1/2}+X_2^{-1/2}+F/\sqrt X\right).
$$
This follows from Cauchy on the two character sums as in Theorem 41. Both lengths are polynomial and $F\le 2N^{.38}$, so take $H$ sufficiently large. The arbitrary dependence on $q$ of the mark coefficient was removed at fixed $a$ by taking the maximum over reduced classes.

In both cases the factor $\tau(q)$ is harmless by Cauchy with the arbitrary log saving and the trivial bound $O(XL^{O(1)}/q)$ on the convolution progression. Indeed count $d'$ first at fixed $k$, using $D/a\gg Q$ here. Finally sum $X=Z/a$ over $a$ at harmonic cost. This proves the small-modulus claim.

## 3. Larger moduli and the two choices of grouping

For $\alpha\ge .38$ use Poisson and the separation of [Theorem 32, section 3](BeyondProduct.md#3-nonzero-frequencies). On a frequency dyad $H$ put $\nu=\log_N H\ge0$. We have
$$
       \nu\le\Gamma-1+5\xi,\qquad 3\alpha+5\nu<2-.99\epsilon           \tag{5}
$$
for large $N$ by (4). In particular $\nu<.172$. It suffices to save a power over $QD$ in the separated nonzero frequencies.

Put $t_0=\epsilon/100$ and choose a grouping threshold $U=N^z$ with
$$
 z=\begin{cases}
       \nu+t_0,&.38\le\alpha<1/2-t_0,\\
       2\nu+t_0,&\alpha\ge1/2-t_0.
    \end{cases}
$$
In the first range
$$
      \beta-4\nu\ge 1-\alpha-3\nu-5\xi>.10 ,
$$
since substituting $\nu\le.4-.6\alpha$ gives $-.2+.8\alpha-5\xi$. In the second,
$$
      \beta-6\nu\ge1-\alpha-5\nu-5\xi
                > 2\alpha-1+.99\epsilon-5\xi>.96\epsilon .
$$
It follows that $\beta>3z$ with a fixed margin in both ranges. Also $\beta-z>.29$ by $\beta>.499$, $z\le\max(.172+t_0,2(.1+.6t_0)+t_0)$.

Expand $\mu(d')$ by (8) of Theorem 39 with short factors through $N^{.10}$. This is valid since $\beta\le(7-8(.38))/5<.8$. Include the mark $a$ as a separate factor. If a single factor exceeds $D/U$ up to the dyadic constants, it must be a free factor, since the mark is $\le N^{.2}$ and $\beta-z>.29$. Otherwise we can group into two lengths $K\le J$ each $\gg U$ as in Theorem 39, using $\beta>3z$. When the actual threshold $z$ is small, a short Möbius factor or the mark itself may be an entire group.

For a large free factor the completion estimate of Theorem 39, divided by $D$ at fixed $q$, is
$$
                      \ll N^{o(1)}(H/Q+U Q^{1/2}H/D).
$$
The first term saves since $\nu<.172$. For the second, in the first range
$$
 z+\alpha/2+\nu-\beta\le \nu+1.5\alpha-1+t_0+5\xi
                              \le .9\alpha-.6+t_0+5\xi<-.14.
$$
In the second range the corresponding bound is $2\nu+1.5\alpha-1+t_0+5\xi\le .3\alpha-.2+t_0+5\xi<-.03$, since $\alpha\le 7/13$ by (4).

In the grouped case write $u=\log_N K$ and $v=\log_N J$, so $u+v=\beta+o(1)$ and $u\ge z-o(1)$. The product restriction separates by Perron as in Theorem 39. At fixed $q$ put the dependent array coefficient into the group containing $a$. The coefficients remain divisor bounded.

* When $\alpha<1/2-t_0$ use the finite Fourier matrix with the frequency grouped with the **shorter** factor. By (7) of Theorem 32 with the roles of $K,J$ exchanged, the squared normalized bound is at most
$$
                 N^{o(1)}(QH/D+H/K+H^2/J+H^2/Q).
$$
The first exponent is at most $2\alpha-1+5\xi$, the second is $\le-t_0+o(1)$, the third is $\le 2\nu-\beta/2+o(1)<-.049$ and the fourth is at most $.344-.38$. These save a power.

* When $\alpha\ge1/2-t_0$ use (9) of [Theorem 39](ReciprocalEnergy.md#3-splitting-the-long-label-and-covering-all-exponents). Here $u>2\nu+t_0/2$, $v>3\nu+.47\epsilon$ and $\alpha>4\nu+.09$. If $v\ge4\nu+t_0$ use its second row. The first exponent is $\le-t_0$, the third is $2\nu+\alpha-\beta-u\le-t_0/2$ and the other two are strictly negative with fixed margin. Otherwise use the first row. The only further inequality needed is
$$
       3\nu+\alpha-\beta-u
         \le 7\nu+\alpha-2\beta+t_0+o(1)
         \le 5\nu+3\alpha-2+t_0+10\xi+o(1)<-.96\epsilon
$$
by (5). This is where the coefficients 8 and 5 in (1) arise.

Restore the Poisson factor $Z/(QD)$ and sum over the logarithmically many dyads and $g\mid N$ as in Theorem 39. This proves Theorem 58. $\square$

## 4. Reflection in the asymmetric variable

It suffices to consider $0<\gamma<1/5$ and the half of (2) with $s=5T_a+8T_b\le1-\kappa$. For larger $\gamma$ only the pair $(1,1)$ remains, and for $\tau\ge1/5$ its bound follows from the ordinary two-root upper sieve. In taking the two halves count overlaps only once. On $n=am$, $N-n=bl$, form the score
$$
  \sum_{d\mid m,\,e\mid l}\mu(d)\mu(e)\varphi(5T_d+8T_e+s/2),
  \qquad
          \varphi(t)=\frac{(13/2-t)^2}{40}\,\omega(t).
$$
Use a smooth cutoff equal to one through $13/2-\kappa/8$, zero from $13/2+\kappa/8$, with $\omega(t)+\omega(13-t)=1$ and the derivative bounds of [Theorem 33](MarkedRigidity.md). The argument is $5T_{ad}+8T_{be}-s/2$. Hence $5T_{ad}+8T_{be}<7$ with a fixed margin on the support. A smooth cutoff in $s$ through $1-\kappa$ and vanishing above $1-\kappa/2$ retains a margin for the full test.

The score summed with the central weight and any allowed mark array therefore gives
$$
                       2M\sum_{a,b}\frac{\lambda_{a,b}}{ab}+o(M).
$$
Indeed $5\cdot8\varphi''(s/2)=2$ and as in Corollary 40 the local corrections at marks are $1+O_\gamma(N^{-\gamma})$ on the inversion lines. The total reciprocal mass is bounded by Mertens.

On squarefree opposite-parity rows with $\mu(ab)=-1$ complementing $d,e$ preserves the joint sign. The arguments add to $5T_n+8T_{N-n}=13+O(1/L)$. After symmetry the polynomial is $(13/2-t)^2/80$, so its mixed coefficient is 1. The sum is $\Lambda(m)\Lambda(l)/L^2$ up to the summed $O(M/L)$ replacement error. The absolute estimates in sections 2–3 of Theorem 33 are unchanged: multiplying the logarithmic increments by 5 or 8 raises the derivative constant by at most a fixed factor per order. At most $2^{2/\gamma}$ marks are possible per pair, and the small primes used there are never removed. Thus the small-prime cost is $O(\tau M)$, the square cost $O(M/L)$ and the same-parity cost $O(\sqrt{M E_\tau})$. Both prime quotients exceed $N^{.2}$ at large $N$, so pairs with prime quotients and our marks really are squarefree. For even mark rank these prime rows are themselves same-parity, and the polynomial score gives the same Cauchy bound. Choosing signs separately as in Corollary 40 proves (3). $\square$

The asymmetric region still contains the same limiting diagonal point $x=y=7/13$ on its boundary. In particular this argument does not improve the diagonal exponent of Theorem 39 or exclude either alternative in Theorem 30.
