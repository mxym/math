# A finite support gap and a lower bound on the harmonic mass of large discrepancies

Keep the central weights and $D_N(j)=e^{2j}(F_N(j)-A_N(j))/j^2$ from [Theorem 37](MovingRealShifts.md), with the full Euler product. Write $L=\log N$.

**Theorem 57.** Fix $\delta>0$ and $0<b<\log4$. There are constants $B,c>0$ such that for every sufficiently large even $N$ with $|g_N-1|\ge\delta$ and every integer $K\ge L$,
$$
 \sum_{\substack{K\le j\le B(KL+L^2\log L)\\
              |D_N(j)|>\exp(bj/L)}}\frac1j\ \ge\ \frac cL.             \tag{1}
$$
In particular for $K\ge L\log L$ at least $cK/L$ such indices occur by $2BKL$. Equivalently the discrepancies at these indices exceed $j^2\exp(-(2-b/L)j)$ in absolute value before rescaling.

This removes the bounded-error branch of [Theorem 56](MissingEndpoint.md) at sufficiently large scales. For example if $g_N=0$, $\epsilon>0$ and $J\ge L^{1+\epsilon}$, take $K=J$ in (1). For $\gamma=\min(.01,\epsilon/20)$ the first alternative preceding (4) there is then mandatory. This uses $J/L\gg J^{\epsilon/(1+\epsilon)}$, $e^{bJ/L}>J^\gamma$ and $2BJL\le J^{2+\epsilon}$ for large $N$.

The gap used here shrinks to zero with $N$. The result does not exclude the limiting endpoint obtained by sending $N$ to infinity **first**, and it gives no upper bound on the actual shifted errors.

## 1. Where the double integral is insensitive to a bounded change

Let $V_N$ be as in Theorem 37, the functional formed by applying $T_N-H_N^0$ to
$$
                  \int_2^t(t-u) f(e^{2-u})\,du .
$$
For fixed $0<a<\log4$ and any bounded piecewise continuous $f$ vanishing on $[e^{a/L},8]$, we have
$$
                 |V_N(f)|\ll_{A} L^{-A}\|f\|_\infty.                 \tag{2}
$$
In fact every physical point has $t=\log(de)/L\le\log(n(N-n))/L\le2-\log4/L$. On the whole interval $t\le2-a/L$ the inner integral is an affine function of $t$ with coefficients $O(\|f\|_\infty)$. The difference from this affine extension is zero on the physical points and has supremum and first derivative $O(\|f\|_\infty)$ on the remaining interval. Both affine moments of $T_N-H_N^0$ are negligible. On $t\ge 2-a/L$ the Euler series starts at $d\ge e^{-a}N^2$, so (6) of Theorem 37 and partial summation give (2), including the normalization. No bound on derivatives of $f$ is needed.

On all of $[1,8]$ we will also use $|V_N(f)|\ll_w L^4\|f\|_\infty$. The absolute sum in $H_N^0$ costs $O(L^4)$ since $2^{\omega(d)}\le\tau(d)$ and $\sum_{d\le N^2}\tau(d)/d\ll L^2$. For $T_N$ use $\tau(n)\le2\sum_{d\mid n,d\le\sqrt N}1$ on each side. Only coprime $d,e$ occur, with at most $N/(de)+1$ choices on the two progressions. This gives the same bound after normalization.

## 2. Deleting powers at a cost proportional to their harmonic mass

Fix $0<\sigma<1$. For every sufficiently large $K\ge L$ and finite set $\mathcal E$ of integers $j\ge K$ with
$$
                    \sum_{j\in\mathcal E}1/j\le c_\sigma/L,           \tag{3}
$$
there is a signed discrete measure $\nu$ on $[0,\sigma/L]$ with
$$
    \nu(1)=1,\qquad \|\nu\|_{\rm TV}\le2,\qquad
                       \int e^{-ju}\,d\nu(u)=0\quad(j\in\mathcal E).   \tag{4}
$$
Here $\nu(1)$ means integration of the constant function.

Partition the set into dyadic blocks starting at $K$ and enumerate the nonempty blocks $[R_d,2R_d)$ consecutively from $d=0$. On each such block with $m$ points put $h=4/R_d$, $l=8m+2d+12$, and $r_j=e^{-jh}\le e^{-4}$. Let $P$ be the degree $<m$ polynomial interpolating $t^l$ at the $r_j$. Its coefficient norm is at most $2\cdot 2^{-l}3^m$. Indeed with $\Pi(t)=\prod_j(t-r_j)$ the interpolation formula is
$$
      P(t)=\frac1{2\pi i}\int_{|v|=1/2}
                 \frac{v^l}{\Pi(v)}\,\frac{\Pi(v)-\Pi(t)}{v-t}\,dv .
