# A trace and Frobenius criterion for positive perturbations

**Yongxian Zhang** · AI-assisted proof draft. This note improves the sufficient rank thresholds in the [rank-restricted Schatten argument](en/rank.md). The new criterion itself does not impose a rank bound.

Fix local dimensions $2\le m\le n$. Let $X\succeq0$ be nonzero and define
$$
 B=\|X\|_{\rm F}^2,\quad L=\mathrm{Tr}\,X,\quad
 \epsilon=1-2/B,\qquad \Delta=\epsilon-1/L .
$$

**Theorem 1.** If $I+X$ is APPT, either row of the following table suffices for absolute separability.

| Upper bound on $\epsilon$ | Upper bound on $\Delta$ |
|---:|---:|
| $0.072$ | $0.005$ |
| $0.0325$ | $0.0112$ |

In both cases any trace-one block-positive operator pairing to zero in a given orientation must be a pure partial transpose in that orientation.

**Corollary 2.** With $K_j=\binom j2$ and $r=\max\{2\le j\le m:K_j\le k\}$, consider the two largest radii guaranteeing APPT and AS respectively for every $I+X$ with $X\succeq0,\ \mathrm{rank}\,X\le k$ and $\|X\|_q$ at most the radius. Those radii coincide in the following ranges, with values given by [the graph and moment formulas](en/rank.md#1-results).

* For $k\ge91$ they coincide for $1\le q\le2$. At $q=2$ the common value is $\sqrt{2r/(r-1)}$.
* For $k\ge1035$ they coincide for every $1\le q\le\infty$.

Both bounds are uniform in $m,n$. In particular the two-level APPT test for the high multiplicity $k<K_m$ also decides AS whenever $k\ge1035$.

## 1. An ordered supporting witness

Suppose an orientation admits a trace-one block-positive operator with nonpositive pairing. Maximize $-\mathrm{Tr}(WUXU^*)$ over such normalized block-positive $W$ without a pairing restriction and over all unitaries $U$. The maximum is attained by compactness and is at least one. Replace $X$ by the maximizing conjugate divided by this maximum. This can only decrease $\epsilon,\Delta$, and $I+X$ remains APPT by convexity. Thus
$$
 -\mathrm{Tr}(WX)=1 .
$$
At a maximizing pair $W,X$ commute, either by the first variation in $U$ or by spectral rearrangement. For any original equality witness when the maximum equals one, the given pair also maximizes, so the following argument covers every such witness.

Write $W_+,W_-$ for the positive and negative parts, both positive semidefinite. Set
$$
 z=\mathrm{Tr}\,W^2,\qquad d=1-z,\qquad v=\mathrm{Tr}\,W_-^2,\qquad
 \tau=\mathrm{Tr}(W_+ X),\qquad s=\mathrm{Tr}(W_-^2 X).
$$
Then $\mathrm{Tr}(W_- X)=1+\tau$. We claim
$$
 2v+s\le\sqrt z+\tau . \tag{1}
$$
Indeed local congruences of $W$ show that $W$ and $-WX$ have the same marginals, by differentiating $\mathrm{Tr}[(I+tD)W(I+tD)(I+X)]$ at zero for each Hermitian local $D$. For $R=W_- X$ both marginal increments over those of $W$ are therefore positive of trace $\tau$, being the marginals of $W_+X$. Write $D_S$ for the tensor product of square roots of the two marginals of $S$. By [the marginal inequalities](en/triangular.md) and [the tangent estimate](signed-margin.md#1-a-comparison-with-perturbed-marginals),
$$
 2v+s\le\mathrm{Tr}(D_W |W|)+\mathrm{Tr}[W(D_R-D_W)]\le\sqrt z+\tau.
$$
Only the analytic marginal comparison from the signed note is needed.

Cauchy–Schwarz gives $v\ge(1+\tau)^2/B$ and $s\ge(1+\tau)^2/L$. Thus
$$
 \sqrt z\ge(1-\Delta)(1+\tau)^2-\tau\ge1-\Delta .
$$
Since $z\le1$ this forces $\Delta\ge0$ and $\epsilon\ge0$. Also
$$
 \begin{aligned}
 \|X-2W_-\|_{\rm F}^2
 &=B-4(1+\tau)+4v\\
 &\le B-2-2/L-d
 =\frac{2\epsilon^2}{1-\epsilon}+2\Delta-d
 \le0.025-d . \tag{2}
 \end{aligned}
$$
Here (1) and $2\sqrt z\le2-d$ give the first bound. The last follows by substitution in either row.

## 2. Extracting the pure partial transpose

From $2v\ge2/B=1-\epsilon>3/4$ the [two-marginal purity estimate](en/frobenius.md#1-large-negative-part-implies-low-marginal-purities) bounds the purity of either marginal of $W$ by $\epsilon$. We show that one may write
$$
 W^\Gamma=\lambda Q+Y,\quad Q=\psi\psi^*,\quad Y\psi=0,\quad
 t=1-\lambda,\quad y=\|Y\|_{\rm F},\quad
 t\le0.013,\quad y\le(17/4)t . \tag{3}
$$

In the first row, $d\le2\Delta\le0.01$. Since $\|W_-\|_{\rm F}^2\ge(1-\epsilon)/2$, the maximum product expectation is at most $\|W_+\|_{\rm F}<0.96$. Thus the [purity stability theorem](uniform-purity.md#1-a-stability-statement-and-its-consequences) gives an approximation by a pure projector or a pure partial transpose within $3.2d$. The nonzero negative part excludes a pure projector since its distance is at least $\sqrt v$. Taking the largest eigenvalue of $W^\Gamma$ yields $t\le3.2d\le0.032$.

In the second row, $z\ge0.9888^2$. Let $s_0$ be the sum of cubes of the positive eigenvalues of $W,W^\Gamma$ together, and $\lambda$ their maximum. By [the cubic estimate](en/frobenius.md#2-extracting-a-pure-direction-from-a-cubic-inequality),
$$
 s_0\ge(3z-1)/2-2\epsilon^{3/2}>0.9548,\qquad
 \lambda\ge\frac32-\frac{1/2+2\cdot0.0325^{3/2}}{0.9888^2}
                        -\frac{0.065}{0.9548}>0.9085.
$$
These comparisons also follow using $2\cdot0.0325^{3/2}<0.01172$. Since $\lambda^2+v>1$, the eigenvalue occurs in $W^\Gamma$. Hence $t\le0.0915$.

In both cases the marginal of $(W^\Gamma)^2$ is bounded above by that of $W^\Gamma$ and below by $\lambda^2$ times the respective marginal of $Q$. Thus the marginal purity $d_\psi$ of $Q$ is at most $\epsilon/\lambda^4$, and its largest squared Schmidt coefficient is at most $\sqrt{d_\psi}<4/5$. By the [hyperplane bound](hyperplane-sharp.md), $y\le(17/4)t$. Hence
$$
 0.0224\ge 2\Delta\ge d=2t-t^2-y^2\ge 2t-(305/16)t^2 .
$$
The last quadratic is concave and exceeds $0.0224$ at both $0.013$ and $0.0915$. Thus $t<0.013$ as required. In particular $d\ge1.75t$ and $d_\psi\le0.072/0.987^4<0.076$.

## 3. Using the actual APPT test

Set $M=Q^\Gamma$. Since $Y$ is nonnegative on product vectors orthogonal to $\psi$, the [diagonal projection argument](en/frobenius.md#4-preserving-diagonal-terms-in-the-orthogonal-complement) gives
$$
 \mathrm{Tr}(Y^\Gamma |M|)\ge-d_\psi^{3/2}y\ge-0.021y .
$$
The absolute value map is Frobenius nonexpansive on Hermitian matrices, by expanding in the two spectral bases. In particular $\||W|-\lambda |M|\|_{\rm F}\le y$. As $\mathrm{Tr}(Y^\Gamma W)=y^2$,
$$
 \mathrm{Tr}(Y^\Gamma 2W_-)\ge-0.021y-2y^2 .
$$
By (2), (3) and $\mathrm{Tr}[M(I+X)]\ge0$,
$$
 0=\mathrm{Tr}[W(I+X)]\ge
 t-y\left(0.021+2y+\sqrt{0.025-d}\right).
$$
But $2y\le(8.5/1.75)d\le5d$ and
$$
 5d+\sqrt{0.025-d}\le0.175
$$
by completing the square in $\sqrt{0.025-d}$. Since $(17/4)(0.021+0.175)<1$, this forces $t=0$, and $W=M$ is a pure partial transpose. If we had scaled by a maximum larger than one, its pairing with the original APPT operator in the maximizing orientation would be negative, a contradiction. This proves Theorem 1 and the assertion about all equality witnesses.

## 4. Application to rank limits

If $k\ge K_m$ the [full moment theorem](en/moments.md) already gives both sharp radii, so assume $k<K_m$ and $K_r\le k<K_{r+1}$. In particular $m\ge r+1$. At the sharp PPT radius every allowed $I+X$ is APPT.

At $q=2$ the [PPT radius formula](en/rank.md#2-duality-and-graphs) gives
$$
 B\le2r/(r-1),\qquad L\le\sqrt{k B}\le\sqrt{r(r+2)}\le r+1 .
$$
Hence $\epsilon\le1/r$ and $\Delta\le1/[r(r+1)]$. For $r\ge14$ we may use the first row of Theorem 1. The same equality argument as in [the rank proof](en/rank.md#4-equality-and-splitting-a-mass) classifies all maximizers of the first $k$ negative squares for these ranks. Indeed the perturbation formed from their magnitudes pairs to zero, so Theorem 1 forces a pure partial transpose. The graph classification then applies unchanged. For $1\le q<2$ use [the interpolation argument](en/rank.md#3-from-all-magnitudes-to-the-first-k) between the exponent $p=2$ and the switch exponent $p_r$, and the full moment theorem above that switch, where $1/p+1/q=1$. Since $K_{14}=91$, this proves the first range in the corollary.

For $2\le q\le\infty$, let $R$ denote the sharp PPT radius. Any simple graph on $r+1$ vertices with $k$ edges and adjacency spectral radius $\Lambda$ gives
$$
 R\le 2k^{1/q}/\Lambda,\qquad
 B\le k^{1-2/q}R^2\le4k/\Lambda^2,\qquad L\le 2k/\Lambda .
$$
In fact choose the unit nonnegative Perron vector as Schmidt coefficients, and place equal perturbations on the antisymmetric directions associated with the edges. The pairing with the pure partial transpose is zero at amplitude $2/\Lambda$. Increasing it violates PPT. The norm comparisons now follow by Hölder. In particular $L\le r+1$ by the Rayleigh quotient of the constant vector.

Use a clique on $r$ vertices and attach one more vertex by $s=k-K_r$ edges. Put $a=r-1$ and $x=s/r$. The Rayleigh quotient at $(1,\ldots,1,x)$ gives
$$
 \Lambda\ge\frac{r(r-1)+2s x}{r+x^2}\ge a+x^2 .
$$
Consequently
$$
 B\le \frac{2(a+1)(a+2x)}{(a+x^2)^2}
 \le 2+\frac3a+\frac{2}{3a^2}=:B_a .
$$
For the second inequality expand
$$
 (1+3/(2a))(a+x^2)^2-(a+1)(a+2x)
 =2a(x-1/2)^2+3x^2-2x+(1+3/(2a))x^4\ge-1/3 .
$$
For $a\ge45$ we obtain
$$
 \epsilon\le 1-2/B_a=\frac{9a+2}{6a^2+9a+2}\le0.0325,\qquad
 \Delta\le\frac{3a^2+11a+2}{(a+2)(6a^2+9a+2)}\le0.0112 .
$$
Both rational functions decrease there by differentiation. Thus the second row of Theorem 1 applies. Since $K_{46}=1035$, this proves Corollary 2.
