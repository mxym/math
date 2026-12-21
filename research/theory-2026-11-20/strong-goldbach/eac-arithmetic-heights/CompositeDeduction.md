# A strict deduction from the upper bound on weighted four-prime coincidences

Use [Theorem 47](FiniteFourPrime.md), in particular its finite statistic $R_\eta$, the weights $h(a)=J_{\mathbf t(a)}((1-4u)_+)$ and the successive error notation $o_*(1)$. Here $M=SN\int W/L^2$, $W=w^2$, $S=\mathfrak S(N)$ and $L=\log N$. All interval endpoints below are fixed decimal rationals.

**Theorem 49.** At all large even targets,
$$
                  R_\eta+g_N^2\le 15.99336+o_*(1).                  \tag{1}
$$
The threshold in criterion (3) of Theorem 47 is still $16/3$. The improvement in (1) comes from showing that certain actual composite complements must contribute to a square which also contains the prime count. To control cancellation in the square, we count the exceptional factor patterns in the opposite direction. All first-factor sizes in $\mathcal A_\eta$ are retained.

## 1. A marked lower bound on the prime source

Write $n=aq$, $r=N-n$. In all source sums take $a\in\mathcal A_\eta$, $q>N^\eta$ prime, $(q,a)=1$, $(n,N)=1$, $n\in I$. Thus $n$ is squarefree. Define
$$
  [b,F]=\frac1M\sum_{a,q} b_a W(aq/N)\frac{\log q}L F(r),
  \qquad b_a=h(a)^2\min(X_a,4).
$$
This notation is local to this proof. We have
$$
   \sum_a b_a/a=4+o_*(1),\qquad
   [b,{\bf1}_{\rm prime}\log r/L]=R_\eta+g_N^2+o_*(1).              \tag{2}
$$
Indeed (6)–(8) of Theorem 47 allow clipping at 4 with error $o_\eta(1)$ for either sum, since $h,X_a$ are bounded at fixed $\eta$. The diagonal in the second moment is negligible as there. Here $o_\eta(1)$ means convergence as $N\to\infty$ at fixed $\eta$.

Take the following bank of integers $r$:
$$
 \mathcal T:\quad r=\ell m,\quad \ell\ \text{prime},\quad
 x=\log\ell/L\in[.01,.1],\qquad P^-(m)\ge N^{z(x)},\qquad
                         z(x)=1/4-2x/3 .
$$
The mark $\ell$ is unique since $z\ge11/60>.1$. We take only squarefree $r$ in the bank. Write $\psi(x)=16x^2/9$. Then
$$
       [b,\psi(x){\bf1}_{\mathcal T}]\ge
         4\int_{.01}^{.1}\psi(x)d(x)\,\frac{dx}x-o_*(1),\qquad
       d(x)=\frac2{1/2-x}\log\frac{1/2-x-z(x)}{z(x)}.                 \tag{3}
$$

