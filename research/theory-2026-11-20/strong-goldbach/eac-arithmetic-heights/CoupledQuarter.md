# A coupled nonnegative divisor square beyond the quarter marginal

Let $N$ be a sufficiently large even integer, $L=\log N$, $z=\exp(\sqrt L)$, $n+m=N$. Take a fixed smooth nonnegative nonzero weight $W(n/N)$ supported inside $(1/3,2/3)$. We may work on the entire interval, or impose $n\equiv b\bmod a$ for
$$
      a\le L^B,\qquad (a,2N)=1,\qquad (a,b(N-b))=1
$$
with any fixed $B$. The entire interval corresponds to $a=1$. Write
$$
 M_a=\frac{\mathfrak S(N)N\int W}{a L^2}\prod_{\ell\mid a}\frac{\ell}{\ell-2},
 \quad
 P_a=\sum_{\substack{n+m=N,\ n\equiv b\bmod a\\n,m\ \rm prime}}W(n/N).
$$
The singular series is as in [Theorem 20](BothComposite.md), prime divisors are denoted by $\ell$. All results here are unconditional.

**Theorem 72.** For any fixed $\epsilon>0$ there is a smooth real two-variable test $F$ with $F(0,0)=1$ and a constant
$$
          \frac{247}{976}-\epsilon<\alpha<\frac{247}{976}
$$
such that the nonnegative weights
$$
 \Omega(n,m)=W(n/N)1_{P^-(nm)>z}
      \left(\sum_{d\mid n,\ e\mid m}\mu(d)\mu(e)
                          F(\log d/L,\log e/L)\right)^2             \tag{1}
$$
on the stated progression satisfy, with $c_F=\int_0^\infty |\partial_y F(0,y)|^2\,dy$ and $4<c_F<4+\epsilon$,
$$
 \sum\Omega\sim\frac{c_F}{\alpha}M_a,\qquad
 \sum_{n\ {\rm prime}}\Omega\sim c_F M_a,\qquad
 \sum_{m\ {\rm prime}}\Omega\sim c_F M_a.                           \tag{2a}
$$
In particular both marginal prime probabilities tend to $\alpha$. The weighted mass with both entries composite satisfies
$$
       \sum_{n,m\ {\rm composite}}\Omega
            =c_F(1/\alpha-2)M_a+P_a+o(M_a).                        \tag{2b}
$$
All error terms are uniform over the indicated $a,b$. The construction uses only divisors $d,e<N^{.292}$ and no test of primality in defining (1). In particular it applies at $a=1$ with no further conditions on $N$.

