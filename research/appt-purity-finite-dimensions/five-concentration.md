# Concentration for the first five negative magnitudes at exponents from one to two

**Yongxian Zhang** · AI-assisted research draft. This note uses [the determinant correction](hyperplane-determinant.md) and [the scaled change of signs](rank-twelve.md). A [rational verification](five-concentration-check.py) checks the scalar estimates.

Maximize the $\ell_p$ norm of the first five negative magnitudes over trace-one block-positive operators, where $1\le p\le2$ and both local dimensions are at least four. Use the setup of [the coupled remainder estimate](coupled-remainder.md), including $t=1-\lambda$ with $\lambda=\lambda_{\max}(W^\Gamma)$. Take
$$
 \ell_0=2.5615528,\quad c=\ell_0^2/20,\quad p_0=0.5727806,\quad
 \alpha=\ell_0/10,\quad \Delta=1-2c-\alpha .
$$
The clique on three vertices with a fourth vertex adjacent to two gives the required bounds on $C$ and $\mathrm{Tr}(WD_W)$ by [the ordered moment argument](cubic-radii.md#4-an-ordered-negative-moment-with-a-rank-constraint), since $(\ell_0^2+\ell_0-2)(\ell_0-2)<4$ and $p_0^2<c$.

**Proposition 1.** If $t>0$, write $u_i$ for the squared Schmidt weights in decreasing order, $d_\psi=\sum_i u_i^2$, $\mu=u_1/(1-u_2)$ and $\nu=u_2/(1-u_1)$. Then
$$
 1.65<y\le2.23,\quad t<0.1433,\quad
 u_1<0.52,\quad 0.25<d_\psi<0.385,\quad \nu\le\mu<0.8 .
$$
The graph of the five largest products $u_i u_j$ with $i<j$ has either four vertices or five vertices and their mass exceeds $0.94$.

## 1. Initial concentration

Put $\delta_*=1-c-(c+\alpha)^2/(1-c)<0.164$. We have $d=1-\mathrm{Tr}\,W^2\le\delta_*$ by [the scaled change of signs](rank-twelve.md#1-allowing-the-reflected-eigenvalues-to-change-magnitude), and the [row estimate](rank-thirteen.md#1-a-marginal-bound-for-all-the-maximizers) bounds both marginal norms by $1/(1+4c)<0.4325$. Their purities are at most $1-2c$ by [the half-marginal theorem](en/half.md).

In [the centered cubic estimate](rank-nineteen.md#2-a-bound-on-the-residual-trace) use $0.09$ for the coefficient of $d$ in the bound on $B$ since $(4h/(1+h)-1)h<0.09$ at $h=0.4325$. Take $\beta=0.41$, replace $e\sqrt{1-c-d}$ by $(4.4e^2+(0.672-d)/4.4)/2$, then use $e^2\le2(0.08769)-d$, $\Delta<0.08769$ and $\alpha<0.25616$. At $d=0,0.164$ the resulting affine lower bound for the cubic trace exceeds both $0.71(1-d)$ and $0.833^3+(1-d-0.833^2)^{3/2}$. By the same convexity and eigenvalue argument, $\lambda>0.833$ and $u_1\le0.4325/\lambda^2<0.625$.

Suppose $y\le1.65$. Then $2t-(1+1.65^2)t^2\le\delta_*$ gives $t<0.101$ by the endpoints $0.101,0.167$. The [single quadratic test](rank-thirteen.md#3-one-quadratic-for-each-graph) with $\ell=2.562,\ \rho=6.67,\ c_1=p_0$ and no row terms gives a contradiction. The adjacency bound is checked on the three strict partitions of five.

## 2. Keeping the marginal in a single row

For a fixed $i$ put $h=u_i$, $x=\sqrt{(1-h)/h}$, $X=x^2$, $H=1+X$. Let $M_i,L$ be the quantities $m_i,L_i$ in [the simultaneous trace tests](simultaneous-traces.md). The average $j$ of the two diagonal entries of the marginals of $Y$ at $i$ satisfies
$$
 j=Y_{ii,ii}+L/2=(1-h)M_i+(h-1/2)L,\qquad
 j\ge-h .
$$
The inequality follows from [the compression identities](hyperplane-ball.md#2-compression-of-arbitrary-witnesses). The average of the corresponding marginal entries of $W$ is $\lambda h+tj$.

If $1/2\le h<0.625$, we have $M_i>0$. Indeed if $M_i\le0$, in [the reciprocal scale bound (5)](hyperplane-sharp.md#2-compression-to-the-hyperplane) we have $0.77\le x\le1$, $q=xr\le L$ and $0\le g\le1-(H-x)L\le1-0.82L$. Maximizing $-qc-(1-h^2)c^2$ over the scalar $c$ of that bound gives
$$
 y^2\le1.42L^2+1.85g^2+4Lg\le1.65^2(g+0.82L)^2 ,
$$
a contradiction. Thus $j\ge0$ in this range and $h\le0.4325/0.833<0.52$. The same upper bound is automatic for smaller weights.

We also claim that
$$
 0.36\le h\le0.52,\quad y\ge2.23\qquad\Longrightarrow\qquad j>0.81h. \tag{1}
$$
Use [the unconditional row bound (2)](five-row.md#1-deleting-an-arbitrary-schmidt-direction) with $r=L$ after the monotonicity step. Substitute
$$
 M_i=\frac{Hj+(H/2-1)L}{X} .
$$
The right side is quadratic in $j,L$ with negative coefficient of $L^2$. Maximizing in $L$ gives $a_0+b_1 j+b_2 j^2$ with $b_2>0,\ Hb_1>2b_2$. This is increasing for $j\ge-h$, and its value at $0.81h$ is below $2.23^2$. The [script](five-concentration-check.py) multiplies by $96X^3$ before completing the square and verifies all four comparisons by polynomial coefficients on $0.95\le x\le1.35$. This proves (1).

If $y\ge2.23$ and $\nu\ge0.75$, both leading weights are at least $0.75(1-0.52)=0.36$. Their squares sum to at least $18/49$ by $u_1\ge u_2\ge0.75(1-u_1)$. By (1) and convexity of the square, the average purity of the two marginals of $W$ is at least
$$
 (1-0.19\cdot0.167)^2(18/49)>1-2c .
$$
This contradicts Section 1.

## 3. Revised bounds using the second weight

For $u_1\le0.58$ the following rows strengthen [the two-weight estimate](second-weight.md), with the same notation.

| Upper bound $m_0$ for $\nu$ | Bound for $y$ |
|---:|---:|
| $0.50$ | $2.14$ |
| $0.55$ | $2.16$ |
| $0.60$ | $2.18$ |
| $0.65$ | $2.20$ |
| $0.70$ | $2.22$ |
| $0.75$ | $2.23$ |

Here is the change to the proof. In the inner estimate $f=1$ the coefficient of $\|Z\|_{\rm F}^2$ is $h$. By [the determinant correction (3)](hyperplane-determinant.md#2-keeping-the-off-diagonal-block-in-the-norm-calculation), in the bound for $y^2$ we may replace the contribution $2\|D\|_{\rm F}^2$ by $2(1-hX(1-m_0))\|D\|_{\rm F}^2$. This coefficient is nonnegative. Thus $2x\|D\|_{\rm F}\le g$ allows the improvement $h(1-m_0)g^2/2$ over the old bound. Use the same declared $m_0$ also when the conditional estimate has the better cap $1/X$. In the polynomials of [the two-weight proof, Section 2](second-weight.md#2-scalar-comparison), increase $A$ by $h(1-m_0)/2$ on the inner branch. When $x\ge1.691$, one has $\nu\le1/1.691^2<0.38$, so $2.07$ suffices by [the smaller constants](second-weight.md#4-four-smaller-constants).

The cutoff comparisons at $0.61$ in the other two tests of that proof all use $2.14$ and the original $A$ on $0.85\le x\le1.691$. The elementary signs persist, since in particular $2.14^2/2>2+4/15$. The [script](five-concentration-check.py) checks the modified determinant inequalities by clearing denominators as in that proof.

## 4. Consequences for the graph

The last row and Section 2 imply $y\le2.23$. Thus $2t-(1+2.23^2)t^2\le\delta_*$ gives $t<0.1433$ by comparison at $0.1433,0.167$. Using [the projection inequality (1)](rank-thirteen.md#2-bounds-on-the-pure-direction-and-the-residual) yields
$$
 d_\psi\le1-2(c-2.23^2\cdot0.1433^2)/(1-0.1433)^2<0.385.
$$
Now $u_1+0.8u_2\le\sqrt{(1+0.8^2)d_\psi}<0.8$ and $u_1+u_2\le1$ give $\nu\le\mu<0.8$.

Apply [the scaled sign reversal (2)](rank-twelve.md#2-controlling-all-omitted-negative-directions) with $\kappa=0.88,\ \sigma=0.42$. The same quartic test, on $0\le t\le0.1433$, gives $a-g<0.233^2$. Consequently $g>(1-0.385)/2-0.233^2>1/4$, excluding the star. Also $2g\le2.562d_\psi$ yields $d_\psi>0.25$. The mass $s$ on the incident vertices exceeds $1/2$ since $g\le s^2/2$. As $s(1-s)\le a-g<0.233^2$, we have $s>0.94$, proving Proposition 1.
