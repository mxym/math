# A positive average of complex shifts with one genuine prime

Here one of the two variables is prime throughout. Keep $N,L,w,S,M_w,g_N$ from [Theorem 37](MovingRealShifts.md). Set $r=N-p$, and for $\Re z>0$ put
$$
 \begin{split}
  F_N^*(z)&=\frac1{M_w}\sum_{\substack{p\ {\rm prime}\\(p,N)=1\\p\in I}}
       w(p/N)^2\,\frac{\log p}{L}\prod_{\ell\mid r,\ \ell\ {\rm prime}}
                                 (1-\ell^{-z/L}),\\
  A_N^*(z)&=\frac{L}{S}\prod_{\ell\nmid N}
                                \left(1-\frac{\ell^{-z/L}}{\ell-1}\right),\\
  D_N^*(z)&=\frac{e^z}{z}\big(F_N^*(z)-A_N^*(z)\big).
 \end{split}                                                        \tag{1}
$$
All Euler products in the note are over primes. The principal comparison is the one for a prime in the residue class $N\bmod d$. The argument below at no point assumes prime distribution up to moduli $d$ near $N$.

**Theorem 38.** There exist absolute constants $C,C_0$ with the following property. Given real $a\ge1$ and integral $m\ge C_0a$, there are explicitly specified nonnegative numbers $\lambda_j$ independent of $N$ summing to 1, supported on integers $0\le j\le C m\log(2m)$, such that for every fixed $A>0$,
$$
      g_N-1=\sum_j\lambda_j\Re D_N^*(a+i\pi j/2)
                      +O_{w,A}\left(a/m+L^{-A}\right).              \tag{2}
$$
All errors are uniform in $a,m$. Thus for each fixed $\delta>0$ there exists $C_{w,\delta}$ such that if $g_N=0$, for every $a\ge1$ at least one integer $0\le j\le C_{w,\delta}a\log(2a)$ satisfies
$$
                \Re D_N^*(a+i\pi j/2)\le-1+\delta                   \tag{3}
$$
once $N$ is sufficiently large in terms of $w,\delta$. This holds also for $a$ moving with $N$. Only a lower bound is needed on the tested quantities. For example, a uniform lower bound $-1+2\delta$ on that grid for one choice of $a=a(N)$ implies $g_N\ge\delta$ for large even $N$, on increasing $C_{w,\delta}$ as needed.

In view of (1), the missing lower bound concerns the signed projection of an error on scale $|z|e^{-a}$. Neither a lower bound nor a bound of this size on the absolute error has been proved. The positivity assertion concerns the coefficients of the average in (2).

## 1. A functional for the reflected divisor sums

Write $T_d=\log d/L$, and use two functionals
$$
 \begin{split}
 \mathcal T(f)&=\frac1{M_w}\sum_p w(p/N)^2\frac{\log p}L
                               \sum_{d\mid N-p}\mu(d) f(T_d),\\
 \mathcal H(f)&=\frac{L}{S}\sum_{(d,N)=1}\frac{\mu(d)}{\phi(d)} f(T_d).
 \end{split}
$$
Use the prime range of (1). Write $\mathcal H_0$ for the restriction to $d\le N$. For each fixed $B$ we have
$$
       \sum_{\substack{d\le X\\(d,N)=1}}\mu(d)\frac d{\phi(d)}
                        \ll_B X/\log^B X\qquad(X\ge N^{1/2}).          \tag{4}
