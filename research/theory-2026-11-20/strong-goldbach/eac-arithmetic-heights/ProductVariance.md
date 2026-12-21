# Joint short-interval variance for products of primes

**Theorem 116 (conditional).** Assume RH for $\zeta$. In the setup of [Theorem 113](ShortGoldbachIntervals.md) the prime variance satisfies
$$
        \limsup\int_D |Z_g-W|^2\,d\nu\le\frac{7}{10}\frac{V}{c}.       \tag{1}
$$
In particular the positive proportion assertion of [Theorem 114](ManySums.md) holds for $c=.553$, using $(7/10)V$ in the definition of $d$. Indeed $(7/10)\cdot.78954<.553$.

We first prove a joint estimate. This step concerns products of primes with arbitrary fixed factor proportions, including correlations between products with different numbers of factors. We then subtract a divisor sum with vanishing variance and use the cancellation from [Theorem 115](ZeroExchange.md).

## 1. The norm for prime products

Let $L=\log x$, $\ell=\log(1+cL^2/x)$, $Y=1/\ell$, and
$$
 \mathcal D_j=\{(t_1,\ldots,t_j):t_i>0,\ \sum t_i<1\},
 \qquad t_0=1-\sum t_i,\qquad d\sigma_j=\frac1{j!}\prod_{i=1}^j\frac{dt_i}{t_i}.
$$
For $j=0$ use a unit atom. Start with a finite family $s_j\in C_c^\infty(\mathcal D_j)$ of real functions symmetric in $t_1,\ldots,t_j$. They may distinguish $t_0$. Define
$$
 \begin{aligned}
 \|s\|^2&=\sum_j\int s_j^2\,d\sigma_j,\qquad
 m(s)=\sum_j\int s_j\,d\sigma_j,\\
 \mathcal Q(s)&=\|s\|^2-2\sum_j\int_{\mathcal D_j}s_j(\mathbf t)
               \int_0^{t_0}s_{j+1}(\mathbf t,u)\,du\,d\sigma_j(\mathbf t)\\
 &=\sum_j\int_{\mathcal D_j}\int_0^{t_0}
                 |s_j(\mathbf t)-s_{j+1}(\mathbf t,u)|^2\,du\,d\sigma_j.
 \end{aligned}                                                       \tag{2}
$$
The equality uses symmetry of the $j+1$ marked entries. The coefficient of $s_j^2$ in the last expression is $t_0+\sum_{i=1}^j t_i=1$. In particular $0\le\mathcal Q(s)\le 2\|s\|^2$.

For $n_0,\ldots,n_j\ge2$, put $t_i=\log n_i/L$ for $i\ge1$. The actual logarithm of $n_0$ is not used to evaluate $s_j$. Consider
$$
 Z_s(y)=\frac1{\ell y}\sum_{j\ge0}\frac1{j!}\sum_{n_0,\ldots,n_j\ge2}
   \Lambda(n_0)\prod_{i=1}^j\frac{\Lambda(n_i)}{\log n_i}\,
   s_j(\mathbf t)\,g\left(\frac{\log(n_0\cdots n_j/y)}{\ell}\right).
$$
Here $Z_s$ depends on the fixed test $g$ of Theorem 113. We claim
$$
       \limsup\int_D |Z_s-Wm(s)|^2\,d\nu\le \mathcal Q(s)\,V/c .        \tag{3}
$$

### 1.1. Explicit formula in the distinguished variable

Put $a_j(\mathbf t)=s_j(\mathbf t)/\prod_{i=1}^j t_i$ and
$$
 D_j(\gamma)=L^{-j}
  \sum_{n_1,\ldots,n_j}\prod_{i=1}^j
       \frac{\Lambda(n_i)}{n_i^{1/2+i\gamma}}\,a_j(\mathbf t),
 \qquad D_0(\gamma)=s_0 .
$$
Apply (4) of Theorem 113 to $n_0$ at $y/(n_1\cdots n_j)$. On the support this is $\gg x^\delta$ for some fixed $\delta>0$, uniformly on $|\log(y/x)|\le R$ at fixed $R$. The main term after normalization is $Wm(s)+o(1)$ by partial summation and the prime number theorem, since each marked variable has harmonic weight $\Lambda(n_i)/(n_i\log n_i)$. The contribution of trivial zeros to the unnormalized formula at height $z$ is $O_g(\ell/z)$ by integration on its support, so their normalized contribution here is $o(1)$ by the same harmonic estimate. The remaining term is
$$
     -y^{-1/2}\sum_\gamma P_\ell(\gamma/Y)y^{i\gamma}
                       \sum_j D_j(\gamma)/j!,
 \qquad P_\ell(v)=\int g(t)e^{\ell t/2+ivt}\,dt .                       \tag{4}
