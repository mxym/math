# Flipping five eigenvalue signs and bounding the omitted directions

**Yongxian Zhang** · AI-assisted research draft. We complete the [five-edge argument](five-graphs.md). The new step uses the marginal bound after changing signs on just the selected eigenspaces. A [rational check](five-flip-check.py) verifies the two quartics and four endpoint comparisons.

**Theorem 1.** For every trace-one block-positive operator $W$ on a finite-dimensional complex bipartite space,
$$
 \boxed{\qquad \sum_{i=1}^5\mu_i(W)^2\le\frac13 .\qquad}
$$
Here $\mu_i$ are the negative eigenvalue magnitudes in decreasing order, padded by zeros. Equality holds precisely for pure partial transposes with positive squared Schmidt coefficients $1/3,1/3,1/3$, allowing one of the three entries to be split into two arbitrary positive parts when the dimensions permit.

## 1. A bound on the omitted negative squares

We first give an estimate valid at any rank. Write $H,K$ for the marginals of a trace-one block-positive $W$, $D_W=\sqrt H\otimes\sqrt K$. Let $T$ be the restriction of $W_-$ to the first $k$ negative directions, $S=\mathrm{Tr}\,T^2$, and suppose
$$
 2S+\mathrm{Tr}(WD_W)\ge b_0.
$$
Suppose $W^\Gamma=\lambda Q+tY$, where $\lambda>0$ is an eigenvalue, $Q=\psi\psi^*$ its unit eigenprojector of rank one, $t=1-\lambda>0$ and $Y\psi=0$. Set $M=Q^\Gamma$, $a=\|M_-\|_{\rm F}^2$, $g=\sum_{i=1}^k\mu_i(M)^2$, $y=\|Y\|_{\rm F}$ and $d=1-\|W\|_{\rm F}^2$. For every $\kappa\ge0$,
$$
 (\lambda+\kappa\lambda^2)\sqrt{a-g}
 \le ty+\sqrt{1-d+\kappa^2-2\kappa b_0}. \tag{1}
$$

