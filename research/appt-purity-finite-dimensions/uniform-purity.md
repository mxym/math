# A dimension-independent purity bound with denominator mn − 1.01

**Yongxian Zhang** · AI-assisted research draft. This improves the [earlier explicit margin](uniform-ball.md) using a quantitative stability theorem for block-positive operators. All finite decimals denote exact rational numbers. The bounds hold on any finite complex bipartite space with local dimensions $m,n\ge2$ and $N=mn$. A [short rational check](uniform-purity-check.py) is provided for the scalar comparisons.

**Theorem 1.** If $Z=I-X$ is absolutely PPT and $X=X^*$ satisfies $\|X\|_{\rm F}^2\le1.01$, then $Z$ is absolutely separable. In particular, for every trace-one APPT state $\rho$,
$$
 \boxed{\qquad\mathrm{Tr}\,\rho^2\le\frac1{N-1.01}
   \quad\Longrightarrow\quad \rho\text{ is absolutely separable}.\qquad} \tag{1}
$$
If $Z$ is PPT in its given orientation and also satisfies $\langle u\otimes v,Z(u\otimes v)\rangle\ge0.07$ for every unit product vector, the same Frobenius bound implies separability in that orientation.

The normalization in (1) uses $\min_{s>0}\|I-s\rho\|_{\rm F}^2=N-1/\mathrm{Tr}\,\rho^2$. The [Gurvits–Barnum ball](https://arxiv.org/abs/quant-ph/0204159) gives the guarantee up to squared distance one without assuming APPT. See also [Kocupyr](https://hexagonmath.org/2612.02322v2) for related results at fixed dimensions. We make no claim of optimality or priority. The full conjecture remains open here.

## 1. A stability statement and its consequences

A Hermitian operator is block positive if its expectation on every product vector is nonnegative. Use first-factor partial transpose $\Gamma$. Let $\mathcal L$ be the set of all global unitary conjugates of partial transposes of unit pure projectors. This includes all pure projectors. All its members have trace one and Frobenius norm one. They need not be block positive after conjugation.

**Theorem 2.** Let $W$ be block positive with trace one and put
$$
 d=1-\mathrm{Tr}\,W^2,\qquad p=\max_{\|u\|=\|v\|=1}(u\otimes v)^*W(u\otimes v).
$$
If $d\le0.01$, then there exists $L\in\mathcal L$ with
$$
 \boxed{\quad\|W-L\|_{\rm F}\le3.2d .\quad} \tag{2}
$$
When $p\le0.96$, one can take $L$ to be a pure projector or a pure partial transpose in the original orientation.

We first deduce Theorem 1. Suppose $\|X\|_{\rm F}^2\le1.01$ and $\mathrm{Tr}(WX)\ge1$. By [the block norm estimate](en/triangular.md), $\|W\|_{\rm F}\le1$. Hence $0\le d\le1-1/1.01<0.01$ and $\|X-W\|_{\rm F}^2\le0.01-d$. Theorem 2 implies
$$
 \begin{aligned}
 \mathrm{Tr}[(W-L)X]
 &\le(\|W-L\|_{\rm F}^2-d)/2+\|W-L\|_{\rm F}\sqrt{0.01-d}\\
 &\le d[(3.2^2\cdot0.01-1)/2+0.32]\le0 ,
 \end{aligned} \tag{3}
$$
strictly for $d>0$. If $Z$ is APPT, then $\mathrm{Tr}(LX)\le1$ for every $L\in\mathcal L$. Thus no block-positive operator has negative pairing with $Z$. By duality $Z$ is separable. Apply the same argument in every global orientation.

For the assertion with PPT, the hypothesis on products means that every product expectation of $X$ is at most $0.93$. If $p>0.96$, write $x$ for the expectation of $X$ on a maximizing product vector for $W$. By orthogonal projection onto the corresponding pure projector and Cauchy–Schwarz,
$$
 \mathrm{Tr}(WX)\le p x+\sqrt{1-p^2}\sqrt{1.01-x^2}
 \le0.96\cdot0.93+0.28\sqrt{1.01-0.93^2}<1 .
$$
The maximum uses $x\le0.93$ and $p\ge0.96$, as is seen by differentiating or using the angle between the two planar vectors. This contradicts the starting inequality. Hence $p\le0.96$ and the original PPT test suffices.

**Corollary 3.** For any nonzero Hermitian $X$, define
$$
 A(X)=\max_{U,W}\mathrm{Tr}(WUXU^*),\qquad
 B(X)=\max_{L\in\mathcal L}\mathrm{Tr}(LX)
$$
with $U$ unitary and $W$ block positive of trace one. We have $A(X)\ge B(X)$, and if $A(X)\ge\|X\|_{\rm F}/\sqrt{1.01}$ then $A(X)=B(X)$. Every maximizing $W$ is then a pure projector or a pure partial transpose. In fact apply (3) to $UXU^*/A(X)$ and use strictness at $d>0$ together with [the classification at norm one](en/triangular.md#4-the-case-of-frobenius-norm-one). This compares the support functions even on directions that fail APPT.

## 2. Two estimates for a large eigenvalue

For the rest of the proof assume $0\le d\le0.01$. For either $W$ or $W^\Gamma$ write $H,K$ for its marginals, using the selected matrix as $W$ in this section. Both orientations have the same $p,d$ and the same marginal spectra. The row estimates
$$
 \|W_{ij}\|_{\rm F}\le\|W_{ij}\|_1\le
       \sqrt{\mathrm{Tr}\,W_{ii}\,\mathrm{Tr}\,W_{jj}}
$$
hold in any row basis and on either factor. Thus the marginals of $W^2$ are bounded above by those of $W$, by summing over any specified first row. Also,
$$
 \mathrm{Tr}\,H^2,\mathrm{Tr}\,K^2\le p+d,\qquad
 \|H\|_\infty,\|K\|_\infty\le P:=p_*+0.01/(2p_*)\quad (p_*\ge p,\ p_*>0).
 \tag{4}
$$
Indeed $d$ is a sum of nonnegative squared block norm deficits. In an eigenbasis of $H$, the diagonal deficits sum to $\mathrm{Tr}\,H^2-\sum_i\mathrm{Tr}(W_{ii}^2)$ and $0\preceq W_{ii}\preceq pI$. For an individual block of trace $s\ge p_*$, its squared norm is at most $p_*^2+(s-p_*)^2$. This follows by majorization for $s\le2p_*$ and by $\mathrm{Tr}(W_{ii}^2)\le p_* s$ for larger $s$. Thus $2p_*(s-p_*)\le d$. The other marginal is identical in treatment.

Let $\lambda$ be the largest eigenvalue of the two matrices together and choose the orientation attaining it. Write
$$
 W=\lambda Q+Y,\quad Q=\psi\psi^*,\quad Y\psi=0,\quad
 t=1-\lambda,\quad y=\|Y\|_{\rm F}.
$$
Let $U,V$ be the marginals of $Q$ and $h$ the largest squared Schmidt coefficient of $\psi$. Then $H\succeq\lambda^2 U,\ K\succeq\lambda^2 V$ by the marginal bound on the square. In particular $h\le P/\lambda^2$.

**First estimate.** If $t\le0.09$ and $h\le4/5$, then (2) holds with constant $2.4$ and a pure projector in this orientation. Indeed by [the sharp hyperplane estimate](hyperplane-sharp.md), $y\le(17/4)t$, so
$$
 d=2t-t^2-y^2\ge t[2-(305/16)t] .
$$
Using $d\le0.01$ successively gives $t\le0.036,\ t\le0.008,\ t\le0.545d$. Hence $\|W-Q\|_{\rm F}\le\sqrt{305/16}\,t\le2.4d$. Returning to the original orientation may require a partial transpose, which preserves this norm.

**Second estimate.** For any $\lambda$ as above,
$$
 \left[\lambda(1-2p)-h(1+\lambda)(1+2P)\right]t\le(1/2-h)d . \tag{5}
$$
To prove it, use the nonnegative homogeneous cubic $G$ on block-positive operators from [the hyperplane proof](hyperplane-ball.md#3-a-second-order-estimate-at-a-pure-state). Its value and gradient vanish at $Q$. The coefficient of $u^2$ in $G(Q+uW)$ is therefore nonnegative. By homogeneity of the cubic this coefficient is the derivative at $W$ in direction $Q$. Dividing by three and using $WQ=\lambda Q$ gives, for $M=Q^\Gamma$,
$$
 \begin{aligned}
 \lambda t\le d/2
 &+\mathrm{Tr}[M(W^\Gamma)^2]+\mathrm{Tr}(UH^2)+\mathrm{Tr}(VK^2)\\
 &-\mathrm{Tr}[(H\otimes K)Q]-\mathrm{Tr}[(U\otimes K+H\otimes V)W].
 \end{aligned}
$$
Write $H=\lambda^2U+A,\ K=\lambda^2 V+B$ with $A,B\succeq0$ of trace $(1+\lambda)t$. Let $j=\mathrm{Tr}\,U^3=\mathrm{Tr}\,V^3$. Since $(M^2)^\Gamma=U\otimes V$,
$$
 \mathrm{Tr}[M(W^\Gamma)^2]
 \le h y^2+2\lambda\mathrm{Tr}[(U\otimes V)W]-\lambda^2 j .
$$
By block positivity the last trace subtracted in the previous display is at least $2\lambda^2\mathrm{Tr}[(U\otimes V)W]$. The remaining product expectation is at most $p$. Also by expansion,
$$
 \begin{aligned}
 &\mathrm{Tr}(UH^2)+\mathrm{Tr}(VK^2)-\mathrm{Tr}[(H\otimes K)Q]-\lambda^2 j\\
 &\quad=(\lambda^4-\lambda^2)j+
 \mathrm{Tr}(A H U)+\mathrm{Tr}(B K V)-\mathrm{Tr}[(A\otimes B)Q]\\
 &\quad\le2P h(1+\lambda)t .
 \end{aligned}
$$
Here $\mathrm{Tr}[(A\otimes V)Q]=\mathrm{Tr}(A U^2)$ and similarly on the other side. Now use $y^2=(1+\lambda)t-d$ to obtain (5).

## 3. Small product expectations

If $p\le0.083$, (4) gives $P\le0.144$ using $p_*=0.083$, and both marginal purities are at most $0.093$. Let $s$ be the sum of the cubes of the positive eigenvalues of $W$ and $W^\Gamma$ together. By the [cubic inequality and trace estimate](en/frobenius.md#2-extracting-a-pure-direction-from-a-cubic-inequality),
$$
 s\ge [3(1-d)-1]/2-2\cdot0.144\cdot0.093>0.958,\qquad
 s^2\le(1-d)(\lambda s+2\cdot0.093).
$$
Indeed each marginal cube trace is bounded by its operator norm times its purity. It follows that
$$
 \lambda\ge\frac32-\frac{1/2+2\cdot0.144\cdot0.093}{0.99}
                 -\frac{2\cdot0.093}{0.958}>0.77 .
$$
Thus $h\le0.144/0.77^2<0.244$. In the bracket in (5) use
$h(1+\lambda)\le0.144(1+\lambda)/\lambda^2$, a decreasing bound in $\lambda$. The bracket is greater than $0.06$. Hence $t\le d/0.12<0.09$ and Section 2 proves (2).

## 4. Blocks at a maximizing product vector

For the remaining cases choose a product vector realizing $p$ and denote it by $|00\rangle$. Use the labels $0,1$ on either factor for the indicated first direction and its entire orthogonal complement. In the order $00,01,10,11$, the selected matrix takes the form
$$
 W=\begin{pmatrix}
 p&0&0&v^*\\
 0&B&D&E\\
 0&D^*&A&F\\
 v&E^*&F^*&C
 \end{pmatrix}. \tag{6}
$$
The zero blocks follow by maximizing with each factor fixed in turn. In this section the letters $A,B$ refer only to these blocks. Write
$$
 \alpha=\mathrm{Tr}\,A,\quad \beta=\mathrm{Tr}\,B,\quad m_0=\alpha+\beta,\quad
 \gamma=\mathrm{Tr}\,C=1-p-m_0,\quad a=\|v\|,\quad b=\|D\|_{\rm F}.
$$
Here $A,B\succeq0$ and $C$ is block positive. Partial transpose interchanges $a,b$, preserves $p,m_0,\gamma$ and preserves the individual Frobenius norms of $E,F$. We may work in the orientation with $a\ge b$ until Section 7. The choice between first- and second-factor transpose changes the result by a full transpose and does not affect the estimates.

**Block deficits.** We have
$$
 d_C:=\gamma^2-\|C\|_{\rm F}^2\le d-p m_0,\quad
 m_0\le d/p,\quad a^2+b^2\ge p(1-p)-d/2 . \tag{7}
$$
For the first inequality split the first factor into the first row and the remaining rows. All squared Frobenius deficits are nonnegative, since the rectangular block estimates follow by summing the individual squared row bounds. The diagonal block on the first row is $\mathrm{diag}(p,B)$ and contributes at least $2p\beta$ to $d$. In the remaining compression split the second factor in the same way, retaining the deficit $d_C$. Thus $d\ge2p\beta+d_C$ and also $d\ge2p\alpha+d_C$ by interchanging factors. For the last inequality use $\|E\|_{\rm F}^2\le\beta\gamma,\ \|F\|_{\rm F}^2\le\alpha\gamma$ from the same block estimates on the respective compressions. This gives $1-d\le p^2+(1-p)^2+2(a^2+b^2)$.

**Joint estimate.** For $z=u\otimes v_1$ in $11$ put $V=v^*z$ and $D_1=v_1^*D u$. Test (6) on $(s|0\rangle+u)\otimes(w|0\rangle+v_1)$. Averaging over the simultaneous sign change of $s,w$ removes $E,F$. Choose both phases to make $\bar s\bar w V,\bar s w D_1$ nonpositive real. Minimize after division by $2|sw|$, first over $|s|/|w|$ and then $|sw|$. This gives
$$
 |V|+|D_1|\le\sqrt{p C(z)}+\sqrt{A(u)B(v_1)}.
$$
Choose the product basis equalizing $|V|/a$ and $|D_1|/b$ termwise as in [Lemma 2](hyperplane-sharp.md#1-two-reciprocal-choices-of-scale), or any product basis if either norm vanishes. Taking Euclidean norms and using the triangle inequality yields
$$
 a+b\le\sqrt{p\gamma}+\sqrt{\alpha\beta}\le\sqrt{p\gamma}+m_0/2 .
$$
In particular
$$
 2ab\le d/2+(\sqrt{p\gamma}-p)m_0+m_0^2/4 . \tag{8}
$$
For $p\ge1/2$, concavity of $\sqrt{p(1-p-m_0)}+m_0/2$ in $m_0$ and its derivative at zero give $a+b\le\sqrt{p(1-p)}$, whence $ab\le d/4$.

**Residual estimate.** Suppose $a>0$ and put
$$
 e=v/a,\quad w=a^2/p,\quad x=a/p=\sqrt{w/p},\quad
 q=2x\sqrt{\alpha\beta},\quad Z_0=C-vv^*/p,\quad
 G=\gamma-w+q,\qquad c_*=e^*Ce .
$$
In the original product test take the scalar in the second factor to be $-V/(ps)$, so the $00$ and $00,11$ terms together contribute $-|V|^2/p$. This gives precisely (2) of [Lemma 2](hyperplane-sharp.md#1-two-reciprocal-choices-of-scale) with $Z=Z_0,\ r=v/p$ and the appropriate cross blocks. Therefore $G\ge0$ and
$$
 \begin{aligned}
 \|E\|_{\rm F}^2+\|F\|_{\rm F}^2&\le2m_0 G,\\
 \|Z_0\|_{\rm F}&\le\gamma-w+2q,\qquad
 \|Z_0\|_{\rm F}^2\le G^2-q(c_*-w).
 \end{aligned} \tag{9}
$$
For the first norm bound on $Z_0$ use the block-positive operator $R_\theta$ in that proof and the triangle inequality, taking $\theta=x\sqrt{\alpha\beta}$ or the corresponding limit. Expanding the squared bound in (9) yields
$$
 (2w-q)(\gamma-c_*)\le d_C+q[2(\gamma-w)+q]. \tag{10}
$$

## 5. The interval from 0.083 to 0.15

The following six rows are rational bounds. They are included to show explicitly how the product-vector and cubic estimates overlap. The columns bound quantities in (4)–(10), with $l\le p\le r$.

| $l$ | $r$ | $J$ | $B_0$ | $w_0$ | $X_0$ | $\Delta$ | $\lambda_0$ | $P_0$ | $h_0$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| .083 | .090 | .016 | .062 | .803 | 3.111 | .111 | .774 | .146 | .244 |
| .090 | .105 | .015 | .056 | .804 | 2.989 | .084 | .801 | .153 | .239 |
| .105 | .120 | .014 | .048 | .810 | 2.778 | .048 | .850 | .162 | .225 |
| .120 | .135 | .012 | .039 | .810 | 2.599 | .030 | .879 | .173 | .224 |
| .135 | .145 | .011 | .034 | .809 | 2.448 | .019 | .903 | .180 | .221 |
| .145 | .150 | .011 | .033 | .808 | 2.361 | .014 | .918 | .184 | .219 |

First $m_0\le m_*:=0.01/l$. By (8),
$$
 ab\le0.0025+0.005\left(\sqrt{(1-l)/l}-1+0.01/(4l^2)\right)\le J.
$$
Let $z_0=l(1-l)-0.005$. Then $a^2+b^2\ge z_0$ and
$$
 B_0^2<z_0/2,\qquad B_0^2(z_0-B_0^2)>J^2 .
$$
Since $a\ge b$, we have $b^2\le ab\le J<z_0/2$, so monotonicity of $u(z_0-u)$ up to $z_0/2$ gives $b\le B_0$. Therefore
$$
 w\ge1-r-(0.005+B_0^2)/l\ge w_0,\qquad
 X_0\ge\sqrt{w_0/l}.
$$

We next prove $\gamma-c_*\le\Delta$. Since $q\le m_0\sqrt{w/p}$,
$$
 2w-q\ge 2w_0-m_*X_0>0
$$
by monotonicity in $w\ge w_0\ge0.8$. The quadratic $q[2(\gamma-w)+q]$ is convex in $q$, so take the larger endpoint on $[0,m_0\sqrt{w/p}]$. At the upper endpoint it is nonincreasing in $w\ge0.8$. In fact the derivative has the sign of $m_0\sqrt{w/p}+\gamma-3w$ if $m_0>0$, which is negative since $m_0<0.121,\ p\ge0.083,\ \gamma\le1$. Set $w=w_0$ in this upper bound. With $w_0\le1-l$ and $X_0\ge\sqrt{w_0/p}\ge2$, we can then bound the expression above by
$$
 m_0^2 X_0(X_0-2)+2m_0 X_0(1-l-w_0).
$$
This follows by first replacing $1-p-w_0$ by $1-l-w_0$ and then increasing the square root. The displayed expression is nonnegative. Add $d_C\le0.01-lm_0$ from (7). The result is convex in $m_0$, so its maximum is at zero or $m_*$. Thus (10) gives the claimed bound by
$$
 \frac{\max\{0.01,\ m_* X_0[m_*(X_0-2)+2(1-l-w_0)]\}}{2w_0-m_* X_0}\le\Delta .
$$

On the span of $|00\rangle$ and $e$ the largest eigenvalue is bounded below by that of the two-by-two matrix with diagonal $l,\ 1-r-m_*-\Delta$ and off-diagonal $\sqrt{l w_0}$. Indeed use a nonnegative top eigenvector of the latter. Its largest eigenvalue is at least $\lambda_0$ in the table. Thus the larger eigenvalue maximum over both orientations in Section 2 satisfies $\lambda\ge\lambda_0$. From (4) at $p_*=r$ we have $P\le P_0,\ h\le P_0/\lambda_0^2\le h_0$. In all six rows,
$$
 \lambda_0(1-2r)-h_0(1+\lambda_0)(1+2P_0)>0.06.
$$
As in Section 3 this is a lower bound for the bracket in (5), using the decreasing function $(1+\lambda)/\lambda^2$. Hence $t<0.09$ and the first estimate of Section 2 applies. Each scalar check in this section is a rational comparison after squaring nonnegative quantities.

## 6. The interval from 0.15 to 0.96

Take $\chi=\sqrt p\,|00\rangle+v/\sqrt p$ in the orientation $a\ge b$. By (6) and (9),
$$
 \|W-\chi\chi^*\|_{\rm F}^2
 \le m_0^2+2b^2+4m_0G+(\gamma-w+2q)^2=:\mathcal E .
$$
In either interval below we have $a>0$ by (7). Since a positive rank-one approximation can capture at most the square of the largest positive eigenvalue, the $\lambda$ in Section 2 satisfies
$$
 \lambda^2\ge1-d-\mathcal E .
$$
We use
$$
 G\le \frac{d/2+b^2}{p}+(x-1)m_0,\qquad
 \gamma-w+2q\le\frac{d/2+b^2}{p}+(2x-1)m_0 . \tag{11}
$$
These follow from (7) and $q\le x m_0$.

For $0.15\le p\le0.6$ we have $m_0\le0.067,\ a^2+b^2\ge0.1225$. By (8) we obtain $ab\le0.01$, using
$$
 ab\le0.0025+0.005\max\{0,\sqrt{0.85/0.15}-1+0.01/(4\cdot0.15^2)\}.
$$
As in Section 5, $0.03^2(0.1225-0.03^2)>0.01^2$ gives $b\le0.03$. By Section 4,
$$
 x\le\sqrt{(1-p)/p}+0.01/(2p^2)\le2.61.
$$
Consequently (11) gives $G\le0.149,\ \gamma-w+2q\le0.324$. Thus $\mathcal E\le0.152$, yielding $\lambda\ge0.91$. Using (4) with $p_*=0.6$ gives $h\le(0.6+0.01/1.2)/0.91^2<4/5$, and Section 2 applies.

For $0.6\le p\le0.96$, use $m_0\le5d/3,\ a^2+b^2\ge0.0334,\ ab\le d/4$. Then $b\le1.4d$ since
$$
 (1.4)^2[0.0334-(1.4\cdot0.01)^2]>1/16 .
$$
The case $d=0$ follows from $a>0$. Now $x\le\sqrt{(1-p)/p}\le0.817$. Equation (11) yields $G\le0.87d,\ \gamma-w+2q\le1.93d$, hence $\mathcal E\le16.23 d^2$. Thus $1-\lambda\le0.59d$ by squaring. With $p_*=0.96$ in (4),
$$
 h\le(0.96+0.01/1.92)/(1-0.59\cdot0.01)^2\le0.98 .
$$
By (1) of the [sharp hyperplane bound](hyperplane-sharp.md) we have $y^2\le27t^2$ for $h\le0.98$, using the corresponding estimate for each range. Therefore $\|W-Q\|_{\rm F}\le\sqrt{28}\cdot0.59d<3.2d$ for $d>0$, with equality at zero in (2). As before we may need to transpose back.

## 7. Product expectation above 0.96

Here we need the unitary orbit in (2). All bounds obtained by selecting the larger of $a,b$ will be used on the corresponding block of the **original** $W$. Let $a_1=\|v\|,\ b_1=\|D\|_{\rm F}$ in that orientation, and denote by $w_1$ the $11,00$ vector of $W^\Gamma$. Then $\|w_1\|=b_1$. In this section $a=\max(a_1,b_1),\ b=\min(a_1,b_1)$. We have
$$
 m_0\le1.05d,\qquad a+b\le\sqrt{p(1-p)},\qquad ab\le d/4,\qquad a/p\le0.205 .
$$
Use (11) with $b^2\le ab$. This gives $G\le0.782d$ and $\gamma-w+2q\le0.782d$ in the orientation of the larger cross block. Therefore
$$
 \|E\|_{\rm F}^2+\|F\|_{\rm F}^2\le2m_0\cdot0.782d,\qquad
 \|C-C_0\|_{\rm F}\le0.782d ,
$$
where $C_0$ is $vv^*/p$ if $a=a_1$ and $(w_1 w_1^*)^\Gamma/p$ otherwise. If $a=0$, (7) gives $1-p\le d/(2p)$, so $\gamma\le0.782d$ and the same estimates follow from the elementary block bounds.

Define
$$
 k=p+a_1^2/p,\qquad
 \chi=\sqrt p\,|00\rangle+v/\sqrt p,\qquad
 \xi=\sqrt k\,|00\rangle+w_1/\sqrt k .
$$
Then $\|\chi\|^2=k$. Let $U_0$ rotate $|00\rangle$ into $\chi/\sqrt k$ in the plane of $|00\rangle,v$, acting as the identity elsewhere. If $v=0$ use the identity. Put
$$
 D_0=U_0(\xi\xi^*)^\Gamma U_0^* .
$$
The projector of weight $k$ at $00$ becomes $\chi\chi^*$. The cross term becomes precisely the $01,10$ block $D$ and its adjoint as $U_0$ fixes both subspaces. For the last term $S=(w_1 w_1^*)^\Gamma/k$, first leave it unrotated, defining $D_1=D_0-U_0 S U_0^*+S$. We have
$$
 \left\|C-\frac{vv^*}{p}-S\right\|_{\rm F}
 \le0.782d+b^2/p+a^2 b^2/(p^2 k)\le1.05d .
$$
Indeed the smaller term costs at most $b^2/p$, and changing the denominator from $p$ to $k$ costs $a_1^2 b_1^2/(p^2k)$. Thus
$$
 \|W-D_1\|_{\rm F}^2
 \le m_0^2+4m_0\cdot0.782d+(1.05d)^2\le(2.35d)^2 .
$$
The rotation satisfies $\|U_0-I\|_\infty=\sqrt{2-2\sqrt{p/k}}\le\sqrt2\,a_1/\sqrt{pk}$. Therefore
$$
 \|D_0-D_1\|_{\rm F}\le
 2\sqrt2\,a_1 b_1^2/(k\sqrt{pk})\le0.16d ,
$$
using $a_1 b_1\le d/4,\ b_1\le\sqrt{p(1-p)}\le0.2,\ p,k\ge0.96$.

Finally $0\le1-\|\xi\|^2$ and
$$
 1-\|\xi\|^2
 =1-p-(a^2+b^2)/p+a^2 b^2/(p^2 k)
 \le d/(2p)+d^2/(16p^3)\le0.53d
$$
by (7) and $a+b\le\sqrt{p(1-p)}$. Normalizing $D_0$ to $L=D_0/\|\xi\|^2$ changes its norm by at most $0.53d$ since partial transpose preserves Frobenius norm. We obtain $L\in\mathcal L$ with
$$
 \|W-L\|_{\rm F}\le(2.35+0.16+0.53)d\le3.2d .
$$
This proves Theorem 2, completing Theorem 1 and Corollary 3. The global rotation in this last step explains the distinction between the APPT and fixed-orientation claims.
