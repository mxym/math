# Concentration at an extremum of the first five negative squares

**Yongxian Zhang** · AI-assisted research draft. This note gives necessary conditions and uses the notation of the [cubic estimate](cubic-radii.md) and the [four and nine argument](four-nine.md). The estimates below do not on their own decide rank five.

Let $W$ maximize $S=\sum_{i=1}^5\mu_i^2$ over trace-one block-positive operators in fixed finite complex dimensions with both local dimensions at least four. Here $\mu_i$ are the decreasing negative magnitudes with zero padding.

**Proposition 1.** For $\lambda=\lambda_{\max}(W^\Gamma)$, $Q$ the projector onto a unit eigenvector $\psi$ for $\lambda$, and $Y=W^\Gamma-\lambda Q$, one has
$$
 \lambda>0.86,\qquad
 \text{either }\ Y=0\ \text{ or }\quad
    \frac95<\frac{\|Y\|_{\rm F}}{\mathrm{Tr}\,Y}\le\frac52 . \tag{1}
$$

## 1. Keeping a weighted row deficit

Set $c=1/3,\ \alpha=\sqrt{1/15}>0.25819,\ \Delta=1/3-\alpha<0.0752$. Uniform Schmidt rank three gives $S\ge c$. Write $d=1-\mathrm{Tr}\,W^2$, $H,K$ for the marginals, $D=\sqrt H\otimes\sqrt K$, and
$$
 v=\mathrm{Tr}\,W_-^2,\quad a=\mathrm{Tr}(WD),\quad J=|W|-D,\quad e=\|J\|_{\rm F}.
$$
As in [the squared-moment maximization](four-nine.md#1-the-extremum-and-the-largest-marginal-weight),
$$
 \|H\|,\|K\|\le h=0.423,\qquad
 v\ge c,\quad a\ge\alpha,\quad \mathrm{Tr}\,W_-^3\ge c\alpha,\quad
 d\le1-(2c+\alpha)^2<0.145,\quad e^2\le2\Delta-d.
$$
For $i=2,3$ put $P_i=(\mathrm{Tr}\,H^i+\mathrm{Tr}\,K^i)/2$ and set $A=\mathrm{Tr}(WD^2)$. With $H_2,K_2$ the marginals of $W^2$, keep the nonnegative quantity
$$
 G=\tfrac12\mathrm{Tr}[H(H-H_2)]+\tfrac12\mathrm{Tr}[K(K-K_2)]\le h d .
$$
By [the row calculation for (4)](cubic-radii.md#2-extracting-an-eigenvalue-above-45), before replacing the individual row traces by a common bound, $P_3-A\le 2hG/(1+h)$. Also $\mathrm{Tr}(D W^2)\le P_2-G$. Consequently
$$
 \mathrm{Tr}(D W^2)+2(P_3-A)\le P_2+0.081d . \tag{2}
$$
Here $(4h/(1+h)-1)h<0.081$. In the local eigenbases of the marginals, $W$ has a nonnegative diagonal of sum one, so $A\ge a^2$. The [half-marginal theorem, (2)](en/half.md) gives $P_2\le a+d/2$. By $\mathrm{Tr}(D|W|)=1-(d+e^2)/2\ge a+2v$, this yields
$$
 P_2\le1/3-e^2/2 . \tag{3}
$$

## 2. Centering the positive square

Use $\beta=0.41$. Since $\|W_+\|\le\sqrt{2/3}<2\beta$, spectral calculus gives
$$
 \|W_+^2-\beta W_+\|_{\rm F}\le\beta\|W_+\|_{\rm F}\le\beta\sqrt{2/3-d}.
$$
Also
$$
 \mathrm{Tr}(J W_+)=1-d-v-\tfrac12[\mathrm{Tr}(D|W|)+a]
 \le \Delta/2+e^2/4-3d/4 .
$$
Expanding $\mathrm{Tr}\,W^3$ as in the cubic argument and using (2)–(3) gives
$$
 \begin{aligned}
 \mathrm{Tr}\,W^3+2P_3-3A
 &\le P_2+0.081 d -2c\alpha-\alpha^2+\mathrm{Tr}(J W_+^2)\\
 &\le 1/3-e^2/2+0.081d-2c\alpha-\alpha^2\\
 &\quad+\beta\big[\Delta/2+e^2/4-3d/4+e\sqrt{2/3-d}\big] .
 \end{aligned}
$$
Replace the final product by $(4.5e^2+(2/3-d)/4.5)/2$. The resulting coefficient of $e^2$ is positive, so use $e^2\le0.1504-d$ and $\Delta\le0.0752$. The [cubic inequality](en/frobenius.md#2-extracting-a-pure-direction-from-a-cubic-inequality) therefore implies
$$
 \mathrm{Tr}[(W^\Gamma)^3]>0.78-0.704d .
$$
Indeed before rounding, the intercept is greater than $0.7805$ and the slope is greater than $-0.704$. For $0\le d\le0.145$ this affine bound exceeds $0.71(1-d)$ and $0.86^3+(1-d-0.86^2)^{3/2}$ by the two endpoints and convexity. As in [the eigenvalue extraction](cubic-radii.md#2-extracting-an-eigenvalue-above-45) this proves $\lambda>0.86$.

## 3. The spectral constraint on the residual

Put $t=1-\lambda<0.14$. The largest squared Schmidt coefficient of $\psi$ is at most $0.423/0.86^2<4/5$, so the [uniform hyperplane estimate](hyperplane-uniform.md) gives $\|Y\|_{\rm F}\le(5/2)t$. Suppose $t>0$ and $\|Y\|_{\rm F}\le(9/5)t$. Then
$$
 0.145>d\ge2t-(106/25)t^2 .
$$
At $0.09$ and $0.14$ the last quadratic exceeds $0.145$, giving $t<0.09$.

Use the [two graph bounds](four-nine.md#3-using-the-graph-twice) with $k=5$, $c=1/3$ and $\ell=2.562$. The strict partitions in the graph calculation are $(5),(1,4),(2,3)$. The largest adjacency eigenvalue in each case is below $\ell$, as can be checked by the same rational pivots. Thus (4) of that proof applies with $5/2$ replaced by $9/5$. At $t_*=0.09$, $m_*=(9t_*/5)^2$ and $u=c(\ell-2c)$, the quadratic
$$
 u[1-(1-t_*)z]^2-m_*[\ell-2c(1+\ell)z^2]
$$
has positive leading coefficient and negative discriminant. Hence the affine interpolation is strict for $0<t<t_*$, a contradiction. This proves (1). If $t=0$, the pure partial transpose case gives precisely the uniform or split lists from [the equality classification](en/rank.md#4-equality-and-splitting-a-mass).