$$
Indeed divide the Dirichlet series by $1/\zeta(s)$. The factors of the remaining series are $(1-\ell^{-s})^{-1}$ for $\ell\mid N$ and
$1-\ell^{-s}/((\ell-1)(1-\ell^{-s}))$ elsewhere. Its absolute coefficient sum at $1-1/\log L$ is $\ll(\log L)^{O(1)}$ by precisely the split at $L^2$ in [Theorem 37, section 1](MovingRealShifts.md#1-a-bounded-functional-with-the-right-moments). Use the ordinary Möbius prime number theorem on the first factor and split the second at $\sqrt X$ as there. For the tail of this split, $X^{-1/(2\log L)}$ still saves every log power when $X\ge N^{1/2}$.

Partial summation gives
$$
 \mathcal H(1)=0,\qquad\mathcal H(1-t)=1,\qquad
 \mathcal T(1)=0,\qquad\mathcal T(1-t)=g_N+O_A(L^{-A}).              \tag{5}
$$
For the first two statements differentiate $A_N^*(z)$ at $0$ from the right using (4). The simple zero of $1/\zeta(1+z/L)$ has derivative $1/L$. The remaining product at zero equals $S$, since each factor away from $N$ is $1-1/(\ell-1)^2$ there. For the last two statements use $r>1$ and $\sum_{d\mid r}\mu(d)(-\log d)=\Lambda(r)$, discarding proper prime powers at cost $O_w(N^{-1/2}L^3)$.

Define $V(f)=(\mathcal T-\mathcal H_0)(\int_0^{1-t} f(u)\,du)$ on $[0,1]$. Then
$$
       V(1)=g_N-1+O_A(L^{-A}),\qquad
       V(e^{zu})=D_N^*(z)+O_A(L^{-A}) \quad(\Re z\ge1).              \tag{6}
$$
Indeed the second primitive in this display is $(e^{z(1-t)}-1)/z$. The part of $\mathcal H$ with $t>1$ costs $O_A(L^{-A})$ by (4), uniformly in the imaginary part. On that half-line the absolute value of the primitive is bounded by 2 and the derivative has modulus $e^{-(\Re z)(t-1)}$ with integral $\le1$. The linear test also has a negligible tail by (4).

## 2. Control close to the endpoint

We need a bound which does not lose a power of $m$ when a smooth error concentrates on a scale $1/m$. If on $0\le u\le1$ a smooth $E$ satisfies, for $0\le j\le6$ and some fixed $c>0$,
$$
                   |E^{(j)}(u)|\ll_j a m^{j-1} e^{-cmu},
$$
then
$$
                            V(E)\ll_{w,c} a/m.                      \tag{7}
$$
Here and below the constants can depend on the finitely many derivative constants.

For use with the true prime in $\mathcal T$, the sieve proof of [Theorem 30, equation (3)](ShiftRigidity.md#1-a-fourier-bound-below-cubic-growth) gives, for $0\le g_\ell\le2$,
$$
       \frac1{M_w}\sum_p w(p/N)^2\frac{\log p}L
                          \prod_{\ell\mid N-p}g_\ell
                 \ll_w \exp\left(\sum_{\ell\le N}g_\ell/\ell\right). \tag{8}
$$
To see the coefficient 1, keep the same two-form sieve and the same stopping rule there. The actual prime $p$ is larger than $N^{1/J}$, so each selected small prime must be assigned to $N-p$. The assignment count is one. The no-stop harmonic product is bounded by $\prod(1+g_\ell/(\ell-\nu_\ell))$ with $\nu_\ell$ as there. In the stopped case the Rankin factor and the bound for the omitted primes are unchanged. This proves (8).

Put $G(u)=-\int_u^1 E(v)\,dv$. In the definition of $V(E)$ the omitted constant is $O(a/m^2)$ times $(\mathcal T-\mathcal H_0)(1)$, negligible by (4)–(5). Write $G(u)=(a/m^2)e^{-bmu}\psi(mu)$ with $0<b<c$. On $[0,m]$ the derivatives of $\psi$ through order six are bounded by constants times $e^{-(c-b)v}$ at $v=mu$. Extend through both endpoints by Taylor polynomials and smooth cutoffs of unit width. Thus $|\widehat\psi(y)|\ll(1+|y|)^{-6}$ uniformly.

For the physical exponential the required bound is
$$
             |\mathcal T(e^{(-b+iy)m(1-t)})|
                       \ll_{w,b}m(1+|y|)^2.                         \tag{9}
$$
Indeed $\operatorname{rad}(r)\le r\le N$. Pulling the growing prime factors out of $\prod_{\ell\mid r}(1-e^{(b-iy)m T_\ell})$ cancels at most the outside factor $e^{-bm}$. Use (8) with $g_\ell=|1-e^{(-b+iy)mT_\ell}|$. Below $T_\ell=1/(m(1+|y|))$ the harmonic sum is $O_b(1)$ by the linear bound. From there to $1/m$ it is at most $2\log(1+|y|)+O_b(1)$. Above $1/m$ the contribution of 1 is $\le\log m+O(1)$, and that of $e^{-bmT_\ell}$ is bounded by splitting $mT_\ell\ge1$ into dyadic intervals and using Mertens. These bounds also hold for cutoffs below 2 by starting prime sums at 2. This proves (9) and hence $\mathcal T(G(1-t))\ll_w a/m$ by Fourier inversion.

For $\mathcal H_0$ apply (4) on $t\ge1/2$ with fixed smooth cutoffs. There the sup and variation of $G(1-t)$ are $O(a/m^2)$. For $t\le3/4$, all derivatives through order six are $O_c(a/m)$ because of the fixed exponential gap. On bounded smooth tests the norm of $\mathcal H$ is $O(1)$ against $C^6$. One way to see this is to use Fourier inversion after multiplying the test by $e^t$. The Euler product at $(1-iy)/L$ after zeta extraction has absolute value $\ll S$, since the good-prime ratios are $1+O(1/\ell^2)$ and the removed primes cost at most $N/\phi(N)\ll S$. For $s=(1-iy)/L$, $L/|\zeta(1+s)|\ll (1+|y|)^2$ by the pole for small $|s|$ and the absolute series elsewhere. This proves the asserted norm and (7).

## 3. Nonnegative coefficients and a finite grid

Work on the circle of period 4 with normalized integration $dv/4$ over $[-2,2]$, and frequencies $y_j=\pi j/2$. Put $k_l=\lceil16m/l\rceil$ for $1\le l\le m$. Define
$$
  W(v)=c_m\prod_{l=1}^m
              \left(\frac{\sin(k_l\pi v/4)}
                         {k_l\sin(\pi v/4)}\right)^2,\qquad
             \int_{-2}^2 W(v)\,dv/4=1 .
$$
Use removable values at zero. Each factor is the squared modulus on the real line of the average of $e^{iy_jv}$ over $0\le j<k_l$. Thus $W$ is even, nonnegative and has nonnegative Fourier coefficients supported at $|j|\le\sum_l(k_l-1)\ll m\log(2m)$.

We give derivative details for this particular kernel. For $|v|\le2$, fixed $j\ge0$,
$$
                c_m\asymp m,\qquad
             |W^{(j)}(v)|\ll_j m^{j+1} e^{-c m|v|}                  \tag{10}
$$
with an absolute $c>0$. Before normalization consider the product at $v+\xi$ for complex $|\xi|\le1/m$. Each factor is an average of $e^{iy_{j-j'}(v+\xi)}$ over independent uniform indices $0\le j,j'<k_l$. Its modulus is at most $\exp(O(k_l^2/m^2))$ by symmetry and $\cosh t\le e^{t^2/2}$. These upper bounds have bounded product. For $|v|\ge2/m$ and $l\le c_1 m|v|$ with a sufficiently small absolute $c_1$, the denominator before squaring has modulus $\gg k_l |v|$ and the numerator is bounded since $k_l/m\le17$. The whole factor therefore has modulus at most $1/2$, by decreasing $c_1$ if needed. This gives exponential decay with an absolute prefactor and the derivative bounds before normalization by Cauchy's formula. The integral is $\ll1/m$ and also $\gg1/m$ by the first derivative bound and value 1 at 0. This proves (10).

Let $H_a$ be the periodic extension of $e^{-a|v|}$ on $[-2,2]$. Its Fourier coefficients are
$$
              \widehat H_a(j)=\frac{a(1-(-1)^j e^{-2a})}
                                       {2(a^2+y_j^2)}>0 .
$$
Take $Q(u)=e^{au}(H_a*W)(u)$ with the periodic normalized convolution. It is a finite sum of $e^{(a+iy_j)u}$ with nonnegative coefficients $d_j=\widehat H_a(j)\widehat W(j)$. Define
$$
             \lambda_0=d_0/Q(0),\qquad
             \lambda_j=2d_j/Q(0)\quad(j>0).
$$
Their sum is one. We have $Q(0)=1+O(a/m)$ since $1-e^{-a|v|}\le a|v|$. This is at least $1/2$ for $m\ge C_0a$ with sufficiently large $C_0$.

To apply (7), put $B=\int_{-2}^2e^{av}W(v)\,dv/4=1+O(a/m)$ by (10). The function $E(u)=Q(u)-B$ on $[0,1]$ is the sum of two integrals
$$
 \int_u^2\!\left(e^{a(2u-v)}-e^{av}\right)W(v)\,\frac{dv}{4}
   + \int_{-2}^{u-2}\!\left(e^{a(2u-4-v)}-e^{av}\right)W(v)\,\frac{dv}{4}.
$$
The second term includes the wrap around the circle. In the first integral the difference is bounded by $2a(v-u)e^{av}$. For derivatives of positive order $j$, the integrated term is bounded by $(2a)^j\int_u^2 e^{av}W(v)\,dv/4$. The first boundary term vanishes, and further boundary terms are bounded by constants times $a^s e^{au}|W^{(j-1-s)}(u)|$, $1\le s\le j-1$. In the wrap integral $|v|\ge 2-u\ge1$, both exponents are nonpositive, and the undifferentiated difference is $O(a)$; the analogous boundary estimates have no growing exponential. By (10), after decreasing $c$ and increasing $C_0$, these are exactly the bounds in (7), through order six.

Consequently
$$
  \sum_j\lambda_j\Re D_N^*(a+iy_j)
              =V(Q)/Q(0)+O_A(L^{-A})
              =V(1)+O_{w,A}(a/m+L^{-A})
$$
by (6)–(7). We used $V(1)=O_w(1)$, which follows also by the ordinary two-form sieve. This proves (2). Taking $m=\lceil C_{w,\delta}'a\rceil$ with sufficiently large constant proves (3) and the stated sufficient condition.

The proof uses no positivity assumption on the signed divisor sum at an individual complement. In particular (3) cannot be excluded by replacing the complex product in (1) by its modulus.
