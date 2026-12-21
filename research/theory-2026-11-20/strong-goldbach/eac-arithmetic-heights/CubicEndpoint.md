# A quantitative endpoint theorem using only one semiprime and one prime

Keep the central unit setting of [Theorem 30](ShiftRigidity.md) and its subsequence on which $F_N$ converges locally uniformly to $F$. Write $W=w^2$, $M=SN\int W/L^2$ and $g=\lim g_N$. The rate $\rho$ below is the one in that theorem. Use the genuine prime statistic
$$
  C_N=\frac2M
     \sum_{\substack{p+qr=N,\ p,q,r\ {\rm prime},\ q<r\\
                        (qr,N)=1,\ qr\in I}}
     W(qr/N)\frac{\log p}L\frac{\log q}L\frac{\log r}L .
$$
The factor 2 includes both orientations. Its reference value is 1. Write $C_N[b]$ for the same sum with $q>N^b$.

**Theorem 53.** The limit $C=\lim C_N$ exists on this subsequence. Suppose $g=0$ and $0<h\le .01$. If $\rho\le \exp(-2+h)$, then
$$
                   2-17.17h\ \le C\le\ 2+15.84h.                    \tag{1}
$$
Consequently on **any** exceptional subsequence with $g=0$, at least one of the following assertions holds.

* $\rho>e^{-1.99}$.
* $\liminf_N C_N[.025]\ge1.6283$. The reference for this restricted sum is $.95$. Only three true primes occur, with $N^{.025}<q<r$ and $p$ central.

This quantifies a neighborhood of the endpoint, without assuming the exact parity saturation of Theorem 31. The first alternative is possible under the interval of comparisons proved so far. In particular the support bound of [Theorem 39](ReciprocalEnergy.md) does not put us in the second alternative.

## 1. The third derivative and the reflected distribution

