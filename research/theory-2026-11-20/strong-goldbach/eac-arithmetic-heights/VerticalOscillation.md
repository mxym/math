# Alternating signs at large complex shifts, with a true prime on one side

Let $W=w^2$, $L$, $M_w$, $g_N$ be as in [Proposition 84](NegativeShifts.md). We use both discrepancies
$$
 \begin{split}
  D_2(z)&=\frac{e^{2z}}{z^2}\big(F_N(z)-A_N(z)\big),\\
  D_1(z)&=\frac{e^z}{z}\big(F_N^*(z)-A_N^*(z)\big),\\
  F_N^*(z)&=\frac1{M_w}\sum_{\substack{p\ {\rm prime}\\(p,N)=1}}
                    W(p/N)\frac{\log p}L\prod_{\ell\mid N-p}(1-\ell^{-z/L}),\\
  A_N^*(z)&=\frac L{S(N)}\prod_{\ell\nmid N}
                              \left(1-\frac{\ell^{-z/L}}{\ell-1}\right)
 \end{split}                                                        \tag{1}
$$
for $\Re z>0$, with prime indices $\ell$ in the products and $F_N,A_N$ from [Theorem 85](ManyLargeShifts.md), allowing complex arguments. The projections will be the real parts **after** the rotations and normalizations in (1).