$$

For $\gamma$ above a small power of $x$ in absolute value replace $D_j$ by
$$
 (-1)^j M_j(\gamma),\qquad
 M_j(\gamma)=
 \sum_{\gamma_1,\ldots,\gamma_j}
  \int_{\mathcal D_j}a_j(\mathbf t)
     \exp\left(iL\sum_{r=1}^j t_r(\gamma_r-\gamma)\right)d\mathbf t,
 \qquad M_0=s_0 .                                                     \tag{5}
$$
We justify this substitution. In distributions on $t>0$, the explicit formula used above, with $z=e^{Lt}$, reads
$$
 \sum_{\gamma'}e^{iL\gamma't}
    =e^{Lt/2}-\frac{e^{-Lt/2}}{e^{2Lt}-1}
      -\frac1L\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
                                   \delta_{\log n/L}(t).              \tag{6}
$$
It follows by differentiating the integrated formula twice in $z$ and multiplying by $\sqrt z$. Take the product in separate variables and test with $a_j(\mathbf t)e^{-iL\gamma\sum t_i}$. The all-atomic term is $(-1)^jD_j$. Every other term has a continuous variable with compact smooth cutoff away from zero, so integration by parts in that variable gives $O_{A,s}(x^{O_j(1)}|\gamma|^{-A})$ for $|\gamma|\ge1$, with the exponent of $x$ independent of $A$. Thus the total error for $|\gamma|\ge x^\kappa$ is negligible for each fixed $\kappa>0$.

For $|\gamma|<x^\kappa$, the elementary bound $|D_j|\ll x^{(1-\delta)/2}L^{O_j(1)}$ follows by grouping the product of its variables, or by factoring out $x^{(1-\delta)/2}$ and using harmonic sums. The unit interval count gives $|M_j|\ll_s (1+\log(2+|\gamma|))^j$ from the Schwartz kernel. Take $0<\kappa<\delta/3$. The total of either expression on these low zeros is $o(1)$ in (4) after multiplication by $y^{-1/2}$.

### 1.2. Matchings in the joint moment

Set $M=\sum_j(-1)^jM_j/j!$. For continuous compactly supported $P$ the analogue of (2) of Theorem 115 is
$$
 \frac{2\pi}{Y\log Y}\sum_\gamma P(\gamma/Y)|M(\gamma)|^2
                         \ \longrightarrow\ \mathcal Q(s)\int P .     \tag{7}
