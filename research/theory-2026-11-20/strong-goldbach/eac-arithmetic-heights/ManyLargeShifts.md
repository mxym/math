# Exponentially small reconstruction coefficients with arbitrary missing shifts

Write $L=\log N$ for an even target and use [Theorem 37](MovingRealShifts.md) and [Proposition 84](NegativeShifts.md). In particular $g_N$ is the central weighted Goldbach count divided by its predicted main term. For $j$ a positive integer put
$$
 \begin{split}
    D_N(j)&=\frac{e^{2j}}{j^2}\left(F_N(j)-A_N(j)\right),\\
    A_N(j)&=\frac{L^2\phi(N)}{NS(N)}
             \prod_{p\nmid N}(1-2p^{-1-j/L}),\\
    F_N(j)&=\frac1{M_w}\sum_{\substack{n+r=N\\(n,N)=1}}
                      W(n/N) Z_j(n) Z_j(r),\qquad
          Z_j(n)=\prod_{p\mid n}(1-p^{-j/L}).
 \end{split}
$$
The exponential normalization is essential. We do not claim large absolute errors in the unnormalized sieve sums.

**Theorem 85.** Fix $b>0$, $A>1+b$. There are constants $c,C>0$ with the following property. Put
$$
 \begin{array}{c|c|c}
    & T & \text{allowed mass }m_*\\ \hline
 \text{unconditional} & L & c/L\\
 \text{under the inputs of Proposition 84}
      & L^{1-\nu},\quad 0<\nu<1/2 & c(\log L)/T .
 \end{array}                                                         \tag{1}
$$
For any integer $TL^b\le K\le L^A$, any set of deleted integers
$$
       \mathcal E\subset [K,CKT],\qquad
                      \sum_{j\in\mathcal E}\frac1j\le m_* ,
$$
there are real coefficients on the remaining integers, independent of the arithmetic data apart from $T,K,\mathcal E$, with
$$
 \begin{split}
      &\sum_{K\le j\le CKT,\ j\notin\mathcal E}|c_j|\le e^{-K/T},\\
      &g_N-1=\sum_{K\le j\le CKT,\ j\notin\mathcal E} c_j D_N(j)
                      +O(L^{-\delta})                               \tag{2}
 \end{split}
$$
for some $\delta>0$. In the unconditional case the last error is $O_D(L^{-D})$ for every fixed $D$. In the second case one may take $\delta=(1-2\nu)/4$, using Proposition 84 with $\epsilon=(1-2\nu)/4$ and $c$ sufficiently small. The two qualifications on targets without a zero hypothesis in that proposition apply as well.

Consequently if $g_N=0$ then for every such $K$,
$$
       \sum_{\substack{K\le j\le CKT\\
                       |D_N(j)|\ge\frac12 e^{K/T}}}\frac1j>m_* .     \tag{3}
$$
There are more than $K m_*$ such integers. One sufficient condition for a positive count would be failure of (3) at a single allowed scale per target, uniformly for large targets. This condition remains open.

For example for $0<\eta<1/4$ use $T=L^{1/2+\eta}$, $K=\lceil L^{1/2+2\eta}\rceil$ in the second case. Absence of a central prime pair implies $\gg L^\eta\log L$ discrepancies at least $\tfrac12\exp(L^\eta)$ in modulus at indices up to $O(L^{1+3\eta})$. Unconditionally $K=\lceil L^{1+\eta}\rceil$ gives $\gg L^\eta$ such discrepancies up to $O(L^{2+\eta})$.

## 1. A polynomial on the positive side

We give the polynomial details because its behaviour within distance $1/T$ of $1$ and its very small coefficient norm are both needed. We construct
$$
        P(x)=\sum_{K\le j\le CKT} p_j x^j,\qquad
                  \sum|p_j|\le e^{-K/T},                              \tag{4}
$$
such that $P(x)=1+O(e^{-5K/T})$ on $[1+1/T,8]$. Also for every fixed $l\ge0$ the functions $1-P(e^{y/T})$ have uniformly bounded derivatives through order $l$ on $-\infty<y\le 1.2$.

Use the dyadic distances $a_i=2^i/T$, $0\le i\le I$, stopping at the last $a_I\le7$. Put $B_i=C_1(i+1)K a_i$ with $C_1$ a sufficiently large absolute constant. As in the separation argument of Theorem 37, construct a real polynomial $q_i(u)$ of degree
$$
             d_i\ll B_i/a_i^2
$$
with values in $[0,1]$ on $[-2,9]$, at most $e^{-B_i}$ on $[-2,2]$, and at least $1-e^{-B_i}$ on $[2+a_i^2/8,9]$. We additionally need bounded scaled derivatives at the first transition.

