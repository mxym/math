# An opposite sign forced on genuine two- and three-prime products

We use [Proposition 93](PredecessorInteractions.md), including its shift-one preprint input, and [Proposition 92](PowerRanks.md). Retain $G(N),I,L,k,r,\mathbf a,A,h,w(h),P,Q$ and the unnormalized inner product of Proposition 93. Use $W_N=\mathfrak S(N)|I|$ and $g_N=G(N)/W_N$ as in Proposition 92.

Refine each bin of Proposition 93 by **also** recording the residue of the coordinate modulo
$$
       M=\prod_{\ell\le y}\ell,\qquad y=\sqrt{\log L}.
$$
Here $\ell$ runs over primes. We have $M=L^{o(1)}$ and $M$ is smaller than all the primes in the bands. In this note $E_i$ and $\Delta=\prod_{i=1}^r(1-E_i)$ use these refined bins. Define
$$
 \sigma_M(N)=2C_2\!
    \prod_{\substack{2<\ell\le y\\\ell\mid N}}\frac{\ell-1}{\ell-2}
    \prod_{\substack{\ell>y\\ \ell\nmid N-1}}
                 \left(1+\frac1{(\ell-1)(\ell-2)}\right),
 \qquad \theta_N=\sigma_M(N)/\mathfrak S(N).
$$
Then $\sigma_M(N)\ge 2 C_2$ and $\theta_N\le1+O(1/y)$. There is no need for a uniform lower bound close to 1 on $\theta_N$.

For $j=2,3$, $0<\tau<1/4$ fixed, put
$$
 C_j(n)=1_I(n)\frac{L}{(\log n)^j}
       \sum_{\substack{q_1\cdots q_j=n\\q_i>N^\tau\ {\rm prime}}}
                                  \prod_i\log q_i,\qquad
 Q_j(\mathbf a,h)=C_j(N-1-Ah).
$$
Use zero outside $I$. The tuples are ordered and repeated primes are allowed. Both $Q_j$ vanish on prime arguments. Write $T_j(\tau)$ for $T_j$ of Proposition 92 restricted to prime factors $>N^\tau$ and set
$$
       m_2(\tau)=1-2\tau,\qquad
       m_3(\tau)=(1-3\tau)^2/2.
$$

**Proposition 94.** As $N$ tends to infinity through the even integers,
$$
 \begin{split}
  \langle\Delta P,\Delta Q\rangle/W_N
           &=g_N-\theta_N+o(1),\\
  \langle\Delta P,\Delta Q_j\rangle/W_N
           &=T_j(\tau)-\theta_N m_j(\tau)+o_\tau(1)\qquad(j=2,3).
 \end{split}                                                       \tag{1}
$$
In each case the sum of absolute correlations on all nonempty proper subsets of the coordinates, in the notation $D_T$ of Proposition 93, is $O_\tau(NL^{-4})$ before normalization.

In particular with $\tau=10^{-5}$, every sufficiently large even $N$ satisfies
$$
 \begin{split}
 \tfrac12 g_N+\langle\Delta P,\Delta(Q_2+Q_3)\rangle/W_N
                              &>.0259,\\
 g_N+\langle\Delta P,\Delta(2Q_2+\tfrac83 Q_3)\rangle/W_N
                              &>.3213.                               \tag{2}
 \end{split}
$$
Thus if $G(N)=0$, the same projection of $P$ must have negative correlation of order at least $|I|$ with the prime test and positive correlation of order at least $W_N$ with both displayed composite tests. For the negative assertion the error in the first line of (1) can be taken $O(N L^{-\delta})$ **before** normalization, for some $\delta>0$. For a sufficient bound one may seek
$$
        \limsup\frac{\langle\Delta P,\Delta(Q_2+Q_3)\rangle}{W_N}
                                                       \le .0259 .
$$
The upper bound is not proved. The two prime-product tests in (2) concern actual central integers. The resampling used in constructing $\Delta$ neither changes $h$ nor breaks any recorded local congruence.

## 1. Retaining the residues

