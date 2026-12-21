# A strict gap at the lower end of the finite four-prime statistic

Keep the notation of [Theorem 47](FiniteFourPrime.md). All multiplier sums here omit 1 unless stated otherwise. This note proves that $4/3$ cannot be the limiting constant value of $X_a$ in the weighted mean square (4) there on a sequence with vanishing normalized prime count.

**Theorem 50.** On every sequence with $g_N\to0$,
$$
           \liminf_{\eta\downarrow0}\liminf_N R_\eta>5.33475 .       \tag{1}
$$
If the stronger parity saturation condition of [Theorem 31](ShiftRigidity.md) holds, then
$$
            \lim_{\eta\downarrow0}\limsup_N |R_\eta-8|=0.             \tag{2}
$$
The new lower bound in (1) holds independently of that condition. In particular a uniform upper bound strictly below $8$ would rule out the saturated alternative alone. To apply (1) directly it suffices to get an upper limit at most $5.33475$. Neither upper bound is proved here.

## 1. A second constraint using the same prime counts

Let $\mathcal B$ be the set of $a$ for which the completed profile $\mathbf t(a)$ has rank from 2 through 5 and all coordinates at least $1/10$. For $0<\eta<1/10$ we have
$$
     \sum_{a\in\mathcal B}\frac{X_a}{a}\ \le\
     U+o(1),\qquad
     U=4\left(1+\int_2^4\frac{\log(t-1)}t\,dt\right).                \tag{3}
