# A two-step return probability and a bounded negative test

Use the central weights, units and $\mathcal A_\eta$, $M$, $X_a$, $h(a)$, $R_\eta$ of [Theorem 47](FiniteFourPrime.md), with its successive limits and $o_*(1)$ convention. The matrix below has no diagonal entry at the prime state if there is no central unit Goldbach pair. We obtain a restriction involving the whole matrix. A single small component with a negative eigenvalue would not by itself give the bounded test with the mass required here.

## 1. Matrix and assertion

Use only pairs $n+r=N$ with $n,r\in I$, $(n,N)=1$, $nr$ squarefree, and $P^-(nr)>N^\eta$. For each such integer $n$ define on $\mathcal A_\eta$
$$
    v_a(n)=\sum_{\substack{q\mid n,\ q\ {\rm prime}\\n/q=a}}
                        \frac{\log q}L\,h(a)^2 .
$$
All quotients are eligible. Define a symmetric nonnegative matrix and row totals by
$$
 B_{ab}=\frac1M\sum_{n+r=N} W(n/N)v_a(n)v_b(r),\qquad
 d_a=\sum_b B_{ab},\qquad d=\sum_a d_a .
$$
Symmetry uses $W(x)=W(1-x)$. On the positive rows put
$$
       K_{ab}=B_{ab}/d_a,\qquad \pi_a=d_a/d,\qquad
       \langle f,g\rangle_\pi=\sum_a\pi_a f(a)g(a).
$$
All tests below are real. This Markov matrix is self-adjoint for the indicated inner product. The prime state is $a=1$, and $e(a)={\bf1}_{a=1}$. Write $u=Ke$, the one-step probability of reaching 1.

**Theorem 51.** Uniformly at all even targets,
$$
  \sum_a|d_a-4h(a)^2/a|=o_*(1),\qquad d=16+o_*(1),\qquad
       \pi_1=1/4+o_*(1),                                             \tag{1}
$$
$$
    K_{11}=g_N/4+o_*(1),\qquad
    (K^2)_{11}=(R_\eta+g_N^2)/16+o_*(1).                             \tag{2}
$$
In particular the prime row exists for sufficiently small fixed $\eta$ and sufficiently large $N$ depending on $\eta$.

On any sequence with $g_N\to0$, define $f=e-u$. Then $|f|\le1$, $\langle f,1\rangle_\pi=0$, and
$$
 \liminf_{\eta\downarrow0}\liminf_N\|f\|_\pi^2>1/3,\qquad
 \limsup_{\eta\downarrow0}\limsup_N
              \frac{\langle f,Kf\rangle_\pi}{\|f\|_\pi^2}
                                <-.33342.                           \tag{3}
$$
The same lower magnitude holds for the two-step return probability, whose lower limit is strictly greater than $.33342$. In the saturated case that probability tends to $1/2$ and the separate sign test $s(a)=\mu(a)$ satisfies
$$
      \langle s,1\rangle_\pi=o_*(1),\qquad
                   \langle s,Ks\rangle_\pi=-1+o_*(1).                \tag{4}
$$
We do not have an opposing bound to (3) or (4).

## 2. Row comparison in total variation

Use $J_g(n)=\sum_{m\mid n}\mu(m)g(\log m/L)$ and put $J_*=J_{f_*}$ with $f_*(t)=(1-4t)_+$. At fixed $\eta$ we have $\sum_a v_a(n)=J_*(n)^2+O_\eta(1/L)$ on the specified support by summing over all factors. The elementary two-root upper sieve gives $O_\eta(M)$ pairs, so the error is negligible even in the sum of absolute row errors.

Allow any fixed Lipschitz tests $g,j$ on $[0,\infty)$ supported up to $1/4$, including differences of ramps. Write $A_j=\int_0^1 j'^2$, $h_g(a)=J_{\mathbf t(a)}(g)$. For any subset $E\subseteq\mathcal A_\eta$,
$$
   \frac1M\sum_{n+r=N}W(n/N)
        \sum_{\substack{q\mid n,\ q\ {\rm prime}\\ a=n/q\in E}}
           \frac{\log q}L h_g(a)^2 J_j(r)^2
        \le A_j\sum_{a\in E}h_g(a)^2/a + o_\eta(1)                  \tag{5}
