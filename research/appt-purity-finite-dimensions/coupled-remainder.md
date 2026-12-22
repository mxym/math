# Comparing the same remainder on two orthogonal subspaces

**Yongxian Zhang** · AI-assisted research draft. We combine the [scaled change of signs](rank-twelve.md#1-allowing-the-reflected-eigenvalues-to-change-magnitude) with a norm comparison on the diagonal and antisymmetric subspaces. This also gives a way of using the [determinant correction](hyperplane-determinant.md) in a rank-constrained problem.

## 1. Setup

Use the [ordered moment maximization](rank-thirteen.md#1-a-marginal-bound-for-all-the-maximizers) with $1\le p\le2$ and $k<\binom m2$. In particular $W$ is block positive of trace one and $R=\sqrt C X\succeq0$ has rank at most $k$, Frobenius norm one and $-\mathrm{Tr}(WR)=\sqrt C\ge p_0>0$. Put $c=p_0^2$, or use any $0<c\le C$ with $p_0\le\sqrt c$. Suppose $\mathrm{Tr}(W D_W)\ge\alpha$, where $D_W$ is the tensor product of the square roots of the marginals of $W$. Write
$$
 W^\Gamma=\lambda Q+tY,\quad Q=\psi\psi^*,\quad \lambda=1-t>0,\quad
 t>0,\quad Y\psi=0,\quad \mathrm{Tr}\,Y=1,\quad V=Y^\Gamma,\quad y=\|Y\|_{\rm F}.
$$
In Schmidt bases for $\psi$ let $u_i$ be its squared Schmidt coefficients, $M=Q^\Gamma$, and set
$$
 a=\mathrm{Tr}\,M_-^2,\quad g=\sum_{j=1}^k\mu_j(M)^2,\quad
 b=\mathrm{Tr}(M_-R),\quad \epsilon=\mathrm{Tr}(M_+R),\quad w=2\mathrm{Tr}(M_-V).
$$
We have $b\le\min(\sqrt C,\sqrt g)$ by [the alignment argument](rank-nineteen.md#3-exploiting-the-rank-twice), $\epsilon\ge0$, $w\ge0$. Put
$$
 d_i^2=\sum_{j,l\ne i}|Y_{ij,li}|^2
      =\sum_{j,l\ne i}|V_{lj,ii}|^2\le\|V|ii\rangle\|^2 .
$$
Here the two summation indices both avoid $i$. Thus $d_i$ is exactly the norm of the block $D$ in [the determinant correction](hyperplane-determinant.md#2-keeping-the-off-diagonal-block-in-the-norm-calculation) when Schmidt term $i$ is singled out. Only indices with $u_i>0$ are needed.

## 2. Two estimates on a common error

Choose $t\le t_*<1$, $\rho>0$ such that $z=1-(1+\rho)t_*\ge0$, and a scalar $A>0$. Define
$$
 E=V-\rho M_-+AR,\qquad
 f_i=\frac{2(1-t_*)u_i}{2(1-t_*)u_i+A t_*\|R\|_\infty}.
$$

**Proposition 1.** Let $\Pi$ project onto the negative subspace of $M$. Then
$$
 \|\Pi E\Pi\|_{\rm F}^2+\sum_{i:u_i>0} f_i d_i^2
 \le y^2+\rho^2a-\rho w+A^2-\frac{2A}{t_*}(\sqrt C-z b). \tag{1}
$$

**Proof.** We have $-\mathrm{Tr}(VR)=(\sqrt C-b+\epsilon)/t+b-\epsilon$. By $b\le\sqrt C$ this is at least the expression with $t_*$ in place of $t$. Expanding the squared norm of $E$ gives the right side of (1) as an upper bound on
$$
 \|E\|_{\rm F}^2+\frac{2A(1-t_*)}{t_*}\epsilon .
$$
The range of $\Pi$ is orthogonal to all $|ii\rangle$ and $M_-|ii\rangle=0$. We can therefore keep the squared column norms $\|(V+AR)|ii\rangle\|^2$ in addition to the first term of (1). Moreover $M_+\succeq\sum_i u_i|ii\rangle\langle ii|$ and $R^2\preceq\|R\|_\infty R$. The corresponding share of the second term is at least
$$
 \frac{2(1-t_*)u_i}{A t_*\|R\|_\infty}\|AR|ii\rangle\|^2 .
$$
Adding to the squared column norm and completing the square proves the claim. $\square$

For the negative subspace use $\kappa\ge0$ and define
$$
 \begin{aligned}
 d&=1-\mathrm{Tr}\,W^2=2t-(1+y^2)t^2,\\
 \delta_\kappa&=(1-c)(1+\kappa^2)-2\kappa(c+\alpha),\\
 L(t)&=1-(1+\rho)t+\kappa(1-t)^2.
 \end{aligned}
$$
Then
$$
 \boxed{\qquad L(t)\sqrt{a-g}\le
         t\|\Pi E\Pi\|_{\rm F}+\sqrt{\delta_\kappa-d}.\qquad} \tag{2}
$$

Indeed put $F=W+(1+\kappa)\sqrt C R-\kappa D_W$. The one-sided marginal bound $W+D_W\succeq0$ gives $\mathrm{Tr}(R D_W)\ge\sqrt C$. Using also $-\mathrm{Tr}(WR)=\sqrt C$, expansion gives $\|F\|_{\rm F}^2\le\delta_\kappa-d$. Now
$$
 \Pi(F-tE)\Pi=
 \big[(1+\kappa)\sqrt C-tA\big]\Pi R\Pi
 -\big[(\lambda-\rho t)M_-+\kappa\Pi D_W\Pi\big].
$$
The first term has rank at most $k$. The operator in the last brackets dominates $L(t)M_-$ by $D_W\succeq\lambda^2 |M|$, as in [the sign reversal argument](five-flip.md#1-a-bound-on-the-omitted-negative-squares). Its squared error in Frobenius norm under any rank-$k$ approximation is therefore at least $L(t)^2(a-g)$. This proves (2).

## 3. A scalar form for rational verification

Suppose $y\le v$. Choose $J,B\ge0$ with
$$
 J(a-g)\le \frac1\rho\|\Pi E\Pi\|_{\rm F}^2+B .
$$
One sufficient test, when $J>0$, is
$$
 L(t)^2>J\rho t^2,\qquad
 B[L(t)^2-J\rho t^2]\ge J[\delta_\kappa-2t+(1+v^2)t^2]. \tag{3}
$$
This follows from (2) by squaring and using Cauchy–Schwarz with weights $J\rho t^2$ and $L(t)^2-J\rho t^2$. For $J=0$ one can use $B=0$.

With $0\le z_0\le z$ and $r>0$, use
$$
 \sqrt C-zb\ge(1-z+z_0)p_0-z_0(r+g/r)/2 .
$$
Here we apply $b\le\sqrt C$ to the fraction $z-z_0$ and $b\le\sqrt g$ to the fraction $z_0$. Substitution in (1) gives
$$
 \begin{aligned}
 w+\sum_{i:u_i>0}\frac{f_i}{\rho}d_i^2
 &\le \frac{y^2+A^2}{\rho}+(\rho-J)a
       +\left(J+\frac{A z_0}{\rho t_* r}\right)g+B\\
 &\qquad-\frac{A}{\rho t_*}\big[2(1-z+z_0)p_0-z_0r\big]. \tag{4}
 \end{aligned}
$$
The coefficient $f_i/\rho$ may be reduced by using any upper bound for $\|R\|_\infty$. In particular $\|R\|_\infty\le1/(2\sqrt c)$. To see this, the normalized spectrum of $R$ is proportional to $\mu_i^{p-1}$ on the selected strictly negative eigenvalues. Since $p-1\le1$, its largest entry is at most $\mu_1/\sqrt{\sum_{i\le k}\mu_i^2}$. The numerator is at most $1/2$ by [the single-eigenvalue bound](en/triangular.md), and the denominator is at least $\sqrt C$ by Cauchy–Schwarz.