$$
Here and below the $a$ in $\mathcal B$ belong to $\mathcal A_\eta$. Indeed recombine $n=aq=N-p$. The weights $\log q/L$ add to at most one over all prime factors of $n$. In the completed profile the actual last prime satisfies $q\ge N^{1/10}/3$, and every factor of $a$ is at least $N^{1/10}$. Thus the sum on the left is at most the count of $N-p$ free of primes below $N^{1/10}/3$ on the genuine prime source, weighted by $W(1-p/N)(\log p/L)/M$. The change of variable in the weight has integral $\int W$. Apply the upper linear sieve at level $N^{1/2}\exp(-\sqrt L)$ by prime Bombieri–Vinogradov. The limiting ratio is 5, the local product is $(1+o(1))10 S e^{-\gamma_E}/L$ and $10e^{-\gamma_E} F(5)=U$ by [the dimension-one formulas in Theorem 44](MultiplierChen.md#3-a-directed-evaluation). This proves (3).

For real $b,u>0$, $X\ge0$, $s\ge0$,
$$
 s(X-b)^2+2uX\ge F_{b,u}(\sqrt s),\qquad
 F_{b,u}(h)=
 \begin{cases}
   b^2h^2& bh^2\le u,\\
   2bu-u^2/h^2& bh^2>u .
 \end{cases}                                                       \tag{4}
$$
The right side is the minimum over $X\ge0$ and increases with $h\ge0$. Complete the square in the full statistic with constant $b$, use (4) only on $\mathcal B$ and discard the nonnegative squares elsewhere. With $g_N\to0$, the two moments of Theorem 47 excluding 1 are $3+o_*(1)$ and $4+o_*(1)$. Hence (3) and the simplex rule of [Theorem 45](FourPrimeVariance.md) give
$$
 \liminf_{\eta\downarrow0}\liminf_N R_\eta
   \ \ge\ 8b-3b^2-2uU+
          \sum_{k=2}^5\int_{\substack{\sum t_i=1\\\min t_i\ge1/10}}
             F_{b,u}(|J_{\mathbf t}(f_*)|)
                 \frac{dt_1\cdots dt_{k-1}}{k!\prod t_i}.             \tag{5}
$$
This improves the constant-choice square bound by an inequality which uses no information on the multipliers outside these four ranks.

## 2. A rational enclosure of (5)

Use $b=27/20$, $u=1/100$. The [standalone bound calculation](check_quarter_variance.py) uses integers and rational numbers, with the directed logarithm and quadrature routines of [the Chen calculation](check_multiplier_chen.py). It gives a lower bound for the right side of (5) of at least $5334753754/10^9$. Here are the details of its finite certificate.

* For the integral in $U$ use midpoint intervals with the second derivative bounded in absolute value by 2, as follows by differentiating $\log(t-1)/t$ twice on $[2,4]$. The logarithm uses the odd power series in $(x-1)/(x+1)$ through exponent 27 and an upper geometric tail. All midpoint estimates for $U$ are rounded up.
* On rank $k$ set $m=240$ and $t_i=(j_i+y_i)/m$, $0\le y_i\le1$. Use $j_i\ge m/10$ and sort the integers $j_i$. Write $d=m-\sum j_i$ so $\sum y_i=d$. Only $1\le d<k$ have positive volume. For bin multiplicities $n_l$ the ordering factor after $1/k!$ is $1/\prod_l n_l!$. The slice in $y_1,\ldots,y_{k-1}$ has volume
$$
       \frac{1}{(k-1)!}\sum_{j=0}^{d}(-1)^j{k\choose j}(d-j)^{k-1},
$$
by inclusion and exclusion of the upper faces. The numerators are the rows $(1),(1,1),(1,4,1),(1,11,11,1)$ used in the code. The centroid has all $y_i=d/k$. The density $1/\prod t_i$ is convex by log convexity, so its average is at least its value at the centroid. Including the scaling $m^{1-k}$ gives precisely the mass rounded down to multiples of $10^{-18}$ in `distribution`.
* Since every triple sum exceeds $1/4$, the scaled score is
$$
 mJ_{\mathbf t}(f_*)=m-\sum_i(m-4j_i-4y_i)_+
             +\sum_{i<j}(m-4j_i-4j_j-4y_i-4y_j)_+ .
$$
The single-coordinate terms are affine or zero by grid alignment. Keep each pair affine if its argument is nonnegative throughout the box. For a crossing pair use its interval from zero to the maximum at the lower corner. The affine part reaches its extrema by putting 1 on the $d$ smallest or largest slopes and 0 on the rest. This yields the interval in `distance`. Its distance from zero divided by $m$ is a lower bound for $|J|$, sufficient by (4).

The interval arithmetic uses lower bounds on both the density integral and the nonnegative test, with no sampling step. This proves (1).

## 3. The value at parity saturation

At fixed $\eta$, [Theorem 41](AllPrimeMultipliers.md) gives
$$
        \sum_{a\in\mathcal A_\eta}|X_a-(1-\mu(a))|/a=o_\eta(1)
$$
on a saturated sequence. Restricting $q>N^\eta$ costs only the boundary strip $N^{1-\eta}/3<a\le N^{1-\eta}$, of harmonic mass $O_\eta(1/L)$, by its unrestricted comparison. Square multiples cost a power saving. The individual bound of Theorem 46 gives $X_a\ll_\eta1$, so this comparison passes to the squares with the bounded weight $h^2$. A completed rank $k$ has $1-\mu(a)=1+(-1)^k$. We therefore need the even part of the norm of $J(f_*)$.

For smooth real $f$ there is a signed version of the isometry of Theorem 45:
$$
      \int (-1)^k J_{\mathbf t}(f)^2\,d\lambda
                       =-\int_0^1 f'(x)f'(1-x)\,dx.                 \tag{6}
$$
Indeed in its proof replace the exponential generating function at variable total mass by the one with negative exponent. For the two exponential tests of parameters $z,v>0$ the Laplace transform at $s$ becomes
$$
          \frac{s(s+z+v)}{(s+z)(s+v)}-1
                  =-\frac{zv}{(s+z)(s+v)}.
$$
At total 1 its inverse is $-zv\int_0^1 e^{-zx-v(1-x)}dx$. The Fourier inversion and absolute convergence bounds of that proof are unchanged by rank signs. Approximation in derivative norm extends (6) to the ramp by the unsigned isometry. Its right side is zero since the derivative is supported in $[0,1/4]$. Hence the squared norm 4 splits into two equal parts. The squared multiplier count is 4 on the even part and zero elsewhere, including rank 1. Taking the limits in that order gives $4\cdot2=8$, proving (2). $\square$
