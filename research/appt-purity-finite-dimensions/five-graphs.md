# The three possible graphs at five edges

**Yongxian Zhang** · AI-assisted research draft. We continue the [rank-five maximization argument](five-cubic.md) using [the second Schmidt weight](second-weight.md) and [simultaneous trace tests](simultaneous-traces.md). Write $W^\Gamma=(1-t)Q+tY$ with $Q=\psi\psi^*$ and $Y$ of trace one if $t>0$.

## 1. Reduction

Assume $t>0$. In Schmidt coordinates let $u_1\ge u_2\ge\cdots$ be the squared Schmidt coefficients of $\psi$, $d_\psi=\sum_i u_i^2$, $a=(1-d_\psi)/2$, and $y=\|Y\|_{\rm F}$. By [the concentration estimate](second-weight.md#3-consequence-for-five-negative-squares),
$$
 1.8<y\le2.21,\qquad t<0.105,\qquad 0.14<d_\psi<0.303,\qquad u_1<0.58 .
$$
Put $M=Q^\Gamma$, $b=\mathrm{Tr}(M_- R)$ for the normalized rank-five negative part $R$ of $W$, $w=2\mathrm{Tr}(Y^\Gamma M_-)\ge0$. If $v\ge y$ and $t_*\ge t$ with $t_*\le0.14$, then
$$
 \frac1{\sqrt3}\le(1-t_*)b+t_*\left(v\sqrt{1-b^2/a}-\frac{wb}{2a}\right),
 \qquad b^2\le g=\sum_{ij\in E} u_i u_j . \tag{1}
$$
Here $E$ selects the five largest products for unordered pairs of distinct indices, with zero padding and lexicographic tie breaking. Indeed the projection of $R$ onto $M_-$ contributes exactly the displayed $w$ term in the [projection argument](four-nine.md#3-using-the-graph-twice). Since $b\le1/\sqrt3$, the same affine comparison in $t$ applies.

By the [strict partition argument](four-nine.md#4-the-small-graphs), the three possibilities are
$$
 \begin{array}{c|l}
 \text{partition}&g\\ \hline
 (5)&u_1(u_2+u_3+u_4+u_5+u_6)\\
 (1,4)&u_1(u_2+u_3+u_4+u_5)+u_2u_3\\
 (2,3)&u_1u_2+(u_1+u_2)(u_3+u_4).
 \end{array}
$$

## 2. Excluding the star

Suppose the first graph occurs. Put $h=u_1$, $T=u_2+\cdots+u_6$ and $m=u_2/(1-h)$. Then $b^2\le hT\le1/4$. We have $d_\psi\ge h^2+\eta T^2$ with $\eta=1/5$ in general and $\eta=5/16$ when $m>1/2$. Indeed in the latter case $u_2>T/2$, so the five squares sum to at least $u_2^2+(T-u_2)^2/4\ge5T^2/16$.

Since $h+T\le1$, completion of a square gives
$$
 d_\psi\ge 2b^2-f,\qquad f=\frac{1-\eta}{3+\eta}.
$$
Use the two rows below in (1).

| Condition | $f$ | $v$ | $t_*$ |
|---|---:|---:|---:|
| $m\le1/2$ | $1/4$ | $2.16$ | $0.102$ |
| $m>1/2$ | $11/53$ | $2.21$ | $0.105$ |

The first row uses [the two-weight theorem](second-weight.md) and $2t-(1+v^2)t^2\le0.1447$, whose left side exceeds $0.1447$ at $0.102$ and $0.105$. Dropping the nonpositive $w$ term and using $a\le(1+f-2b^2)/2$, (1) implies
$$
 (0.577-(1-t_*)b)^2(1+f-2b^2)-(vt_*)^2(1+f-4b^2)<0 .
$$
Substitute $b=x/(2(1+x))$ and multiply by $(1+x)^4$. In ascending order, the coefficients multiplied by $2500000000$ in the first row and $21200000000$ in the second are
$$
 \begin{aligned}
 &(888712805,1935644970,809852211,15303232,381936),\\
 &(7144494016,15357752064,5945365389,-130550350,14626059).
 \end{aligned}
$$
The last three coefficients in the second row form a quadratic with negative discriminant and positive leading coefficient. Both polynomials are therefore positive on $x\ge0$, with positive leading coefficient for the endpoint $b=1/2$. This excludes the star.

## 3. Subtracting a comparison operator

Let $S$ be the vertices incident to the five edges, with mass $s=\sum_{i\in S}u_i$. We first show $s>0.8$. Indeed by clique redistribution $g\le s^2/3$ and by the [graph spectral bound](five-cubic.md#3-the-spectral-constraint-on-the-residual) $b^2\le\ell d_\psi/2$ with $\ell=2.562$. If $s\le0.8$ then $b<0.462$ and (1) would imply
$$
 1/\sqrt3\le0.895 b+0.105(2.21)\sqrt{1-2b^2\ell/(\ell-2b^2)} .
$$
The right side is increasing on $[0,0.462]$, by concavity and the positive derivative at the right endpoint, and is less than $0.577$ there. The graph and support calculations below are verified by the [rational script](five-graphs-check.py).

Write $w=2\mathrm{Tr}(Y^\Gamma M_-)$. Let $\rho>0$ with $z=1-(1+\rho)t_*\ge0$. We have
$$
 1/\sqrt3\le z\sqrt g+t_*\sqrt{v^2+\rho^2 a-\rho w}. \tag{2}
$$
Indeed in the original pairing,
$$
 \begin{aligned}
 1/\sqrt3&\le -\mathrm{Tr}(WR)
 \le(1-t)b-t\mathrm{Tr}(Y^\Gamma R)\\
 &=[1-(1+\rho)t]b-t\mathrm{Tr}[(Y^\Gamma-\rho M_-)R].
 \end{aligned}
$$
Use $b\le\sqrt g$, $\|R\|_{\rm F}=1$ and Cauchy–Schwarz, then extend to $t_*$ by affinity as in (1), since $g\le1/3$.

Squaring (2) after moving $z\sqrt g$ to the left, taking $p=0.577351>1/\sqrt3$ in the positive mixed term and using $2\sqrt g\le r+g/r$ for $r>0$, we get
$$
 w\le K+L g-\rho d_\psi/2,\qquad
 K=\frac{v^2}{\rho}+\frac{\rho}2+\frac{pzr-1/3}{\rho t_*^2},
 \qquad L=\frac{pz/r-z^2}{\rho t_*^2}. \tag{3}
$$

## 4. Excluding the five-vertex graph

Suppose $g=u_1(u_2+\cdots+u_5)+u_2u_3$. Write $u=(u_1,\ldots,u_5)^t$ and $g=u^t G u$ with $G$ half the adjacency matrix. For any interval $v_0<y\le v$ use the lower bound [from each Schmidt direction](five-row.md) with $n=5$. As $d_\psi\ge u^tu$, (3) gives
$$
 0\ge u^t A u+B(v_0)s-0.33-K,\qquad
 A=\frac{\rho-1}2 I-LG,\qquad B(v_0)=0.165+0.0875v_0^2 . \tag{4}
$$
Here are the parameters. The columns $v_0,v$ are consecutive endpoints starting at $1.8$. Each $m_0>0$ is a lower bound for $u_2/(1-u_1)$ by the [two-weight estimates](second-weight.md), since $y>v_0$. Each $t_*$ follows as in Section 2 from the trace quadratic at $t_*$ and $0.105$.

| $v$ | $m_0$ | $t_*$ | $\rho$ | $r$ |
|---:|---:|---:|---:|---:|
| 2.00 | 0 | 0.09485 | 6.37 | 0.541 |
| 2.05 | 0 | 0.09666 | 6.33 | 0.538 |
| 2.09 | 0 | 0.09828 | 6.29 | 0.535 |
| 2.11 | 0.42 | 0.09916 | 6.485 | 0.5365 |
| 2.12 | 0.42 | 0.09962 | 6.474 | 0.5358 |
| 2.135 | 0.46 | 0.10033 | 6.52 | 0.5335 |
| 2.15 | 0.46 | 0.10108 | 6.464 | 0.5317 |
| 2.16 | 0.47 | 0.10160 | 6.448 | 0.5302 |
| 2.17 | 0.50 | 0.10213 | 6.524 | 0.528 |
| 2.18 | 0.52 | 0.10268 | 6.557 | 0.5259 |
| 2.20 | 0.56 | 0.10384 | 6.612 | 0.5209 |
| 2.21 | 0.60 | 0.10446 | 6.686 | 0.5162 |

For each row we give a quadratic lower bound as follows. Use the constraints $c_j^t u\ge b_j$ given by $u_2+m_0u_1\ge m_0$ for $m_0>0$, with the additional constraint $u_1-u_2\ge0$ when $m_0\ge0.50$. Solve the rational linear system
$$
 \mathbf1^t x=1,\quad c_j^t x=b_j,\quad
 Ax=\lambda_0\mathbf1+\sum_j\lambda_j c_j .
$$
The [script](five-graphs-check.py) checks $\lambda_j\ge0$ for $j\ge1$ and positive definiteness of $A$ on the zero-sum subspace, using elimination in the basis $e_i-e_5$ for $i<5$. Thus by expanding at $sx$,
$$
 u^t A u\ge D s^2+H s(1-s),\qquad D=x^t A x,\qquad H=2\sum_j\lambda_j b_j .
$$
Indeed $u-sx$ has sum zero and $c_j^t(u-sx)\ge(1-s)b_j$. The resulting lower bound on the right side of (4) is positive at both $s=0.8,1$ in every row. It is either concave or increasing on $[0.8,1]$ since $B(v_0)+H>0$. This contradicts (4) and excludes the five-vertex graph.