The diagonal and Type I estimates of Proposition 93 before averaging $\mathfrak S(D)$ use only preservation of counting measure, the bin width and the multiplier sizes. All three remain valid. For its Type II estimate (6), split the selected coordinate $a_i$ into the residue classes of each of its $k$ prime factors. This costs at most $M^k=L^{o(1)}$ choices, with $k$ fixed. In a subinterval of a band the set of primes in one class has reciprocal mass $o(1)$ by Siegel–Walfisz. Write its indicator as the difference of two indicators permitted by [JLL (4.1)](https://arxiv.org/html/2611.12467v2#S4.SS1). Indeed choose a disjoint subset in the same subinterval of reciprocal mass $.3+o(1)$, possible by the total mass $\log(3/2)+o(1)$ and the bound on a single prime reciprocal. Use the union minus this subset. Expanding over the $k$ factors costs at most another $2^k$. All the power savings in (5) of Proposition 93 remain sufficient.

For $D=A(N-1)+b$ we now have $D\equiv AN\bmod M$. Thus its small prime factors up to $y$ are prescribed. In (12)–(13) of Proposition 93 use odd $c\le L^{100}$ coprime to $M$. Count the new coordinate in the fixed bin class modulo $M$ and any specified unit class modulo $c$. The estimates use moduli $Mc$ and $M$ in Siegel–Walfisz, both below $L^{101}$ for large $N$. The reference count in the joint class is the count in the bin class divided by $\phi(c)$, with the same arbitrary log precision on average. There are at most $M$ times as many bins. The divisor tail argument there applies unchanged to primes above $y$. It gives
$$
     \mathbb E\,\mathfrak S(D)=\sigma_M(N)+O(L^{-14}),
$$
where the possible factor $O(\log L)$ for the fixed small primes has been absorbed. This proves the first line of (1) with the stated stronger error.

## 2. The two composite sources

We give details for replacing the second prime in Proposition 93. One has $0\le C_j(n)\ll L$ by uniqueness of factorization. On the unchanged row, proper powers among the factors cause total loss $O(N^{1-\tau}L^2)$ after removal of the multiplicity weights, by counting square multiples. The nonunit condition in $T_j$ removes at most the primes $p\in I$ dividing $N$, with negligible cost. The argument of Section 2 there for deficient bands also applies. In the sieve choose $1/J<\tau$. Every complement counted by $C_j$ then avoids the same two-root sieve on the opposite arm, and the extra forbidden class on $p-1$ is unchanged. Hence
$$
                 \langle P,Q_j\rangle=W_N T_j(\tau)+O_\tau(NL^{-\delta})
$$
for some $\delta>0$. For any nonempty resampling the estimate on $R$ in Section 3 there uses only boundedness by $O(L)$ of the second weight and its independence of the coordinate being summed within a bin.

Here is the progression input needed in Section 4 there. For $m\le N^{.26}$ let
$$
 \mathcal E_j(m)=\max_{J'\subseteq I,\ (c,m)=1}
    \left|\sum_{n\in J',\,n\equiv c\bmod m} C_j(n)
                -\frac1{\phi(m)}\sum_{n\in J'}C_j(n)\right|
$$
with $J'$ an interval. Then
$$
                  \sum_{m\le N^{.26}}\tau_3(m)\mathcal E_j(m)
                                    \ll_{\tau,F}NL^{-F}              \tag{3}
$$
for every fixed $F$. The principal sum may be unrestricted since a nonunit needs a prime divisor $\ell>N^\tau$ of $m$. Their contribution divided by $\phi(m)$ is $O_\tau(N^{1-\tau}L^2/\phi(m))$.

For completeness, take the last prime as one variable and the ordered product of the preceding primes as the other, with dyadic lengths $X,Y\gg N^\tau$, $XY\asymp N$. Their coefficients before the common factor $L/(\log n)^j$ are bounded by $O(L^j)$ and the last prime has its usual log weight. Use partial summation for the common factor. To justify the interval maximum, smooth the interval in $\log(n/N)$ at width $L^{-B}$ for arbitrarily large fixed $B$. The boundary costs $O(L^j(NL^{-B}/m+1))$ per modulus by counting integers, as each integer has bounded multiplicity. Separate the smooth function by Fourier inversion. The transform has a bound independent of the endpoints, with integral $O_B(\log L)$ and tail $O_F(L^{-F})$ past $L^{2B}$ by integration by parts. Small frequencies give factors $a^{it},q^{it}$ on the two variables.

Use the [full-scale large sieve argument](AllPrimeMultipliers.md#1-convolution-in-full-scale-progressions) on each separated sum. Explicitly, expand the error with the coprime principal by characters and write $m=fv$ with primitive conductor $f>1$. Apart from fixed log powers and the harmonic sum over $v$, Cauchy and the multiplicative large sieve bound a dyad $f\asymp D$ by
$$
       \frac{\sqrt{(X+D^2)X(Y+D^2)Y}}{D}
                       \ll N(D^{-1}+X^{-1/2}+Y^{-1/2}+D/\sqrt N).
$$
This suffices at $D\ge L^{H}$ with $H$ large. At $f<2L^H$ use Siegel–Walfisz on the last prime, with partial summation and $|t|\le L^{2B}$, discarding the prime divisors of $v$ at negligible cost. This gives arbitrary log savings also there. These bounds first treat the unweighted sum of discrepancies. The trivial per-modulus upper $O(NL^2/m)$ and Cauchy's inequality with the fixed divisor harmonic moment supply $\tau_3(m)$ at the expense of increasing the requested log saving. This proves (3).

For the Type I estimate (9) of Proposition 93 write $b'=bd$ and $e=sf$ as there. If the class of $q$ modulo $b'e$ fails to be a unit, it can contribute only for an $\ell>N^\tau$ dividing both $e$ and $dD$. Such primes must divide $D$ since $d=N^{o(1)}$. Sum the crude progression upper $O(L(N/(b'e)+1))$ over these $e\le N^{.24}$, including the $O(L)$ divisor coefficient. The total is $O_\tau(N L^4 N^{-\tau}/b')$ since $\sum_{\ell\mid D,\,\ell>N^\tau}1/\ell\ll L N^{-\tau}$. The determinant condition on all other terms is thus retained without charging a nonunit class the principal term.

On unit classes (3) gives (10) of Proposition 93. Use the discrete principal sum of $C_j(q)$ throughout in place of integration in $q$. All estimates for the small-prime sieve and the rough sums there are uniform in $v$, so the calculation with $v=1+(A/b)(N-1-q)$ gives
$$
      \frac{\mathfrak S(D)}{bd}
                  \sum_{q\in I,\ v\in I} C_j(q)
$$
in place of $|\mathcal I_{A,b}|\mathfrak S(D)/(Ad)$. Here $1/(bd)$ comes from the progression of $q$ itself. Replacing $b$ by $A$ in the denominator and dropping the cut on $v$ costs at most $O((N/(Ad))\,r L^{-38})$ by the bin width and $C_j\ll L$. Consequently, for every nonempty $S$ we get
$$
   \langle P,E_S Q_j\rangle
          = m_N\sigma_M(N)\sum_{n\in I} C_j(n)+O_\tau(N L^{-5}).
$$
The common discrete sum is kept until the alternating expansion of $\Delta$ is over.

By the ordinary prime number theorem,
$$
             |I|^{-1}\sum_{n\in I}C_j(n)\longrightarrow m_j(\tau).
$$
Indeed, after fixing the first $j-1$ factors with product $a$, sum the last log-weighted prime on $I/a$ with the cutoff $q_j>N^\tau$. The uniform absolute error is $o_\tau(N/a)$ throughout the contributing range. The other factors give the product of $d(\log q_i/L)$ by partial summation of $(\log q_i)/(q_i L)$. Since $\log n/L=1+O(1/L)$ on $I$, the limit is the volume on $t_i>\tau$, $\sum_{i<j} t_i<1-\tau$, equal to $(1-j\tau)^{j-1}/(j-1)!$. The terminal partial interval has limiting measure zero. This proves (1).

## 3. The positive discrepancy

For $j=2,3$ the angular upper estimate of Proposition 92 gives
$$
       \limsup (T_j-T_j(\tau))\le 4(m_j(0)-m_j(\tau)).
$$
One may first stay away from all coordinate faces, then use the small-factor estimate there. For the two logarithmic products this also follows by fixing the least prime of size at most $N^\varepsilon$ and marking a largest prime of size at least $N^{1/j+o(1)}$. With the other factors of product $a$ fixed, upper-sieve the marked prime $q$ and $N-aq$ to $N^{1/(100j)}$. The number on the required interval is $\ll_j N\mathfrak S(N)(a/\phi(a))/(a L^2)$ by the two-root sieve. Summing the remaining log weights against the prime reciprocals costs $O_j(\varepsilon)$ after normalization, since $\sum_{p\le N^\varepsilon}(\log p)/(p L)\ll\varepsilon$ and $a/\phi(a)\le 2^{j-1}$.

Thus the lower limit of the first left side in (2) is at least
$$
           1.52608-1.5-3(5\tau-9\tau^2/2)>.02593 .
$$
For the second use the formula of [Proposition 92, Section 8](PowerRanks.md#8-equal-coefficients-for-the-two-convolutions) at $l=8/3$. With $m=4\log 2-\pi^2/6$ use $d_2=b_2+1-m$ from Section 9. It gives
$$
 \liminf(g_N+2T_2+\tfrac83 T_3)\ge
       4-4\left(E_{8/3}+\frac{.113796+.142847380+1-m}{2}\right)
               >3.65509 .
$$
Subtract $10/3+3(12\tau-12\tau^2)$ to obtain a lower limit $>.32139$. This proves (2).
