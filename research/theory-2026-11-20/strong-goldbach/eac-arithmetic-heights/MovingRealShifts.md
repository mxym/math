# Recovering the prime-pair deficit from a moving interval of real shifts

Use $N,L,I,w,S,U_N,M_w$ and the central unit bracket of [Theorem 29](ThreeRealShifts.md). In particular $L=\log N$, $M_w=(SN/L^2)\int w^2$ and $w$ is symmetric. Use the true logarithmically weighted prime count
$$
   g_N=M_w^{-1}\sum_{\substack{p+r=N,\ (p,N)=1\\p,r\ \mathrm{prime}}}
                   w(p/N)^2\frac{\log p\log r}{L^2}.
$$
For $k\ge1$ define
$$
 \begin{split}
 Z_k(n)&=\prod_{p\mid n}(1-p^{-k/L}),\qquad F_N(k)=[Z_k,Z_k]/M_w,\\
 A_N(k)&=\frac{L^2\phi(N)}{NS}
                 \prod_{p\nmid N}\left(1-\frac2{p^{1+k/L}}\right),\\
 D_N(k)&=\frac{e^{2k}}{k^2}\left(F_N(k)-A_N(k)\right).
 \end{split}                                                        \tag{1}
$$
The full Euler product converges absolutely here. Subtracting just $k^2$ at moving $k$ can magnify a small local-density error by $e^{2k}$. We retain the product.

**Theorem 37.** Fix $\epsilon>0$. There are $\eta,c>0$, a positive integer $r$, and for each sufficiently large integer $K$ a number $M=\lceil K^{1+\eta}\rceil$ and real coefficients $b_j=b_j(K)$ independent of $N$, such that
$$
 \begin{split}
    b_K&=1+O(K^{-\eta}),\\
    \sum_{i=1}^r |b_{iM}|&\ll K^{-\eta},\\
    \sum_{rM<j\le K^{2+\epsilon}}|b_j|&\le e^{-K^c}.
 \end{split}                                                        \tag{2}
$$
All other coefficients vanish. Uniformly in $K,N$, for each fixed $A>0$,
$$
     g_N-1=\sum_j b_j D_N(j)+O_{w,\epsilon,A}(K^{-1}+L^{-A}).        \tag{3}
$$
In particular if $N\to\infty$ through even integers with **no central unit pair of primes**, then for every choice of integers $K=K(N)\to\infty$,
$$
              \max_{K\le j\le K^{2+\epsilon}}|D_N(j)|\ge1-o(1).      \tag{4}
$$
If the discrepancies on the interval stay bounded, then $D_N(K)=-1+o(1)$ on such a sequence. In (4) one may take the maximum just over the indicated support. This is a finite-target version of an endpoint test. [Theorem 30](ShiftRigidity.md) took a limit of $N$ first and then sent the shifts to infinity. It did not justify (4).

A sufficient estimate for $g_N\ge\delta-o(1)$, $\delta>0$, is the following set of inequalities on some such family of intervals, for all large even targets:
$$
 \begin{split}
 D_N(K)&\ge -1+\delta,\qquad
               \max_{1\le i\le r}|D_N(iM)|=o(K^\eta),\\
 \max_{rM<j\le K^{2+\epsilon}}|D_N(j)|&\le \exp(K^c/2).
 \end{split}                                                        \tag{5}
$$
This follows because $b_K>0$ and the other two sums cost $o(1)$. The estimates (5) are **not proved here**. Even the last one demands strong accuracy in (1) when $j$ is large. The result does not establish Goldbach for large targets or address the finite threshold of any future asymptotic proof.

## 1. A bounded functional with the right moments

