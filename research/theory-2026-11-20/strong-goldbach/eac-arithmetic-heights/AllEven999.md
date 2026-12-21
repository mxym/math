# Reducing the all-even factor exponent to 999/1000

Write $D_b(N)$ for the number of distinct primes $p$ for which $N=p+rq$, with $q$ prime and either $r=1$ or $r$ prime satisfying $r\le q^b$. Put
$$
 L=\log N,\quad C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right),
 \quad C_N=C_2\prod_{\ell>2,\ \ell\mid N}\frac{\ell-1}{\ell-2},\qquad
 H_N=C_NN/L^2.
$$
Products indexed by $\ell$ are over primes.

**Proposition 64 (conditional on the inputs in `1).** For $b=999/1000$ and every even $N\ge4$,
$$
 D_b(N)>0,\qquad D_b(N)>.0002 H_N\quad\text{if }L\ge42.83.
$$
In particular a failure of binary Goldbach at such an $N$ would force more than $.0002H_N$ distinct representations by a prime and two primes with the smaller factor at most the $.999$ power of the larger one. The result leaves the possibility that **all** these representations have $r>1$. In comparison [Guo, Li, Luo, Shen and Yan, `4](https://arxiv.org/pdf/2612.04463#page=35) use $b=.9996$. The scope here differs from the sufficiently large result in [Proposition 62](PairRegroup.md).

## 1. Precise inputs

Use GRH in the form specified in [Proposition 63](FirstPowerKernel.md). The numerical lower inputs below are taken from the [Li–Shen preprint](https://zenodo.org/records/24603388), the [pinned Section 4 calculations](https://github.com/Our-Proof/The-global-1-plus-2-Goldbach-conjecture/tree/fb0c54a25b251d41b5799a687e4920c2fd193f14/section-4) and the [public all-even supplement of Guo et al.](https://github.com/Nero-17/goldbach-below-two). We take these **component estimates** as hypotheses. The checker does not recompute the original distribution estimates or the 104 underlying runs.

* For $42.83\le L\le980$ put $v(z)=\prod_{2<\ell\le z}(\ell-2)/(\ell-1)$ and $V_N(z)$ equal to the same product omitting $\ell\mid N$. In each closed cell $[a,c]$ the sum over primes $p$ with $N-p$ prime or a squarefree product of two primes, weighted by $(\log p)f(1-p/N)$, is at least $mNV_N(z)/d$, where $(f,d)=(x(1-x),6)$ or $(x,2)$. For $[42.83,43]$ use the quadratic input $m=.008$, $\log z=4.0625$, $v\ge.1803$. Above this take the lower numbers `volume` and `margin` in `square_refund.tsv`, reduced respectively by $10^{-9}$ and $4\cdot10^{-9}$. The latter includes the half refund at internal squares already charged once at the first power. At $[310,315]$ take the larger of this margin and $.001581522$ from the revised switched estimate in the supplement.
* For $58\le a<c\le77$ use the same component inequalities **before subtracting** the first-power term. Specifically the lower margin before this debit is at least $m+\texttt{half_upper}-10^{-9}$, in units $NV_N(z)/6$. The outstanding first-power debit is bounded by $B$ in Proposition 63 with $\log y$ from the row. This is the same additive use of a replacement debit as in the supplement. The pointwise inclusion of squares in the first-power charge persists. Use the larger of $m$ and this pre-debit margin minus the new estimate. No auxiliary overlap estimates on $[58,74]$ are used.
* On $[980,4600]$ take the triangular lower estimate $>.0108495622\, C_N N/L$ with weight $(\log p)(1-p/N)$ from `triangular-bridge.tex` and the supplement. Above 4600 take the unweighted lower estimate $.0420627H_N$ from the last subtraction in the proof of Li–Shen Proposition 3.1. Both use $2e^{-\gamma_E}>1$.
* For smaller $N$ use the [published verification through $4\cdot10^{18}$](https://doi.org/10.1090/S0025-5718-2013-02787-1), since $e^{42.83}<4\cdot10^{18}$.

We give the exclusion proof for the changed exponent. Only the strip
$$
                   r<q<r^{1/b},\qquad rq<N,\qquad p=N-rq\text{ prime}       \tag{1}
$$
has to be removed. Each such $p$ occurs at most once. Write $\delta=1-b$.

## 2. Common local comparisons

For any nonnegative nonincreasing denominator weight on squarefree $d$, changing a local factor $g$ to $g'\le g$ changes the denominator by a factor at least $(1+g')/(1+g)$. Indeed the denominator is $A+gB$ with $0\le B\le A$. In the integer large sieve use generic factors $g_2=1$, $g_\ell=2/(\ell-2)$ at odd primes. At odd primes dividing $N$ these become $1/(\ell-1)$. In the one-dimensional prime-input sieve omit 2 and use $1/(\ell-2)$, replaced by 0 at prime divisors of $N$. Both comparisons give $(\ell-2)/(\ell-1)$. Thus any such denominator $G_N$ with generic counterpart $G_*$ satisfies
$$
 V_N(z)G_N\ge v(z)G_*/E,\quad C_NG_N\ge C_2G_*,\quad
 V_N(z)/C_N\ge v(z)/E,\quad E=(1-c/((z-2)\log z))^{-1}.                 \tag{2}
$$
For the tail use at most $c/\log z$ prime divisors above $z$ and $e^x\le1/(1-x)$ for $0\le x<1$. Also $C_2>.65$ by the product through 101 and $\sum_{n>101}(n-1)^{-2}<.01$.

For the unweighted cutoff $d\le e^y$ let $G_{*,j}(e^y)$ denote the generic sum in dimension $j=1,2$. We use
$$
 G_{*,2}(e^y)\ge 3((y-.845)^2/8+.45(y-.845)),\quad
 G_{*,1}(e^y)\ge .75(y+.4)\qquad (y\ge1,\ y\ge11\text{ respectively}).    \tag{3}
$$
For clarity, sum one or two odd harmonic coordinates, with additional squarefree weights $1/(\ell(\ell-2))$ at $3\le\ell\le23$ and an optional factor 2 of weight 1 in dimension two. Group by the radical of the product. At each auxiliary prime the positive-valuation mass is $(1+1/(\ell(\ell-2)))(1-1/\ell)^{-j}-1$, exactly the generic local factor. At the other odd primes it is smaller. The odd harmonic mass through $x\ge1$ is at least $.45+\frac12\log x$ by integrating from 3 in steps of 2. Its two-coordinate convolution is at least $\log^2(x)/8+.45\log x$ there by partial summation. Extend the two-coordinate bound by zero below 1. The auxiliary mass in dimension one exceeds $1.5$ and its mean log is below $.498$. In dimension two the mass exceeds $3$ and the mean log is below $.845$. Apply Jensen to the convex two-coordinate bound. For a single coordinate, extending the affine formula past the cutoff can overcount by at most $.45e^{-y}\prod_{3\le\ell\le23}(1+1/(\ell-2))<2.25e^{-y}$, by the first moment of the auxiliary integer. For $y\ge11$ this is absorbed by $1.5(.5-.498)/2$. This proves (3) with the indicated ranges.

## 3. Below 130, including the two denominator ranges at 50

Take $Q=e^y$, constant on each cell, $7\le y\le a/4$. Here $y$ is a log sieve level unrelated to the upper first-power cutoff in `1. Pay at most $(Q+Q^{1+1/b})L\sup f$ for the cases $p\le Q$ or $r\le Q$. For the rest fix $r$ and let $q$ run over the interval (1) restricted to a superlevel set of $f(rq/N)/\sup f$. This is an interval of real length $H$, containing at most $H+1$ integers. Sieve out $q=0$ and $rq=N$ modulo every prime through $Q$. The two residues coincide exactly at the primes dividing $N$.

Here are the length bounds from the finite exclusion method with constants for the new exponent. Sum over prime $r$ and integrate the superlevel parameter from 0 to 1, ignoring empty intervals. Let $H_\Sigma$ be the sum of lengths and $M_\Sigma$ the total measure of nonempty intervals. Then
$$
 H_\Sigma/N\le D\delta/b,\qquad M_\Sigma/N\le Je^{-a/2}/a.             \tag{4}
$$
Use $D=.338,.256$ for the quadratic and linear cases respectively, improved to $.3334,.2501$ for $a\ge65$. With $K=\exp(\delta c/(2b))<1.07$, take
$$
 J=\frac{2}{1-9.211/a}\left(.012551+
 \begin{cases}4(K/3-1/5)+.008 &\text{quadratic},\\
              K/3+.011 &\text{linear}.
 \end{cases}\right)
$$

Indeed, vary the upper endpoint $\min(r^{1/u},N/r)$ over $b\le u\le1$. With $k=1/u$, $X=N^{u/(1+u)}$, the length integral before division by $\sup f$ is
$$
 \int_b^1 u^{-2}\sum_{r\le X}r^k f((r/X)^{1+k})\log r\,du.
$$
For $x\ge X/100$ the relative error in $\vartheta(x)$ is at most $\epsilon=.0026$, improved to $.00004$ at $a\ge65$, by [Lee–Nosal, Theorem 1.2](https://arxiv.org/pdf/2312.05628v4#page=2) and $\log(X/100)\ge ab/(1+b)-4.606$. For the quadratic weight the summand without $\log r$ is a unimodal function $h(r)$ with zero endpoints, integral $N/(6(k+1))$ and $rh(r)\le4N/27$. Splitting at the maximum gives $\int r|h'|\,dr\le(8/27+1/12)N$. Below $X/100$ the variation costs at most $10^{-8}N$ using $|\vartheta(x)-x|\le x$ (the elementary bound $\vartheta(x)\le2x$ suffices). For the linear weight the function is increasing and partial summation gives the upper bound $(1+\epsilon)-\frac34(1-\epsilon)(1-10^{-8})$ after division by $N$. These yield $D$.

For (4)'s second inequality write $t=r/\sqrt N$. The normalized height on the interval is at most $g(t)=4(Kt^2-t^4)$ or $Kt^2$, respectively. The primes below $\sqrt N/100$ use $\pi(x)\le1.25506 x/\log x$ ([Rosser–Schoenfeld, (3.6)](https://doi.org/10.1215/ijm/1255631807)). Above that point replace $1/\log r$ by $1/\log(\sqrt N/100)$. Partial summation against $\vartheta$ costs, beyond the integral of $g$,
$$
 .0026\left(g(1)+.01g(.01)+\int_{.01}^1 t|g'(t)|\,dt\right).
$$
The variation of the quadratic majorant is at most $2K^2$. This proves the stated bounds.

By [Montgomery–Vaughan, Theorem 1 and Corollary 1](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=2), the ordinary arithmetic large sieve gives a survivor bound $(H+1+Q^2)/G_{N,2}(Q)$. Divide the resulting weighted exclusion by $NL V_N(z)\sup f$. Its upper bound is
$$
 \frac1{v(z)}\left[\frac E{G_{*,2}(Q)}
 \left(D\delta/b+(1+Q^2)Je^{-a/2}/a\right)
            +(Q+Q^{1+1/b})e^{-a}\right].                         \tag{5}
$$
At $[50,50.25]$ instead apply their weighted inequality (1.8) with $\log Q=75/8$ and split its denominator at $\log Q_0=59/8$. Define
$$
 T(u,v')=\left(\sum_{d\le Q}
   \frac{g_N(d)}{u+(1+3Qd/2)v'}\right)^{-1},
$$
where $g_N(d)$ is the squarefree weight in dimension two. The per-interval bound is $T(H,1)$. This function is increasing, concave and positively homogeneous. Indeed by Cauchy–Schwarz it is the infimum, over real $x_d$ with $\sum x_d=1$ on the positive support, of
$\sum x_d^2 (u+(1+3Qd/2)v')/g_N(d)$. Thus summing and integrating gives at most $T(H_\Sigma,M_\Sigma)$. Apply (4), then (2) to the decreasing denominator weight. In (5) replace everything multiplying $E$ by
$$
 \left[G_{*,2}(Q_0)(R(Q_0)-R(Q))+G_{*,2}(Q)R(Q)\right]^{-1},\quad
 R(x)=\left[D\delta/b+(1+3Qx/2)Je^{-a/2}/a\right]^{-1}.             \tag{6}
$$
Both coefficients of the two cumulative sums are positive. Consequently downward rounding of each sum is valid. The ordinary or weighted bound is compared to $2m/(3c)$ for the quadratic profile or $m/(2c)$ for the linear profile.

## 4. Smoothed prime columns for all $L\ge130$

We give a uniform estimate to avoid changing character-bound tables as $L$ increases. Let $h=.0003$, $\eta=10^{-8}$. For $.47L\le u<v'\le.51L$, $v'-u\ge h/2$, write $B=e^{v'}$. In log coordinates let $W$ be 1 on $[u,v']$, zero outside $[u-\eta,v'+\eta]$, and linear on the two remaining intervals. For $j=0,1$ use
$$
 P_j(\chi)=\sum_n\Lambda(n)\chi(n)(n/B)^j W(\log n).
$$
For all characters of modulus at most $e^{.308L}$,
$$
 \left|P_j(\chi)-\mathbf1_{\chi\ {\rm principal}}
     \int W(\log t)(t/B)^j\,dt\right|\le100L\sqrt B.                \tag{7}
$$

To prove this, use the contour and (2),(5) of [Proposition 63](FirstPowerKernel.md) for the inducing primitive character. The transform at $s$ equals
$$
 \frac{e^{(s+j)(v'+\eta)}-e^{(s+j)v'}-e^{(s+j)u}
        +e^{(s+j)(u-\eta)}}{B^j\eta(s+j)^2}.
$$
On $s=1/2+i\gamma$ its absolute value divided by $\sqrt B$ is at most $\min(3,3/|\gamma|,5/(\eta\gamma^2))$, using the integral, one integration by parts and the formula, respectively. For $2\le R\le2^{27}$ the zero sum with kernel $R/(R^2+\gamma^2)$ is at most $(.308L+\log(R+2)+6)/2<.26L$ by (2), $\psi(x)\le\log x$ and the absolutely convergent series at $R+1/2\ge2.5$. On $|\gamma|\le2$ the first transform bound costs 12 times the kernel at 2. On $R/2<|\gamma|\le R$, $R=2^2,\ldots,2^{27}$, the second bound costs 12 times the kernel at $R$. On the remaining tail the last bound costs at most $10/(\eta 2^{27})<8$ times the kernel at $2^{27}$. The total is below $90L$ in these units.

At zero the possible trivial residue is bounded by $L$ because the log support has length below $L$ and the integrand is at most $e^\eta$. On the new line the kernel is bounded by $5e^{-u/2}/(\eta(1/4+t^2))$. By (5) of Proposition 63 this costs at most $6(.308L+100)e^{-.235L}/\eta<1$. Passing to the imprimitive character removes at most $2L^2$ by summing the prime-power chains at primes dividing the modulus. These estimates prove (7).

In particular a nonprincipal column after division by $u$ costs at most $(100/.47)\sqrt B$. The principal column after this division is at most
$$
                  \frac{1.001}u\int_{e^u}^B(t/B)^j\,dt .            \tag{8}
$$
The integral is at least $Bh/3$, and extending it by the ramps costs at most $3\eta B$. The relative error is bounded by $9\eta/h+300Le^{-.235L}/h<.001$.

## 5. Two-prime sieve and the infinite ranges

Use $j=1$ for $130\le L\le4600$, $j=0$ above. Let
$$
 T_j=\frac{(j+1)L}N\sum_{(1)}(rq/N)^j,\qquad
 \theta=\begin{cases}.092 & L<190,\\ .154 & L\ge190.\end{cases}
$$
At shared endpoints either adjoining cell's choice may be used. Take $Z_0=N^\theta$. Paying for $r<N^{.47}$ by the two Rosser–Schoenfeld bounds on $r,q$ and for $p\le Z_0$ by uniqueness costs at most
$$
 \frac{15}{L}e^{-(j+1)(1-.47(1+1/b))L}+2Le^{-(1-\theta)L}.           \tag{9}
$$

Partition $[.47L,L/2]$ into $\lceil.03L/h\rceil$ equal blocks. If $R,Y$ are the exponentiated endpoints of a block, cover (1) there by $R\le r\le Y$, $R\le q\le U=\min(N/R,Y^{1/b})$. Both log widths are at least $h/2$ since $U\ge Y$, and $\log U\le.51L$. Bound $(rq/N)^j$ by $(YU/N)^j(q/U)^j$. Enlarge both column weights to the nonnegative smoothed von Mangoldt measures in `4 divided by $\log R$. They majorize the actual prime inputs, including the interval endpoints.

Apply the upper Selberg square on $N-rq$ for squarefree $d\le Z_0$ coprime to $2N$. On (1) with $p>Z_0$ it equals 1. For each pair of indices $d,e$ detect $rq\equiv N\bmod [d,e]$ by characters, since $(N,[d,e])=1$. The principal coefficient is $1/\varphi([d,e])$. To use a common principal mass, take the two columns for the **trivial character of modulus one** and charge the difference at each principal character to its error, or restrict both enlarged columns from the start to powers of primes exceeding $Z_0$. We use the latter restriction. It omits no original prime and makes all principal sums identical. For a nonprincipal sum the extra deletion requires care, since there are many primes below $Z_0$. Each removed prime contributes at most $2L$ and there are at most $e^{.154L}$ of them. This costs at most $2Le^{-(.235-.154)L}\sqrt B<L\sqrt B$ and fits inside the slack from $90L$ to $100L$ in (7). For (8) deletion only decreases the positive sum.

For completeness set $g(d)=\prod_{\ell\mid d}1/(\ell-2)$ on the allowed squarefree support, $G=\sum g(d)$. For real coefficients $\lambda_1=1$, the principal form equals
$$
 \sum_d \frac1{g(d)}
       \left(\sum_{d\mid e}\frac{\lambda_e}{\varphi(e)}\right)^2.
$$
This follows by expanding and using $\sum_{d\mid (e,f)}1/g(d)=\varphi((e,f))$. Set the inner sum to $\mu(d)g(d)/G$, giving $1/G$. Möbius inversion gives $|\lambda_d|=\prod_{\ell\mid d}(1+g(\ell))\sum_{m\le Z_0/d,(m,d)=1}g(m)/G\le1$, by inserting all divisors of $d$ in the denominator. Thus $G=G_{N,1}(Z_0)$.

The total nonprincipal error in $T_j$ is at most
$$
 10^5 e^{3h/2}(1+.03L/h)L e^{(2\theta-1/2)L},                       \tag{10}
$$
by (7), $YU\le e^h N$, $2(100/.47)^2<10^5$ and at most $Z_0^2$ coefficient pairs in a block. Write $\mathcal E_j$ for (9) plus (10).

For the main term replace $1/\log^2 R$ by $1/(\log r\log q)$ at cost at most $(1+h/(.47L))^2/b$. The rectangles have disjoint interiors in the first variable. Put $s=\log(rq)$, $v'=(\log r)/s$. Their union satisfies
$$
 .94L\le s\le L+h,\qquad
 \frac b{1+b}-\frac h{(1+b)s}\le v'\le\frac12+\frac h{2s}.
$$
The integral of $dv'/(v'(1-v'))$ over the central interval equals $\log(1/b)\le\delta/b$. The two extensions cost at most $6h/(.94L)$ as the endpoints remain between $.49$ and $.51$. The radial density after normalization is $(j+1)e^{(j+1)(s-L)}L/s$. Using $L/s\le1+(L-s)_+/(.94L)$ and paying $e^{jh}$ for the upper weight gives
$$
 T_j\le \frac{A_j(L)}{G_{N,1}(Z_0)}+\mathcal E_j(L),\quad
 A_j(L)=\frac{1.001^2e^{3h}}b\left(1+\frac h{.47L}\right)^2
 \left(1+\frac1{(j+1).94L}\right)
 \left(\frac\delta b+\frac{6h}{.94L}\right).                           \tag{11}
$$

For a finite linear cell compare
$E A_1(a)/(.75(\theta a+.4))+\mathcal E_1(a,c)$ to $mv(z)$ by (2)–(3). Here in the errors use $c$ in increasing polynomial factors and $a$ in denominators and decaying exponentials. For $L\ge980$ in units $C_NN/L$ for $j=1$ and $H_N$ for $j=0$, the total exclusion is at most
$$
 \frac{1}{(j+1).65}\left(\frac{A_j(a)}{.75\theta}+a\mathcal E_j(a)\right)
$$
where $a=980$ or $4600$ respectively. This follows from $L/(\theta L+.4)\le1/\theta$ and monotonicity of $L\mathcal E_j(L)$ there. The remaining coefficients exceed $.004140128$ and $.028668591$ respectively.

## 6. Finite certificate and conclusion

Run `python3 check_all_even_999.py /path/to/square_refund.tsv`, or pass the zip containing `inputs/square_refund.tsv`. The [checker](check_all_even_999.py) verifies the supplement table digest and endpoint coverage. It uses exact fractions, with outward decimal bounds on exponentials and logs. Floating-point comparisons select only proposed weights and levels. On $[58,77]$ the first-power choices are recomputed on log-prime pieces of length at most $1/4$ with $a$ rounded down to a multiple of $1/8$. The finite sum in (5)–(6) through the smaller of $\lfloor Q\rfloor$ and $6\,200\,000$ uses a squarefree recurrence rounded down at scale $10^{15}$. Take the maximum of this lower bound and (3).

| $L$ range | Cells | Worst cell | Upper bound on excluded fraction | Lower bound in units $H_N$ |
|---|---:|---|---:|---:|
| $[42.83,58]$ | 69 | $[50,50.25]$ | .95993797 | .000702958 |
| $[58,77]$ | 534 | $[76,76.25]$ | .97434441 | .000421455 |
| $[77,130]$ | 807 | $[108.125,108.25]$ | .80662918 | .003217672 |
| $[130,190]$ | 264 | $[151.5,152]$ | .69174789 | .003205550 |
| $[190,980]$ | 230 | $[228,230]$ | .94769032 | .000240293 |

If the excluded fraction is at most $\rho$, divide the remaining weight by $L\sup f$ and apply (2). The coefficient in units $H_N$ is at least $(1-\rho)mav(z)/(E d\sup f)$. The table reports the smallest such bound in each range, which need not occur at the cell of largest $\rho$. The two infinite-range estimates and the initial binary verification complete the conditional proof. No hypothesis about membership of a prime in a special component of the decomposition graph enters the argument.