To justify this, use the full-scale convolution estimate of [Theorem 41](AllPrimeMultipliers.md#1-convolution-in-full-scale-progressions) on $aq$ with the bounded (for fixed $\eta$) source weights $b_a$. The sharp lower truncation of $q$ is allowed by imposing it on the prime sequence on each dyad in that proof. For $a=1$ ordinary prime Bombieri–Vinogradov suffices. The exclusion $q\mid a$ has power-saving cost in the physical and principal terms by the square-multiple estimate there. For a fixed mark $\ell\nmid N$, sieve $r/\ell$ by the lower linear sieve with level $D/\ell$, $D=N^{1/2}\exp(-\sqrt L)$, and sifting limit $N^{z(x)}$. One can omit $\ell$ in the sieve and remove nonsquarefree $r$ afterwards. Indeed even the whole contribution from $r$ with a repeated prime $\ge N^{.01}$ is negligible by counting square multiples. The moduli $\ell d\le D$ have only divisor multiplicity as $\ell$ varies. All densities are for reduced progressions. Marks dividing $N$ do not occur.

The principal at each $a$ with $(a,\ell)=1$ gains $1/(\ell-1)$ and the remaining local densities are $1/(p-1)$ away from $aN\ell$ and zero on it. The survival product is $(1+o_\eta(1))S e^{-\gamma_E}/(z(x)L)$ by Mertens, uniformly on the indicated interval. Excluding primes of the physical modulus from the source prime sum has negligible summed cost as in Theorem 47, section 1. The truncation of $q$ only changes the full principal $\frac{N\int W}{aL}$ near $N^{1-\eta}/3<a\le N^{1-\eta}$, of harmonic mass $O_\eta(1/L)$ on this rough set. Excluding marking primes dividing $aN$ costs $o_\eta(1)$ in the harmonic mark sum. The ratio $s=(1/2-x)/z(x)$ is in a compact subinterval of $(2,4)$. Hence the [linear sieve lower function](MultiplierChen.md#3-a-directed-evaluation) contributes
$$
          \frac{e^{-\gamma_E}}{z(x)} f(s)
                    =\frac{2}{1/2-x}\log(s-1)=d(x).
$$
The vanishing change from the $\exp(-\sqrt L)$ reserve has no effect. Prime harmonic summation and (2) prove (3).

## 2. When can the quarter-cutoff weight be small?

Use $J_*(r)=\sum_{d\mid r}\mu(d)(1-4\log d/L)_+$. On $\mathcal T$ write $v_i$ for the logarithms divided by $L$ of the prime factors of $m$. Every pair of these has sum above $1/4$ and $x+v_i>1/4$. Thus **exactly**
$$
             J_*(r)=4\left(x-\sum_i(1/4-v_i)_+\right).               \tag{4}
$$
Call a coordinate in the interval $[z(x),1/4]$ a marked coordinate of $m$ and put $y_i=1/4-v_i$ there. Each $0\le y_i\le 2x/3$. Define the exceptional subbank $\mathcal E$ by either of the following conditions.

* There are two marked coordinates with $y_i+y_j\ge2x/3$.
* There are three marked coordinates such that every pair among the three has sum of deviations less than $2x/3$.

Outside $\mathcal E$ the total deviation is at most $2x/3$, so (4) gives $J_*(r)^2\ge\psi(x)$ on $\mathcal T\setminus\mathcal E$.

We bound the logarithmic simplex mass of the exceptional patterns with the factor $dx/x$ for $\ell$ removed. Use the measures of [Proposition 34](ProfileModels.md) at residual total $1-x$. Denote this exceptional mass by $V(x)$. We claim
$$
                             V(x)\le15x^2 .                          \tag{5}
$$
Choose the two marked coordinates of the first case without order. The remaining total $t$ is in $[1/2-x,1/2+x/3]\subset[.4,8/15]$. It is less than $3z(x)$, so there are one or two remaining coordinates, of combined density
$$
  \frac1t\left(1+\max\left(0,\log\frac{t-z(x)}{z(x)}\right)\right)
       \le \frac52(1+\log(21/11))<4.125.
$$
Here the two-coordinate term is obtained by integrating $du/(2u(t-u))$ over $[z,t-z]$ if nonempty. The allowed triangle of the two deviations has area $(2x/3)^2/2$. Including $1/2!$ and $1/v_i\le60/11$, its contribution is at most $4.125(40/11)^2 x^2/4$.

For the second case choose an unordered triple. The remaining total is positive, at most $1/4+x<2z(x)$ by $x\le.1$. Thus at most one coordinate is possible, of density at most $60/11$ whenever eligible. The volume in the unit cube with every pair sum below one is $1/4$, by adding the cube of side $1/2$ and $3\int_{1/2}^{1}(1-u)^2du$. Scaling the deviations and including $1/3!$ gives at most $(40/11)^3 x^3(60/11)/24$. The sum of the two bounds is less than $15x^2$, proving (5). Overcounting in either choice is harmless.

## 3. Switching only the exceptional patterns

We need two bounds,
$$
 \begin{split}
   [b,S_g^2]&\le4\int_0^1 g'(u)^2\,du+o_*(1),\\
   [b,\psi(x){\bf1}_{\mathcal E}]&\le
               16\int_{.01}^{.1}\psi(x)V(x)\,\frac{dx}x+o_*(1).      \tag{6}
 \end{split}
$$
Here $g(0)=1$ is smooth with strict upper support below $1/4$. For the first inequality use the convolution progression estimate from section 1 with the divisor expansion of $S_g^2$. The principal evaluated at each $a$ is the harmonic square calculation (9) of Theorem 47, with excluded primes those of $aN$. It has the same leading factor since $\mathfrak S(aN)/S=1+o_\eta(1)$. The bound $\sum b_a/a=4+o_*(1)$ gives the claim. The output truncation of $q$ may also be dropped by positivity for this upper bound.

For the second inequality first use $b_a\le4h(a)^2$. For fixed $\eta$ on the rough squarefree source, $h(a)=J_*(n)+O_\eta(1/L)$ uniformly, since only the last coordinate differs from the actual log by $O(1/L)$. Summing $\log q/L$ over the prime factors of $n$ gives $\log n/L\le1$. There are $O_\eta(M)$ candidate pairs by the elementary two-root upper sieve at $N^{\min(\eta,.01)}$, so the error here tends to zero. We obtain
$$
    [b,\psi(x){\bf1}_{\mathcal E}]
         \le\frac4M\sum_{r\in\mathcal E}^{\prime} W(n/N)\psi(x)J_*(n)^2
                 +o_\eta(1),
$$
where the prime on the sum retains the squarefree, unit and $N^\eta$-rough conditions on $n=N-r$. For fixed $\eta$, replace $J_*(n)$ by $S_g(n)$ as $g$ tends uniformly to $(1-4u)_+$ with convergence of derivatives in $L^2[0,1]$. The error in the normalized sum is $O_\eta(\|g-(1-4u)_+\|_\infty)$ for this approximating family, by bounded rank and the same upper sieve. Now drop all restrictions on $n$ except the unit and interval conditions by positivity.

Use $r$ from the exceptional bank as source. Its weighted mass satisfies
$$
   \sum_{\substack{r\in\mathcal E\cap I\\(r,N)=1}}W(1-r/N)\psi(x)
       =\frac{N\int W}L\left(\int_{.01}^{.1}\psi(x)V(x)\,\frac{dx}x
                              +o(1)\right).                          \tag{7}
$$
This follows by the prime number theorem on the final prime and harmonic integration on the others, with the unordered factorials for the residual factors of $m$. Every factor exceeds or equals $N^{.01}$. Square factors and primes of $N$ have negligible cost. The defining inequalities give finitely many regions with boundary of measure zero on each simplex of positive dimension. To see this directly, eliminate the last exponent by the sum constraint. The linear boundaries for one, two or three selected coordinates are proper hyperplanes, and the exceptional bank always has a residual factor after the relevant choice of coordinates.

For clarity, this source admits a Bombieri–Vinogradov estimate for the required moduli $d\le N^{2\theta}$ with $\theta<1/4$, residue $N\bmod d$, to any fixed log precision. Split the prime variables into boxes of relative mesh $L^{-C}$, with $C$ fixed sufficiently large in terms of that precision. Order the factors, resolving the two cases by their union to avoid multiplicities. On full boxes group all but one factor into a bounded-multiplicity sequence and keep one genuine prime for small conductors. Both lengths are polynomial. Apply [the full-scale convolution proof](AllPrimeMultipliers.md#1-convolution-in-full-scale-progressions) on each such box and use prime Siegel–Walfisz with partial summation on the last variable. The continuous weights can be separated by Fourier inversion in the logarithm of the product, keeping $\psi$ on the marked prime. The number of boxes is a fixed log power, so higher precision absorbs it. Boxes hitting a boundary cost $O(N L^{-C+O(1)}+N^{1-.01} L^{O(1)})$ even by integer counting: in one variable with nonzero coefficient the logarithm lies in an interval of length $O(L^{-C})$ with the others fixed. Sum the resulting length plus one over the other factors by harmonic bounds and the minimum size of the chosen factor. For the total progression error these counts have only divisor weights of $N-r$ and harmonic losses, handled by Cauchy and the fixed divisor moments. This also handles ordering boundaries and discarded prime divisors of $N$. The reduced principal can use the full mass in (7), as the moduli sharing any prime of $r$ have weighted harmonic mass $O(N^{-.01}L^{O(1)})$.

Now expand $S_g(n)^2$, with divisor coefficients bounded by a fixed divisor power. The principal is (7) multiplied by $(S/L)(\int g'^2+o(1))$, using Theorem 47 once again. First take the upper limit in $N$, then let $g$ approach the ramp **at fixed $\eta$**. This proves the second inequality of (6) since $\int g'^2\to4$. In particular no distribution estimate at the square-root endpoint on the switched source is needed.

## 4. The numerical saving

On primes $S_g(r)^2=1$. On $\mathcal T\setminus\mathcal E$ its value is at least $\psi(x)-O(\|g-(1-4u)_+\|_\infty)$ by (4) and bounded rank. The bank mass $[b,{\bf1}_{\mathcal T}]$ is bounded in the successive limits by the upper linear sieve on the original convolution source, sifting $r$ at any fixed small power below $.01$ and using (2). The implied constant is independent of the approximation to the ramp. Hence (2), (3) and (6), followed by that approximation, give
$$
 R_\eta+g_N^2\le 16-
       4\int_{.01}^{.1}\psi(x)\big(d(x)-4V(x)\big)\frac{dx}x+o_*(1).
$$
Since $\log((1+u)/(1-u))\ge2u$ for $0\le u<1$,
$$
 d(x)\ge\frac{16x}{3(1-2x)^2}\ge\frac{16x}3(1+4x+12x^2).
$$
By (5) the integral without the prefactor 4 is therefore at least
$$
  \frac{16}9\left[\frac{16}9x^3+
                   \frac{64/3-60}{4}x^4+\frac{64}5 x^5\right]_{.01}^{.1}
                         >.00166 .
$$
This proves (1). $\square$

The saving uses only the displayed range of least factors. The factor 4 in front of $V(x)$ inside the integral reflects the cost of clipping $X_a$ in the switch. Ignoring it would overstate the deduction.