Use $V_2(f)=V_N(x\mapsto f(\log x))$ on $[0,2]$ (the underlying double primitive uses only $x\le e^2$). Use $V_1$ from [Theorem 38, part 1](OneSidedShifts.md#1-a-functional-for-the-reflected-divisor-sums) on $[0,1]$. For $i=1,2$ and any $B>0$,
$$
       V_i(1)=g_N-1+O_B(L^{-B}),\qquad
       V_i(e^{zu})=D_i(z)+O_B(L^{-B}) \quad(\Re z\ge1).              \tag{2}
$$
The second bound is uniform in the imaginary part. For $i=2$ the proof of Theorem 37 (7) applies to the tail $t>2$ by partial summation with the test $e^{z(2-t)}/z^2$, whose sup norm and total variation there are at most one. Both functionals have norm at most polynomial in $L$ even on the uniform norm, by the absolute divisor sums and their primitives.

**Theorem 86.** Fix $b>0$ and $A>1+b$. Take either $T=L$ unconditionally or $T=L^{1-\nu}$, $0<\nu<1/2$, with the same analytic inputs and target classes as in Proposition 84. There are absolute $c_1,c_2,C>0$ such that the following holds for all sufficiently large even $N$, all real
$$
               TL^b\le a\le L^A,\qquad 0\le\lambda<1,
$$
and each $i=1,2$. If $|g_N-1|\ge\delta$ for fixed $\delta>0$, take the ordered list of distinct nonnegative frequencies
$$
          y=\frac{\pi}4 |j+\lambda|,
           \qquad j\in\mathbb Z,\quad |j|\le C a\log(2a).
$$
After deleting every frequency at which $|\Re D_i(a+iy)|<\exp(c_1 a/T)$, there are at least $\lfloor c_2 a/T\rfloor$ **changes of sign** in the remaining list. In particular a target with no prime pairs has, for each of the two tests, $\gg a/T$ different large negative values and $\gg a/T$ different large positive values on each grid. The sets of real frequencies in $[0,C' a\log(2a)]$ attaining each sign at this magnitude have Lebesgue measure $\gg a/T$ by integration over $\lambda$. We do not require the frequencies giving the assertion for $i=1,2$ to coincide.

For instance, under the stated inputs with $0<\eta<1/4$, take $T=L^{1/2+\eta}$ and $a=L^{1/2+2\eta}$. The count of forced changes is $\gg L^\eta$ and the threshold is $\exp(c_1L^\eta)$. In (1) with a true prime, the tested errors before normalization can still be as small as $|a+iy|\exp(-a+c_1 L^\eta)$.

## 1. Local control on a true prime source

We need an analogue of (2) of Proposition 84 for $V_1$. Uniformly for smooth profiles $h=h_N$ on $[0,\infty)$ supported on $[0,1/4]$ with all fixed derivatives uniformly bounded, we have
$$
                         V_i(h(Tu))=o(1),\qquad i=1,2.                \tag{3}
$$
For the unconditional choice $T=L$, the physical points $u$ in the underlying divisor distributions satisfy $u\ge\log(3/2)/L$ for the one-sided functional, and $u\ge\log4/L$ for the two-sided one. Indeed $d\le N-p\le 2N/3$ in the first and $de\le N^2/4$ in the second. The first or second primitive of $h(Lu)$ is constant or affine beyond the profile. Subtract that polynomial, using the negligible zeroth or zeroth and first moments from Theorems 38 and 37. The remaining Euler tests save arbitrary powers of $L$ by partial summation with (4) of Theorem 38 or (6) of Theorem 37. For $i=2$ the second choice of $T$ follows from Proposition 84. Smooth extension through zero here and below can be replaced by Taylor extension with a cutoff through any required finite order.

For $i=1$ in the second case, set $s=L^{-\nu}(1+iv)$, $|v|\le L^{\epsilon/32}$ with $\epsilon=(1-2\nu)/4$. Use the same $f_s$, $\xi,\theta,z$, bands and masks as in Proposition 84. The singly integrated identity of Theorem 38, applied on the negative side with the **truncated** Euler distribution, gives
$$
 V_1(e^{-Lsu})
   =-\frac1{Ls M_w}\sum_{\substack{p\ {\rm prime}\\(p,N)=1}}
       W(p/N)\frac{\log p}L\left(\frac{N-p}N\right)^s f_s(N-p)
                        +O_B(L^{-B}).                                \tag{4}
$$
The Euler term is negligible by the same split into $t\le1/2$ and $1/2\le t\le1$ as in Theorem 38. We claim the right side is $\ll L^{-1/2+\nu+\epsilon}$.

On the exceptional part of $N-p$ use Theorem 38 (8), whose exponential involves a **single** prime sum, with the weights of Proposition 84, part 6. The sum in (4), divided by $M_w$, is in absolute value at most
$$
          L^{1-\theta+2(\xi-\nu+\epsilon/32)+o(1)}.
$$
This suffices after division by $|Ls|$. On the typical part it is enough to prove arbitrary fixed log saving, choosing $k$ in the band pattern accordingly. Replace the logarithmically weighted prime by $\Lambda(n)R_z(n)$ and take $(n,N)=1$. The prime powers cost $N^{1/2+o(1)}$ before normalization, and the smooth factor can be removed by partial summation. Apply the rough Vaughan identity K (8.1) with $U=N^{.06},V=N^{.40}$ as in K, Lemma 16.9. In its Type II term the first coefficient is $\mu_z(m)1_{m>U}1_{(m,N)=1}$, the second is supported on $j>V$ coprime to $N$ and bounded by $L$. The typical weight on $N-mj$ is exactly the one treated in Proposition 84, part 5. All length restrictions are the same there.

For the Type I terms the short factor is $u$ or $u l$ with $u\le U,l\le V$ and coefficients bounded by $L$ before summing over factorizations. The remaining factor is rough, with at most a logarithm removable by partial summation. The Bonferroni step of Proposition 84, part 4 gives moduli $\le N^{.46+o(1)}$ with fixed divisor weights times $L$. On the complementary progression the sequence is $P(r) f_s(r)1_{(r,N)=1}$. Use the very same short convolution there and maximal Möbius Bombieri–Vinogradov at length $\ge N^{.995}$. Thus (4) has the claimed bound. Fourier inversion of $e^y h(y)$ as in Proposition 84, part 7 now proves (3), using the polynomial norm bound in the tails. All errors in (3) are uniform under fixed derivative bounds.

## 2. Filters imposing arbitrary sign changes

The following construction will allow us to match prescribed signs on the vertical grid. Use the Fourier transform $\widehat f(y)=\int_{\mathbb R} f(v)e^{-iyv}\,dv$. Start with a fixed smooth probability density $\psi$ supported in $[1/64,1/32]$. Form the even function
$$
   g(v)=e^{-a|v|} T\psi(T|v|),\qquad
        R_0(y)=\frac{\widehat g(y)^2}{\widehat g(ia)^2}.
$$
Then $R_0(ia)=1$, $R_0\ge0$ on the real line, and $\sup_{\mathbb R}R_0\le4e^{-a/(32T)}$. The functions $e^{a v}g(v)$ in the scaled variable $Tv$, divided by $T$, have bounded derivatives of every fixed order. In particular
$$
        |R_0(t+ia)|\ll_l(1+|t|/T)^{-l} \quad(l\ge0).                 \tag{5}
$$

For each requested boundary $s\ge0$ use the factor
$$
      B_s(y)=\frac{s^2-y^2}{s^2+a^2}
          \left(\frac{\sin(2y/a)}{2y/a}\frac2{\sinh 2}\right)^4 .      \tag{6}
$$
Its sign at real $y$ follows $s^2-y^2$, with extra zeros allowed, and $B_s(ia)=1$. The inverse transform is supported on $[-8/a,8/a]$ since the fourth power is a rescaled convolution of four interval densities and the quadratic corresponds to taking at most two derivatives. We have
$$
         \sup_{\mathbb R}|B_s|\le1,\qquad
         \sup_{t\in\mathbb R}|B_s(t+ia)|\le1.                        \tag{7}
$$
For the first use $x=y/a$ and $(1+x^2)\min(1,(2|x|)^{-4})(2/\sinh 2)^4<1$. For the second put $x=t/a$. The first factor has modulus at most $1+x^2$ by the triangle inequality. The remaining factor has modulus
$$
           \left(\frac{1+\sin^2(2x)/\sinh^2 2}{1+x^2}\right)^2.
$$
Since $(1+\sin^2(2x)/\sinh^2 2)^2\le1+x^2$ by $\sin^2(2x)\le\min(1,4x^2)$ and $4(2+\sinh^{-2}2)<\sinh^2 2$, (7) follows.

Take at most $a/(128T)$ such boundaries, repetitions allowed, and form
$$
      R(y)=R_0(y)\prod_s B_s(y)=\widehat\Phi(y),\qquad
      Q(v)=e^{av}\Phi(v).
$$
The inverse transform $\Phi$ is real and even. By the support calculation, (5), (7), and Fourier inversion,
$$
    \operatorname{supp}Q\subset[-1/(8T),1/(8T)],\qquad
    \int Q=1,\qquad \|Q^{(l)}\|_\infty\ll_l T^{l+1}.                  \tag{8}
$$
Indeed the support radius is at most $2/(32T)+8/(128T)$, and $\widehat Q(t)=R(t+ia)$. These bounds do not depend on the chosen boundaries.

## 3. A finite family of samples

Let $H(v)=e^{-a|v|}$ on the real line, $F=H*\Phi$ and $G(u)=e^{au} F(u)$. Then $\widehat F(y)=2aR(y)/(a^2+y^2)$ and
$$
         G(u)=\int_{v\le u}Q(v)\,dv+
                       \int_{v>u} e^{2a(u-v)}Q(v)\,dv .              \tag{9}
$$
In particular $G(u)=1$ for $u\ge1/(8T)$ and all fixed derivatives of $G$ are $O_l(T^l)$ on the full line. To see this, the two kernels in (9) together give a convolution with a function bounded by one, and one differentiates $Q$. By evenness $F(u)=e^{-a|u|}$ when $|u|\ge1/(8T)$.

On the period-eight circle put $h=\pi/4$ and take a nonnegative even trigonometric polynomial $W_m(v)$ of mean one with frequencies $hj$, $|j|\le C m\log(2m)$, Fourier coefficients $w_j$ in $[0,1]$, and $W_m(v)\ll m e^{-c m |v|}$ on $[-4,4]$. Use the rescaled product of squared geometric sums from [Theorem 38, part 3](OneSidedShifts.md#3-nonnegative-coefficients-and-a-finite-grid). Let $m=\lceil C_0 a\rceil$ with $C_0$ an absolute constant large enough that $cm\ge10a$. Define
$$
       B_\lambda=\int_{-4}^4 e^{av}\cos(h\lambda v) W_m(v)\,\frac{dv}{8}.
$$
Then $B_\lambda=1+O(a/m)\ge1/2$ after enlarging $C_0$.

Put $y_j=h(j+\lambda)$, retaining positive and negative frequencies in the sum, and define
$$
          d_j=\frac{w_j}{8 B_\lambda}\frac{2a}{a^2+y_j^2}R(y_j).
$$
These real coefficients satisfy
$$
           \sum_j |d_j|\ll e^{-a/(32T)}
$$
since $\sum_{j\in\mathbb Z} a/(a^2+y_j^2)\ll1$. Their signs are those of $\prod_s(s^2-y_j^2)$ whenever $d_j\ne0$. We claim that, uniformly in this choice,
$$
        g_N-1=\sum_j d_j\Re D_i(a+i y_j)+o(1)
                     \qquad(i=1,2).                                  \tag{10}
$$

Indeed the quasiperiodic function
$$
      \sum_{l\in\mathbb Z} e^{-2\pi i\lambda l}F(u+8l)
$$
has coefficients $\widehat F(y_j)/8$ at frequencies $y_j$ by integration over one period. Convolve it over $[-4,4]$ with $e^{ih\lambda v}W_m(v)\,dv/8$, multiply by $e^{au}/B_\lambda$ and take the real part. The result is $\sum_j d_j e^{au}\cos(y_j u)$. For $0\le u\le2$, terms with $l\ne0$ are $O(e^{-c'a})$ after these operations. In fact $|u-v+8l|\ge8|l|-u-|v|\ge2$ and $W_m$ absorbs the factor $e^{a|v|}$. The term with $l=0$ equals
$$
       \frac1{B_\lambda}\int_{-4}^4
              G(u-v)e^{av}\cos(h\lambda v)W_m(v)\,\frac{dv}8 .
$$
Its fixed derivatives are $O_l(T^l)$ by (9), and for $u\ge 3/(16T)$ it differs from one by $O(\exp(-c'a/T))$, since the difference requires $v\ge1/(16T)$. Thus the full expression equals one plus a profile as in (3) and a uniform $O(\exp(-c'a/T))$ error. Use a smooth cutoff equal to one through $3/(16T)$ and zero from $1/(4T)$ to define the profile from the $l=0$ term. Apply (2) and (3), noting $a/T\ge L^b$, to prove (10).

## 4. Consequences for signs

Take $c_1=1/64$ and $c_2=1/256$. Suppose there are fewer changes of sign than asserted for a given $i$ on the remaining list. Between adjacent retained frequencies at which the signs differ choose one boundary strictly between them. The product of the sign factors in (6) agrees with the pattern or its negative. If necessary append $s=0$ to reverse all nonzero frequencies, at the cost of annihilating the frequency zero. The total number of boundaries is at most $a/(128T)$ for large $L$. Choose the orientation so all retained terms on the right of (10) have sign opposite to $g_N-1$ or vanish. Repeated or opposite frequencies have the same real part. The deleted terms cost at most $O(\exp(-a/(64T)))$. This contradicts $|g_N-1|\ge\delta$. The same contradiction applies if the retained list is empty. This proves Theorem 86. $\square$

In particular (10) with no boundaries is a nonnegative reconstruction with exponentially small total weight. Arbitrary prescribed samples can be suppressed by inserting each corresponding boundary twice. The sign-change conclusion uses more of the flexibility of (6). No bound precluding these changes of sign for the arithmetic discrepancies is obtained here.
