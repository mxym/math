# Three explicit levels for the signed prime-complement test

Use the prime source, central third $I$, $S=\mathfrak S(N)$, $L=\log N$, bracket $\langle\cdot\rangle$ and $g_N=G/(S|I|)$ from [Proposition 77](SparseSignedTest.md). We keep its [angular input 3.446](../angular_prime_first_composite/Proof.md). We replace the specific variation certificate there by a Fourier calculation using the **general** floor estimate in the [public Lean project](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/EnergyStrata.lean) at commit `63a7753c`. The floor estimate is an input. We have not rebuilt the Lean project, and the additional estimates in this note have a separate [interval and integer certificate](check_spectral_window.py).

The underlying reflection principle is [Aquila, Section 9.2](https://hexagonmath.org/2612.00985v2). Compare also [Wakid, Theorem 1.2 and Corollary 1.3](https://hexagonmath.org/pdf/2612.04274v1), which treats a transition with unspecified implied constants. We use a different signed test. No priority claim is needed.

**Proposition 88.** In each row below one can choose a nonincreasing $C^1$ piecewise quadratic $f$, supported on $[0,\gamma]$ on the positive half-line, $0\le f\le 1/2$. Put
$$
 B_\gamma=\langle\mu(n)H_f(n)\rangle
    =\frac L{S|I|}\sum_{\substack{d\le N^\gamma\\(d,N)=1}}
           \mu(d)f(\log d/L)A_d,\qquad
 A_d=\sum_{\substack{n\in I,\ (n,N)=1\\d\mid n}}
                  \Lambda_*(N-n)\mu(n).
$$
Writing $B_\gamma^c$ for the same bracket restricted to composite $n$ with $P^-(n)>N^{r_N}$, for any $r_N>0$ tending to zero, we have
$$
 \liminf_{2\mid N,\ N\to\infty} (g_N+B_\gamma)
 =\liminf_{2\mid N,\ N\to\infty} (g_N/2+B_\gamma^c)
 \ \ge\ \delta_\gamma .
$$

| $\gamma$ | half-width $h$ | variation upper $V_*$ | $\delta_\gamma=1-1.723 V_*$ | $2\delta_\gamma$ |
|---|---|---|---|---|
| .49975 | .00025 | .573685 | .011540745 | .023081490 |
| .49980 | .00020 | .545188 | .060641076 | .121282152 |
| .49990 | .00010 | .480377 | .172310429 | .344620858 |

Thus for the first row it would suffice to prove either
$$
 \limsup B_{.49975}\le .01154
 \quad\text{or}\quad
 \limsup \frac{L}{S|I|}\sum_{\substack{d\le N^{.49975}\\(d,N)=1}}
          \mu^2(d)|A_d| \le .02308 .
$$
At the former cutoff $.4999$ the admissible signed error increases from $.139$ to $.1723$. These are sufficient hypotheses, **not established estimates for the signed prime source**. The table uses no hypothesis on zeros. Under the extra inputs of [Proposition 78](SparseSignedTest.md#3-testing-the-original-progressions-on-a-sparse-set) the full $B_\gamma$ can be restricted to the same exceptional moduli and cofactor conditions there, with $o(1)$ error. Its argument uses only a fixed $\gamma<1/2$ and the support and regularity properties proved below.

## 1. Profiles and comparison

Take $\epsilon=1/5000$. For each row specify an odd function $F$ by setting $F(0)=0$, $F'(0)=-1$, and prescribing its curvature on the positive half-line. The arrays in `profile` of the certificate give consecutive nodes $p_j$ in units of $1/4$. The curvature is zero up to $p_0=h/\epsilon$, constant $v_j$ on $(p_j,p_{j+1})$ and zero above $16$. The initial integers for the $v_j$ are in units of $10^{-5}$, and the first and last entries are adjusted by the unique rational correction satisfying
$$
                 \int_0^{16} F''(u)\,du=1,\qquad
                 \int_0^{16} u F''(u)\,du=0 .
$$
Thus $F=F'=0$ from 16 onwards. The partial first integrals at every node are nonnegative, so $F'\ge-1$. Set
$$
          g(t)=\epsilon F((t-1/2)/\epsilon),\qquad
          f(t)=(1/2-t-g(t))1_{t<1/2}\quad(t\ge0).
$$
These have the stated regularity. The support of $g$ lies in $[.4968,.5032]$ and it equals $1/2-t$ on $|t-1/2|\le h$. Thus $f$ is nonincreasing, $f(0)=1/2$, $f'(0)=-1$ and $f(t)=0$ for $t\ge\gamma$. The small-factor bound, first-moment computation and reflection in Proposition 77 apply unchanged. In its notation,
$$
  g_N+B_\gamma=1+\langle H_g\rangle+o(1)=g_N/2+B_\gamma^c+o(1),
  \quad
  \limsup|\langle H_g\rangle|\le 1.723 V(g).
$$
The desired assertion follows once $V(g)\le V_*$. The key point in changing the profile is that the input below is uniform in the profile.

## 2. The floor input in Fourier variables

For $U$ on the real line put $\Delta_x U(v)=U(v)-U(v+x)$ and
$$
 \begin{split}
 E_s(U)&=.0945\,s^{-17/12}
   \left(\frac1\pi\int_0^\infty |\widehat U(\xi)|^2
        \left(e^{(3/2)\operatorname{Ci}(s\xi)}+
                          .002+20(\epsilon s)^{3/4}\right)d\xi\right)^{1/2},\\
 \widehat U(\xi)&=\int_\mathbb R U(x)e^{-i\xi x}dx,\qquad
          \operatorname{Ci}(v)=-\int_v^\infty\cos(t)\frac{dt}{t}.
 \end{split}
$$
We use the bound
$$
 V(g)\le E_5(F)+\int_0^5 E_5(\Delta_x F)\frac{dx}{x}
       +\int_0^5\int_0^s E_s(\Delta_x\Delta_s F)\frac{dx}{x}\frac{ds}{s}.    \tag{1}
$$

Here are the exact dependencies and the change of normalization. In the simplex measure $d\lambda_k$ of [Proposition 34](ProfileModels.md) replace total mass $1$ by $R$, retaining the density $1/(k!\prod t_j)$ in the first $k-1$ variables. The sum of the absolute integrals of $J(H)$ with all $t_j\ge\epsilon s$ is `floorTotal`. The general input [`floor_from_event`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/EnergyStrata.lean) with [`fit_event_estimate`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/NormalEvent.lean) and [`floorEstimate`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/OrderedIntegrals.lean) bounds it by [`weightBound`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/StratumScale.lean) when

* $.998\le R\le1$, $0<s\le5$, $H(t)=\epsilon U((t-1/2)/\epsilon)$,
* $H$ is bounded measurable, supported in $[R/2-w,R/2+w]$ with $w=16\epsilon+(1-R)/2$,
* $H(R-t)=(-1)^{m+1}H(t)$ for a nonnegative integer $m$.

Split lists by the number of coordinates below $5\epsilon$. When there is one, remove it. When there are at least two, remove the two smallest, in increasing order. A removed coordinate $\epsilon x$ replaces $U$ by $\Delta_x U$, costs $dx/x$, reduces $R$ by $\epsilon x$ and increases $m$ by one. The choices cancel the factorials, with ties of measure zero. In the two-coordinate case the lower cutoff on the rest is now the larger removed coordinate $\epsilon s$. In all cases $m\le2$, $1-R\le10\epsilon$ and the support expands only to the left by at most $1-R$, so the hypotheses hold. This is the decomposition [`floorTotal_two_small`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/SmallFactors.lean). It gives (1) once $E_s$ is shown to majorize `weightBound`.

For this verification put $H_0(t)=1_{t\ge1}/t$. Let $C_a(x)$ be the cumulative mass through $x$ of
$$
             \delta_0+\sum_{j\ge1}\frac{a^j}{j!}H_0^{*j}(t)\,dt .
$$
The sum is locally finite. This is the cumulative function in [the delay calculation](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/Delay.lean). Indeed multiplying the $j$-fold convolution by $t$ and using symmetry gives $j$ times the integral of the $(j-1)$-fold convolution through $t-1$. This is exactly the [layer recursion](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/Layers.lean) after division by $j!$.

The normalizer in [the kernel bounds](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/Kernels.lean) is $c(a)=a\inf_{x\ge1}C_a(x)x^{-a}$ for positive $a$. For $\sigma>0$,
$$
 \sigma\int_0^\infty C_a(x)e^{-\sigma x}dx
       =\exp\left(a\int_1^\infty e^{-\sigma t}\frac{dt}{t}\right).
$$
Multiply by $\sigma^a$ and take $\sigma\downarrow0$. The right side tends to $e^{-a\gamma_E}$ by the expansion of the exponential integral at zero. The left side has lower limit at least $c(a)\Gamma(1+a)/a$ by restricting to $x\ge1$. Thus $c(a)\le e^{-a\gamma_E}/\Gamma(a)$. In [`spectrumConstant`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/SpectralTarget.lean) this gives
$$
 \epsilon^{1/12} c(3/4)
        \sqrt{.359\,c(4/3)/2}\,(1000/499)^{1/4}< .0945 ,
$$
as checked by interval arithmetic before the mesh calculation.

The [spectral operator](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/63a7753c75788ae7c93568899f5429bff5c89b75/lean/Conjectures/Goldbach/AlpogeAquilaOddQuadraticSplineCapFourVariation/SpectralOperator.lean) in that bound is $U(v)-\int q(t)U(v+st)dt$, where $q$ is the probability density obtained by negating the continuous part above at $a=-3/4$. With $\sigma>0$ the expansion for its transform is absolutely convergent because $\int_1^\infty e^{-\sigma t}dt/t<\infty$. Taking the limit gives, for $u>0$,
$$
 \left|1-\int q(t)e^{iut}dt\right|^2
  =\lim_{\sigma\downarrow0}\left|\exp\left(-\frac34
                 \int_1^\infty e^{(-\sigma+iu)t}\frac{dt}{t}\right)\right|^2
  = e^{(3/2)\operatorname{Ci}(u)} .
$$
The first limit uses $q\in L^1$, the second follows by integrating the oscillatory tail by parts. In particular the multiplier on the right is at most 4. Plancherel on the real functions in (1), with the local error $.002+20(\epsilon s)^{3/4}$ of the floor estimate, proves the asserted majorization.

## 3. Enclosing the three integrals

The calculation uses `python-flint==0.9.0` with 240-bit Arb intervals. A call to `upper` takes the upper endpoint and rounds up after scaling. All large dot products and the sums of the resulting square-root bounds use integers.

**Near zero.** Put $b=5e^{-12}$. The kernel in parentheses in $E_s$ has square root less than $2.03$ for $s\le5$. The rational profile checks give $\|F''\|_2\le1.1$ and $\|F'\|_\infty\le4$, hence $\|F'\|_2<24$. Translation and integration give $\|\Delta_x F\|_2\le24x$ and $\|\Delta_x\Delta_s F\|_2\le1.1xs$. In (1) the part $x<b$, including the entire triangle $s<b$, therefore costs at most
$$
 .0945\cdot 2.03\left(5^{-17/12}24 b+
           1.1\left(\frac{12}7+\frac{12}5\right)b^{7/12}\right).
$$
For the double integral, the two terms come from integrating $s^{-17/12}\min(b,s)$ over $ds$ below and above $b$.

**Frequency masses.** Write $D=240$, $d=1/D$, $r=e^d$. On each frequency panel $[r^k,r^{k+1}]$ for $-8D\le k<12D$ compute an upper bound for $\int|\widehat F|^2\,d\xi/\pi$. Adjoin the lower tail to the first panel. For $k<4D$ use the exact primitive below. The positive knots $p_j$ have jumps $c_j$ of $F''$, including the first and last. Oddness of $F''$ makes the jump at $-p_j$ equal to $c_j$. Thus
$$
 |\widehat F(\xi)|^2=\frac{2}{\xi^6}\sum_{j,l}c_jc_l
            \big(\cos((p_j-p_l)\xi)+\cos((p_j+p_l)\xi)\big).
$$
For frequency parameter $a\ge0$, $t=a\xi$, successive primitives of $\xi^{-m}\cos(a\xi)$ are
$$
 I_2=-\frac{\cos t+t\operatorname{Si}(t)}{\xi},\qquad
 I_m=\frac{-\cos t+t(\sin t-t\xi^{m-3}I_{m-2})/(m-2)}
                  {(m-1)\xi^{m-1}}\quad(m=4,6).
$$
They follow by differentiation. In their $I_6$ combination the poles at zero cancel since the integrand is bounded. The primitive tends to zero by oddness of its Laurent expansion. For $k\ge4D$ use $36/\xi^6$ as the upper envelope for $|\widehat F|^2$, by the rational check $2\sum|c_j|\le6$. The omitted frequencies $\xi>e^{12}$ have mass at most $36e^{-60}/(5\pi)$. They are added to every squared norm with multiplier $80$, covering the kernel and up to two squared differences.

**Multiplier bounds.** Use the panels $[5r^i,5r^{i+1}]$ for $-12D\le i<0$ and the singleton $\{5\}$ at index zero for $s$ and $x$. On a product of panels the argument $u=s\xi$ or $x\xi$ lies in $[z/r,zr]$ with $z=5r^{k+i+1}$. Put $t=z(r-1)$. We use
$$
 \begin{split}
 \operatorname{Ci}(u)&\le\operatorname{Ci}(z)+
       \min(d,|\cos z|d+zrd^2/2),\\
 |1-e^{iu}|^2&\le\min(4,(zr)^2,2(1-\cos z)+2|\sin z|t+t^2).
 \end{split}
$$
For the first formula the first two logarithmic derivatives are $\cos u,-u\sin u$. For the second use Taylor's theorem in $u$. In the enlarged first frequency panel $zr<1$, so the bound for $\operatorname{Ci}$ remains valid by monotonicity on the lower tail. The code raises the difference bound there to at least $(zr)^2$. The additive local error uses the upper endpoint of $s$, the factor $s^{-17/12}$ the lower.

**Integer sums.** Mass bounds are in units of $2^{-100}$, kernel, squared difference and prefactor bounds in units of $2^{-64}$. For fixed $s$ collect the mass, kernel and, in the last integral, the first squared difference in a vector. The dot products with the shifts of the second difference vector are coefficients of the polynomial product with the first vector reversed. This is an exact integer convolution. Each squared norm is put on the common denominator $2^{100+3\cdot64}$, then `isqrt` plus one provides the upper numerator on the square-root scale. The log-panel weights are $1/D$ or $1/D^2$, halved on the diagonal of the triangle. In millionths the check gives the following rounded-up numbers.

| $\gamma$ | no difference | one | two | small $x$ | total rounded once |
|---|---:|---:|---:|---:|---:|
| .49975 | 108088 | 139471 | 324089 | 2039 | 573685 |
| .49980 | 95539 | 125607 | 322004 | 2039 | 545188 |
| .49990 | 64106 | 89464 | 324769 | 2039 | 480377 |

The total is taken before the per-column decimal roundings. This completes the variation bound and Proposition 88. $\square$
