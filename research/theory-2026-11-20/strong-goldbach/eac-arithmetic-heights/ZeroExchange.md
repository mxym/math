# Exchanging zeros in the relative-interval mean square

**Theorem 115 (conditional).** Assume RH for the Riemann zeta function. In [Theorem 113, Section 2](ShortGoldbachIntervals.md#2-the-quadratic-upper-bound-on-rh) the quadratic upper bound can be replaced by
$$
             \limsup_{x\to\infty}\int_D |Z_g-W|^2\,d\nu
                           \le \frac{5V}{6c}.                         \tag{1}
$$
Here $g$ is any of the real continuous compactly supported tests specified there, $H=c\log^2 x$, $\ell=\log(1+H/x)$, $D=[\rho x,x]$ and $d\nu=dy/x$. In particular [Theorems 113 and 114](ManySums.md) hold with $V$ replaced by $5V/6$ in the variance and in the definition of $d$. **Every sufficiently large real $x$ admits a positive proportion of well-represented even integers in $(x,x+.658\log^2 x]$**, in the precise sense of (2) of Theorem 114. Indeed $.78954\cdot5/6=.65795$.

The basic cancellation is finite-dimensional. At frequency $L=\log x$, a coefficient of the phase $e^{iL\gamma}$ can be modified by a local sum over other zeros, using an antisymmetric function of the fractions $t,1-t$ of the total frequency. The two- and three-level correlations determine the energy of the modified coefficients. The total frequency in the phase is $L$ itself throughout the exchange, even though the zero statistics are normalized by $\log(1/\ell)$.

## 1. Local zero sums and their second moments

Put $Y=1/\ell$, so $\log Y/L\to1$. All ordinates are signed and repeated with their multiplicities. Take any real $h\in C_c^\infty(0,1)$ such that $h(1-t)=-h(t)$. Define
$$
 k(s)=\int_0^1 h(t)e^{its}\,dt,\qquad
 M_\gamma=\sum_{\gamma'}k(L(\gamma'-\gamma)).
$$
These sums converge absolutely. We claim that for continuous compactly supported $P$ on $\mathbb R$,
$$
 \frac{2\pi}{Y\log Y}\sum_\gamma P(\gamma/Y)|1+M_\gamma|^2
   \ \longrightarrow\ \int_{\mathbb R}P(u)\,du\ \mathcal E(h),
 \qquad
 \mathcal E(h)=1+2\int_0^1 t h(t)\,dt+\int_0^1 t h(t)^2\,dt .          \tag{2}
$$