Here is a construction ensuring that property. Write $u=7/2+(11/2)\cos t$. Take a smooth cutoff in $(u-2)/a_i^2$ with values in $[0,1]$ vanishing up to $1/32$ and equal to one from $3/32$ onwards. Periodically convolve in $t$ with the probability kernel proportional to
$$
        \left|\frac{\sin(m t/2)}{m\sin(t/2)}\right|^{2l},
            \qquad m=\lceil C_2/a_i^2\rceil,\quad l=\lceil C_3 B_i\rceil .
$$
For $C_2$ sufficiently large, at circular distance $\ge a_i^2/200$ the absolute quotient is at most $1/4$. The normalizing integral is $\gg1/(m\sqrt l)$ by the Taylor bound near zero. Thus the kernel mass outside that distance is $\le e^{-B_i}$ for large $L$, since $K/T\ge L^b$ and $m,l$ grow at most polynomially in $L$. The derivative of $u$ is at most $11/2$ in absolute value, so the required constant regions follow. The convolution is an even trigonometric polynomial of degree $\le l(m-1)$, giving $q_i$. Its angular derivative of fixed order $h$ is $O_h(a_i^{-2h})$ for $a_i\le1$ by differentiating the smooth input. For $i=0$, at $x=e^{y/T}$, $|y|\le2$, the angle for $u=x+x^{-1}$ is away from $0,\pi$, and each of its fixed positive order derivatives in $y$ is $O_h(T^{-2})$. Thus the derivatives of $q_0(e^{y/T}+e^{-y/T})$ of every fixed order are bounded.

Expand $q_i(x+x^{-1})$ as a Laurent polynomial. Its coefficients have modulus $\le e^{-B_i}$ by integration over the unit circle. Keep just powers $j\ge K$, writing the result as $W_i(x)$. For $s=x-1\in[0,7]$,
$$
 \|W_i\|_1\le(2d_i+1)e^{-B_i},\qquad
 |W_i(x)-q_i(x+x^{-1})|\le(2d_i+1)e^{-B_i+Ks}.                       \tag{5}
$$
Here $\|\cdot\|_1$ denotes the sum of the absolute coefficients. Set
$$
                  P=1-\prod_{i=0}^I(1-W_i).
$$
Then $\deg P\le\sum d_i\ll KT$ since $\sum(i+1)2^{-i}<\infty$. The coefficient claim follows immediately from (5) and $K/T\ge L^b$.

If $a_i\le s<2a_i$ then $x+x^{-1}-2=s^2/x\ge a_i^2/8$ and
$|1-W_i|\le e^{-B_i/2}$. For $j>i$ the product of $|1-W_j|$ is at most 2 by (5), and for $j<i$ the loss is at most $(2e^{Ks})^i$. Taking $C_1$ sufficiently large proves the stated approximation on $[1+1/T,8]$. On this interval every fixed-order derivative of the error is $O_h(e^{-4K/T})$ by Markov's polynomial inequality. On $1\le x\le1+1/T$, (5) for the first factor and the bounds $0\le q_i\le1$ alone would not ensure that later factors remain close to one. We justify the derivative bound directly. In this interval $0\le y=T\log x\le1$. For every $i$ with $a_i\le1$ the same scaled derivative calculation used for $q_0$ gives bounds $O_h(1)$, and for $i\ge3$ we have $s^2/x\le a_i^2/64$. The angular distance $a_i^2/400$ still leaves the original cutoff identically zero there. The kernel estimate (enlarging $C_2$) gives $|q_i|\le e^{-B_i}$ throughout that interval for $i\ge3$. The derivatives of the products of these later $1-W_i$ differ from those of the constant one by exponentially small amounts by Markov's inequality on the interval of length $1/T$ and (5). For $i=0,1,2$ the omitted powers in (5) have exponentially small derivatives of every fixed order there by direct differentiation. This proves the claim for positive $y$. For $y\le0$ it follows from (4).

## 2. Removing prescribed exponents without growing the norm

Pass to $u=\log x$, and take a fixed smooth function $\chi$ equal to one for $y\le1$, zero for $y\ge1.2$. Define
$$
       h(y)=\chi(y)(1-P(e^{y/T})),\qquad
       1-P(e^u)=h(Tu)+R(u).
$$
The function $e^yh(y)$ and its derivatives of all fixed orders are uniformly integrable. Also $R$ is zero for $u\le1/T$, and on $(-\infty,\log 8]$ its derivatives through order five are $O(e^{-3K/T})$ by part 1.

For $a\in\mathcal E$ define the operator
$$
      (\mathcal B_a F)(u)=-F(u)+2a\int_0^\infty e^{-at}F(u-t)\,dt,
       \qquad b_a(z)=\frac{a-z}{a+z}.