**Proof.** Changing signs on the selected negative eigenspaces preserves the Frobenius norm. The [marginal bound](en/triangular.md#1-local-marginals) $W+D_W\succeq0$ gives $\mathrm{Tr}(D_W T)\ge S$. Hence
$$
 \|W+2T-\kappa D_W\|_{\rm F}^2
 \le 1-d+\kappa^2-2\kappa b_0 .
$$
In Schmidt coordinates for $\psi$ we have $D_W\succeq\lambda^2|M|$. Indeed, the [marginals of the square](hyperplane-ball.md#2-compression-of-arbitrary-witnesses) of $W^\Gamma$ are bounded above by the corresponding marginals of $W^\Gamma$ and below by $\lambda^2$ times those of $Q$. Transpose the first marginal back, use operator monotonicity of the square root and take the tensor product. In these coordinates the tensor product of the square roots of the pure marginals is exactly $|M|$.

Consequently $A=\kappa D_W-\lambda M$ has its $j$-th largest eigenvalue at least $(\lambda+\kappa\lambda^2)\mu_j(M)$ for every $j$ with $\mu_j(M)>0$, by restriction to the negative subspace of $M$. Any approximation to $A$ of rank at most $k$ has squared Frobenius error at least the sum of the squares of its singular values beyond the first $k$. In particular
$$
 (\lambda+\kappa\lambda^2)\sqrt{a-g}
 \le\|A-2T\|_{\rm F}
 \le ty+\|W+2T-\kappa D_W\|_{\rm F}.
$$
This proves (1). The two selections of negative eigenspaces, for $W$ and for $M$, need not agree.

## 2. Two trace intervals

When the smaller local dimension is at most three, use the [full moment theorem](en/moments.md). Otherwise maximize $S$ for $k=5$. Uniform Schmidt rank three gives $S\ge1/3$. By [concentration at an extremum](five-cubic.md) the largest eigenvalue of $W^\Gamma$ exceeds $0.86$ and
$$
 2S+\mathrm{Tr}(WD_W)\ge 2/3+1/\sqrt{15}>0.9248.
$$
Take $\lambda$ to be that eigenvalue. If $t>0$, use the normalized $Y$ of Section 1. By the [two-weight estimate](second-weight.md#3-consequence-for-five-negative-squares),
$$
 1.8<y\le v=2.21,\qquad 0<t<0.105,\qquad d=2t-(1+y^2)t^2 .
$$
For each row below, (1) gives $a<g+r^2$.

| Lower endpoint $l$ | Upper endpoint $t_*$ | $r$ | $\eta$ used below |
|---:|---:|---:|---:|
| $0$ | $0.09$ | $0.2$ | $1/2$ |
| $0.09$ | $0.105$ | $0.185$ | $2/3$ |

In fact take $\kappa=0.94$ and $b_0=0.9248$. For $l\le t\le t_*$ set
$$
 L=r[(1-t)+\kappa(1-t)^2]-vt .
$$
We have $L>0$ and
$$
 L^2>1+\kappa^2-2\kappa b_0-2t+(1+v^2)t^2 .
$$
Substituting $t=(l+t_*x)/(1+x)$ and clearing denominators gives strictly positive coefficients for both $L$ and the quartic difference, including the leading coefficients at the right endpoint. The [script](five-flip-check.py) expands the polynomials using fractions.

## 3. The four-vertex graph

By the [other two graph exclusions](five-graphs.md), the remaining possibility has squared Schmidt coefficients $u_1\ge u_2\ge\cdots$ with
$$
 g=u_1u_2+(u_1+u_2)(u_3+u_4),\qquad 0.8<s=u_1+u_2+u_3+u_4\le1 .
$$
Put $x=(u_3+u_4)/2$. By averaging within each pair,
$$
 g\le s^2/4+sx-3x^2,\qquad
 a=\tfrac12(1-\textstyle\sum_i u_i^2)\le1/2-s^2/4+sx-2x^2 .
$$
Mix $a\le g+r^2$ with weight $\eta$ and the second bound with weight $1-\eta$. Maximizing the resulting $sx-(2+\eta)x^2$ gives
$$
 a\le A_0+A_2 s^2,\qquad
 A_0=(1-\eta)/2+\eta r^2,\qquad A_2=(2\eta-1)/4+1/(8+4\eta). \tag{2}
$$
In particular no mass condition on the other Schmidt directions was imposed.

For $w=2\mathrm{Tr}(Y^\Gamma M_-)$, the [simultaneous row estimate](five-row.md) on these four vertices gives
$$
 w\ge -0.304+(0.165+0.0875y^2)s-\tfrac12\sum_{i\le4}u_i^2
 \ge a-0.804+(0.165+0.0875y^2)s .
$$
Use [the comparison inequality (2)](five-graphs.md#3-subtracting-a-comparison-operator) with the actual $y$ and $\rho=(1-t_*)/t_*$, so $z=0$. It gives
$$
 w\le y^2/\rho+\rho a-\frac1{3\rho t_*^2}.
$$
Combining with (2), using $\rho>1$ and $0.0875s<1/\rho$, yields
$$
 0\ge(0.165+0.0875 v^2)s-0.804-\frac{v^2}{\rho}
          +\frac1{3\rho t_*^2}-(\rho-1)(A_0+A_2 s^2).
$$
The right side is concave in $s$. At both $s=0.8$ and $s=1$ it exceeds $0.004$ in each row, as verified by the script. This is impossible. Thus $t=0$, so $W^\Gamma=Q$ by the Frobenius bound. The [graph equality argument](en/rank.md#4-equality-and-splitting-a-mass) gives exactly the lists in Theorem 1.

## 4. Consequence for every rank and every exponent up to two

**Theorem 2.** Let $2\le m\le n$, $1\le k\le mn$, $K_j=\binom j2$ and $r=\max\{2\le j\le m:K_j\le k\}$. Then
$$
 \max_{W\ \mathrm{block\ positive},\ \mathrm{Tr}\,W=1}
 \sum_{i=1}^k\mu_i(W)^2=\frac{r-1}{2r}.
$$
All maximizers are pure partial transposes. Their squared Schmidt coefficients are uniform on $r$ indices, with an optional split of one entry into two positive parts only when $r<m$ and $k=K_{r+1}-1$.

For the family $I+X$ with $X\succeq0$, $\mathrm{rank}\,X\le k$, $\|X\|_q\le R$, take $1\le q\le2$ and $1/p+1/q=1$. The largest radii guaranteeing APPT and AS coincide, with
$$
 \boxed{\quad R_{\rm PPT}=R_{\rm AS}=
 \min_{2\le j\le r}\frac{j}{K_j^{1/p}} .\quad}
$$
At $q=1$ use $K_j^{1/\infty}=1$.

**Proof.** The [original rank theorem](en/rank.md), [cubic estimate](cubic-radii.md), [four and nine theorem](four-nine.md) and Theorem 1 give the squared moment bound and its equality cases. The value is attained at uniform Schmidt rank $r$. The [switch and interpolation argument](en/rank.md#3-from-all-magnitudes-to-the-first-k) now applies for every $k$, proving the radius formula. These radii test the whole family simultaneously. They leave open whether every individual APPT spectrum is absolutely separable.