We use [Rudnick and Sarnak, *Zeros of principal L-functions and random matrix theory*, Theorems 3.1–3.2, pp. 19–20 and the cutoff argument on pp. 36–37](https://empslocal.ex.ac.uk/people/staff/mrwatkin/zeta/rudnick-sarnak.pdf#page=20), with degree one. The relevant correlations sum over **all** tuples, allowing equal indices. For two and three ordinates, a smooth Fourier test $\Phi(\xi)$ on $\sum \xi_j=0$ supported in $\sum|\xi_j|<2$ has limiting correlation
$$
                \Phi(0)+\sum_{i<j}\int_{\mathbb R}|v|\,
                                  \Phi(v(e_i-e_j))\,dv .              \tag{3}
$$
The convention for the plane measure is $\delta(\sum \xi_j)\,d\xi$ and for the exponential it is $e^{2\pi i z}$, with scaled ordinates $\gamma\log Y/(2\pi)$. A simultaneous change of all frequency signs has no effect on (3). One may extend a compact test on the plane smoothly to a sufficiently thin neighborhood. The height factor for a common interval of ordinates $[aY,bY]$ is $b-a$ with the normalization in (2).

For the term $M_\gamma$ the frequencies are $(-t,t)$. Thus the pair term is $\int t h(t)\,dt$. For $|M_\gamma|^2$ the frequencies are $(s-t,t,-s)$ with test $h(t)h(s)$. Their absolute sum is $2\max(s,t)$, strictly below 2 on the support. Only the pair of the last two coordinates survives in (3), at $s=t$, giving $\int t h(t)^2\,dt$. The constant term uses the ordinary zero count. This explains (2).

Here are the details justifying the changes of cutoff and scale in this application.

* For a fixed interval $[aY,bY]$ we may replace the restriction on all the ordinates by the restriction on the first alone. If that ordinate is within 1 of either endpoint the absolute sum costs $O_{a,b,h}((\log Y)^3)$ by the unit interval zero bound and rapid decay. Otherwise a tuple meeting the difference of the cutoffs has some distance greater than 1, giving an arbitrarily high saving in $\log Y$ from the kernel. For example the sum of the absolute kernel over such a distant ordinate is $O_{a,b,h,N}((\log Y)^{1-N})$ for any fixed $N>2$.
* The change from $\log Y$ to $L$ in the scale changes the test and all its Schwartz seminorms of the difference by $o(1)$. To see that the normalized sums stay bounded on absolute majorants, cover the height range by bins of width $1/\log Y$ with counts $n_j$. For $m=2,3$ the estimate $\sum_j n_j^m=O(Y\log Y)$ on any fixed enlarged height range follows from (3). Take a nonnegative Schwartz function $u$ with sufficiently small compact Fourier support and $u\ge1$ on $[-1,1]$ (a rescaled squared transform of a bump), and test with $\prod_{j=2}^m u(z_j-z_1)$ on the scaled ordinates. This dominates tuples from the same bin, with the required Fourier support. For any fixed offsets of the other bins, Hölder gives the same count bound for the product of bin counts. Sum the offsets against a summable power decay. Ordinates farther than 1 can again be discarded with the unit interval bound. This proves the required continuity. It also allows replacing $\log(bY)$ by $\log Y$ for any fixed $b>0$.
* Approximate $P$ by steps using this absolute bound. Equivalently one can first prove the statement for positive heights, reflect for negative heights and let the size of the central omitted interval tend to zero using the same count bound at its own fixed multiple of $Y$.

This proves (2) without any correlation input outside the open support range of (3).

## 2. Exchanging two ordinates before applying the quadratic bound

For fixed $R>0$ let $w_R$ be the weight in Theorem 113 and put
$$
 \|F\|_R^2=\int w_R(v)|F(v)|^2\,dv,\qquad
 S_P(v)=\sum_\gamma P(\gamma/Y)e^{i(L+v)\gamma}.
$$
For $P$ smooth with support in a fixed compact interval and bounded $C^1$ norm, we have
$$
 \left\|\sum_\gamma P(\gamma/Y)M_\gamma e^{i(L+v)\gamma}\right\|_R
                              =o(\sqrt Y L).                           \tag{4}
$$
The constants here may depend on the fixed $h,R$ and the support and norm bounds for $P$.

For a dual test $F$ with $\|F\|_R\le1$, set
$$
 B(t)=P(t/Y)\int w_R(v)\overline{F(v)}e^{ivt}\,dv .
$$
By Plancherel and the compact support of $w_R$, the integral as a function of $t$ has bounded Sobolev norm $H^2$ depending only on $R$. Hence
$$
 \sum_{j\in\mathbb Z}\sup_{t\in[j-2,j+2]}\bigl(|B(t)|^2+|B'(t)|^2\bigr)
                                                   \ll_{R,P}1 .        \tag{5}
$$
Use the one-dimensional $H^1$ bound for the integral and for its derivative separately, then the product rule.

With $s=L(\gamma'-\gamma)$, the identity
$$
 e^{iL\gamma}k(s)=-e^{iL\gamma'}k(-s)
$$
follows by $t\mapsto1-t$. Thus the pairing on the left of (4) is
$$
       \tfrac12\sum_{\gamma,\gamma'}e^{iL\gamma} k(s)
                                         (B(\gamma)-B(\gamma')).       \tag{6}
$$
All exchanges are justified by rapid decay and compact support of $B$.

For $|\gamma'-\gamma|>1$ the absolute kernel sum for each $\gamma$ on the support is $O_N(L^{1-N})$. Also $\sum_\gamma |B(\gamma)|=O(\sqrt Y L)$ by (5) and the unit interval count. For the remaining pairs at least one ordinate is in the support, hence both are $O(Y)$. Their total absolute kernel mass is $O(YL)$ by the two-bin estimate in Section 1. Furthermore
$$
 \begin{aligned}
 \sum_{|\gamma'-\gamma|\le1}|k(s)|\,|B(\gamma)-B(\gamma')|^2
   &\ll \sum_{j}\sup_{[j-2,j+2]}|B'|^2\cdot O(L^2)\cdot O_h(L^{-2})\\
   &\ll 1 .
 \end{aligned}
$$
Here only bins of unit length meeting the support or its unit enlargement are needed. The two factors are the number of pairs per bin and the bound on $|\gamma'-\gamma|^2|k(s)|$, respectively. Hence (6) is $O(\sqrt{YL})+o(\sqrt Y L)$ by Cauchy–Schwarz. Taking the supremum proves (4).

## 3. The improved mean square

We may now replace $P(\gamma/Y)$ in $S_P$ by $P(\gamma/Y)(1+M_\gamma)$ at the cost in (4). Apply the nonnegative Fourier transform bound (5) of Theorem 113 to these coefficients. The row sum is at most $(1+o_R(1))L$ uniformly for $|\gamma|\ll Y$, by the asymptotic there at large ordinates and boundedness on compact sets. Thus (2) and (4) give
$$
       \limsup\frac{\|S_P\|_R^2}{YL^2}
                          \le\frac{\mathcal E(h)}{2\pi}\int|P(u)|^2du . \tag{7}
$$
This works also for $P$ varying with $x$ on a common compact support with bounded $C^1$ norm and a uniform limit, using that limit on the right. In (2) the error from replacing $|P|^2$ by its limit is bounded by the uniform error times the normalized sum with a fixed continuous majorant of the support.

Use
$$
 P_\ell(u)=\int g(t)e^{\ell t/2+iut}\,dt
$$
times a smooth cutoff equal to 1 on $[-B,B]$ and zero outside $[-2B,2B]$, of values in $[0,1]$. For fixed $B$ this satisfies the conditions above. The omitted tail in (7), measured in the original norm divided by $\sqrt Y L$, tends uniformly to zero as $B\to\infty$ by the original row sum bound, $P_\ell(u)\ll_g(1+|u|)^{-2}$ and the unit interval zero count. In particular one need not estimate $M_\gamma$ at arbitrarily large heights. Taking $B\to\infty$ gives the right hand side $\mathcal E(h)V$ by Plancherel. In (4)–(5) of Theorem 113 the coefficients are $\ell P_\ell(\gamma/Y)$, so the factor converting (7) to the variance is $YL^2/x\to1/c$. The main term, prime powers and the final passage $R\to\infty$ are unchanged.

Finally, by antisymmetry,
$$
 \mathcal E(h)
   =1+\int_0^1(2t-1)h(t)\,dt+\tfrac12\int_0^1 h(t)^2\,dt
   =\frac56+\frac12\int_0^1(h(t)-(1-2t))^2\,dt .
$$
Approximate $1-2t$ by smooth antisymmetric cutoffs supported strictly inside $(0,1)$, **after** taking the limit in $x$ for each cutoff. This proves (1). No value of the three-level correlation at the boundary of its known support is used.

## 4. A limitation of adding further positive frequency fractions

The optimization above is already sharp for a larger class of corrections. Consider
$$
 M_\gamma^{(j)}=
  \sum_{\gamma_1,\ldots,\gamma_j}
   \int_{\mathcal D_j} h_j(t_1,\ldots,t_j)
     \exp\left(iL\sum_{r=1}^j t_r(\gamma_r-\gamma)\right)d\mathbf t ,
 \qquad
 \mathcal D_j=\{\mathbf t:t_r>0,\ \sum t_r<1\}.
$$
Take smooth compactly supported kernels symmetric in their $j$ arguments and satisfying, for $t_0=1-\sum_{r=1}^j t_r$,
$$
           \sum_{a=0}^j h_j(t_0,\ldots,\widehat{t_a},\ldots,t_j)=0 .    \tag{8}
$$
The hat means omission. This is the zero-sum condition when the distinguished ordinate is exchanged among the $j+1$ positions.

Under the normalized second moment of Section 1 the limiting vector $1+M^{(1)}$ for $h_1(t)=1-2t$ is orthogonal to every $M^{(j)}$ of this form with $j\ge2$. To see this use the all-index version of the same Rudnick–Sarnak formula. In degree $n$ it includes every matching of disjoint pairs, with one factor $|v|\,dv$ per pair, all unmatched frequencies zero. The proof for compact height tests is as in Section 1, using the bin bound of order $n$ with a sufficiently narrow Fourier support. For products of two kernels the Fourier support condition follows from $2\max(\sum t_r,\sum s_r)<2$ with compact margin.

For the inner product with 1 there are at least two strictly positive frequencies and only one negative frequency, so no matching survives. Against the one-variable correction there is at most one further negative frequency and the distinguished coordinate, leaving only $j=2$ possible. In that case the two matchings give, up to the common height factor, the integral
$$
 \int_{\mathcal D_2}tu\,h_2(t,u)\bigl((1-2t)+(1-2u)\bigr)\,dt\,du
       = 2\int_{\mathcal D_2}tu(1-t-u)h_2(t,u)\,dt\,du=0 .
$$
The vanishing follows by averaging (8) against the symmetric product $t_0t_1t_2$. Passage to the limiting one-variable kernel follows by its $L^2$ approximation and Cauchy–Schwarz. It is also orthogonal to all one-variable perturbations by the square completion in Section 3. Thus adding any finite list of these higher corrections cannot decrease the limiting energy below $5/6$. This restriction concerns the specified positive-frequency exchanges in the coefficient norm. Other estimates for the zero sum are not covered by it.
