# A full range of single multipliers and the actual rank laws forced by saturation

Use the central weight and notation of [Theorem 37](MovingRealShifts.md). For $0<\gamma,\delta<1$ take
$$
  \mathcal A=\{a\le N^{1-\delta}:\mu^2(a)=1,\ (a,N)=1,\ P^-(a)>N^\gamma\},
                      \qquad P^-(1)=+\infty .
$$
For $a\in\mathcal A$ put
$$
 C_a=\sum_{\substack{aq+p=N,\ q,p\ \mathrm{prime}\\(aq,N)=1}}
                    w(aq/N)^2\frac{\log q\log p}{L^2}.
$$
The prime $q$ can now be **smaller** than some or all of the factors of $a$. Different choices of $q$ in the same integer $aq$ are counted separately. Let $E_\tau$ be the weighted count of squarefree central unit pairs of the same rank parity with all factors $>N^\tau$, as in [Theorem 33](MarkedRigidity.md).

**Theorem 41 (unconditional inequality).** For every fixed $0<\tau<\min(\gamma,\delta/2)$,
$$
     \sum_{a\in\mathcal A}\left| C_a-\frac{1-\mu(a)}a M_w\right|
       \ll_{\gamma,\delta,w}
          M_w^{24/25} E_\tau^{1/25}+\tau^{.04} M_w+L^{-.002} M_w .   \tag{1}
