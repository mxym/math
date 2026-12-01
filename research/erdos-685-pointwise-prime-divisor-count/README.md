# A pointwise range for Erdős Problem 685

**Status:** Proof note, internally checked; not externally refereed. The first range below is unconditional. The stronger second range assumes RH. Neither proves the full conjecture.

Write $\omega(a)$ for the number of **distinct** prime divisors of $a$. Erdős asked for the asymptotic $\omega(\binom nk)\sim k\sum_{k<p<n}1/p$ in a wide polynomial range, and possibly even when $k$ is a power of $\log n$. See the original [Erdős paper, printed p. 77](https://www.renyi.hu/~p_erdos/1979-23.pdf#page=7) and [problem 685](https://www.erdosproblems.com/685).

**Theorem.** For every fixed $\epsilon>0$,

$$
\omega\!\left(\binom nk\right)
=(1+o_\epsilon(1))\,k\sum_{k<p<n}\frac1p
\tag{1}
$$

uniformly for all integer $k$ with $n^{3/5+\epsilon}\le k\le n^{1-\epsilon}$. Under the Riemann hypothesis the same conclusion holds throughout $n^{1/2+\epsilon}\le k\le n^{1-\epsilon}$. If the range is empty the assertion is vacuous. The result is pointwise in $n$ with no exceptional set.

The key is to count through the integer quotients of the primes larger than $k$. Their intervals in the prime variable do not overlap, which allows an exceptional-*measure* short-interval result to imply a pointwise asymptotic for the sum. An all-interval prime number theorem at exponent $17/30$ instead, applied directly to every quotient, would only give the unconditional range with lower exponent $30/43$ (with a fixed margin).

## 1. The quotient windows

Put

$$
a_m=\frac{n-k}{m},\qquad b_m=\frac nm,\qquad H_m=b_m-a_m=\frac km,
\qquad M=\lfloor n/k\rfloor-1.
$$

For $p>k$, the denominator $k!$ of $\binom nk$ contributes no $p$, and there is at most one multiple of $p$ in the length-$k$ numerator interval $(n-k,n]$. Thus each qualifying prime occurs in exactly one quotient window $(a_m,b_m]$, with $m\le\lfloor n/k\rfloor$. For $1\le m\le M$ the entire window is at or above $k$; the open left endpoint excludes $k$ even if it is met. Moreover

$$
a_m\ge b_{m+1}\quad\text{if }m\le n/k-1.
\tag{2}
$$

The final possible window contributes at most $O(k^2/n+1)=o(k)$ even if every available integer there is counted. Primes at most $k$ contribute at most $\pi(k)=o(k)$ in the stated ranges.

Write $\Psi(x)=\sum_{j\le x}\Lambda(j)$ for the von Mangoldt summatory function. With (2), the total weight of higher prime powers in the full windows is $O(\sqrt n(\log n)^2)=o(k)$ in either range. Also every prime number in $(a_m,b_m]$ has logarithm $\log b_m+O(k/n)$, with $\log b_m\ge\log k$. Therefore it suffices to establish

$$
\sum_{m\le M}
\frac{\Psi(b_m)-\Psi(a_m)-H_m}{\log b_m}=o_\epsilon(k).
\tag{3}
$$

For the log-weight replacement, the intervals are disjoint and contain at most $\sum_{m\le M}(H_m+1)=O(k\log n+M)$ integers; here $M=O(n/k)$ and $k>n^{1/2+\epsilon}$. The resulting error in the prime count is $o(k)$, as is the divided prime-power weight. The main term in (3) is

$$
k\sum_{m\le M}\frac1{m\log(n/m)}
=k\log\!\left(\frac{\log n}{\log k}\right)+o(k).
\tag{4}
$$

Indeed the summand is decreasing on this range, so integral comparison costs $O(1/\log n)$ before multiplying by $k$, and $n/M=k(1+O(k/n))$. By Mertens' reciprocal-prime theorem, (4) equals $k\sum_{k<p<n}1/p+o(k)$. The ratio $\log n/\log k$ is at least $1/(1-\epsilon)$, so this main term is bounded below by a positive multiple of $k$.

## 2. From exceptional measure to a fixed row of binomial coefficients

For fixed $0<\beta<1$, let $\mu(\beta)$ be the exceptional exponent with the convention of [Gafni–Tao, Definition 1.1](https://arxiv.org/pdf/2505.24017#page=4): for every fixed $\delta>0$ and $\zeta>0$ the set of real $x\in[Y,2Y]$ with

$$
\left|\frac{\Psi(x+x^\beta)-\Psi(x)}{x^\beta}-1\right|\ge\delta
\tag{5}
$$

has measure $O_{\beta,\delta,\zeta}(Y^{\mu(\beta)+\zeta})$ whenever $\mu(\beta)$ is finite. The convention $\mu(\beta)=-\infty$ in a pointwise short-interval range means that (5) is empty for all large $Y$.

Here is the elementary transfer to windows of a varying, longer length. Take $I=(a,a+H]$ with $a,a+H$ comparable to $Y$, with $H\ge Y^{\beta+\xi}$ for some fixed $\xi>0$. Then

$$
\int_a^{a+H}\frac{\Psi(x+x^\beta)-\Psi(x)}{x^\beta}\,dx
=\Psi(a+H)-\Psi(a)
+O_\beta\!\left(Y^\beta\log Y + H Y^{\beta-1}\log Y\right).
\tag{6}
$$

To see this, exchange the sum over integers with the integral. An integer $j$ in the interior contributes the integral of $x^{-\beta}$ from the root of $x+x^\beta=j$ up to $j$. Since $j-x=x^\beta$ at the lower endpoint, this integral equals $1+O_\beta(Y^{\beta-1})$. Deviations from the full kernel arise only for integers in strips of width $O_\beta(Y^\beta)$ at the two endpoints (including a possible strip beyond the right endpoint), and their aggregate weight is bounded using $\Lambda(j)\ll\log Y$. Each kernel has uniformly bounded integral. This proves (6). Both errors are $o(H)$ in the stated range.

If $|\Psi(a+H)-\Psi(a)-H|\ge\delta H$, then for sufficiently large $Y$, (6) shows that at least $\gg_{\beta,\delta} H/\log Y$ points of $I$ satisfy (5) with tolerance $\delta/4$. Indeed the integrated discrepancy has absolute value at least $\delta H/2$, whereas every integrand discrepancy is $O_\beta(\log Y)$ and those away from (5) contribute at most $\delta H/4$ in absolute value. Consequently for a collection of **disjoint** anomalous longer windows at the same scale, the sum of their lengths is

$$
O_{\beta,\delta,\xi,\zeta}\!\left((\log Y)Y^{\mu(\beta)+\zeta}\right).
\tag{7}
$$

The estimate allows their starts in $[Y/2,2Y]$ by splitting this interval into two dyadic pieces. If (5) is eventually empty there cannot be any such anomalous longer windows.

For application to (3), put $\theta=\log k/\log n$ and $d=1-\theta$. Group the windows by dyadic scales $Y$ with $Y\le b_m<2Y$, and put $u=\log Y/\log n$ within each group. Here $u\ge\theta-O(1/\log n)$, $u\le1$, $a_m\ge Y/2$, and

$$
Y^\gamma\le H_m<2Y^\gamma,\qquad \gamma=1-d/u.
\tag{8}
$$

The two cases to be used are

| Case | Exceptional bound on the lower interval range | Pointwise range |
|---|---|---|
| Unconditional | $\mu(\beta)\le\frac32(1-\beta)$ for $1/3<\beta\le17/30$ | $\beta>17/30$ |
| RH | $\mu(\beta)\le1-\beta$ for $0<\beta\le1/2$ | $\beta>1/2$ |

The unconditional bound is checked in §3. The unconditional pointwise range is [Guth–Maynard, Theorem 1.2 and §13.2](https://arxiv.org/pdf/2405.20552), or Gafni–Tao, Theorem 1.1(i), with their global density exponent $30/13$. For the RH row see Gafni–Tao, Lemma 1.1(ii) and Theorem 1.1(i).

In the unconditional case take $\theta\ge3/5+\epsilon$. Then $\gamma$ stays a fixed positive distance above $1/3$, uniformly in all groups, for all sufficiently large $n$. Under RH, $\theta\ge1/2+\epsilon$ puts $\gamma$ a fixed positive distance above zero. In either case $\gamma\le1-\epsilon$. Choose a sufficiently fine finite grid of fixed exponents $\beta$, with some exponents on each side of the relevant pointwise threshold. For each $\gamma$ choose a grid point $\beta$ with $g\le\gamma-\beta\le2g$ for some fixed sufficiently small $g=g(\epsilon)>0$, with $\beta>1/3$ or $\beta>0$, respectively. This ensures the uniform margin $\xi=g$ in (6). Taking the pointwise result where applicable, the other exponents satisfy

$$
u(\mu(\beta)+\zeta)
\le c\,d+2cg+\zeta,\qquad
c=\begin{cases}3/2&\text{unconditionally},\\1&\text{on RH}.\end{cases}
$$

There is fixed slack because $\theta-cd=(1+c)\theta-c\ge(1+c)\epsilon$, so fix $g,\zeta$ small enough that the right side is at most $\theta-\kappa$ for some $\kappa=\kappa(\epsilon)>0$. The grid and bound are independent of $n,k$. By (2), (7) and summing $O(\log n)$ scales, the total lengths of all windows whose discrepancy is larger than $\delta H_m$ are $O_{\epsilon,\delta}(n^{\theta-\kappa}(\log n)^2)$. Their contribution to the left side of (3) is $o(k)$, because $\Psi(b_m)-\Psi(a_m)\ll(H_m+1)\log n$ and $H_m$ is uniformly at least a fixed power of $n$. The remaining windows contribute at most $\delta\sum H_m/\log b_m=O_\epsilon(\delta k)$. For every fixed $\delta>0$ the bounds are uniform in $k$; now let $\delta$ decrease to zero. This proves (3) and hence (1).

## 3. Checking the unconditional exceptional line

This section proves the needed numerical consequence of the existing zero-density and additive-energy estimates; it asserts no new zero-density estimate. Let $A(\sigma),A^*(\sigma)$ be Gafni–Tao's zero-density and energy exponents, and set $t=1-\beta$. By their [Theorem 1.3](https://arxiv.org/pdf/2505.24017#page=6), after dividing by $t$, the bound is the infimum as $\lambda\downarrow0$ of the supremum, over $A(\sigma)\ge1/t-\lambda$, of the lesser of

$$
B_2=(1-\sigma)A(\sigma)+\frac{2\sigma-1}{t},\qquad
B_4=(1-\sigma)A^*(\sigma)+\frac{4\sigma-3}{t}.
\tag{9}
$$

We prove the upper bound $3/2$ for this infimum for $13/30\le t<2/3$. The endpoint $t=2/3$ is not needed. All input estimates below are from their Tables 1–2 or the explicit classical formulae listed in their §3. For $\sigma\le1/2$, $B_2\le1$ because $(1-\sigma)A(\sigma)=1$.

**Case $1/2\le t<2/3$.**

* For $1/2\le\sigma\le7/10$, Ingham gives $B_2\le3(1-\sigma)/(2-\sigma)+4\sigma-2$. This is increasing, with endpoint value $97/65<3/2$.
* For $7/10\le\sigma\le3/4$, first suppose $t\le53/100$. The classical Heath-Brown energy bound gives
  $B_4\le(18-19\sigma)/(4-2\sigma)+(4\sigma-3)/t$.
  Its derivative is $-40/(4-2\sigma)^2+4/t>0$ on this rectangle, and its endpoint value is $3/2$. If $53/100\le t<2/3$, use Guth–Maynard:
  $B_2\le15(1-\sigma)/(3+5\sigma)+(2\sigma-1)/t$.
  Its derivative is $-120/(3+5\sigma)^2+2/t>0$, with endpoint at most $5/9+50/53<3/2$.
* For $3/4\le\sigma\le4/5$, the classical Heath-Brown bound gives
  $B_4\le12(1-\sigma)/(4\sigma-1)+8\sigma-6$ (where the endpoint $\sigma=3/4$ uses the preceding case). The right side is convex, with endpoint values $3/2$ and $82/55$.
* Table 1 gives $A(\sigma)\le 3/(2\sigma)$ on $[4/5,9/10]$ and $A(\sigma)\le3/2$ on $[9/10,1)$. For the first interval, the listed $\frac3{2\sigma}$, $\frac3{10\sigma-7}$, $\frac{24}{30\sigma-11}$ assemble this bound since the last two are at most $\frac3{2\sigma}$ there. For the second interval the rational bounds decrease on each listed piece and their values at left endpoints are at most $3/2$; on the final infinite family of Pintz pieces with integer $j\ge6$, the listed bound is at most $3/(j-1)\le3/5$. The second interval is thus ineligible for sufficiently small $\lambda$ since $1/t>3/2$. In the first interval eligibility implies $\sigma\le(3/2)/(1/t-\lambda)$. The bound
  $B_2\le3(1-\sigma)/(2\sigma)+(2\sigma-1)/t$
  is increasing there, and at $\sigma=(3/2)t$ its expression is $3/2$. Allowing the $O_t(\lambda)$ slack change costs $O_t(\lambda)$; when $(3/2)t<4/5$ the interval is ineligible for small enough $\lambda$. This gives the claimed bound upon taking $\lambda\downarrow0$.

**Case $13/30\le t<1/2$.** Jutila's bound $A(\sigma)\le2$ for $\sigma>11/14$ excludes that range for sufficiently small $\lambda$. On $[1/2,2/3]$ and $[2/3,3/4]$ use the respective classical Heath-Brown bounds $(1-\sigma)A^*(\sigma)\le (10-11\sigma)/(2-\sigma)$ and $(18-19\sigma)/(4-2\sigma)$. Since $4\sigma-3\le0$, it suffices to plug in $t=1/2$; each resulting $B_4$ bound is increasing and the respective maxima are $4/3$ and $3/2$.

For the last range, define $J(\sigma)=(1-\sigma)A^*(\sigma)$. This is nonincreasing, since the set of zero quadruples is nested as $\sigma$ increases. The following four fixed evaluations from Table 2 suffice. They all use the Tao–Trudgian–Yang bounds. A row bounds $B_4$ over the stated closed interval by its entry in the last column, by monotonicity of $J$ and $1/t\le30/13$.

| Interval $[s,s']$ | Bound for $J(s)$ | Bound for $B_4$ |
|---|---:|---:|
| $[3/4,19/25]$ | $25/18$ | $1733/1170<3/2$ |
| $[19/25,77/100]$ | $89/68$ | $6601/4420<3/2$ |
| $[77/100,39/50]$ | $1685/1402$ | $134761/91130<3/2$ |
| $[39/50,11/14]$ | $298/265$ | $35068/24115<3/2$ |

For reference, the first two evaluations use $J(s)\le5(18-19s)/(2(5s+3))$, the third uses $5(18-19s)/(2(13s-3))$, and the fourth uses $4(10-9s)/(5(4s-1))$. This completes the certificate for (9). In particular no disputed extension of Bazzanella's formula below $\beta=1/2$ is used.

## Scope, sources, and checks

* P. Erdős, *Some unconventional problems in number theory*, Acta Math. Acad. Sci. Hungar. 33 (1979), 71–80, [p. 77](https://www.renyi.hu/~p_erdos/1979-23.pdf#page=7), states the conjectural count and its possible logarithmic range, as distinct from the small-prime-part question (problem 684).
* A. Gafni and T. Tao, [On the number of exceptional intervals to the prime number theorem in short intervals](https://doi.org/10.2140/ent.2026.5.221), Essential Number Theory 5 (2026), 221–241. The displayed theorem/section/table labels in this note follow their [open manuscript](https://arxiv.org/pdf/2505.24017). See its Table 1 for the original zero-density attributions and Table 2 for the zero-energy attributions. The exceptional-set estimates are their framework; the use of the disjoint quotient windows is the separate step here.
* L. Guth and J. Maynard, [New large value estimates for Dirichlet polynomials](https://arxiv.org/abs/2405.20552), Theorem 1.2, Corollary 1.3 and §13.2, supply the unconditional pointwise short-interval input.
* Nearby work includes Erdős's [1976 article on distinct prime factors of binomial coefficients](https://www.renyi.hu/~p_erdos/1976-29.pdf), the small-prime-part normal-order study [arXiv:2606.08216](https://arxiv.org/abs/2606.08216), and a separate [2026 preprint on an almost-all claim](https://www.researchgate.net/publication/409214012_A_Definitive_Erdos-Kac_Law_for_Distinct_Prime_Divisors_of_Binomial_Coefficients). The latter two are not inputs here and their formulations are not pointwise in the stated $n,k$ range. No priority claim is made.
* As finite checks, the quotient identity and uniqueness were compared directly with the exact binomial coefficient for 24,090 pairs $(n,k)$ with $2\le n\le220$ and $1\le k<n$, covering 123,221 quotient windows. All bounds in the displayed rational certificate were also checked in exact arithmetic. These checks do not replace the limiting proof.

In particular this does not establish (1) below the stated fixed polynomial cutoffs, at the threshold endpoints, or in the logarithmic range. The results concern counts and their asymptotics.
