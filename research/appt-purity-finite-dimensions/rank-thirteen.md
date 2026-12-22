# Sharp Schatten radii at every rank limit from thirteen on

**Yongxian Zhang** · AI-assisted research draft. We use a local row inequality at a maximizer and a quadratic comparison for each possible graph. The [exact verification](rank-thirteen-check.py) uses only integer and rational arithmetic.

**Theorem 1.** Let $2\le m\le n$, $1\le k\le mn$. For the family
$$
 I+X,\qquad X\succeq0,\qquad \mathrm{rank}\,X\le k,\qquad \|X\|_q\le R
$$
the sharp APPT and AS radii coincide for **all** $1\le q\le\infty$ when $k\ge13$ or $k\in\{9,11\}$. The values are given by the [moment and graph formulas](en/rank.md#1-results). For $2\le q\le\infty$ and $k<\binom m2$ in these ranges every maximizer of the dual negative moment is a pure partial transpose.

The [rank nineteen theorem](rank-nineteen.md) covers $k\ge19$ and $k=14,16$, while $k=15$ is triangular. The [five-sign argument](five-flip.md#4-consequence-for-every-rank-and-every-exponent-up-to-two) covers all $q\le2$. It suffices to prove the assertion for $2\le q\le\infty$, $k<\binom m2$ and
$$
 k\in\{9,11,13,17,18\}.
$$

## 1. A marginal bound for all the maximizers

Use [the setup of the rank nineteen theorem](rank-nineteen.md#1-setup), including the same 24 bisections for the lower spectral bound $\ell_0$. Let
$$
 c=\ell_0^2/(4k),\quad \alpha=\ell_0/(2k),\quad
 \Delta=1-2c-\alpha,\quad \delta=1-(2c+\alpha)^2.
$$
For these five ranks, $c\ge0.369$, $\alpha<0.203$ and $\Delta<0.076$. At a trace-one block-positive maximizer $W$, let $X$ have the eigenvalues $\mu_i^{p-1}/S_p$ on the selected strictly negative directions as in the [ordered moment argument](cubic-radii.md#4-an-ordered-negative-moment-with-a-rank-constraint), with $1/p+1/q=1$. Then $I+X$ is APPT, $C=1/\|X\|_{\rm F}^2\ge c$, and $R=\sqrt C X$ has Frobenius norm one. The marginals of $-WX$ equal those of $W$, denoted by $H,K$. We also have $d=1-\mathrm{Tr}\,W^2\le\delta$.

Let $P$ be a projection onto one local row, on either side, and $h=\mathrm{Tr}(PW)$. Since $PWP,PRP\succeq0$ and $-\mathrm{Tr}(PWR)=\sqrt C h$,
$$
 \sqrt C h\le\|PW(I-P)\|_{\rm F}\|PR(I-P)\|_{\rm F}
       \le\tfrac12\sqrt{h(1-h)} .
$$
The first norm bound follows from the [row block estimate](en/triangular.md#1-local-marginals). For the second, put $j=\mathrm{Tr}(PR^2)$. Cauchy–Schwarz on $R^{1/2}P R^{1/2}$ and $R$ gives $\|PRP\|_{\rm F}^2\ge j^2$, so the squared cross norm is at most $j-j^2\le1/4$. Thus
$$
 \max(\|H\|,\|K\|)\le1/(1+4c)<0.404.
$$

In [the cubic extraction](rank-nineteen.md#2-a-bound-on-the-residual-trace), use $0.404$ for the marginal bound. This permits replacing $0.121$ in its formula for $B$ by $0.062$. Take $\beta=0.4$ and bound $(1+\alpha)\Delta$ by $0.092$. As there, replace $e\sqrt{1-c-d}$ by $2e^2+(0.631-d)/8$ and then $e^2$ by $0.152-d$. At both $d=0,0.147$ the resulting affine lower bound on the cubic trace exceeds
$$
 0.71(1-d),\qquad 0.855^3+(1-d-0.855^2)^{3/2}.
$$
By convexity and $\delta<0.147$ the same eigenvalue argument gives $\lambda=\lambda_{\max}(W^\Gamma)>0.855$.

## 2. Bounds on the pure direction and the residual

Write $W^\Gamma=\lambda Q+tY$, $Q=\psi\psi^*$ for a unit eigenvector, $t=1-\lambda$. If $t=0$ we are done. Otherwise $Y$ has trace one and $Y\psi=0$. Let
$$
 y=\|Y\|_{\rm F},\quad M=Q^\Gamma,\quad
 a=\mathrm{Tr}\,M_-^2=(1-d_\psi)/2,\quad b=\mathrm{Tr}(M_-R),
 \quad w=2\mathrm{Tr}(M_-Y^\Gamma)\ge0 .
$$
Use decreasing squared Schmidt coefficients $u_i$ of $\psi$, with $d_\psi=\sum_i u_i^2$ and $\nu=u_2/(1-u_1)$. We have $u_1\le0.404/\lambda^2<0.58$. As in the [projection argument](rank-nineteen.md#3-exploiting-the-rank-twice), $a>0,\ b\le\sqrt C$ and for $t_*\ge t$ and $v\ge y$,
$$
 \sqrt c\le\sqrt C\le(1-t_*)b+t_* v\sqrt{1-b^2/a}
       \le\sqrt{(1-t_*)^2 a+t_*^2v^2}. \tag{1}
$$
The extension in $t$ follows by affinity since $b\le\sqrt C$ at zero.

Start with $y\le2.5$ by the [uniform bound](hyperplane-uniform.md) and $t<0.145$. Use the entries in each row in order. A triple gives $(v,t_*,\text{upper bound for }\nu)$, with a dash when the last bound is unnecessary.

| $k$ | Successive triples |
|---:|---|
| 9 | $(2.5,0.0813,0.52)$, $(2.17,0.0722,-)$ |
| 11 | $(2.5,0.1168,0.60)$, $(2.2,0.0922,0.46)$, $(2.12,0.08922,-)$ |
| 13 | $(2.5,0.145,0.70)$, $(2.23,0.1069,0.46)$, $(2.12,0.1006,0.40)$, $(2.08,0.0992,-)$ |
| 17 | $(2.5,0.145,0.65)$, $(2.21,0.1000,0.42)$, $(2.09,0.0946,0.38)$, $(2.07,0.09385,-)$ |
| 18 | $(2.5,0.145,0.65)$, $(2.21,0.1008,0.42)$, $(2.09,0.0953,0.38)$, $(2.07,0.09452,-)$ |

Each improvement of $t_*$ follows by checking $2x-(1+v^2)x^2>\delta$ at the new and previous bounds, since $2t-(1+v^2)t^2\le d$. Use (1) to upper bound $d_\psi$ and then $d_\psi\ge2\nu^2/(1+\nu)^2$ to bound $\nu$, except for $0.40$ at $k=13$. Each successive $v$ now follows by [the two-weight estimates](second-weight.md).

For the exceptional step (1) gives $d_\psi<0.181$. If $\nu>0.40$ then $D=u_1^2+u_2^2\ge8/49$. The sum $g$ of the largest thirteen products $u_i u_j$ for $i<j$ is bounded by
$$
 b^2\le g\le D/2+\sqrt{6(0.181^2-D^2)}<0.523^2.
$$
Indeed keep the largest product separately and apply Cauchy–Schwarz to the other twelve. The sum of all squared products except the largest is at most $(d_\psi^2-D^2)/2$. The upper bound decreases with $D$ in the indicated range. In (1), take $a\le(1-8/49)/2$, $v=2.12$, $t_*=0.1006$. The middle expression with this upper bound for $a$ is increasing up to $b=0.523$ and is less than $0.614<\sqrt c$ there. This proves the exceptional step.

## 3. One quadratic for each graph

Let the graph of the $k$ largest products have $N$ incident vertices and adjacency spectral radius at most $\ell$. Use lexicographic tie breaking and zero padding. Then $b^2\le g\le\ell d_\psi/2$ by the Rayleigh bound. For $\rho>0$ let $z=1-(1+\rho)t_*\ge0$. Subtracting $\rho M_-$ from $Y^\Gamma$ in the residual pairing as in [the five-edge comparison](five-graphs.md#3-subtracting-a-comparison-operator) gives
$$
 \sqrt C\le z b+t_*\sqrt{y^2+\rho^2 a-\rho w}. \tag{2}
$$
Let $c_1=\lfloor10^7\sqrt c\rfloor/10^7$. In each test $z<c_1$, so $c_1-zb>0$. With $a\le1/2-b^2/\ell$, squaring (2) yields the necessary condition
$$
 0\ge\frac{(c_1-zb)^2}{\rho t_*^2}-\frac{y^2}\rho
          -\frac{\rho}{2}+\frac{\rho}{2}d_\psi+w . \tag{3}
$$

For $k=11,13$ we first show $y>1.8$ and $d_\psi>0.14$. Use the last $t_*$ in each row above. For $y\le1.8$ put $y=1.8$ on the right of (3), $w=0$, $d_\psi=2b^2/\ell$. Use $(\ell,\rho)=(4.052,8.38),(4.428,7.59)$ respectively. The resulting quadratic has strictly positive minimum. For $d_\psi\le0.14$, we have $b\le0.533,0.557$ respectively. Use the same substitutions with $y=v$ from the last triple and $\rho=4.5,5.1$ respectively. Each lower quadratic is decreasing up to the stated endpoint and positive there.

Here are the remaining tests. The last column specifies how many terms of [the simultaneous row estimate](five-row.md) to use.

| $k$ | $N$ | $\ell$ | $\rho$ | Row terms |
|---:|---:|---:|---:|---:|
| 9 | all | 3.646 | 10.31 | 0 |
| 11 | 6 | 4.052 | 8.07 | 6 |
| 11 | $\ge7$ | 3.78 | 8.33 | 0 |
| 13 | 6 | 4.428 | 7.32 | 6 |
| 13 | 7 | 4.254 | 7.28 | 7 |
| 13 | 8 | 4.163 | 7.26 | 8 |
| 13 | $\ge9$ | 3.924 | 7.52 | 0 |
| 17 | all | 5.1356 | 8.255 | 0 |
| 18 | all | 5.2966 | 8.228 | 0 |

For zero terms drop $w$ in (3), use $y=v$ and $d_\psi=2b^2/\ell$ as lower-bound substitutions. Otherwise, let $s$ be the mass on the $N$ incident vertices. The clique redistribution argument gives $b^2\le g\le0.4s^2$ since these graphs have clique number at most five. Thus $s\ge1.581 b$. Use
$$
 w\ge-0.2-0.026N+(0.165+0.0875y^2)s-d_\psi/2 .
$$
As $s\le1$ and $1/\rho>0.0875$, we can replace $y$ by $v$ after substitution. Then take $s=1.581b$ and $d_\psi=2b^2/\ell$. In either case the resulting quadratic in $b$ has positive leading coefficient and strictly positive minimum.

The [verification](rank-thirteen-check.py) checks all numerical bounds above. For the adjacency estimates it enumerates the [strict partitions](four-nine.md#4-the-small-graphs) and uses positive elimination pivots for $\ell I-A$ with $A$ the adjacency matrix. There are $8,12,18,38,46$ graphs at the respective rank limits. Thus $t>0$ is impossible, which proves the assertion by duality.