$$
In particular the left side is $o(M_w)$ along the second alternative of [Theorem 30](ShiftRigidity.md), by taking $N$ to infinity before sending $\tau$ to zero. The exponent $1-\delta$ can be arbitrarily close to 1. The extension past [Corollary 40](ReciprocalEnergy.md#4-a-larger-range-of-genuine-prime-multipliers-on-both-sides) is for **one side** only. It works by keeping a genuine prime variable in the source of a convolution estimate at scale $N$.

We prove a separate asymptotic that uses no exceptional-sequence assumption. Write
$$
 A(r)=\sum_{d\mid r}\mu(d)\left(1-\frac{2\log d}{\log r}\right)_+,
 \qquad
 B_a=\sum_{\substack{q\ \mathrm{prime},\ r=N-aq\\(aq,N)=1\\
                        \mu^2(aq)=\mu^2(r)=1,\ aq\in I}}
                  w(aq/N)^2\frac{\log q}{L} A(r).
$$
Then for all large even $N$,
$$
             \sum_{a\in\mathcal A}|B_a-2M_w/a|
                       \ll_{\gamma,\delta,w} L^{-.002} M_w .         \tag{2}
$$
This is a signed score on $r$. Inequality (1) quantifies what is lost when one turns it into a prime count in the specified parity class.

## 1. Convolution in full-scale progressions

Use weights $|\lambda_a|\le1$ on $\mathcal A$ and put
$$
     b(n)=w(n/N)^2\sum_{\substack{aq=n,\ q\ {\rm prime}\\(q,N)=1}}
                            \lambda_a\log q/L .
$$
For $D\le N^{1/2}\exp(-\sqrt L/2)$ and each $B>0$,
$$
 \sum_{d\le D}\max_{(c,d)=1}
    \left|\sum_{n\equiv c\bmod d} b(n)
                -\frac1{\phi(d)}\sum_{(n,d)=1}b(n)\right|
                     \ll_{B,\gamma,\delta,w} NL^{-B}.                \tag{3}
$$
The case $a=1$ uses ordinary prime Bombieri–Vinogradov with partial summation. Prime powers cost $O(D\sqrt N L)$, and excluding $q\mid N$ costs $O(DL)$. For the other $a$ we give the full-scale argument explicitly. An earlier use of this principle on prime multipliers is [FullScaleConvolutionBV](../FullScaleConvolutionBV.md).

Use dyads $a\asymp X$, $q\asymp Y$ with $XY\asymp N$, $X\gg N^\gamma$, $Y\gg N^\delta$. Separate $w(aq/N)^2$ by ordinary Fourier inversion in $\log(aq/N)$, with a rapidly decreasing transform, twisting both sequences by $n^{it}$. Denote the resulting two sequences by $\alpha,\beta$ so $|\alpha|,|\beta|\le1$ and $\beta$ is supported on actual primes. Expand each error by nonprincipal characters. Writing $d=fr$ with $f>1$ the primitive conductor and using $1/\phi(fr)\ll L/(fr)$, the absolute total is bounded, up to a constant, by
$$
  L\sum_{r\le D}\frac1r\sum_{\substack{F\ {\rm dyadic}\\F\le D/r}}
          \frac1F\sum_{\substack{f\asymp F\\f>1}}\ \sum_{\chi\bmod f}^{*}
             \left|\sum_{(a,r)=1}\alpha_a\chi(a)\right|
             \left|\sum_{(q,r)=1}\beta_q\chi(q)\right| .              \tag{4}
$$
Enlarging the dyads at the upper boundary costs nothing. For $F\ge L^H$ apply Cauchy and the [multiplicative large sieve](https://kskedlaya.org/18.785/largesieve2.pdf) at fixed $r$. Including $1/F$, this costs
$$
        \ll\frac{\sqrt{(X+F^2)X(Y+F^2)Y}}F
        \ll N\left(F^{-1}+X^{-1/2}+Y^{-1/2}+F/\sqrt N\right).
$$
The large-sieve sequences include the restrictions at $r$ and are independent of $f$. For $F<L^H$ use prime Siegel–Walfisz and partial summation in the second factor, giving $O_{A,H,\delta}((1+|t|)Y L^{-A})$ for any fixed $A$. Removing primes dividing $Nr$ costs $O(L)$ and the conductor is nonprincipal. The first factor is $O(X)$. Choose $H$ large in terms of $B$, then $A$ large in terms of $B,H$. The harmonic sum in $r$, dyads and Fourier integration preserve (3).

Any fixed power of $\tau(d)$ is allowed as an additional weight on the left of (3), since $|b(n)|\ll_\delta1$ by the number of eligible prime divisors $q\gg N^\delta$. Thus each discrepancy is $\ll_\delta NL/d$, and Cauchy followed by the classical fixed divisor moments absorbs the extra multiplicities using (3) at higher precision. In the use of (3) the residue is $N\bmod d$ with $(d,N)=1$. For this residue one may also discard nonsquarefree $n$, which require $q\mid a$. There are $\ll_\gamma N^{1-\delta}$ such pairs. The total physical error from that deletion is $\ll N^{1-\delta+o(1)}$ by the divisor bound on $N-n$, and the principal error has only a harmonic loss.

## 2. A signed sum evaluated at its natural normalization

Put $T=L/2-\sqrt L$ and $A_T(r)=\sum_{d\mid r}\mu(d)(1-\log d/T)_+$. First replace $A$ by $A_T$ in $B_a$. Sum with arbitrary $\lambda_a$ as above. Open $\mu^2(r)$ over $v^2\mid r$ up to $v\le L^J$. For any desired fixed log saving, take $J$ sufficiently large: the number of integers with a discarded square divisor is $O(N/L^J)$, and Cauchy with fixed divisor moments handles all multiplicities. Use (3) for $[v^2,d]\le e^T L^{2J}$, absorbing the fixed divisor multiplicity. Moduli meeting $N$ do not occur on unit pairs. The reduced-residue principal for $m=[v^2,d]$ is
$$
      \frac{N\int w^2}{L\phi(m)}
                      \sum_{\substack{a\in\mathcal A\\(a,m)=1}}
                          \frac{\lambda_a}{a}
$$
up to arbitrary summed log precision. Indeed apply the ordinary prime number theorem to the $q$ interval at scale $N/a\gg N^\delta$. Exclusion of $q\mid mN$ costs $O(L)$ before dividing by $\phi(m)$, and $\sum_a1/a\ll_\gamma1$ by Mertens. The count of the marks is at most $N^{1-\delta}$.

For fixed $a$ the resulting constant is exactly the squarefree calculation in [Theorem 23, section 6](EvenPairTail.md#6-the-fixed-cutoff-with-unit-and-squarefree-restrictions), now excluding primes dividing $aN$. For clarity, write $d=u d_0$ with $u\mid\operatorname{rad}(v)$ and $(d_0,aNv)=1$ on the squarefree support of $\mu(d)$. By (13) there, for $(v,aN)=1$ the sum over $d$ contributes
$$
    \frac1{\phi(v^2)}
       \sum_{u\mid\operatorname{rad}(v)}\mu(u)
                         \left(\frac{\mathfrak S(aNv)}T+O_A(L^{-A})\right).
$$
Hence $v>1$ has zero main term. For $v=1$, $\mathfrak S(aN)/S=\prod_{\ell\mid a}(\ell-1)/(\ell-2)=1+O_\gamma(N^{-\gamma})$. Since $L/T=2+O(L^{-1/2})$, choosing the signs of the errors proves (2) with $A_T$ and error $O(M_w L^{-1/2})$.

## 3. Uniform passage to the central cutoff and the parity estimate

Write $\eta=\min(\gamma,\delta/2)$. On the physical support $P^-(n)>N^\eta$ for $n=aq$ once $N$ is large. There are $O_\delta(1)$ eligible choices of $q$ at each $n$. We need the following version of the absolute bound from [Theorem 23](EvenPairTail.md). For squarefree central unit pairs with $P^-(n)>N^\eta$ one has, for $A_*=A_T$ or $A$,
$$
     \sum_{n+r=N}1.03^{\omega(r)} |A_*(r)|\ll_\eta U_N,\qquad
     \sum_{\substack{n+r=N\\P^-(r)\le N^\sigma}}
                   1.03^{\omega(r)} |A_*(r)|
                                \ll_\eta \sigma^{.04} U_N.           \tag{7}
$$
The following are the details of the change of the first weight in that proof. In its sections 1–5 take the initial small constant there smaller than $\min(10^{-8},\eta/2)$. The $n$ side never splits, since none of its prime factors is small for that stopping scale. In the upper bound for that side retain just 1, with empty small product. One can even omit selecting its other factors, using $n$ itself as the one remaining rough variable. The pair sieve therefore uses only the one-split and no-split estimates of [section 2](EvenPairTail.md#2-a-count-when-both-sides-split), with the same two forbidden residues outside $N$. The other side, its selected factors, the integration of its signed small-prime differences and the Plancherel estimate are unchanged. In the rank summation the $n$ side has bounded rank $\le1/\eta$. The allowed exponent in the least-prime estimate exceeds $.04$, since $1.03\sqrt2+.04<1.5$. This proves (7).

To pass from $A_T$ to $A$, first discard $\omega(r)>.2\log L$ and $P^-(r)\le N^{L^{-.05}}$ by (7), at total cost $O_{\gamma,\delta,w}(M_w L^{-.002})$. The discarded rank cost uses $.2\log(1.03)>.002$. At most $O_\eta(U_N L^{.1})$ pairs remain by the ordinary two-root sieve, and the difference of the two scores at each $r$ is $O(2^{\omega(r)} L^{-1/2})$ by Lipschitz continuity of the positive part. The bounded multiplicity in $q$ is harmless. This proves (2) at the exact center.

Now $|A(r)|\le2^{\omega(r)}$, so (7) implies
$$
                      \sum |A(r)|^{25/24}\ll_\eta U_N
$$
because $2^{1/24}<1.03$. For $\mu(a)=-1$, $n=aq$ has even rank when squarefree. If $r$ has odd rank, complementary divisors give
$$
                     A(r)=\Lambda(r)/\log r={\bf1}_{r\ {\rm prime}}
$$
on squarefree $r$. For $r$ of even rank, bound the contribution with $P^-(r)\le N^\tau$ by (7). The rest belongs to the same-parity count $E_\tau$, so its weighted cost by Hölder with exponents $25/24,25$ is $O_{\eta,w}(M_w^{24/25}E_\tau^{1/25})$, including all eligible mark choices. Reinstating $\log r/L$ on primes costs $O(M_w/L)$ by the two-root sieve at a fixed small power. The deleted $q\mid a$ cases are negligible as before.

For $\mu(a)=1$, each genuine prime output with squarefree $aq$ is already in $E_\tau$. Its total cost is also $O_{\eta,w}(M_w)$ by the two-root sieve since $P^-(aq)>N^\eta$ and $r$ is prime. Interpolating these two bounds gives the same right side. Combine these facts with (2) to obtain (1).

## 4. A whole simplex of true prime-factor distributions

**Corollary 42.** Suppose along a sequence of even targets $E_\tau=o(M_w)$ for every fixed $\tau>0$. Fix an integer $k\ge1$. For squarefree $n$ of rank $k$ put $t_i=\log p_i/\log n$ for its prime factors. If $f$ is a continuous symmetric function compactly supported in the relative interior of the simplex $\sum t_i=1$, $t_i>0$, then
$$
 \lim_N\frac1{M_w}
    \sum_{\substack{n+p=N,\ (n,N)=1,\ p\ {\rm prime}\\
                          \mu^2(n)=1,\ \omega(n)=k}}
       w(n/N)^2 f(t_1,\ldots,t_k)
        = (1+(-1)^k)
                     \int_{\sum t_i=1}\frac{f(\mathbf t)}
                      {k!\, t_1\cdots t_k}\,dt_1\cdots dt_{k-1}.      \tag{8}
$$
Use unit mass for the singleton simplex. In particular, for $0<u<v<1/2$ the total weight of genuine representations $N=p+q_1q_2$ with $q_1<q_2$ primes and $u<\log q_1/\log(q_1q_2)<v$, in the same range and with the same unit restriction, must be
$$
              \left(2\log\frac{v(1-u)}{u(1-v)}+o(1)\right)M_w.       \tag{9}
$$
The factor 2 applies even to intervals very close to half, as long as their endpoints are fixed. Equation (8) treats each fixed rank at the sparse $N S/L^2$ scale. Convergence of ranked factors for a typical prime complement on the larger $N/L$ scale would not give (8).

**Proof.** Choose $\gamma,\delta$ sufficiently small for the support of $f$ to leave a fixed margin in both constraints in $\mathcal A$, no matter which of the $k$ prime factors is singled out as $q$. For each $a$ of rank $k-1$ multiply $C_a$ by $f$ evaluated on the $k-1$ logarithms of its factors divided by $L$, with last coordinate $1-T_a$. Extend $f$ by zero near the faces. The logarithms on an actual row differ from these coordinates by $O_k(1/L)$. The sum over all choices of $q$ uses $\sum_{q\mid n}\log q/L=\log n/L=1+O(1/L)$, and the other prime weight is also $1+O(1/L)$. The support is away from the faces, so the total cost of these changes is $o(M_w)$ by uniform continuity and the fixed-power two-root upper sieve. The rows with $q\mid a$ are negligible. Apply (1) and then let $\tau$ tend to zero. The main sum is a product of prime harmonic sums. Removing primes dividing $N$ and excluding repeated primes costs $o(1)$ in that sum. By Mertens and approximation by rectangles, its limit is
$$
         \frac{1+(-1)^k}{(k-1)!}
                      \int \frac{f(\mathbf t)}{t_1\cdots t_{k-1}}
                                            \,dt_1\cdots dt_{k-1}.
$$
Symmetry allows replacing the additional numerator $t_k$ over the full denominator by $1/k$. This proves (8). By continuous upper and lower approximation away from the faces one may use regions with boundary of zero simplex measure. For $k=2$ the integral of $dt/(t(1-t))$ gives (9).

An upper bound strictly below (9) on any such fixed interval, or a lower bound of positive relative size for a compact region of any odd rank, would rule out saturation. This would still leave the other alternative in [Theorem 30](ShiftRigidity.md). These statements are deductions from the saturation hypothesis, not measured asymptotics for every target.
