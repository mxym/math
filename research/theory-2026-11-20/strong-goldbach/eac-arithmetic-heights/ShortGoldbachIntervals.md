# Goldbach numbers in shorter intervals under RH

**Theorem 113 (conditional).** Assume the Riemann hypothesis for the Riemann zeta function. For every sufficiently large real $x$, there are odd primes $p,q$ with
$$
           x<p+q\le x+\frac{79}{100}\log^2 x .
$$
The lower endpoint for $x$ is not evaluated here. The conclusion allows the even integer $p+q$ to vary.

The starting point is the reflected pair of relative intervals and the positive-definite weight in [A. Vynohradov, version 0.6.1, Remarks 2–3 and Lemmas 6–7](https://hexagonmath.org/pdf/2611.00885v2#page=1). His result gives coefficient $1$ with an explicit starting point. We use a fixed compact weight first, then let its width increase after the limit in $x$. The extra input is a sieve bound for the second moment on every fixed small fraction of the interval. It limits the mass the two sloping sides of a trapezoid can pick up from primes adjacent to an empty interval. The local inequality in Section 4 is where the fixed gain enters.

## 1. Coordinates and the empty set of windows

Let $L=\log x$, $c>0$ fixed, $H=cL^2$ and $\ell=\log(1+H/x)$. Work with
$$
 u=\ell^{-1}\log(y/x),\qquad u_p=\ell^{-1}\log(p/x),\qquad
 d\nu=dy/x=\ell e^{\ell u}\,du .
$$
Write $D$ for $\rho x\le y\le x$, with $0<\rho<1/2$ fixed, and $D^{+h}$ for its extension by $h$ at both ends **in the $u$ coordinate**. We identify functions of $u$ and $y$ by this change of variables.

Suppose along a sequence $x\to\infty$ that $(x,x+H]$ contains no sum of two odd primes. Set
$$
 U=\bigcup_{p\ {\rm odd\ prime}}[u_p-1,u_p],\qquad E=D\setminus U .
$$
Up to a null set, $U$ consists of starts of intervals $(y,e^\ell y]$ containing an odd prime. For $0<y<x$, that interval and $(x-y,e^\ell(x-y)]$ cannot both contain odd primes, since their sum lies in $(x,x+H]$. Reflection preserves $dy/x$, so
$$
      \nu(U\cap D)\le 1/2,\qquad e:=\nu(E)\ge 1/2-\rho .                 \tag{1}
$$

Put $T=1/2$ and use the continuous function
$$
 g(t)=1\ (0\le t\le1),\qquad g(-t)=g(1+t)=(1-t/T)_+\quad(t\ge0).
$$
Write
$$
 W=\int g=1+T=3/2,\qquad V=\int g^2=1+2T/3=4/3,\qquad
 Z_g(y)=\frac1{\ell y}\sum_{p\ {\rm odd\ prime}}\log p\,g(u_p-u).
$$
The prime number theorem and interchange of summation and integration give
$$
                   \int_D Z_g\,d\nu=W(1-\rho)+o(1).                    \tag{2}
$$
Indeed each prime away from the endpoints contributes $W\log p/x$, and the two boundary strips have length $O(\ell x)$ in $y$.

## 2. The quadratic upper bound on RH

We prove
$$
              \limsup_{x\to\infty}\int_D |Z_g-W|^2\,d\nu\le V/c .       \tag{3}
$$
The same assertion holds for any fixed real continuous compactly supported piecewise smooth $g$ with derivative of bounded variation, with the corresponding $W,V$.

For a fixed $R$ let $w_R(v)$ be the autocorrelation of $h(v/R)$ divided by its value at zero, where $h$ is a nonzero nonnegative smooth bump supported in $[-1/2,1/2]$. Then $w_R\ge0$, $w_R(0)=1$, $\widehat w_R\ge0$ and $w_R\to1$ uniformly on $[\log\rho,0]$ as $R\to\infty$. We take $\widehat h(t)=\int h(v)e^{-itv}\,dv$.

Replace the prime sum by the sum over $n$ with weight $\Lambda(n)$. On $|\log(y/x)|\le R$ the normalized difference tends to zero in $L^2(d\nu)$. Its supremum is $O_{R,g}(L)$ by counting integers, and its $L^1$ norm is $O_{R,g}(x^{-1/2} L^2)$ by counting proper prime powers, each contributing $O_g(L/x)$.

For the resulting sum, RH gives
$$
 \sum_n\Lambda(n)g(\ell^{-1}\log(n/y))
 =\ell y\int g(t)e^{\ell t}\,dt
 -\sqrt y\sum_\gamma b_\ell(\gamma)y^{i\gamma}+O_{R,g}(1),
 \qquad b_\ell(\gamma)=\ell\int g(t)e^{(1/2+i\gamma)\ell t}\,dt .       \tag{4}
$$
The ordinates run over both signs, with multiplicity. For justification, use the [integrated explicit formula of Dudek, Grenié and Molteni, Section 2](https://sites.unimi.it/molteni/research/papers-pdf/36-molteni-Primes_in_explicit_short_intervals_on_RH.pdf#page=2) for $\sum_{n\le z}(z-n)\Lambda(n)$. Integrate against the second derivative measure of $g(\ell^{-1}\log(z/y))$. The integrated series converges absolutely uniformly on compact subsets of $z>1$, the affine terms vanish and two integrations by parts give (4). The trivial zeros contribute an integral of $O(z^{-2})$ on the support. Also
$$
             |b_\ell(\gamma)|\ll_g \ell(1+|\ell\gamma|)^{-2}
$$
by the same integrations in $t$. The normalized main term is $W+O_g(\ell)$.

Taking the weighted square of the normalized zero sum in (4), with $v=\log(y/x)$ and $dy/y=dv$, gives the bound
$$
 \begin{aligned}
 \frac1{x\ell^2}\int w_R(v)\left|\sum_\gamma b_\ell(\gamma)
                  x^{i\gamma} e^{i\gamma v}\right|^2dv
 &\le\frac1{x\ell^2}\sum_\gamma |b_\ell(\gamma)|^2 A_R(\gamma),\\
 A_R(t)&=\sum_{\gamma'}\widehat w_R(t-\gamma').
 \end{aligned}                                                        \tag{5}
$$
Here we used the even nonnegative transform and $2|ab|\le |a|^2+|b|^2$.

For fixed $R$, $A_R(t)\sim\log |t|$ as $|t|\to\infty$. Indeed, the Riemann–von Mangoldt formula and [Littlewood's RH bound for $S(t)$, see Carneiro, Chandee and Milinovich](https://arxiv.org/abs/1309.1526) give
$$
 \frac{\#\{\gamma':t+a<\gamma'\le t+b\}}{\log t}
       \longrightarrow \frac{b-a}{2\pi}
$$
for fixed $a<b$ as $t\to+\infty$. Approximate on compact intervals, then use the unit interval count $O(\log(2+|t|))$ and rapid decay to discard the tails. The constant is $\int\widehat w_R/(2\pi)=w_R(0)=1$.

For clarity, put $M=\log(1/\ell)$. The rescaled measures
$$
           \frac{\ell}{M}\sum_\gamma\delta_{\ell\gamma}
             \ \longrightarrow\ \frac{dt}{2\pi}
$$
converge on compactly supported continuous tests by the same counting formula. On compact sets disjoint from $0$, $A_R(t/\ell)/M\to1$ uniformly and $b_\ell(t/\ell)/\ell\to\widehat g(-t)$ uniformly. The part $|t|\le\eta$ contributes $O_R(\eta)+o(1)$ after normalization, by the zero count. On any unit interval $[j,j+1]$ the mass of the rescaled measure and the supremum of $A_R(t/\ell)/M$ are each $O_R(1+\log(2+|j|))$, so the squared decay above controls the tails. Plancherel now gives
$$
 \frac1{\ell M^2}\sum_\gamma |b_\ell(\gamma)|^2 A_R(\gamma)
         \longrightarrow \frac1{2\pi}\int|\widehat g(t)|^2dt=V .
$$
Since $M^2/(x\ell)\to1/c$, the weighted limsup is at most $V/c$. Divide by the minimum of $w_R$ on $[\log\rho,0]$ for large fixed $R$, then send $R$ to infinity. This proves (3).

## 3. A second moment on a small fraction of the window

Use the measure and its local average
$$
 \mu=\sum_{p\ {\rm odd\ prime}}\frac{\log p}{\ell p}\delta_{u_p},
 \qquad f_\epsilon(v)=\frac{\mu([v-\epsilon/2,v+\epsilon/2])}{\epsilon},
 \qquad 0<\epsilon<1/2 .
$$
For each fixed $\rho,\epsilon$,
$$
 \int_{D^{+2}} f_\epsilon\,d\nu=1-\rho+o(1),\qquad
 \limsup_{x\to\infty}\int_{D^{+2}} f_\epsilon^2\,d\nu\le C(1-\rho),
 \qquad C=4 .                                                          \tag{6}
$$
The first follows by integrating each atom and using the prime number theorem. The second is uniform in the sense that the limiting **constant** does not deteriorate as $\epsilon$ decreases.

Here are details of the sieve input to (6). For fixed $0<a<b$ and $1\le d\ll L^2$ put
$$
 \mathfrak S(d)=2C_2 {\bf1}_{2\mid d}
  \prod_{\substack{r\mid d\\ r>2}}\frac{r-1}{r-2},\qquad
 C_2=\prod_{r>2}\left(1-\frac1{(r-1)^2}\right)
$$
with $r$ prime. Uniformly in $d$ we have
$$
 \sum_{\substack{ax<p\le bx\\p,\ p+d\ {\rm prime}}}
       \log p\log(p+d)\le (4+o(1))\,\mathfrak S(d)(b-a)x .            \tag{7}
$$
Odd $d$ is immediate. For even $d$ sieve $p+d$ using primes $p$ weighted by $\log p$. Take $z=x^{1/4}/L^B$ with $B$ a sufficiently large absolute constant. Use a Selberg square
$\left(\sum_{m\mid p+d}\lambda_m\right)^2$ with $\lambda_1=1$ and squarefree $m\le z$ coprime to $d$. Put $a_m=1/\varphi(m)$ and $h_m=\prod_{r\mid m}(r-2)^{-1}$ on those indices. With $G_d(z)=\sum_m h_m$, the main quadratic form has minimum $1/G_d(z)$. Indeed
$$
 \sum_{m,n}\lambda_m\lambda_n a_{[m,n]}
   =\sum_k h_k^{-1}\left(\sum_{k\mid m}\lambda_m a_m\right)^2 .
$$
Choose the inner sums equal to $\mu_{\rm M}(k)h_k/G_d(z)$ where $\mu_{\rm M}$ is the Möbius function. Inversion gives $\lambda_1=1$ and $|\lambda_m|\le h_m/a_m\le\tau(m)$, with $\tau$ the divisor count.

The [maximal Bombieri–Vinogradov theorem](https://kskedlaya.org/ant/chap-bombieri.html) bounds the sum of absolute progression errors through $z^2$ by $O_A(xL^{-A})$ for any prescribed $A$ on increasing $B$. Here we can use $\theta$ in place of $\psi$ by the trivial count of proper prime powers for each modulus. Grouped by $k=[m,n]$, the extra coefficient is at most $\tau(k)^4$. Cauchy–Schwarz removes it using the trivial error $O(xL\tau(k)/k)$ and $\sum_{k\le z^2}\tau(k)^9/k\ll L^{O(1)}$ by an Euler product. Thus the weighted count has upper bound $(b-a)x/G_d(z)+O(xL^{-3})$.

For $d=2$, convolution with $1/n$ gives
$G_2(z)\sim\log z/(2 C_2)$. In fact the quotient Euler factors at zero are $1/2$ at 2 and $(1-1/r)(1+1/(r-2))$ for $r>2$. The quotient coefficients are absolutely summable since both nonconstant terms at $r>2$ are $O(1/r^2)$. In general
$$
 G_2(z)\le G_d(z)\prod_{r\mid d,\ r>2}(1+1/(r-2)).
$$
Multiplication by the upper bound $L+O(1)$ for $\log(p+d)$ proves (7). Also $\sum_{1\le d\le t}\mathfrak S(d)\sim t$ as $t\to\infty$. Expand the product over divisors of $d/2$ for even $d$, then apply dominated convergence using $\prod_{r>2}(1+1/(r(r-2)))=1/C_2$.

To get (6), divide $[\rho,1]$ into fixed intervals $[a,b]$. On $ax\le y\le bx$,
$$
 f_\epsilon(u)\le\frac{1+o(1)}{a\epsilon\ell x}
           \sum_{|p-y|\le h_b/2}\log p,\qquad
 h_b=2bx(e^{\epsilon\ell/2}-1)\sim b\epsilon\ell x .
$$
In integrating the square, primes in boundary strips of width $O(h_b)$ cost $o(1)$ after normalization by the crude bound $O_{\rho,\epsilon}(L)$ for the local average. The diagonal costs $O_{\rho,\epsilon}(L/h_b)=o(1)$. For $d>0$ the two orderings give overlap length at most $2(h_b-d)_+$. Apply (7) and $2\sum_{d\le h_b}(h_b-d)\mathfrak S(d)\sim h_b^2$ to bound the limsup on this piece by $4(b/a)^2(b-a)$. Refine the partition. The enlargement to $D^{+2}$ again costs $o(1)$.

We will also use
$$
 \int_D\left|Z_g(y)-\int g(v-u)f_\epsilon(v)\,dv\right|d\nu(u)
       \ll_g\epsilon+o(1).                                            \tag{8}
$$
In the sum defining $Z_g$ replacing $1/y$ by $1/p$ costs $O_g(\ell)$ in this norm since $p/y=e^{O_g(\ell)}$. Averaging $g$ over an interval of width $\epsilon$ changes it by $O_g(\epsilon)$ on a support of bounded length. The integral of the local mass of $\mu$ is bounded by integrating each atom against $d\nu$ and applying the prime number theorem. The constant on $\epsilon$ is independent of $\rho$.

## 4. How much mass can the empty windows see?

Write
$$
 J=\int_E Z_g\,d\nu,\qquad K(v)=\int_{u\in E}g(v-u)\,du,\qquad
 \lambda=\frac{121}{500}.
$$
Here the integral in $K$ is Lebesgue measure in window units. We prove
$$
 \limsup_{x\to\infty}J
    \le \lambda\bigl(\sqrt{C(1-\rho)/2}-(1-\rho)\bigr).                \tag{9}
$$

**A single component.** Take any finite subset of prime locations $u_p$. A connected component of their union of intervals $[u_p-1,u_p]$ has the form $[a-1,b]$, where $a,b$ are the first and last locations in that component. Call $[a,b]$ its core. Since $E$ misses this whole component, for $a\le v\le b$ we have
$$
  K(v)\le G(v-a)+G(b-v),\qquad G(z)=\frac{T}{2}(1-z/T)_+^2
              \quad(z\ge0).
$$
In fact the two terms are the integrals over $u<a-1$ and $u>b$ respectively. The useful inequality is
$$
         \int_a^b(\lambda+K(v))^2dv\ \le\ \lambda^2(b-a+1).           \tag{10}
$$
Thus one additional unit of length pays for the whole excess over $\lambda^2$ on the core.

To prove (10) put $s=b-a$, $r=s/T$. The integral of $G(v-a)+G(b-v)$ over the core is $T^2 M_1(r)$ and that of its square is $T^3 M_2(r)$. For $0\le r\le1$ integration around the midpoint gives
$$
 M_1=r-r^2+r^3/3,\qquad
 M_2=rA^2+Ar^3/6+r^5/80,\qquad A=(1-r/2)^2 .
$$
For $r\ge1$ the two individual tails fit in the core, giving
$$
 M_1=1/3,\qquad M_2=1/10+(2-r)_+^5/60 .
$$
The needed inequality is $P=\lambda^2-2\lambda T^2 M_1-T^3 M_2\ge0$. For $r\ge1$ its minimum is at $1$ and exceeds $.0036$. On $[0,1]$,
$$
 1500000P(r)=87846-369000r+556500r^2-373000r^3+125000r^4-21875r^5 .
$$
For an exact sign check, the coefficients in ascending order of
$1024\cdot1500000(1+t)^5P((u+vt)/(1+t))$ are
$$
\begin{array}{c|rrrrrr}
 (u,v)&0&1&2&3&4&5\\\hline
 (0,13/20)&89954304&204165120&157881600&43303552&2700064&468245\\
 (13/20,1)&468245&2148004&14691232&29703040&22411520&5602304 .
\end{array}
$$
All are positive. Taking $0\le t<\infty$ and the limits at infinity proves (10).

**Passage to the full set.** Let $B_\epsilon=D^{+2}\cap\{v:f_\epsilon(v)>0\}$. We claim
$$
 \limsup_{x\to\infty}\int_{B_\epsilon}(\lambda+K)^2\,d\nu
                   \le \lambda^2/2+O(\epsilon).                       \tag{11}
$$
Fix $R>4$ and partition the $u$ axis into half-open boxes of length $R$. Use just the boxes meeting $D^{+3}$. Within each box form the components using only prime locations in this box. The cores extended by $\epsilon/2$ on each side cover $B_\epsilon$ when taken over all boxes. In one box the component intervals are disjoint, have lengths at least 1, and lie between the left endpoint minus 1 and the right endpoint. In particular there are at most $R+1$ of them. On the extended parts of the cores use $0\le K\le W$.

Apply (10) on each core. The density of $\nu$ varies by a factor at most $e^{(R+2)\ell}$ within the enlarged box. Thus the integral on the left of (11) is bounded by the following quantities added together.

* The sum of the $\nu$-measures of all component intervals times $\lambda^2 e^{(R+2)\ell}$. The intervals lie in $U\cap D^{+(R+4)}$. Double counting between adjacent boxes costs at most the measure of one unit strip per boundary.
* The integral on the extended parts, bounded by $(\lambda+W)^2$ times their total measure counted with multiplicity.

The strips together cost $O(1/R)+o(1)$ in measure, since the measure of each is at most $e^{(R+2)\ell}/R$ times that of the corresponding box. The extended parts cost $O(\epsilon)+o(1)$ by the component count in each box. Here all the boxes together have measure at most $1-\rho+o(1)$ at fixed $R$. The two extensions from $D$ to $D^{+(R+4)}$ cost $o(1)$. Using (1), taking $x\to\infty$ and then $R\to\infty$ proves (11). This also covers components of the original union spanning arbitrarily many boxes.

By (8), Fubini and $e^{\ell(u-v)}=1+O_g(\ell)$ on the support of $g(v-u)$,
$$
 J\le (1+O_g(\ell))\int_{D^{+2}} f_\epsilon K\,d\nu+O_g(\epsilon)+o(1).
$$
Apply Cauchy–Schwarz in the form
$$
 \int_{D^{+2}} f_\epsilon K\,d\nu
 \le
 \left(\int_{D^{+2}} f_\epsilon^2\,d\nu\right)^{1/2}
 \left(\int_{B_\epsilon}(\lambda+K)^2\,d\nu\right)^{1/2}
 -\lambda\int_{D^{+2}} f_\epsilon\,d\nu .
$$
Insert (6) and (11), take the limsup, and only then send $\epsilon\downarrow0$. This proves (9).

## 5. The contradiction

The centered indicator $\mathbf1_E-e/(1-\rho)$ on $D$ has squared norm $e-e^2/(1-\rho)\le(1-\rho)/4$. By (2) its inner product with $Z_g-W$ is $J-eW+o(1)$. Thus (1) and (3) imply
$$
 (1/2-\rho)W-\tfrac12\sqrt{(1-\rho)V/c}\le\liminf J.
$$
Combine with (9) and let $\rho\downarrow0$ to obtain
$$
                   W-\sqrt{V/c}\ \le\ 2\lambda(\sqrt{C/2}-1).
$$
For $C=4$ the right side is less than $W$. Every sequence of empty intervals as in Section 1 would therefore satisfy
$$
 c\le \frac{4/3}{\bigl(3/2-(121/250)(\sqrt2-1)\bigr)^2}
       <.78954<.79 .
$$
The last strict bounds follow, for example, from $\sqrt2<1414214/10^6$. This excludes such a sequence for $c=.79$, proving the theorem.

The argument only uses the sieve through (6). Its order of limits is essential. With a window of bounded length in the original variable, the diagonal term in Section 3 grows rather than vanishes. Also (3) scales like $1/c$. Neither estimate here gives a way to prescribe the even sum.