Let $T$ be the limiting distribution of the sum of the two divisor logarithms, $R=T-\delta_0''$. Use $G$ for the pushforward of $R$ by $t\mapsto s=2-t$. The support result in [Theorem 30, section 3](ShiftRigidity.md#3-reading-the-large-positive-shifts) gives
$\operatorname{supp}G\subseteq[0,h]$ under the rate hypothesis. The first four moments are
$$
      G(1)=G(s)=0,\qquad G(s^2/2)=g-1,\qquad G(s^3/6)=C+g-2.          \tag{2}
$$
Here $G(1)$ denotes the constant test. In fact
$$
       G(e^{zs})=e^{2z}(F(z)-z^2),\qquad
              F(z)=gz^2+(C-g)z^3+O(z^4).
$$
For the second identity, $Z_z(n)=\prod_{\ell\mid n}(1-e^{-z\log\ell/L})$ vanishes to order $\omega(n)$ at zero. On squarefree inputs only the prime-prime term and the prime-semiprime terms can contribute through degree three. The cubic from the primes alone is $-g_N+O(1/L)$ by centrality. The other cubic is exactly $C_N$. Nonsquarefree terms vanish in the limit by the absolute estimate for fixed shifts in Theorem 30: equivalently on ranks through two the log products in these coefficients are bounded by a constant times $Z_1(n)Z_1(r)$, whose nonsquarefree part is negligible. This also follows by the absolute rank and square estimates of Theorem 20 applied to $1-e^{-u}$ through its divisor transform, that is, to the kernel $e^{-u}$ smoothly cut off beyond $1$. Local uniform convergence now gives existence of $C$ and (2).

## 2. A short product estimate

This section does not assume the rate hypothesis. Allow the small extra margin $0<h\le .01001$, $Y=N^{2h}$, and for real $v$ set
$$
 U_N(v)=\frac1M\sum_{\substack{n+r=N\\(n,N)=1}}
       W(n/N)\prod_{\substack{\ell\mid nr\\ \ell\le Y}}
                     \big|1-e^{iv\log\ell/(hL)}\big|,\quad
 I(x)=\int_0^x 2|\sin(t/2)|\,\frac{dt}t .
$$
We use $I(x)$ only for this sine integral, distinguishing it from the central interval $I$. We claim
$$
 \limsup_N U_N(v)\ \le\
       \frac{1.02\,e^{-2\gamma_E}}{(2h)^2}\exp(2I(2|v|)),\qquad
             U_N(v)\ll_{w,h}(1+|v|)^4.                              \tag{3}
$$
Only the primes through $Y$ are weighted. This is what gives the factor $h^{-2}$ with explicit constant even for small $h$.

For a prime $\ell$ let $\nu_\ell=1$ if $\ell\mid N$ and 2 otherwise. A prescribed squarefree product $d\le N^{.671}$ of primes off $N$ can be assigned to $n$ and $r$ in $2^{\omega(d)}$ ways, each giving one progression modulo $d$. After one assignment require that every other prime up to $Z\le Y$ avoid $nr$, including the unit condition through $Z$. Set
$$
              V(Z)=\prod_{\ell\le Z}(1-\nu_\ell/\ell).
$$
The count with weight $W$ after this restriction is at most
$$
  \frac{N\int W}{d}\frac{110}{109}\,
      V(Z)\prod_{\substack{\ell\mid d\\\ell\le Z}}
                           (1-\nu_\ell/\ell)^{-1}
             +O_w(N^{.302+o(1)}).                                    \tag{4}
$$

Here is a proof with the level made explicit. On the eligible primes $\ell\le Z$ outside $d$ use the density $r_\ell=\nu_\ell/\ell$, and on their squarefree products use multiplicative $r$ and $b$ with $b_\ell=r_\ell/(1-r_\ell)$. With $D=N^{.151}$ the upper Selberg square gives multiplier $1/H$, $H=\sum_{j\le D}b(j)$ on these products. Indeed the principal quadratic form for coefficients $\lambda_k$ is
$$
    \sum_{k,l}\lambda_k\lambda_l r([k,l])
      =\sum_j b(j)^{-1}
                \left(\sum_{j\mid k}r(k)\lambda_k\right)^2 .
$$
Set the inner sums to $\mu(j)b(j)/H$ up to $D$, zero beyond. Inversion gives $\lambda_1=1$ and $|\lambda_k|\le b(k)/r(k)\le3^{\omega(k)}$. Counting each class by partial summation of the smooth weight gives total rounding error $O_w(D^2N^{o(1)})$. The fraction of the full product $\prod(1+b_\ell)$ beyond $D$ is bounded, by tilting with $j^{1/\log Y}$, by
$$
    \exp\left(-7.5+2\int_0^1(e^u-1)\frac{du}u+o(1)\right)<1/110 .
$$
We used $D\ge Y^{7.5}$ and the prime number theorem for the prime sum with weight vanishing at zero. This proves (4). Mertens gives uniformly as $Z\to\infty$
$$
               V(Z)\le(1+o(1))\frac{S e^{-2\gamma_E}}{\log^2 Z},
$$
because in extending the correcting Euler product only the omitted factors off $N$ can decrease it, with total relative effect $1+O(1/Z)$.

Put $g_\ell=|1-e^{iv\log\ell/(hL)}|$. First prescribe the full product of the primes through $Y$ that divide $nr$, provided that product is at most $N^{.65}$. Apply (4) with $Z=Y$. After summing the main terms one obtains after normalization at most
$$
 (1+o(1))\frac{110}{109}
       \frac{e^{-2\gamma_E}}{(2h)^2}
       E,\qquad
   E=\prod_{\substack{3\le\ell\le Y\\\ell\nmid N}}
                     \left(1+\frac{2g_\ell}{\ell-2}\right).
$$
For each fixed $v$, $\limsup_N E\le \exp(2I(2|v|))$ by prime harmonic summation and $g_\ell\le |v|\log\ell/(hL)$. Uniformly $E\ll(1+|v|)^4$ by the minimum of this linear estimate and 2, splitting at $Y^{1/(1+2|v|)}$ and using Mertens. The $O(1/\ell^2)$ corrections to the denominators are harmless in both bounds.

If the full product exceeds $N^{.65}$, stop in increasing order just after crossing that level. The stopped product $d$ is at most $N^{.671}$. Let the last selected prime lie in $(N^{1/(j+1)},N^{1/j}]$ with $j\ge49$. Necessarily $j=o(L)$ uniformly, since $\omega(d)=O(L/\log L)$ and $d>N^{.65}$. All remaining weights on $nr$ cost at most $2^{1.35(j+1)}$, using $nr/d<N^{1.35}$. Apply (4) with $Z=N^{1/(j+1)}$ and insert
$$
                        1\le e^{-1.95 j}d^{3j/L}.
$$
In the resulting upper Euler product for the prescribed factors, keep only primes up to $\min(Y,N^{1/j})$, enlarging the local correction to $(1-2/\ell)^{-1}$ for every such prime off $N$. Relative to $E$ the increase due to the tilt is at most
$$
 \exp\left(\sum_{3\le\ell\le N^{1/j}}
             \frac{4(\ell^{3j/L}-1)}{\ell-2}\right)
     \le\exp\left(4\int_0^1(e^{3u}-1)\frac{du}u+o(1)\right)\le e^{34}.
$$
The sums here are over primes. Uniformity follows since $N^{1/j}\to\infty$ uniformly. The total additional multiplier on the preceding unstopped upper bound is at most
$$
      \sum_{j\ge49}\left(\frac{j+1}{49}\right)^2
               \exp\big(34-1.95j+1.35(j+1)\log2\big)<.001.
$$
For example the exponent at 49 is below $-14$ using $\log2<.7$, and the ratio of successive terms is below $1/2$. In both parts the sum of all rounding errors is $O_w(N^{.973+o(1)})$ before normalization: use $d\le N^{.671}$, $j=o(L)$, the assignment count and $g_\ell\le2$. Thus $(110/109)(1+.001)<1.02$ gives (3).

## 3. A cubic test supported at the far end

Let $B_4$ be the fourfold convolution of the indicator of $[0,1]$ with itself. Put
$$
                    \Phi_h(s)=\frac{h^3}{3} B_4(2+s/h).
$$
For $0\le s\le h$ its polynomial is
$$
                    2h^3/9-hs^2/3+s^3/6 .                          \tag{5}
$$
The centered spline has Fourier transform $(\sin(v/2)/(v/2))^4$ in the angular frequency convention. It is useful that its third derivative is 1 on the right of its center. To work with distributions, average $\Phi_h(s+\epsilon h+\tau h)$ over an even smooth probability density in $|\tau|\le\epsilon/2$. Call this smooth function $\Phi_{h,\epsilon}$. It vanishes for $s\ge2h$, and its Fourier inversion in $s/h$ has the additional factor of modulus at most 1 from translation and convolution, rapidly decaying at infinity for fixed $\epsilon$.

For any $h$ in the stated range,
$$
      |T(\Phi_{h,\epsilon}(2-t))|\le
        h\,\frac{1.02}{12\pi}
        \int_0^\infty e^{2I(2v)-2\gamma_E}
                          \left(\frac{\sin(v/2)}{v/2}\right)^4 dv
          <16.5h.                                                   \tag{6}
$$
Indeed use the divisor definition of $T_N$ before taking a limit. The two squarefree divisors in that definition combine as a divisor of $\operatorname{rad}(nr)$ by the unit condition. Replace their product by its complementary divisor $d$ in that radical. Its Möbius sign gains the common factor $\mu(\operatorname{rad}(nr))$, and the reflected argument becomes
$$
                  2-\frac{\log\operatorname{rad}(nr)}L+\frac{\log d}L .
$$
The first two terms together are nonnegative. Thus only primes through $N^{2h}$ are needed in forming $d$, also on nonsquarefree pairs. After this restriction, Fourier inversion performs the divisor sum exactly, with absolute value of its product given by the one in (3). The uniform polynomial bound in (3) and the smoothing justify taking an upper limit under the integral. Combining $h^3/(6\pi)$ from inversion with $(2h)^{-2}$ and the two signs of $v$ gives the first bound in (6).

For the numerical inequality in (6), on $[0,\pi]$ use
$$
    I(2v)=2\int_0^v\frac{\sin u}u\,du
       \le P(v):=2(v-v^3/18+v^5/600-v^7/35280+v^9/3265920).
$$
The truncation is an upper bound through $22/7$ by the alternating remainder, and $P(\pi)<3.72$. For $v\ge\pi$, a primitive from $\pi$ of $|\sin u|-2/\pi$ has absolute value below $.23$. Indeed the extreme magnitude per period is $2a/\pi-1+\cos a$ at $a=\arcsin(2/\pi)$, where $a<.7$ and $\cos a<.772$. Integration by parts now gives
$$
                  I(2v)\le3.72+(4/\pi)\log(v/\pi)+.15 .
$$
Since $8/\pi<18/7$, the tail contribution from $\pi$ onward, including $1/(12\pi)$ but excluding 1.02, is at most
$$
   \frac{16 e^{6.6}}{12\pi^5}\left(\frac38\frac73\pi+\frac9{16}\right).
$$
We used $\gamma_E>.57$ and integrated $\sin^4(v/2)$ against $(v/\pi)^{-10/7}$. Its mean is $3/8$ and the primitive of the difference from that mean, based at $\pi$, is $-\sin v/2+\sin(2v)/16$ with the first term meaning $-(\sin v)/2$.

On the first interval divide into 32 equal parts. Use $P$ at the upper endpoint with $\pi$ replaced by $22/7$. Indeed $P'(v)/2\ge\sin(v)/v$ up to $\pi$. From $\pi$ through $22/7$ the alternating remainder gives the stronger lower bound $\sin(v)/v+(v^{10}/11!)(1-v^2/156)>0$, using $3.14<\pi$. Use $1-u^2/6+u^4/120$ at the lower endpoint for $u=v/2$ with $\pi$ replaced by $3.14$ to bound $\sin u/u$. These bounds and the tail give, before multiplication by 1.02, at most $5.473116+10.636285$. The [rational calculation](check_cubic_endpoint.py) includes all rounding, the small exponential integrals of section 2 and the elementary lower bound for Euler's constant. This proves (6).

## 4. Return to the prime statistic

For the rate hypothesis with $0<h\le.01$, choose a slightly larger $H$ with $h<H\le.01001$. Use $\Phi_{H,\epsilon}$ in (6) and take $\epsilon$ so small that $h+2\epsilon H<H$. The smooth test is polynomial on an open neighborhood of the entire support of $G$, including 0. It vanishes near $s=2$, so it removes the principal $\delta_0''$ in $T$ before reflection. Consequently (2) and (5), after letting $\epsilon\downarrow0$ in the polynomial coefficients and then $H\downarrow h$, give
$$
           \left|C+g-2+\tfrac{2h}3(1-g)\right|\le16.5h.              \tag{7}
$$
Using a slightly larger width before taking limits avoids testing a general distribution directly against a merely twice continuously differentiable spline. At $g=0$ equation (7) gives (1).

For $0<b<1/2$ the part of $C_N$ with $q\le N^b$ has upper limit at most $8b$. First restrict to $\tau\le\log q/L\le b$ for fixed $\tau>0$. Apply the selected multiplier bound [Theorem 47, equation (6)](FiniteFourPrime.md) at $a=q$ with the prime variable there equal to $r$. Its coefficient here is $2\log q/L$, giving at most $8(b-\tau)+o_\tau(1)$ by prime harmonic summation. The omitted range costs $O_w(\tau)$ by the absolute small-factor bound of Theorem 20 applied to the rank-two log product as in section 1. Send $\tau$ down to zero. The reference for $C_N[b]$ uses multiplier density 1 in place of the upper bound 4, so is $1-2b$. With $h=.01$ and $b=.025$ we obtain $2-.1717-.2=1.6283$. $\square$

The new estimate is local at the reflected endpoint. It bounds a cubic moment if the entire discrepancy is supported in that interval. It supplies no reason by itself that a slower-decaying discrepancy must have such short support.