Use $T_N$ from [Theorem 30, section 2](ShiftRigidity.md#2-the-limiting-distribution-and-the-empty-interval), supported on $[0,2]$, so $T_N(e^{-kt})=F_N(k)$. Use also
$$
     H_N(f)=\frac{L^2\phi(N)}{NS}\sum_{\substack{d\ge1\\(d,N)=1}}
                  \frac{\mu(d)2^{\omega(d)}}d f(\log d/L).
$$
For tests of polynomial growth with polynomially bounded derivative take the usual increasing order of $d$. We record bounds that also allow a sharp cutoff at 2.

For $X\ge N$ and every fixed $B$, one has
$$
       \sum_{\substack{d\le X\\(d,N)=1}}\mu(d)2^{\omega(d)}
                      \ll_B X(\log X)^{-B}.                          \tag{6}
$$
Indeed the coefficients are $\mu*\mu*h$ with
$$
   \sum h(n)n^{-s}=
        \prod_{p\mid N}(1-p^{-s})^{-2}
        \prod_{p\nmid N}\left(1-\frac{p^{-2s}}{(1-p^{-s})^2}\right)
        \quad(\Re s>1).
$$
At $\sigma=1-1/\log L$ the absolute coefficient sum $\sum |h(n)|n^{-\sigma}$ is $\ll(\log L)^{O(1)}$ for large $N$. The second product is bounded absolutely. In the first, for $p\le L^2$ use $p^{-\sigma}\le e^2/p$ and Mertens, and for $p>L^2$ use $\omega(N)\ll L$. By the ordinary Möbius prime number theorem with arbitrary logarithmic savings and the hyperbola identity, $\sum_{d\le y}(\mu*\mu)(d)\ll_B y/\log^B(2y)$ for all $B$. Indeed at least one factor is $\le\sqrt y$, and the harmonic loss in that variable is absorbed by increasing $B$. Sum against $h(n)$ for $n\le\sqrt X$. For the rest use the trivial divisor bound on the inner sum in mean and
$\sum_{n>\sqrt X}|h(n)|/n\ll X^{-1/(2\log L)}(\log L)^{O(1)}$.
This proves (6).

Let $H_N^0$ be the restriction to $d\le N^2$. By partial summation in (6), the tail $H_N-H_N^0$ is $O_A(L^{-A})$ on $1,t,t^2$ and, uniformly in **all** $k\ge1$, on $e^{k(2-t)}$. For the last assertion the function decreases from 1 on $[2,\infty)$, so integration against its variation costs at most 1 times the uniform harmonic tail bound. The same tail estimate holds on a fixed compact interval in $[2,\infty)$ for a bounded $C^1$ norm.

Now $H_N(1)=H_N(t)=0$ and $H_N(t^2/2)=1$ exactly. Take two derivatives at $z=0$ of $H_N(e^{-zt})$, initially from $z>0$, justified by (6). The factor $\zeta(1+z/L)^{-2}$ has leading term $z^2/L^2$, and the remaining product at zero cancels the normalization as in [Theorem 30, equation (8)](ShiftRigidity.md#2-the-limiting-distribution-and-the-empty-interval). On the physical side $T_N(1)=T_N(t)=0$, and $T_N(t^2/2)=g_N+O_A(L^{-A})$ by the mixed logarithmic term and the $O(\sqrt N L)$ proper prime powers.

The functional $R_N=T_N-H_N^0$ has norm $\ll_w1$ against $C^6[0,2]$. To see this, extend a test with bounded $C^6$ norm to a compactly supported $C^6$ function on $[-1,3]$ with bounded norm, using endpoint Taylor polynomials and fixed cutoffs. For $T_N$ the Fourier majorant is $O_w((1+|y|)^4)$ by [Theorem 30, section 1](ShiftRigidity.md#1-a-fourier-bound-below-cubic-growth). For $H_N$ use the same majorant after multiplying the test by $e^t$, by equation (8) there. Six integrations by parts suffice, and the truncation of $H_N$ was just justified.

Define on $C^4[1,8]$ the real functional
$$
       V_N(f)=R_N\left(t\longmapsto\int_2^t(t-u)f(e^{2-u})\,du\right).
$$
It has norm $\ll_w1$ since $e^2<8$. Applying it to $1$ or to $x^k$ gives
$$
 \begin{split}
 V_N(1)&=g_N-1+O_A(L^{-A}),\\
 V_N(x^k)&=D_N(k)+O_A(L^{-A})\quad(k\ge1).                           \tag{7}
 \end{split}
$$
Indeed in the second formula the inner function is
$(e^{k(2-t)}-1-k(2-t))/k^2$. Both subtracted moments are negligible, and on $t>2$ the normalized exponential is bounded. All errors here are absolute, including when $D_N(k)$ is large.

## 2. A polynomial with controlled coefficients on a long interval

Here is the approximation step used to extract $V_N(1)$. Write $\|Q\|_1$ for the sum of the absolute values of the coefficients of a polynomial. We construct $P(x)=\sum b_j x^j$ satisfying (2) and
$$
                          \|P-1\|_{C^4[1,8]}\ll_\epsilon K^{-1}.     \tag{8}
$$
The approximation interval is **outside** the open unit disk. A bound for the uniform error on this interval would by itself give no useful control of $\sum|b_j|$.

Put $\eta=\min(.01,\epsilon/10)$, $M=\lceil K^{1+\eta}\rceil$, $r=\lceil40/\eta\rceil$, $B=rM$. Interpolate evaluation at 0 on the $r+1$ nodes $K,M,2M,\ldots,rM$. Thus
$$
      P_0(x)=\sum_{a\in\{K,M,\ldots,rM\}} c_a x^a,\qquad
                 c_a=\prod_{b\ne a}\frac{-b}{a-b},
$$
where the product is over these same nodes. We have $c_K=1+O_r(K/M)$ and $\sum_i |c_{iM}|\ll_r K/M$ by the explicit formula. The function $P_0(x)-1$ vanishes to order at least $r+1$ at 1, by interpolation on the falling factorials through degree $r$. For $h=M^{-1-\eta}$ Taylor's theorem gives
$$
            \sup_{1\le x\le1+h}|P_0(x)-1|\ll_r (Mh)^{r+1}.           \tag{9}
$$
Indeed the derivative of order $r+1$ there is $O_r(M^{r+1})$ since $(1+h)^B=O_r(1)$.

### 2.1. Separating a real interval from the unit circle

For $0<a\le7$ and $T\ge1$ there is a real polynomial $q$ of degree $d\ll T/a^2$, taking values in $[0,1]$ on $[-2,9]$, satisfying
$$
   q(u)\le e^{-T}\quad(-2\le u\le2),\qquad
   1-q(u)\le e^{-T}\quad(2+a^2/8\le u\le9).                         \tag{10}
$$
For details write $u=7/2+(11/2)\cos v$. Periodically convolve the indicator of $u\ge2+a^2/16$ with the nonnegative kernel
$$
               \frac1m\left(\frac{\sin(mv/2)}{\sin(v/2)}\right)^2
$$
using $dv/(2\pi)$. Its integral is one by expanding the squared geometric sum. The mass at circular distance $\ge b$ is $\ll1/(mb)$ by $|\sin(v/2)|\ge |v|/\pi$ for $|v|\le\pi$. On either interval of (10) the indicator is constant in a neighborhood of radius $a^2/88$ by the derivative bound $11/2$. Take $m=\lceil C/a^2\rceil$ with $C$ large enough to give error $\le1/16$. The even trigonometric polynomial obtained is a polynomial in $u$ of degree $<m$. Compose it with the probability of a strict majority of successes in an odd number $l$ of independent trials of that probability. This polynomial in the probability has degree $\le l$, and the error on either interval is at most $2^l(1/16)^{l/2}$. Taking $l\asymp T$ large enough proves (10).

Expand $q(x+x^{-1})=\sum_{|n|\le d}a_n x^n$. On $|x|=1$ its modulus is at most $e^{-T}$, so every coefficient has modulus $\le e^{-T}$ by Fourier inversion. Retain just the terms of degree **strictly greater** than $B$, giving a polynomial $W_{a,T}$. For $1\le x\le8$, $s=x-1$, we have
$$
 \begin{split}
       \|W_{a,T}\|_1&\le(2d+1)e^{-T},\\
       |W_{a,T}(x)-q(x+x^{-1})|&\le(2d+1)e^{-T+Bs}.                 \tag{11}
 \end{split}
$$
The factor $e^{Bs}$ comes from the discarded positive powers. Also $x+x^{-1}-2=s^2/x\ge s^2/8$. Thus (10) controls the retained polynomial at distances $s\ge a$, provided we account for the second error in (11).

### 2.2. Combining distances

Use $a_i=2^i h$ for $0\le i\le J$ with $J$ maximal such that $a_J\le7$. Put
$$
        T_i=100\big(M^\eta+B a_i(\log M)^2\big),\qquad
        W_i=W_{a_i,T_i},\qquad
        P(x)=1+(P_0(x)-1)\prod_{i=0}^J(1-W_i(x)).
$$
The degree of $P$ is at most
$$
 B+O\left(\sum_i T_i/a_i^2\right)
       \ll_r B+M^\eta h^{-2}+B(\log M)^2 h^{-1}
       \ll_r M^{2+3\eta}\le K^{2+\epsilon}                           \tag{12}
$$
for sufficiently large $K$, using the strict exponent margin in the last step. The degrees through $B$ agree exactly with $P_0$ including its zero constant term. The coefficient norm is submultiplicative. By (11),
$$
        \|P-P_0\|_1\le \|P_0-1\|_1
                         \left(\prod_i(1+\|W_i\|_1)-1\right)
                          \le e^{-M^\eta}
$$
for sufficiently large $K$. In particular (2) holds with $c=\eta/2$.

For $0\le s\le h$ the second error in (11) is $\le e^{-T_i/2}$ for all $i$, so the product of $|1-W_i(x)|$ is bounded by 2. Use (9). For $h\le s\le7$, take $i$ with $a_i\le s<2a_i$. Now $|1-W_i(x)|\le 2 e^{-T_i/2}$ by (10) and (11). Every other factor is at most $2 e^{Bs}$, and $|P_0(x)-1|\ll_r e^{Bs}$. Since $J=O(\log M)$ and $Bs<2Ba_i$, the single small factor dominates this entire loss. Thus
$$
           \sup_{[1,8]}|P-1|
                  \ll_r M^{-\eta(r+1)}+e^{-M^\eta}.
$$
For a polynomial of degree $d$ on this fixed interval the uniform norm of any of its first four derivatives is at most $O((1+d)^8)$ times its uniform norm by successive applications of Markov's polynomial inequality. By (12) its degree here is at most $K^3$ for large $K$, and $\eta(r+1)>40$. This proves (8).

## 3. Consequence

Apply $V_N$ to $P$ and use (7), (8). The errors in (7) remain $O_A(L^{-A})$ since $\sum |b_j|\le1+O(K^{-\eta})$. This proves (3). If $g_N=0$, the triangle inequality gives (4). For the endpoint expression $F(k)=k^2(1-e^{-2k})$ from [Theorem 30](ShiftRigidity.md), replacing the Euler product by its fixed-$k$ limit $k^2$ gives $D(k)=-1$ at every integer. In this sense the threshold 1 agrees with the limiting obstruction.

The exponential factor in (1) remains essential. For instance, using an error of size $e^{-(39/38-o(1))j}$ in $F_N(j)-A_N(j)$ would allow $|D_N(j)|$ of size $e^{(37/38+o(1))j}$, much too large for (5). Support information of the form in [Theorem 32](BeyondProduct.md) alone therefore does not close the estimate.