$$
in the sense of an upper limit on the difference, uniformly in $E$. First take $j$ smooth with strict subquarter support. Drop the rough and squarefree restrictions on $r$ by positivity. The first estimate of [Theorem 49, section 3](CompositeDeduction.md#3-switching-only-the-exceptional-patterns) works with any bounded nonnegative source coefficients at fixed $\eta$, here $\mathbf1_E h_g^2$. The harmonic square argument is homogeneous and does not require $j(0)=1$. For general $j$, approximate uniformly and in derivative norm by such smooth functions. At fixed $\eta$ the physical ranks on the original left side and the harmonic mass on the right are bounded. Taking the upper limit in $N$ before passing through the approximation proves (5).

In particular (5) for $g=j=f_*$ gives
$$
             \sum_a(d_a-4h(a)^2/a)_+=o_\eta(1)
$$
by taking the subset of rows with positive error. To get (1) we need that the total attains 16 in the successive limits. First take smooth $g$ with strict subquarter support and the derivative bounds of [Theorem 20](BothComposite.md). We claim
$$
      \frac1M\sum_{n+r=N}W(n/N)J_g(n)^2 J_g(r)^2=A_g^2+o_*(1).       \tag{6}
$$
Remove the restrictions of squarefreeness and roughness on $r$ with the absolute error bound of Theorem 20. It applies also to the squares since the extra $2^{\omega(n)+\omega(r)}\|g\|_\infty^2$ is absorbed by the rank tail. On the rough source replace the first square by its sum over $q$ as above. The normalized cost of this replacement is $o_\eta(1)$: the normalized sum of $J_g(r)^2$ over the rough source is bounded in terms of $\eta$ by the unrestricted progression calculation with source coefficients 1.

The convolution progression calculation of (5) now gives equality with
$A_g\sum h_g(a)^2/a$ up to $o_\eta(1)$ and the above restriction errors. The missing prime boundary $N^{1-\eta}/3<a\le N^{1-\eta}$ has harmonic mass $O_\eta(1/L)$, and the squareful inputs $q\mid a$ cost a power. The simplex identity and isometry of Theorem 45 give (6).

Finally use the normalized pair measure in (6) to compare $J_*(n)J_*(r)$ and $J_g(n)J_g(r)$ in mean square. The triangle inequality, (5) applied to $(f_*-g,f_*)$ and $(g,f_*-g)$, symmetry and the isometry bound the upper limit of the norm of their difference by
$$
                 \sqrt{A_{f_*-g}}\left(2+\sqrt{A_g}\right).
$$
In applying (5) one first replaces the first square by its divisor-mark sum on the original rough pairs at fixed $\eta$. Let $g$ approach the ramp in derivative norm. This proves $d=16+o_*(1)$, and the positive-part estimate gives (1) since $\sum h(a)^2/a=4+o_*(1)$.

## 3. Two and three steps from the prime state

We have exactly
$$
                   B_{a1}=h(a)^2 X_a/a,\qquad B_{11}=g_N.
$$
Write $m_a=4h(a)^2/a$, $y_a=\min(1,X_a/4)$. Clipping at 4 by (6) of Theorem 47, followed by (1), gives
$$
       \sum_{d_a>0}d_a|u(a)-y_a|
          \le \sum_a |B_{a1}-m_a y_a|+\sum_a|d_a-m_a|=o_*(1).
$$
Since $0\le u,y\le1$, the second powers also differ negligibly in this measure. Reversibility gives
$$
   d_1 (K^2)_{11}=\sum_a d_a u(a)^2
             =\sum_a m_a y_a^2+o_*(1)
             =\frac14(R_\eta+g_N^2)+o_*(1).
$$
In the last equality use (7) of Theorem 47 and the boundedness of $X_a$ for fixed $\eta$ to undo the clipping, then discard the negligible diagonal as there. This proves (2).

Set $\alpha=\pi_1$, $p=K_{11}$, $b=(K^2)_{11}$. Stationarity gives $\sum_a\pi_a u(a)=\alpha$ and $\|u\|_\pi^2=\alpha b$. Suppose $g_N\to0$, so $p=o_*(1)$. For the third step use $2xy\le x^2+y^2$ only on transitions avoiding 1. Transitions involving 1 have a factor $u(1)=p$. Thus
$$
  \alpha(K^3)_{11}=\langle u,Ku\rangle_\pi
     \le\sum_a\pi_a u(a)^2(1-u(a))+2\alpha p
     \le\alpha(b-b^2+2p),
$$
where Cauchy gives $\sum\pi_a u(a)^3\ge(\sum\pi_a u(a)^2)^2/\alpha$. Consequently
$$
 \|e-u\|_\pi^2=\alpha(1-2p+b),\qquad
 \langle e-u,K(e-u)\rangle_\pi\le\alpha(3p-b-b^2).
$$
The Rayleigh quotient is at most $-b+o_*(1)$. Use (1) of [Theorem 50](QuarterVariance.md) and $5.33475/16>.33342$ to get (3). Centering is exact by stationarity. This test has a substantial norm and is bounded by one on **all** positive rows.

Finally, in the saturated case Theorem 50 gives $b=1/2+o_*(1)$. Every pair contributing to $B_{ab}$ satisfies $\mu(a)\mu(b)=\mu(n)\mu(r)$ because each side removed exactly one prime. For fixed $\eta$ the weights and multiplicities are bounded in terms of $\eta$, so total stationary edge mass with equal signs tends to zero by saturation. This gives the second assertion of (4), and the first follows by averaging $(s(a)+s(b))/2$ over the same edges. $\square$

The matrix is a compression of the involution $n\mapsto N-n$ obtained by averaging over prime factors. A bound on the norm of the original involution, or on the absolute row sums of $K$, gives only 1. This is why the quantitative restriction on bounded centered tests in (3) needs further arithmetic information.