If there is no prime pair on the support, the correlation coefficient of the two prime indicators under (1) tends to $-\alpha/(1-\alpha)$, approaching $-247/729$ as the construction approaches its limit. Equations (2) calibrate a test on composite pairs for positivity of $P_a$. They do not prove such positivity. We use the usual multidimensional Selberg sieve variational idea (compare [Maynard's sieve presentation](https://www.ias.edu/sites/default/files/video/SeminarPresentationJamesMaynard.pdf#page=27)). The additional input here is the enlarged joint support for a prescribed target, proved next.

## 1. A four-divisor comparison

Write $t_d=\log d/L$. Suppose $F$ is smooth, supported on the nonnegative quadrant a fixed positive distance inside
$$
                  6x+5y<3,\qquad 5x+6y<3,\qquad x,y<.292.           \tag{3}
$$
Smoothness here and below means that a smooth compactly supported extension to the plane exists. At each prime $\ell>z$ take two independent indicators of mean $1/\ell$, independently across primes, and extend each by multiplication to squarefree integers with primes $>z$, calling the resulting variables $X_d,Y_e$. Put
$$
  Z_F=\sum_{P^-(de)>z}\mu(d)\mu(e)F(t_d,t_e) X_d Y_e,\qquad
  V_z=\prod_{\ell\le z}(1-1/\ell).
$$
Then for every fixed $A$,
$$
     \sum\Omega=\frac{N\int W}a
         \mathfrak S(N)\prod_{\ell\mid a}\frac{\ell}{\ell-2}\,
                     V_z^2\,\mathbb E Z_F^2+O_A(NL^{-A}).          \tag{4}
$$

Here are details of the comparison. Expand the two copies of $F$ with divisors $d_i,e_i$ for $i=1,2$. Only rough divisors, meaning all prime factors $>z$, are needed. The progression labels are $r=[d_1,d_2]$ and $q=[e_1,e_2]$. We may require $(rq,N)=(r,q)=1$. Indeed physical terms with a prime $\ell>z$ of $N$ dividing $nm$ are negligible. To justify the use of divisor weights even for this set, the number of such $n$ is $\ll NL/z+L$ and Cauchy with fixed moments of divisor functions costs only logarithms. A common prime of $r,q$ would divide $N$. In the independent model the removed harmonic terms are also negligible, by the Euler product bound with local factors $(1+3/\ell)^2$ up to $N$ and the additional cost $O(\sum_{\ell\mid N,\ \ell>z}1/\ell+\sum_{\ell>z}1/\ell^2)$ in the sum. All fixed divisor moments used here are bounded in mean by powers of $L$ by the elementary divisor convolution bound.

For the small primes use the two Bonferroni truncations at adjacent orders about $K\log L$ as in [Theorem 70](PositiveMidpoint.md), before restoring signs of the coefficients. They cost $N^{o(1)}$ individual congruences, each with one extra class $n\equiv b_0\bmod c$ where $c=N^{o(1)}$ includes $a$ and is coprime to $qr$. In the principal term the small-prime factor, including the chosen progression, is
$$
   \frac1a\prod_{\ell\le z,\ \ell\nmid a}
          \left(1-\frac{2-1_{\ell\mid N}}{\ell}\right)
   =\frac{V_z^2}a\,\mathfrak S(N)
                   \prod_{\ell\mid a}\frac{\ell}{\ell-2}(1+O(L/z)).
$$
Choosing $K$ sufficiently large gives arbitrary log saving for the integrated remainder, since the total harmonic weights of all four divisors are at most a fixed power of $L$. We must justify a power saving in the summed nonzero frequencies for each extra congruence. The classes $0,N$ on $r,q$ can be interchanged by reflecting $n$. Below we orient them as $n\equiv0\bmod q,\ n\equiv N\bmod r$ with the longer label called $r$. Reflect $W$ and $b_0$ when necessary.

### 1.1. Factoring the long label

Use dyadic scales $Q,D$ with $Q\le D$ for $q,r$, denote their logarithms to base $N$ by $a_0,b_0'$ and set $\Gamma=a_0+b_0'$. Rounding errors suffice if $\Gamma<1-2\xi$ for a sufficiently small fixed $\xi>0$, since each label carries at most a fixed divisor function. Otherwise, denoting the individual logarithms on the longer side by $x_i$ and those on the shorter by $y_i$, put
$$
    g=(d_1,d_2),\qquad j=t_g,\qquad j'=t_{(e_1,e_2)}.
$$
Here $d_1,d_2$ denote the longer side's two divisors after orienting the two sides. Thus
$$
 b_0'=x_1+x_2-j+O(1/L),\quad a_0=y_1+y_2-j'+O(1/L).
$$
Write $d_1=gk,\ d_2=gl$, so $r=gkl$. The long coefficient is $\mu^2(g)\mu(k)\mu(l)$ with $(g,kl)=1$ and $(k,l)=1$. We may **drop the last condition throughout the comparison**, keeping the formal label $gkl$. Extra terms have a square $\ell^2$ with $\ell>z$ dividing this label. In the physical sum count the square multiples first, using Cauchy and divisor moments as above, since $\sum_{\ell>z,\ \ell\le\sqrt N}N/\ell^2\ll N/z$. In the principal sum use the same reciprocal estimate. This removal can be done before introducing the small-prime truncations. Thus the two factors have separate coefficients for fixed $g$. The orientation and box conditions are imposed on the formal labels throughout.

### 1.2. The exponents from the polygon

Write $s_i=x_i+y_i-1/2$, $d_i'=x_i-y_i$. Condition (3) gives, for a fixed $\delta>0$,
$$
       11s_i+|d_i'|\le1/2-\delta,\qquad
       d_1'+d_2'\ge j-j'-O(1/L).
$$
The second inequality uses the orientation of the scales. For $\{i,l\}=\{1,2\}$ this implies
$$
  5s_i+6s_l-d_i'\le1/2-\delta+6j'/11+O(1/L).
$$
Indeed the extra contribution $-(5|d_i'|+6|d_l'|)/11-d_i'$ is nonpositive if $d_i'\ge0$, and otherwise at most $6j'/11+O(1/L)$ by orientation. Consequently
$$
         3(\Gamma-1)+2j-x_i
     =\tfrac12(5s_i+6s_l-d_i'-1/2)-j-3j'+O(1/L)
     \le-\delta/2+O(1/L).                                        \tag{5}
$$
Also $\Gamma<12/11$ and $a_0\ge1-2\xi-.584-O(1/L)$.

### 1.3. The frequency sum

Use Poisson summation with $W$ on the progression of modulus $cqr$. The zero frequency gives precisely the indicated density. Truncate the nonzero frequencies at $N^\xi\max(1,cQD/N)$, with arbitrary power saving. For $|h|\asymp H$ write $\nu=\log_N H$. Thus $\nu\le\Gamma-1+4\xi$ for large $N$. With $k\asymp K_1,l\asymp K_2$ put $u_i=\log_N K_i=x_i-j+O(1/L)$. Equations (5) and (3) give, with fixed margins,
$$
               3\nu+j<u_i,\qquad 4\nu<a_0.                        \tag{6}
$$
Choose $\xi$ small relative to the support margin. In particular both $K_i$ have fixed positive power size and $H=o(K_i)$.

The extra small modulus does not change the power estimate. Apart from the smooth phase $e(hN/(cqr))$, the CRT phase after reciprocity is
$$
           e_q(-hN\bar c\,\bar r)\ e_c(h(b_0-N)\bar q\,\bar r),
$$
where $e_v(x)=\exp(2\pi i x/v)$. Split $k,l$ into classes modulo $c$ at a cost $N^{o(1)}$. At fixed $q$ the latter factor is then a weight in $h$. Smooth weights separate in dyadic log coordinates as in [Theorem 32, part 3](BeyondProduct.md), including the factor $\widehat W(hN/(cqr))e(hN/(cqr))$. The compact test on the individual logarithms can be kept in its slightly enlarged support by restricting the individual dyads to those meeting that support. Its separated coefficient norms are bounded by Fourier inversion, since the logarithms are divided by $L$. Separate the product restriction on $gkl$ by the half-integer Perron truncation of [Theorem 32, part 5](BeyondProduct.md). For the short label one can simply group the divisor pairs at each $q$ after separation, with divisor-bounded coefficients. If also partitioning the short divisors, it suffices to retain boxes meeting (3) and the label restrictions, since the exponent relations have fixed margins.

At fixed $g$ we may now use (2) of [Theorem 39](ReciprocalEnergy.md) for $K=K_1$, $J=K_2$, with numerator $-N\overline{cg}\bmod q$. The proof there is uniform for a different unit numerator at each $q$, by the permutation of residues in the fourth-moment orthogonality step. The four terms for the fourth power relative to $(QK_1K_2)^4$ have exponents
$$
     3\nu-u_2,\quad 4\nu-a_0,\quad
     3\nu+a_0-u_1-u_2-u_1,\quad 4\nu-2u_1 .
$$
All are strictly negative by (6) since $a_0\le b_0'=u_1+u_2+j+O(1/L)$. Multiply the resulting bound by the Poisson size $N/(cQD)$. Since $K_1K_2\asymp D/g$, the cost for this $g$ is $O(N^{1-\eta}/g)$ for some $\eta>0$ after harmless losses. The sum over $g$ costs only $O(L)$, and the congruences and dyadic costs are $N^{o(1)}$. This proves (4).

## 2. What the square and the two margins measure

For a smooth symmetric $F$ as in (3) impose also
$$
                  F(0,y)=0\qquad(y\ge\theta),\qquad \theta<1/4 .
                                                                    \tag{7}
$$
Write $g=\partial_x\partial_y F$. The independent model gives
$$
                (LV_z)^2\,\mathbb E Z_F^2
                    \longrightarrow \int_0^\infty\int_0^\infty g^2 .
                                                                    \tag{8}
$$
Indeed apply the Fourier calculation in [Theorem 70, part 2](PositiveMidpoint.md) in each coordinate. The two kernels there for the second moment multiply by independence. For complex parameters $b_i=1+it_i$ the limiting multiplier on the two transform copies is
$$
            \frac{b_1 b_2}{b_1+b_2}\frac{b_3 b_4}{b_3+b_4},
$$
where $b_1,b_2$ belong to the first coordinate and $b_3,b_4$ to the second. The polynomial domination from that calculation applies separately. Integrating two exponentials on the positive quadrant gives (8).

At a prime $n$ every divisor $d>1$ has $t_d>.292$. Thus the square reduces to $J_f(m)^2$ for $f(y)=F(0,y)$, with roughness still imposed. By (7) the large modulus of the single remaining side is at most $N^{2\theta}$. The prime-against-square calculation of [Theorem 70, part 3](PositiveMidpoint.md) gives
$$
                 \sum_{n\ {\rm prime}}\Omega\sim c_F M_a .
$$
Explicitly, for an unsieved rough modulus $t=[e_1,e_2]$ and a small sieve divisor $s$, $n$ has residue $N\bmod ts$ and residue $b\bmod a$. The congruences are incompatible if $(ts,a)>1$, and a unit residue otherwise requires $(ts,N)=1$. For the compatible unit classes Bombieri–Vinogradov is applied at modulus $ats\le N^{2\theta+o(1)}$. The reciprocal weights of $t$ may replace $1_{(t,N)=1}/\phi(t)$ as before. The small-prime factor after extracting $1/a$ is
$$
      \frac{a}{\phi(a)}\prod_{\ell\le z,\ \ell\nmid aN}
                      (1-1/(\ell-1))
      =(1+O(L/z))V_z\mathfrak S(N)\prod_{\ell\mid a}\frac{\ell}{\ell-2}.
$$
The weighted sum over $n$ without its prime logarithm costs a further $1/L$ with relative error $O(1/L)$, by positivity after the weighted estimate. The remaining rough second moment times $LV_z$ tends to $c_F$. Interchanging the sides replaces $b$ by $N-b$ and reflects $W$. This proves the other prime margin. If both are prime the divisor square is $F(0,0)^2=1$. Inclusion-exclusion proves (2b), with $\alpha=c_F/\int g^2$.

## 3. A corner with zero change to both prime margins

We first give the limiting piecewise constant data on the quadrant. Put $t=1/4$, $I=[0,t]$, and let $C$ be the corner above both caps,
$$
                 x,y>t,\qquad 6x+5y<3,\quad 5x+6y<3 .
$$
If $r(x)$ denotes the length of its vertical section, set $A=|C|,\ B_2=\int r(x)^2\,dx$. In coordinates $x-t,y-t$ the vertices are $(0,0),(D,0),(h,h),(0,D)$ with $D=1/24,\ h=1/44$. Thus
$$
      A=Dh=\frac1{1056},\qquad
      B_2=\frac{h(D^2+Dh+h^2)+(D-h)h^2}3
             =\frac{23}{836352}.
$$
The following correction integrates to zero along every horizontal and vertical line, ignoring endpoints of measure zero:
$$
 \Phi(x,y)=1_C(x,y)
       -\frac{r(x)1_I(y)+r(y)1_I(x)}t
       +\frac A{t^2}1_I(x)1_I(y).
$$
Let $g_0=1_I\otimes 1_I$. Since the pieces lie on disjoint rectangles or subregions,
$$
       \langle g_0,\Phi\rangle=A,\qquad
       E=\|\Phi\|_2^2=A+2B_2/t+A^2/t^2 .
$$
The function $\tilde g=g_0-(A/E)\Phi$ has exactly the same row and column integrals as $g_0$ and squared norm $t^2-A^2/E$. Taking
$$
      F(x,y)=t^{-2}\int_x^\infty\int_y^\infty
                           \tilde g(u,v)\,dv\,du
$$
gives $F(0,0)=1$, $c_F=1/t$, and
$$
             \alpha=\frac{t^3}{t^2-A^2/E}
                    =t+\frac{A^2}{tA+2B_2}=\frac{247}{976}.        \tag{9}
$$
The improvement in the ratio comes entirely from the decrease in total squared norm. The test has exactly the same values on the two axes as the uncoupled test. Those axes are all that is seen on pairs with a prime summand.

To get smooth interior data, replace $1_I$ by smooth functions supported inside $(0,t)$ tending to it in $L^2$, and $1_C$ by smooth symmetric functions supported compactly inside $C$ tending to it in $L^2$. For the latter take their actual marginal $r$ and mass $A$. In the two subtractions and last addition defining $\Phi$ use the new one-dimensional function divided by its integral in place of $1_I/t$. Both marginals of the correction are then still exactly zero. The rectangle and both strips remain in the polygon by downward closure, since each strip point is coordinatewise dominated by a point of the corner. All upper coordinates stay below $t+D<.292$. Integrate as above, normalizing by the new total integral, and extend smoothly to the plane. This gives (3) and (7) with fixed margins for each approximation. All squared norms and marginal integrals converge by bounded support and $L^2$ convergence. If necessary dilate both coordinates by a common factor just below one to approach (9) from below: replacing $F(x,y)$ by $F(x/\lambda,y/\lambda)$ multiplies $\alpha$ by $\lambda$ and $c_F$ by $1/\lambda$. This proves Theorem 72.

In the limiting constants, the required composite mass in (2b) for a zero prime-pair count is $4(976/247-2)M_a=(1928/247)M_a$. One cannot simply compare this smaller number with the mass from the product weight of Theorem 70. The correction also changes the composite count.
