# A scaled sign reversal and the twelve-edge case

**Yongxian Zhang** · AI-assisted research draft. We combine [the eigenvalue sign reversal](five-flip.md), [the conditional trace bound](conditional-row.md) and a finite quadratic argument. The [verification program](rank-twelve-check.py) uses rational arithmetic on a [table of parameters](rank-twelve-parameters.txt) and checks coverage as well as the inequalities.

**Theorem 1.** In complex dimensions $2\le m\le n$, for every $9\le k\le mn$ and every $1\le q\le\infty$, the sharp APPT and AS radii coincide for the family
$$
 I+X,\qquad X\succeq0,\qquad \mathrm{rank}\,X\le k,\qquad \|X\|_q\le R .
$$
For $k<\binom m2$ and $q\ge2$ in this range every trace-one block-positive maximizer of the dual negative moment is a pure partial transpose.

By [the rank thirteen theorem](rank-thirteen.md), [triangular ranks](en/rank.md) and [the result for all ranks up to exponent two](five-flip.md#4-consequence-for-every-rank-and-every-exponent-up-to-two), it suffices to consider $k=12<\binom m2$ and $q\ge2$.

## 1. Allowing the reflected eigenvalues to change magnitude

Use [the rank thirteen setup](rank-thirteen.md#1-a-marginal-bound-for-all-the-maximizers), including its normalization of $R$ and $C$. A lower bound for the spectral radius of a five-clique with one more vertex of degree two is $\ell_0=4.2014723$, since $(\ell_0^2+\ell_0-2)(\ell_0-4)<4$. Put
$$
 c=\ell_0^2/48,\qquad \alpha=\ell_0/24,\qquad \Delta=1-2c-\alpha.
$$
Thus $c>0.36775$, $\alpha<0.1751$, $\Delta<0.08943$. For the maximizing block-positive $W$, let $D_W$ be the tensor product of the square roots of its marginals. Let $T$ be the restriction of $W_-$ to the selected negative directions. As before
$$
 S=\mathrm{Tr}\,T^2\ge c,\qquad
 \mathrm{Tr}(D_W W)\ge\alpha,\qquad \mathrm{Tr}(D_W T)\ge S.
$$

Write $d=1-\|W\|_{\rm F}^2$. For any $\kappa\ge0$ replace the selected eigenvalues $-\mu_i$ by $\kappa\mu_i$. The norm after subtracting the scaled marginal product satisfies
$$
 \begin{aligned}
 \|W+(1+\kappa)T-\kappa D_W\|_{\rm F}^2
 &\le 1-d+(\kappa^2-1)S+\kappa^2-2\kappa(\alpha+(1+\kappa)S)\\
 &\le \delta_\kappa-d,\qquad
 \delta_\kappa=(1-c)(1+\kappa^2)-2\kappa(c+\alpha).
 \end{aligned} \tag{1}
$$
The coefficient of $S$ is $-(1+\kappa)^2$. Taking the minimum gives
$$
 d\le\delta_*:=1-c-\frac{(c+\alpha)^2}{1-c}<0.1663 .
$$

Apply the [centered cubic estimate](rank-nineteen.md#2-a-bound-on-the-residual-trace). The marginal norm bound $1/(1+4c)<0.405$ from the [row argument](rank-thirteen.md#1-a-marginal-bound-for-all-the-maximizers) permits the coefficient $0.063$ in place of $0.121$. Use $\beta=0.4$ and replace the product $e\sqrt{1-c-d}$ by $(4.5 e^2+(0.63225-d)/4.5)/2$. The resulting coefficient of $e^2$ in the upper bound for $B$ is positive, so take $e^2\le2(0.08943)-d$. With $(1+\alpha)\Delta\le1.1751(0.08943)$ the affine lower bound for $\mathrm{Tr}[(W^\Gamma)^3]$ exceeds $0.71(1-d)$ and $0.84^3+(1-d-0.84^2)^{3/2}$ at $d=0,0.1663$. Convexity and the same extraction give $\lambda=\lambda_{\max}(W^\Gamma)>0.84$.

## 2. Controlling all omitted negative directions

If $\lambda=1$ the Frobenius bound proves the claim. Suppose otherwise. Write
$$
 W^\Gamma=\lambda Q+tY,\qquad Q=\psi\psi^*,\qquad t=1-\lambda>0,\qquad
 Y\psi=0,\quad \mathrm{Tr}\,Y=1,\quad y=\|Y\|_{\rm F}.
$$
Use the notation $M=Q^\Gamma$, $u_i$ for the decreasing squared Schmidt coefficients,
$$
 d_\psi=\sum_i u_i^2,\quad a=(1-d_\psi)/2,\quad
 b=\mathrm{Tr}(M_-R),\quad w=2\mathrm{Tr}(M_-Y^\Gamma)\ge0 .
$$
For the graph of the twelve largest products $u_i u_j,\ i<j$, let $g$ be their sum, $n_G$ the number of incident vertices and $s$ their total mass. In particular $b^2\le g$. For any $\sigma\ge0$ we have
$$
 \boxed{\quad (\lambda+\sigma t+\kappa\lambda^2)\sqrt{a-g}
      \le t\sqrt{y^2+\sigma^2}+\sqrt{\delta_\kappa-d}.\quad} \tag{2}
$$
Indeed subtract $t(Y^\Gamma-\sigma M)$ from the matrix in (1). This costs $t\sqrt{y^2+\sigma^2}$ since $Y\psi=0$. The resulting matrix is
$$
 (1+\kappa)T-[\kappa D_W-(\lambda+\sigma t)M].
$$
Use the [rank approximation argument](five-flip.md#1-a-bound-on-the-omitted-negative-squares) on the negative subspace of $M$, with $D_W\succeq\lambda^2|M|$.

By the marginal bound $u_1<0.405/0.84^2<0.58$. As in [the two-weight reduction](rank-thirteen.md#2-bounds-on-the-pure-direction-and-the-residual), put $\nu=u_2/(1-u_1)$. For $t_*\ge t$, $v\ge y$ use
$$
 c\le(1-t_*)^2a+t_*^2 v^2,\qquad
 d_\psi\ge 2\nu^2/(1+\nu)^2,\qquad
 2t-(1+v^2)t^2\le\delta_* .
$$
Start from the uniform bound $2.5$ and apply the [two-weight estimates](second-weight.md) successively.

| $v$ | $t_*$ | Resulting upper bound on $\nu$ |
|---:|---:|---:|
| 2.50 | 0.16 | 0.88 |
| 2.28 | 0.16 | 0.70 |
| 2.23 | 0.1532 | 0.65 |
| 2.21 | 0.1448 | 0.60 |

Thus $d_\psi<0.28$ and $y\le2.20$. For $y\le1.8$ we would have $t<0.108$. The [single quadratic test](rank-thirteen.md#3-one-quadratic-for-each-graph) there with zero row terms, $c_1=0.60643$, $\ell=4.202$, $\rho=6.86$ excludes this possibility. The spectral bound $\ell$ is checked on all fifteen strict partitions of twelve. Therefore $1.8<y\le2.20$.

For every parameter row used below take $\kappa=0.88$, $\sigma=0.42$. On its interval $l\le t\le t_*$ with $y\le v$, the script verifies
$$
 \begin{gathered}
 L_0=r(\lambda+\sigma t+\kappa\lambda^2)-t\sqrt{v^2+\sigma^2}>0,\\
 L_0^2>\delta_\kappa-2t+(1+v^2)t^2,\qquad r\le0.233 .
 \end{gathered}
$$
Together with (2) this proves $a-g<r^2$. Since $g\le4.202d_\psi/2$, we have $d_\psi\ge0.14$. Also $g\le s^2/2$ and $a>0.36$ imply $s>1/2$. All pairs crossing from the graph to its complement are omitted, so $s(1-s)\le a-g<0.233^2$ and
$$
 s_0=0.94<s\le1 .
$$

## 3. Quadratic bounds on sorted weights

Write $u$ for the vector of weights on the $n_G$ graph vertices in decreasing order. Let $g=u^t G u$, where $G$ is half the adjacency matrix. For a row with $v_0<y\le v$ use the first $N$ vertices to give
$$
 w\ge -0.2+A N+[B+T_0(y^2-v^2)]\sum_{i\le N}u_i-F\sum_{i\le N}u_i^2. \tag{3}
$$
Use one of the following tests.

* Mode B uses the [unconditional row estimate](five-row.md), with $A=-0.026$, $F=0.5$, $T_0=0.0875$, $B=0.515+T_0(v^2-4)$.
* Mode H uses the same estimate with the additional hypothesis $u_1/(1-u_2)\ge0.34$.
* Mode L assumes $u_1/(1-u_2)\le0.34$, $1.94\le v_0<v\le2.07$. Use the [conditional estimate](conditional-row.md), with $A=-0.0305$, $F=0.66$, $T_0=0.1225$, $B=0.5905+T_0(v^2-4)$.

Let $z=1-(1+\rho)t_*$ with $\rho>0$ and $0\le z<0.60$. By [the residual comparison (2)](rank-thirteen.md#3-one-quadratic-for-each-graph),
$$
 \sqrt c\le z b+t_*\sqrt{y^2+\rho^2 a-\rho w}
 \le z\sqrt g+t_*\sqrt{y^2+\rho^2 a-\rho w}.
$$
The extension to $t_*$ uses $b\le\sqrt C$ before replacing $b$ by $\sqrt g$. This does not require $g\le c$. Since $\sqrt c>z\sqrt g$, square after moving $z\sqrt g$ to the left. Use $p=0.6064303\ge\sqrt c$ and $2\sqrt g\le r_0+g/r_0$ for $r_0>0$. Define
$$
 \begin{aligned}
 K&=\frac{v^2}\rho+\frac\rho2+\frac{p z r_0-c}{\rho t_*^2}
            +(T_0-1/\rho)_+(v^2-v_0^2),\\
 L&=\frac{p z/r_0-z^2}{\rho t_*^2}.
 \end{aligned}
$$
The last term of $K$ covers the change from $y$ to $v$ in the combination of (3) with the squared comparison since the selected mass is at most one. Thus
$$
 0\ge-0.2+A N+B\sum_{i\le N}u_i-F\sum_{i\le N}u_i^2-K-Lg+\rho d_\psi/2 .
$$

For $0\le J\le\rho-2F$ use
$$
 \rho d_\psi/2\ge(\rho-J)u^tu/2+J(1/2-r^2-g).
$$
Write $e_i=\mathbf1_{i>N}$, forming a vector $e$. Since $s/s_0\ge1$, we may replace $B\sum_{i\le N}u_i$ by its lower bound $Bs-B s e^tu/s_0$. Hence
$$
 \begin{aligned}
 0&\ge Bs-0.2+A N-K+J(1/2-r^2)+u^t P u,\\
 P&=\frac{\rho-J}2 I-F\,\mathrm{diag}(\mathbf1-e)
              -(L+J)G-\frac{B}{2s_0}(\mathbf1 e^t+e\mathbf1^t).
 \end{aligned} \tag{4}
$$

Apply the [quadratic support calculation](five-graphs.md#4-excluding-the-five-vertex-graph). For selected linear inequalities $c_i^t u\ge b_i$ solve $\mathbf1^tx=1$, $c_i^tx=b_i$, $Px=\lambda_0\mathbf1+\sum_i\lambda_i c_i$. The script verifies $\lambda_i\ge0$ for the selected inequalities and positive definiteness of $P$ on the zero-sum subspace. Expansion at $sx$ gives
$$
 u^t P u\ge D s^2+H s(1-s),\qquad
 D=x^t Px,\qquad H=2\sum_i\lambda_i b_i .
$$
The resulting lower bound in (4) is positive at $s=s_0,1$ and is either concave or increasing there since $B+H>0$. This is a contradiction.

## 4. Reproducing the finite argument

The [table](rank-twelve-parameters.txt) has twelve columns in this order,
$$
 i,\ v_0,\ v,\ \mathrm{mode},\ l,\ t_*,\ r,\ N,\ \rho,\ r_0,\ J,\ \mathrm{mask}.
$$
Divide $v_0,v$ by $1000$ and $l,t_*,r,\rho,r_0,J$ by $100000$. A zero in the $\rho$ column means to use $(1-t_*)/t_*$. The graph index $i$ starts at zero in the lexicographically ordered list of increasing [strict partitions of twelve](four-nine.md#4-the-small-graphs). In zero-based indexing, each part $j$ adds edges from vertex $j$ to all earlier vertices. Sort the vertices by decreasing degree to match the weights. Indeed for the leading products with lexicographic tie breaking the neighbors of a smaller weight, other than the larger vertex itself, are also neighbors of every preceding larger weight, apart from the two vertices being compared. Equal degrees therefore give interchangeable vertices.

The mask selects inequalities by successive binary digits starting at the units bit. For mode H the only choice is $u_1+0.34u_2\ge0.34$. Otherwise, when $v_0$ is among $2.07,2.08,2.09,2.12,2.15,2.16,2.17,2.18$, take $m_0$ respectively equal to $0.38,0.40,0.42,0.46,0.47,0.50,0.52,0.56$. The two choices are $u_2+m_0u_1\ge m_0$ by the two-weight theorem and $u_1\ge u_2$. For all other rows the only choice is $u_{n_G}\ge0$.

The [script](rank-twelve-check.py) rounds $\sqrt{v^2+\sigma^2}$ upward to a multiple of $10^{-8}$ in the quartic tests. It substitutes $t=(l+t_*x)/(1+x)$, clears denominators and checks positivity of all coefficients, bisecting when necessary. Its coverage check treats B as valid on both branches, separates H and L and partitions the $y$ range at all listed endpoints. On each resulting interval it checks coverage in $t$ from zero up to a bound implied by $2t-(1+y^2)t^2\le\delta_*$ and $t<0.16$. The 86 rows use 355 quartic intervals, with every endpoint gap in (4) greater than $10^{-5}$. This proves Theorem 1.