$$
This is polynomial in $t$ and agrees at the nodes by Cauchy's formula. On the circle $|\Pi(v)|\ge(1/2-e^{-4})^m$ and the coefficient norm of the divided difference is at most $2(1+e^{-4})^m$ by expanding each monomial.

Use the coefficients of $(t^l-P(t))/(1-P(1))$ as masses at $0,h,\ldots,lh$. The mass is one, the required transforms vanish, and the total variation is bounded by $1+2^{-2d-6}$ by the interpolation estimate. Convolve over the nonempty blocks. The total variation is less than 2 and the support has length at most
$$
    \sum_{d} \frac{4(8m_d+2d+12)}{R_d}
           \ \ll\ \sum_{j\in\mathcal E}\frac1j .
$$
Here $m_d$ is the size of block $d$. For those terms use $1/R_d\le2/j$ in that block. Since $R_d\ge 2^d R_0$, the sum of the extra lengths is $O(1/R_0)$ and $1/R_0\le2\sum_{j\in\mathcal E}1/j$. This proves (4) with small enough $c_\sigma$. For the empty set take the point mass at 0.

## 3. An approximation with degree $O(KL+L^2\log L)$

Choose $b<a<\log4$ and $0<\sigma<a-b$. Set
$$
 h=(a-b-\sigma)/L,\qquad r=e^{b/L}.
$$
In the variable $y$ construct a real polynomial $W$ without terms of degree $<K$ and with
$$
 \begin{split}
    \deg W&\ll_{a,b,\sigma} KL+L^2\log L,\qquad \|W\|_1\le L^{-12},\\
    \sup_{0\le y\le8}|W(y)|&\le3,\qquad
    \sup_{1+h\le y\le8}|1-W(y)|\le L^{-12}.                           \tag{5}
 \end{split}
$$
For $a_i=2^ih\le 7$ starting at $i=0$, take the cutoffs $W_i=W_{a_i,T_i}$ of [Theorem 37, section 2.1](MovingRealShifts.md#21-separating-a-real-interval-from-the-unit-circle) with powers through $K-1$ discarded and
$$
        T_i=C\big(\log K+(i+1)Ka_i\big),\qquad W=1-\prod_i(1-W_i).
$$
Here $C$ is a sufficiently large fixed constant. The degree is bounded by
$$
       O\left((\log K)h^{-2}+K h^{-1}\sum_{i\ge0}(i+1)2^{-i}\right)
              \ll L^2\log L+KL
$$
since $\log(K/L)\le K/L$. By the coefficient estimate (11) there, all the cutoff coefficient norms are $O(K^{-30})$ for sufficiently large $C$. This gives the claim for $\|W\|_1$ and the bound on $[0,1]$.

For $s=y-1\in[0,h]$ the factors $1-W_i(y)$ have modulus $\le1+O(K^{-30})$ by the discarded-term estimate $O((1+\deg q_i)e^{-T_i+Ks})$ and $0\le q_i\le1$ in that construction. For $a_i\le s<2a_i$ the same applies at all **larger** scales. At scale $i$ the factor has modulus $\le 2e^{-T_i/2}$. At the $i$ smaller scales use $2e^{Ks}$ per factor. The choice of $T_i$ gives the last estimate in (5), proving all the assertions.

## 4. Using the arithmetic moments

Suppose the violating indices in (1) have harmonic mass at most $c_\sigma/L$, with $B$ large enough to cover (5). Use them in (4) and take
$$
                     P(x)=\int W(xe^{-u}/r)\,d\nu(u).
$$
Then $P$ has no terms below $K$, zero coefficients at the violating indices, and $\sum_j|P_j|r^j\le2L^{-12}$. For $1\le x\le8$, $|P(x)|\le6$. For $x\ge e^{a/L}$ the argument of $W$ is at least $e^{(a-b-\sigma)/L}\ge1+h$ and hence $|1-P(x)|\le2L^{-12}$. Apply (2) to the part of $1-P$ below $e^{a/L}$ and the absolute norm bound to the rest. Thus
$$
            V_N(P)=V_N(1)+O_w(L^{-8})=g_N-1+O_w(L^{-8}).
$$
On the other hand (7) of Theorem 37 and $|D_N(j)|\le r^j$ at the surviving powers give $|V_N(P)|\ll_w L^{-12}$. This is impossible for $|g_N-1|\ge\delta$ and large $N$. $\square$