$$
It fixes constants and multiplies $e^{zu}$ by $b_a(z)$ for $\Re z>-a$. All values used at $u$ lie at arguments $\le u$. Let $\mathcal B$ and $b$ be the corresponding products over the deleted exponents (the letter $b$ in this product is a function). Then
$$
     1-\sum_j p_j b(j)e^{ju}=\mathcal B(h(T\cdot))(u)+\mathcal B R(u). \tag{6}
$$
The deleted coefficients vanish and $|b(j)|\le1$ for every $j\ge0$.

There is no loss depending on the number of deletions in the $C^4$ bound for $\mathcal B R$. Each operator has multiplier of modulus one on the imaginary axis, hence is an isometry on $L^2(\mathbb R)$ by Plancherel. On $(-\infty,\log 8]$ it is a contraction by extending the input by zero to the right. Apply this separately to each derivative through order five, which commutes with the integral on the open half-line, and use continuity at the endpoint. One-dimensional Sobolev embedding gives
$$
       \big\|x\longmapsto(\mathcal B R)(\log x)\big\|_{C^4[1,8]}
                          \ll e^{-3K/T}.                             \tag{7}
$$
Thus its contribution to the bounded functional $V_N$ is negligible.

## 3. The remaining profile

For $0<t\le K/2$ the rational multiplier satisfies
$$
    \sup_{\lambda\in\mathbb R}|b(-t+i\lambda)|
        \le \prod_{a\in\mathcal E}\frac{a+t}{a-t}
        \le\exp\left(3t\sum_{a\in\mathcal E}1/a\right).               \tag{8}
$$
In the second case of (1), Fourier inversion of $e^y h(y)$ gives the profile after applying $\mathcal B$ as an integral of $x^{-T(1+iv)}$ against a uniformly rapidly decreasing function times $b(-T(1+iv))$. The integral is convergent in $C^4[1,8]$ by (8). Hence by [Proposition 84, (1) and part 7](NegativeShifts.md),
$$
 \left| V_N\big(x\longmapsto(\mathcal B(h(T\cdot)))(\log x)\big)\right|
                     \ll L^{3c-1+2\nu+\epsilon}.
$$
This gives the desired error, with slack.

In the unconditional case $T=L$. Put $G(u)=\mathcal B(h(L\cdot))(u)$. Its derivatives of fixed orders are polynomially bounded in $L$ by (8) on the line with $t=L$ and the same inversion. On $u\ge(\log 4)/L$ we have the stronger estimate
$$
                       |G(u)|\ll e^{-c_4 K/L}                        \tag{9}
$$
for an absolute $c_4>0$. Indeed, taking $t=K/2$, conjugation by $e^{tu}$ bounds the sup norm of each factor by $1+2a/(a-t)$, but multiplying these crude bounds would depend on the number of factors. Instead apply Fourier inversion to $e^{tu}h(Lu)$ and (8). The Fourier $L^1$ norm is $\ll (1+K+L)^3 e^{1.2t/L}$ by the bounds on that function and its second derivative in $L^1$. Consequently at $u\ge(\log4)/L$ the estimate is
$$
          \ll (1+K+L)^3
            \exp\big[-(t/L)(\log4-1.2-3c)\big],
$$
giving (9) for sufficiently small $c$.

To apply this to $V_N$ recall its definition as the difference $T_N-H_N^0$ of the divisor and truncated Euler distributions evaluated on
$$
   Q(t)=\int_t^2 (v-t)G(2-v)\,dv\qquad(0\le t\le2).
$$
All physical points $t=\log(de)/L$ have $de\le n(N-n)\le N^2/4$, hence $2-t\ge(\log4)/L$. On $t\le2-(\log4)/L$ the function $Q$ is affine up to $O(e^{-c_4K/L})$, by (9). Subtract its tangent there at zero. Both subtracted moments are negligible to arbitrary log order as in Theorem 37, and their coefficients are polynomially bounded. The absolute masses of both distributions are bounded by powers of $L$, by Cauchy and the divisor second moment for the physical one and a harmonic divisor bound for the other. On the remaining interval there is only the Euler distribution, which saves arbitrary powers of $L$ on the resulting test by Theorem 37 (6) and partial summation, using the polynomial variation bound. This proves the unconditional profile estimate.

Apply $V_N$ to (6) with $u=\log x$, use (7), and then use $U_N(0)=g_N-1+O_D(L^{-D})$ and $U_N(j)=D_N(j)+O_D(L^{-D})$ uniformly. This proves (2) with $c_j=p_j b(j)$. If (3) failed, delete every displayed index. The sum in (2) would have absolute value at most $1/2$ when its left side equals $-1$, which is impossible for large $N$. $\square$

For comparison with the needed arithmetic precision, (3) implies $|F_N(j)-A_N(j)|\ge j^2\exp(-2j+K/T)/2$ at the indicated indices. A bound at exponent $14/13$ on the positive side would still fall far short for these growing indices.
