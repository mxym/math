# Sharp radii for rank-five positive perturbations at every exponent

**Yongxian Zhang** · AI-assisted research draft. The argument combines a determinant bound on each deleted row with a rank comparison on the orthogonal antisymmetric subspace. A [verification program](rank-five-check.py) checks all inequalities and the coverage of the [parameter table](rank-five-parameters.txt) using the Python standard library.

**Theorem 1.** For complex local dimensions $2\le m\le n$ and every $1\le q\le\infty$, the largest radii guaranteeing APPT and AS for the family
$$
 I+X,\qquad X\succeq0,\qquad \mathrm{rank}\,X\le5,\qquad \|X\|_q\le R
$$
are equal. For $m\ge4$ and $q\ge2$, every trace-one block-positive maximizer of the dual $\ell_p$ norm of the first five negative magnitudes, $1/p+1/q=1$, is a pure partial transpose.

The [moment and graph formulas](en/rank.md#1-results) give the radii. In particular, for $m\ge4$ and an orthogonal projection $P$ of rank five,
$$
 I+bP\text{ is APPT}\quad\Longleftrightarrow\quad
 0\le b\le\frac4{1+\sqrt{17}}\quad\Longleftrightarrow\quad I+bP\text{ is AS}
 \qquad (b\ge0).
$$
Indeed the adjacency spectral radius of the four-vertex graph is $(1+\sqrt{17})/2$. The star has radius $\sqrt5$ and the five-vertex graph has radius below $5/2$ by the rational pivot test below.

## 1. Comparing a selected row with its trace

By [the result up to exponent two](five-flip.md#4-consequence-for-every-rank-and-every-exponent-up-to-two) and [the full moment argument](en/moments.md), take $m\ge4$ and $q\ge2$. Use [the rank-five concentration result](five-concentration.md), including its notation, and suppose $t>0$. For a block of parameters we have
$$
 v_0<y\le v,\qquad m_0\le\mu=\frac{u_1}{1-u_2}\le m_1 .
$$
Here $1.65\le v_0<v\le2.23$ and $m_1\le0.8$. Deleting any one Schmidt term, the largest remaining normalized weight is at most $m_1$, because $\nu=u_2/(1-u_1)\le\mu$.

Our row test uses a coefficient
$$
 \gamma(h)=\frac{2h}{8(2h+0.584)},\qquad
 p(h,y)=a_0+[b_0+T(y^2-4)]h-Fh^2.
$$
In this formula $a_0,b_0,T,F$ are table entries. We will show for the four-vertex graph that for any set $S$ of vertices
$$
 w+\sum_{i:u_i>0}\gamma(u_i)d_i^2
 \ \ge\ -0.2+\sum_{i\in S}p(u_i,y), \tag{1}
$$
where $d_i$ is the norm of the block in [the coupled remainder estimate](coupled-remainder.md#1-setup). For the five-vertex graph the same inequality with $a_0=-0.027,\ b_0=0.515,\ T=0.0875,\ F=0.5$ follows directly from [the original row calculation](five-row.md). The script verifies the two endpoints $1.65,2.23$ for this slightly weaker constant term. In both calculations it also proves $M_i>0$ for $u_i\ge0.08$ by the same monotonicity argument there. Here $M_i$ denotes $m_i$ in [the simultaneous trace tests](simultaneous-traces.md).

It suffices for the four-vertex graph to prove
$$
 \beta_i M_i+\gamma(h)d_i^2\ge p(h,y),\quad h=u_i\in[0.08,0.52],
 \qquad\beta_i=\min\{0.2,(0.06+0.82h)(1-h)\}. \tag{2}
$$
Indeed the simultaneous tests apply since $d_\psi>0.25$ and $u_1<0.52$. Outside $S$ use $M_i>0$ when $h\ge0.08$ and take $\beta_i=0$ otherwise. For $h<0.08$ in $S$ we also take $\beta_i=0$ since $p(h,y)\le0$ there.

## 2. Derivation of the polynomial row bound

Write $M=M_i$, $d=d_i$ within this section. Use [the one-direction calculation](five-row.md#1-deleting-an-arbitrary-Schmidt-direction) with
$$
 \begin{gathered}
 x=\sqrt{(1-h)/h},\quad X=x^2,\quad H=1+X,\quad H_0=1-h,\\
 0\le r\le L,\quad Q=xr,\quad b=1-M,\quad c'=H(M-L),\quad g'=b+c'+Q .
 \end{gathered}
$$
In particular $g',b\ge0$. To avoid confusion, $Q$ here is a scalar. Take parameters $0\le f,\delta,\tau\le1$, $R_0,\xi\ge0$ from the table and set
$$
 j=1-fH_0,\quad P=1-\delta H_0,\quad C_0=\frac{15}{7(1-m_1)},\quad
 Z_0=2jX(1-m_1)+2R_0-2+\xi .
$$
We derive
$$
 \begin{aligned}
 y^2-\xi d^2\le{}&
 L^2-\tfrac12 r^2+(j+R_0/(2X))g'^2-jQc'-(j-h^2)c'^2\\
 &+j(-g'Q/4+Q^2/32+bQ/3)+(1-j)(25/4)b^2\\
 &+(4-2\tau)P Lg'+2H_0\delta C_0 bL+
       4H_0\delta C_0 m_1 b\sqrt{L^2-r^2}\\
 &+4X\tau^2 P^2 L^2/Z_0 . \tag{3}
 \end{aligned}
$$

For the inner block use [the conditional row argument](conditional-row.md#1-two-additional-estimates-in-the-row-calculation) with mixture $f$ and squared inner factor $25/4$ by the uniform bound. With scale $\nu=1/4$ in [the determinant correction (3)](hyperplane-determinant.md#2-keeping-the-off-diagonal-block-in-the-norm-calculation), this contributes $-2jX(1-m_1)d^2$ in addition to the terms from the old inner block.

For the two cross blocks the original $4Lg'$ can be replaced by $2L(g'+2xd)$ by the same determinant note. Use this improvement with weight $\tau$. Thus the bound before the conditional estimate is $(4-2\tau)Lg'+4\tau x Ld$. On the part orthogonal to the inner Schmidt vector, apply [the conditional cubic estimate](conditional-cubic.md) with weight $\delta$ as in [the two-weight argument](second-weight.md#2-scalar-comparison). It replaces a fraction $H_0\delta$ of the preceding bound by $2H_0\delta C_0 b(L+2m_1\sqrt{L^2-r^2})$, using the compression identity for the cross blocks. This leaves the factor $P$ on the original contribution.

Keep $2d^2$ for the block $D$ itself. Add $R_0(g'^2/(2X)-2d^2)\ge0$ by $2xd\le g'$. After subtraction of $\xi d^2$ the terms still involving $d$ are
$$
 4\tau x P L d-Z_0d^2\le4X\tau^2 P^2 L^2/Z_0,
$$
since $Z_0>0$ in the table. This proves (3).

As in the conditional row argument, without the square-root term the derivative of the upper bound in $Q$ is
$$
 (3j/4+R_0/X)g'+(13j/16-1/X)Q+4jb/3+(4-2\tau)P L .
$$
This is at least $4jb/3$ up to $Q=xL$ by the test $(4-2\tau)P x+13jX/16>1$. Replace $r$ by $L$ in (3), replacing the square-root term by
$$
 \frac{6(H_0\delta C_0 m_1)^2}{xj}bL.
$$
Indeed, use $\sqrt{L^2-r^2}\le\theta L+(L-r)/(2\theta)$ at $\theta=3H_0\delta C_0 m_1/(2xj)$ and absorb the second term by the derivative. If $\delta=0$, simply omit the term.

The resulting quadratic in $M,L$ has negative coefficient of $L^2$. Maximizing in $L$ gives
$$
 y^2-\xi d^2\le A_1+B_1 M+C_1 M^2,\qquad C_1>0.
$$
For each interval in $x$ the script checks, with $p=p(h,y)$,
$$
 (y^2-A_1)\beta_i^2-B_1\beta_i p-C_1p^2>0,\qquad
 (y^2-A_1)\gamma(h)-\xi p>0 . \tag{4}
$$
The first difference is concave in $y^2$ and the second is affine, so only $v_0,v$ are needed. For $p\le0$ the claim (2) follows from $M\ge0$. Otherwise if $\beta_i M+\gamma(h)d^2\le p$, then
$$
 y^2\le A_1+B_1M+C_1M^2+\xi(p-\beta_i M)/\gamma(h),\qquad 0\le M\le p/\beta_i.
$$
The right side is convex in $M$ and below $y^2$ at both endpoints by (4). This proves (2) and hence (1).

## 3. Combining the row and rank bounds

For each trace interval $l\le t\le t_*$ use the parameters $\rho,L,J,B$ of the table. Here $L$ is a new scalar. Set
$$
 A=(1+\rho)p_0,\qquad z_0=\frac{L\rho t_*}{1+\rho},\qquad
 r=p_0,\qquad \kappa=0.87
$$
in [the coupled remainder comparison (4)](coupled-remainder.md#3-a-scalar-form-for-rational-verification). The script checks the two quartics in that argument for $J>0$ and verifies $0\le z_0\le 1-(1+\rho)t_*$. Since $0<\rho\le8$ and
$$
 \frac{A t_*\|R\|_\infty}{1-t_*}\le\frac{1}{2(1-0.1433)}<0.584,
$$
we may use $\gamma(u_i)\le f_i/\rho$ for every positive weight. Consequently
$$
 w+\sum_i\gamma(u_i)d_i^2
 \le \frac{y^2-p_0^2(1+\rho)^2}{\rho}+(\rho-J)a+(J+L)g+B-Lp_0^2 ,
$$
where terms at zero weights have coefficient zero. Apply (1) on the first $N$ vertices, with $N=4$ in the four-vertex case and $N=3$ in the five-vertex case. Moving terms to one side permits replacing $y$ by $v$, since $T\le1/\rho$.

For the vector $u$ of the incident weights use its sum $s> s_0=0.94$ and the matrix $G$ equal to half the adjacency matrix in decreasing degree order. Thus $g=u^tG u$, with $a\le (1-u^tu)/2$. Write $e_i=\mathbf1_{i>N}$, $b=b_0+T(v^2-4)$. We obtain
$$
 \begin{aligned}
 0&\ge a_0 N+bs-0.2-U+u^t P u,\\
 U&=\frac{v^2-p_0^2(1+\rho)^2}{\rho}+\frac{\rho-J}{2}+B-Lp_0^2,\\
 P&=\frac{\rho-J}{2}I-F\,\mathrm{diag}(\mathbf1-e)
     -(J+L)G-\frac b{2s_0}(\mathbf1 e^t+e\mathbf1^t).
 \end{aligned}
$$
We used $b\ge0$, $s\ge s_0$ and $\rho\ge J+2F$. As in [the twelve-edge comparison](rank-twelve.md#3-quadratic-bounds-on-sorted-weights), the quadratic support test gives $u^t P u\ge D s^2+H' s(1-s)$ with $H'\ge0$. The resulting lower bound is either concave in $s$ or increasing, and exceeds $10^{-5}$ at $s_0,1$. This contradiction forces $t=0$, proving the theorem by duality.

## 4. Verification format

Run `python3 -B rank-five-check.py` beside the [table](rank-five-parameters.txt). Its 31 blocks have the following format. The first two fields of each line are the letter and a zero-based block index. Divide the following real parameters by $10^5$. The final two counts, final two flags and final mask, respectively, remain integers.

* A P line contains $v_0,v,m_0,m_1,a_0,b_0,F,T$ and counts of R and T lines. A zero R count selects the five-vertex graph.
* Each R line gives an interval for $x$, then $f,\delta,\xi,R_0$ and the two flags $\tau$ and the branch of $\beta_i$ (zero for $0.2$, one for the other expression). After maximizing in $d$, the polynomial check clears denominators with $HX(Hj)(HZ_0)$ in (3). It verifies coverage across the switch of $\beta_i$ and checks $p(h,v)<0$ below the tested weights.
* Each T line gives $l,t_*,\rho,L,J,B$ and a mask selecting linear inequalities for the [quadratic support calculation](five-graphs.md#4-excluding-the-five-vertex-graph). From the least significant bit the choices are $u_1+m_0u_2\ge m_0$, $u_2+\nu_0u_1\ge\nu_0$, $u_1\ge u_2$, $u_{\rm last}\ge0$, omitting either of the first two when its right side is zero. Use the strongest $\nu_0$ implied by $y>v_0$ in [the two-weight estimates](second-weight.md) and [the corrected table](five-concentration.md#3-revised-bounds-using-the-second-weight) among the rational entries in the script.

The coverage check uses $\mu\ge\nu\ge\nu_0$ and $2t-(1+v^2)t^2\le\delta_*$ on each block. There are 98 row tests and 137 trace tests. The row calculations use 794 polynomial intervals, in addition to 23 for the elementary row estimate. The trace tests with $J>0$ use 129 quartic intervals.