$$
Indeed apply the all-index [Rudnick–Sarnak formula](https://empslocal.ex.ac.uk/people/staff/mrwatkin/zeta/rudnick-sarnak.pdf#page=20) as in Sections 1 and 4 there. In $M_j\overline{M_k}$ the frequencies are $t_1,\ldots,t_j,-u_1,\ldots,-u_k$ and the balancing coordinate $\sum u_i-\sum t_i$. Their absolute sum is $2\max(\sum t_i,\sum u_i)$ with a fixed margin below 2. Apart from the balancing coordinate none can be zero.

* For $j=k$ there are $j!$ matchings. Each has weight $\prod t_i$ and identifies the two lists up to permutation. After dividing by $(j!)^2$ we obtain $\int s_j^2\,d\sigma_j$.
* For $k=j+1$ the extra negative coordinate is matched to the balancing one. There are $(j+1)!$ choices and the extra matching weight $u$ cancels the extra denominator $u$ in $a_{j+1}$. With the sign and the conjugate term this gives exactly the negative term of (2).
* No other terms survive.

For completeness, (7) may also be used with the decaying coefficients in (4). For $|\gamma|\le2Y$ the total absolute moment is $O_s(Y\log Y)$, and for $Z\le|\gamma|\le 2Z$, $Y\le Z\le Y^2$, it is $O_s(Z\log Z)$. Use the absolute bin estimate of Theorem 115 with bins of length $1/\log Z$ on each such block. The ratio $L/\log Z$ is bounded above and below there, so the summable majorant of the kernels is uniform. For $|\gamma|>Y^2$ the crude power of the logarithm bound for $M_j$ suffices since $|P_\ell(v)|\ll_g(1+|v|)^{-2}$.

Now use the row sum bound of (5) of Theorem 113 on (4) with these modified coefficients. On each fixed compact range of $\gamma/Y$ the row sum is at most $(1+o(1))\log Y$. On the tails it is $O_R(\log(2+|\gamma|))$, which gives a summable majorant over dyadic blocks as above. The weighted square therefore has limsup at most
$$
 \lim_{x\to\infty}\frac{Y\log^2 Y}{x}\cdot
       \frac{\mathcal Q(s)}{2\pi}\int |\widehat g|^2
                 = \mathcal Q(s)V/c .
$$
Letting the width $R$ increase proves (3).

## 2. Which divisor statistics disappear in the short-interval average?

Let $f$ be smooth, compactly supported on the real line and zero on $[\theta,\infty)$ for some fixed $\theta<1/2$. Its values to the left of 0 are immaterial. Write
$$
 S_f(n)=\sum_{d\mid n}\mu_{\rm M}(d) f(\log d/L),\qquad
 Z[f](y)=\frac{L}{\ell y}\sum_n S_f(n)\,g(\log(n/y)/\ell),
$$
where $\mu_{\rm M}$ denotes the Möbius function. We show that $Z[f]$ equals a constant depending on $x$ up to $o(1)$ in $L^2(D,d\nu)$.

### 2.1. Ordinary moment bounds

For $a=1,2$ one has
$$
 \sum_{n\asymp x}|S_f(n)|^a\ll_f x/L,\qquad
 \sum_{\substack{n\asymp x\\ P^-(n)\le x^\eta}}|S_f(n)|^a
                  \ll_f\eta x/L+o_f(x/L)                              \tag{8}
$$
for fixed $0<\eta<1/4$, with $P^-$ the least prime factor. The fixed endpoints implicit in $\asymp$ may enter the constants.

Indeed Fourier inversion of $f$ gives divisor products $\prod_{p\mid n}(1-e^{iv\log p/L})$. For the second moment apply Cauchy–Schwarz with the weight $|\widehat f(v)|$. In either case it suffices to treat
$$
 b(n)=\prod_{p\mid n}\min(2,|v|\log p/L)^a .
$$
Uniformly for $\sqrt x\ll X\ll x$,
$$
 \sum_{n\asymp X} b(n)
   \ll \frac X{L}\sum_{m\ll X}\frac{b(m)}m
   \ll \frac X{L}(1+|v|)^{O(1)}.
$$
For the first inequality insert $\log n=\sum_{p^k\parallel n} k\log p$, use $b(p^k)\le4$ and $\sum_{p^k\le z} k\log p\ll z$. For the second use an Euler product, splitting the prime sum at $x^{1/(1+|v|)}$ and applying Mertens' estimates. To require a small factor, remove its exact power $p^k\le\sqrt x$ first and sum the factor $b(p)/p^k$ over $p\le x^\eta$. This costs $O(\eta(1+|v|)^2)$. Powers above $\sqrt x$ with these small bases divide $O(x^{1/2+\eta} L)$ integers in the range, and $b(n)\le 4^{\omega(n)}=x^{o(1)}$ there. Integrate the bounds using rapid decay. This proves (8).

### 2.2. Averaging a short divisor sum

Let $Q=x^\theta$ and $a_q=\sum_{d\le Q,\ q\mid d}\mu_{\rm M}(d) f(\log d/L)/d$. The periodic mean square of $S_f$ is $\sum_{q\le Q}\varphi(q)|a_q|^2$ by grouping the Fourier series into reduced fractions. It differs from the average over $x<n\le2x$ by $O_f(Q^2/x)$, by opening the divisor pair and counting multiples of the least common multiple. Hence
$$
                   \sum_{q\le Q}q|a_q|^2\ll_f(\log L)/L               \tag{9}
$$
by (8) and $q/\varphi(q)\ll\log\log(3q)$ for $q\ge2$.

Replace $\log(n/y)/\ell$ by $(n-y)/(\ell y)$ in $Z[f]$. This costs $o(1)$ uniformly on $D$ by Lipschitz continuity, $|S_f(n)|\ll x^{o(1)}$ and the $O_g(\ell)$ change of argument on the support. Set $v=y/x$, $e(t)=e^{2\pi it}$. Poisson summation on each divisor progression expresses the resulting sum divided by $L$ as
$$
        \sum_{q\le Q} a_q
         \sum_{\substack{b\in\mathbb Z\\(b,q)=1}}
              e(by/q)\,\widehat g(-2\pi b\ell x v/q).
$$
The zero frequency contributes $a_1 W$. At nonzero frequencies both the transform and its derivative in $v$ are $O_{\rho,g}((1+|b|H/q)^{-1})$, since $g$ and $tg(t)$ have Fourier decay of order two. For fixed $v\in[\rho,1]$ the sum of the squared amplitudes, including $a_q$, is therefore at most
$$
                     \ll_{\rho,g} H^{-1}\sum_{q\le Q} q |a_q|^2 .
$$
Distinct reduced fractions are separated on the line by at least $Q^{-2}$. The continuous form of the [additive large sieve](https://kskedlaya.org/ant/chap-largesieve.html) bounds the mean square in $dy/x$ by $O(1+Q^2/x)$ times the squared amplitude sum. One can also see this by majorizing $[\rho x,x]$ by a constant multiple of a translated squared sinc of width $O(x)$ whose Fourier transform is supported in $[-1/x,1/x]$. To restore the dependence $v=y/x$, write each amplitude as its value at $\rho$ plus the integral of its derivative from $\rho$ to $y/x$, and use Minkowski with the same bound. Apply first to finite sums and then pass to the limit. By (9),
$$
         \int_D |Z[f]-L a_1W|^2d\nu
                \ll_{f,\rho,g} L(\log L)/H+o(1)=o(1).                \tag{10}
$$
No estimate for a single prime pair enters (10).

## 3. Passing from products to divisor scores

For a vector of $j+1$ entries summing to 1 set
$$
        J_f(t_0,\ldots,t_j)
          =\sum_{B\subseteq\{0,\ldots,j\}}(-1)^{|B|}
                               f\left(\sum_{i\in B}t_i\right).
$$
We also write $J_f$ for this family evaluated as a function of the $j$ marked entries. For a fully symmetric family, integrating against $d\sigma_j$ is equivalent to integrating against
$$
                  d\lambda_{j+1}=\frac{dt_1\cdots dt_j}{(j+1)!\prod_{i=0}^j t_i}.
$$
Indeed $d\sigma_j=(j+1)t_0\,d\lambda_{j+1}$ and symmetry allows averaging the multiplier to 1. Thus by the [divisor-score isometry, Theorem 45, Section 2](FourPrimeVariance.md#2-norm-of-the-test),
$$
                          \|J_f\|^2=\int_0^1 |f'(u)|^2du .            \tag{11}
$$
For $f$ supported in $[0,\theta]$ on the positive half-line, this identity follows there by Laplace transformation on the full simplex and approximation. Equivalently for exponential tests $e^{-zu},e^{-wu}$ the transform in the total mass with parameter $r$ is $zw/(r(r+z+w))$ for the inner product, the transform of $\int_0^T zw e^{-(z+w)u}du$. Fourier inversion after exponential damping gives (11).

Let $e_0$ be 1 on the atom and zero otherwise. Let $b$ vanish except for $b_1(t)=-t h(t)$ for a smooth antisymmetric $h$ compactly supported in $(0,1)$. We claim that for any fixed $\beta\in\mathbb R$,
$$
    \limsup\int_D |Z_g-W|^2\,d\nu
                  \le \mathcal Q(e_0-\beta J_f+b)\,V/c.               \tag{12}
$$

First multiply $J_f$ by $\prod_{i=0}^j\chi_\eta(t_i)$, where $\chi_\eta$ is smooth, zero below $\eta$, one above $2\eta$ and between zero and one. Denote the resulting finite family by $s^{(\eta)}$. It converges in the norm of (11) by dominated convergence, so (2) also gives convergence in the quadratic seminorm.

For fixed $\eta$ let $x\to\infty$. We have
$$
 \int_D |Z_{s^{(\eta)}}-Z[f]|d\nu\ll_{f,\rho,g}\eta+o_{\eta,f,\rho,g}(1).
                                                                         \tag{13}
$$
To see this, work on the fixed range $n\asymp x$ contributing to the convolutions. Each coefficient costs at most $O_g(1/x)$ per unit absolute mass when integrated in $d\nu$. On the cut off support all $n_i$ including $n_0$ are at least $x^{\eta/2}$ for large $x$. Integers with a square of a prime above $x^{\eta/2}$ cost $o_\eta(1)$ by counting multiples, since the number of factors on this support is bounded in terms of $\eta$. The complementary small-prime part for $Z[f]$ is controlled by (8). For a squarefree product, the cutoff and $J_f$ can be evaluated at the actual logarithms of the primes divided by $L$, with $O_\eta(1/L)$ error in each function because the discrepancy in $t_0$ is $O_\rho(1/L)$. All the $j!$ orderings of the marked primes then give the same value. Summing over the distinguished prime contributes $\sum_{p\mid n}\log p=\log n=L+O_\rho(1)$. There are $O_{\eta,\rho}(x/L)$ integers with no prime factor below $x^{\eta/2}$ by the upper sieve, so the total error from these replacements is $o_\eta(1)$. The common symmetric score equals $S_f(n)$. Removing the cutoff costs $O_f(\eta)+o(1)$ by (8) with $2\eta$, proving (13).

Likewise $Z_{e_0}=Z_g+o(1)$ in $L^1$ by the proper prime power bound, and $Z_b=o(1)$ in $L^1$. For the latter, the two terms at distinct primes $p,q$ with $pq\asymp x$ have sum of coefficients
$$
 -\frac{\log p\log q}{L}\big(h(\log p/L)+h(\log q/L)\big)=O_h(1)
$$
by antisymmetry, with $O_h(x/L)$ possible products. The same square bound suffices for all other terms.

Write $\Pi$ for subtraction of the mean on $D$. From (3), (10), (13) and the preceding observations,
$$
 \limsup\left|\int_D F\,\Pi Z_g\,d\nu\right|
   \le \sqrt{\mathcal Q(e_0-\beta J_f+b)V/c}\,
                          \limsup\|F\|_{L^2(D)}
                                                                         \tag{14}
$$
for every sequence of uniformly bounded real $F=F_x$. In fact apply (3) to $e_0-\beta s^{(\eta)}+b$ after projection, use (13) against the bounded test, and send $\eta\downarrow0$. Projection removes all constants, including the one in (10).

To take $F=\Pi Z_g$ by truncation it suffices to have $\int_D|Z_g|^3d\nu\ll_{\rho,g,c}1$. Here is a proof to control any loss in (13) at large values of the prime count. Up to constants, $|Z_g|$ is bounded by $L/H$ times the number of primes at distance $\ll_g H$ from $\lfloor y\rfloor$. For $1\le k\le3$ distinct shifts $h_i$ in this range the [Selberg upper sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) gives a count of at most
$$
 \ll_{\rho,g} \frac{x}{L^k}
    \prod_{i<j}\prod_{p\mid(h_i-h_j)}(1+C/p)
$$
of integers $n\asymp x$ with all $n+h_i$ prime, for an absolute $C$. For this bound one may sieve only at $p>6$ using the number of distinct shifts modulo $p$. The product over noncolliding primes is bounded by Mertens' theorem, with each collision costing $1+O(1/p)$. The usual Selberg normalization lower bound follows by retaining primes through a sufficiently small fixed power of $x$ in the Euler product so that its mean log divisor is below half the log level, as in [Theorem 20, Section 3](BothComposite.md#3-uniform-sieve-after-fixing-some-factors). The rounding error summed with the square weights is negligible at a fixed small power level. The shift product has bounded average by Hölder, since each fixed moment of $\prod_{p\mid d}(1+C/p)$ has bounded average over $1\le d\ll H$ by expansion over divisors. Expanding the cube now gives $O((L/H)^3\sum_{k=1}^3(H/L)^k)=O(1)$.

Apply (14) on a subsequence attaining the limsup of $\|\Pi Z_g\|_2$, with $F$ the truncation of $\Pi Z_g$ at absolute height $K$. The lost inner product is $O(1/K)$ by the cubic moment. Let $K\to\infty$ and use (2) of Theorem 113 for the mean. This proves (12).

## 4. A two-parameter choice

Take the limiting ramp $f_*(u)=(1-2u)_+$ on $[0,1]$. It is approached in derivative $L^2$ by smooth functions supported on the right strictly below $1/2$, by cutting the ramp a little earlier and smoothing. By (11)–(12) we may take the limit in the right hand side. Let $r=J_{f_*}$. Then
$$
       r_0=1,\qquad r_1(t)=2\min(t,1-t),\qquad \|r\|^2=2 .
$$
All $r_j$ for positive even $j$ vanish. Indeed the list size $j+1$ is then odd and at least 3. Complementary subsets pick out the affine difference $f_*(u)-f_*(1-u)=1-2u$, whose alternating sum vanishes.

Take $b_1(t)=-\alpha t(1-2t)$ by smooth antisymmetric approximation in (12). Its norm squared is $\alpha^2/6$ and its inner product with $r_1$ is zero by reflection. The only adjacent nonzero pair in (2) is at $j=0,1$, so for $s=e_0-\beta r+b$,
$$
 \begin{aligned}
 \|s\|^2&=(1-\beta)^2+\beta^2+\alpha^2/6,\\
 \int_0^1 s_1(t)\,dt&=-\beta/2+\alpha/6,\\
 \mathcal Q(s)&=1-\beta+\beta^2+\alpha^2/6-(1-\beta)\alpha/3 .
 \end{aligned}                                                       \tag{15}
$$
Completing squares gives $\mathcal Q(s)=7/10+5(\beta-2/5)^2/6+(\alpha+\beta-1)^2/6$. Thus $\beta=2/5,\ \alpha=3/5$ give $7/10$, proving (1).
