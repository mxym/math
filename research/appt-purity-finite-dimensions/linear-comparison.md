# A dimension-independent error linear in the operator norm

**Yongxian Zhang** · AI-assisted research draft. This improves the $b^{2/3}$ rate of the [signed comparison](quantitative-flat.md#5-a-signed-bound-for-arbitrary-frobenius-norms). The two tools are a covariance calculation on product vectors and the [square root and Schur estimates](square-comparison.md). Complex finite-dimensional bipartite spaces of arbitrary sizes are allowed.

Let $\Gamma$ denote transposition of the first factor. Use $\|\cdot\|$ for the operator norm, $\|\cdot\|_{\rm F}$ for Frobenius norm and $H_S=\mathrm{Tr}_B S,\ K_S=\mathrm{Tr}_A S$ for the marginals.

**Theorem 1.** Suppose $X=X^*$, $s>0$, $\lambda_{\max}(X^\Gamma)\le s$, and $C=\max(1,\|X\|_{\rm F}/s)$. Then for every block-positive $W$ of trace one
$$
 \mathrm{Tr}(WX)\le s+42 C^5\|X\| . \tag{1}
$$
In particular, if $I-X$ is PPT, the addition of $42\max(1,\|X\|_{\rm F})^5\|X\|$ times the identity suffices for separability. If $I-X$ is APPT the resulting operator is absolutely separable. No sign restriction is placed on $X$ itself.

## 1. A rectangular block transposition estimate

By scaling we take $s=1$. Write $b=\|X\|$. The cases $b=0$ and $b>1/8$ follow from $\mathrm{Tr}(WX)\le\|W\|_{\rm F}\|X\|_{\rm F}\le C$, treating zero directly. Suppose $0<b\le1/8$.

Let $r=\lfloor1/(4b)\rfloor$. Split the first factor into the $p=\min(r,\dim A)$ leading eigenvectors of $H_{T^2}$ for $T=X^\Gamma$ and their orthogonal complement, writing
$$
 T=\begin{pmatrix}G&J^*\\ J&F\end{pmatrix},\quad
 Y=W^\Gamma=\begin{pmatrix}Y_0&U^*\\U&Y_1\end{pmatrix},\qquad
 R=(I-G)^{-1},\quad V=JR,\quad L=JRJ^*,\quad Z=F+L .
$$
Use conjugate coordinates for $X$. The matrices $Y_0,Y_1$ are block positive. Since $\|G\|\le rb$ by the individual block bounds,
$$
 0\prec R\preceq I/d,\qquad
 d=1-rb\ge3/4,\qquad Z\preceq I.
$$

For a rectangular matrix $B=(B_{i\alpha})$ of blocks acting on the second factor, let $\mathcal R(B)$ exchange the row and column block indices without transposing the individual blocks. We have $\|\mathcal R(J)\|,\|\mathcal R(G)\|\le b$ by compression of $X$. We claim
$$
 \|\mathcal R(V)\|\le b/d . \tag{2}
$$
Indeed $\|\mathcal R(VG)\|\le p b\|\mathcal R(V)\|$. To prove this, pair against vectors $(z_\beta)$ and $(x_i)$ of the appropriate sizes and apply Cauchy–Schwarz to
$$
 \sum_{\beta,\alpha,i}
 \langle V_{i\alpha}^* z_\beta,G_{\alpha\beta}x_i\rangle .
$$
The first squared-norm sum is at most $p\|\mathcal R(V)\|^2\sum_\beta\|z_\beta\|^2$, using a block row for each $\alpha$. For the second, fix $\alpha$ and use the block column of $\mathcal R(G)$ with that index to bound $\sum_\beta\|G_{\alpha\beta}x_i\|^2\le b^2\|x_i\|^2$. This gives the claim by $V=J+VG$.

## 2. A covariance computation for a block column

Take a positive definite $B$ on the second factor and a list of operators $V_i$ there. For a standard circular complex Gaussian $g$ let
$$
 f=B^{1/2}g,\qquad D_i=B^{-1/2}V_i B^{1/2},\qquad
 a_i=g^*D_i g-\mathrm{Tr}\,D_i,\qquad v_i=a_i f.
$$
In particular $v=(v_i)$ is a product vector. Wick pairing gives
$$
 \begin{aligned}
 \mathbb E\,ff^*&=B,\\
 \mathbb E\,v_i f^*&=V_i B,\\
 \mathbb E\,v_i v_j^*
  &= V_i B V_j^*+\mathrm{Tr}(D_i D_j^*) B+B V_j^*B^{-1}V_i B . \tag{3}
 \end{aligned}
$$
Indeed, in $\mathbb E\,a_i\bar a_j gg^*$ the centering excludes terms contracting either of the coordinates $g^*D_i g$ or $g^*D_j^*g$ internally. The remaining permutations give $D_iD_j^*$, $\mathrm{Tr}(D_iD_j^*)I$ and $D_j^*D_i$. Multiplication by $B^{1/2}$ on both sides yields the stated order of the matrices.

Now take the uniform measure on unit vectors $u$ of the first group with total mass $p$. Let $E_u f=u\otimes f$ and choose
$$
 B=B_u=I+K_G-(p+1)E_u^*G E_u,\qquad
 V_i=V_i(u)=\sum_\alpha u_\alpha V_{i\alpha}.
$$
The first two Haar moments as in [the integral decomposition](quantitative-flat.md#3-the-cross-terms) give
$$
 \int E_u B_u E_u^*\,d\mu=I-G,\qquad
 cI\preceq B_u\preceq D I,\qquad
 c=1-(2r+1)b\ge3/8,\quad D=1+(2r+1)b\le13/8 . \tag{4}
$$
The vector $(u,-a)\otimes f$ is a product vector on the original space, with entries in the two groups $E_u f$ and $-v$. On averaging its outer product, the upper block is $I-G$ and the lower left block is $-V(I-G)=-J$. The first contribution of (3) to the lower block integrates to $V(I-G)V^*=L$. The other two give
$$
 \begin{aligned}
 B_1&=\int [\mathrm{Tr}(D_i D_j^*)]_{ij}\otimes B_u\,d\mu,\\
 B_2&=\int [B_u V_j(u)^* B_u^{-1} V_i(u)B_u]_{ij}\,d\mu .
 \end{aligned}
$$
These formulas remain valid with the lower blocks empty. The integrated product test on $Y$ therefore gives
$$
 \mathrm{Tr}(WX)=\mathrm{Tr}(YT)\le
 \mathrm{Tr}\,Y_0+\mathrm{Tr}[Y_1(Z+B_1+B_2)]. \tag{5}
$$

## 3. Estimating the two additional terms

Normalize $Y_1$ to a trace-one block-positive operator $Y'$ when it is nonzero. The [block norm bound](en/triangular.md#1-local-marginals) implies $\|Y'\|_{\rm F}\le1$. A zero trace would force $Y_1=0$ and (5) would suffice.

For the first term,
$$
 \mathrm{Tr}(Y' B_1)\le (D/c)\,\|H_L\|\le\frac{D C^2}{c d(r+1)}. \tag{6}
$$
Indeed $[\mathrm{Tr}(D_iD_j^*)]$ is positive semidefinite and dominated by
$c^{-1}[\mathrm{Tr}(V_i(u)B_u V_j(u)^*)]$ by Gram comparison. Each replacement, including $B_u$ by $D I$ in the second tensor factor, increases the pairing with $Y'$ since the differences are separable. The latter Gram matrix before multiplication by $c^{-1}$ integrates to $H_L$. Finally $L\preceq JJ^*/d$, with $JJ^*+F^2$ the compression of $T^2$ to the remaining group. This gives $\|H_L\|\le C^2/[d(r+1)]$ by the choice of group.

For the other term write $S_u$ for the horizontal concatenation of $V_i(u)$. Then
$$
 \|S_u\|\le b/d,\qquad
 \int S_u^*S_u\,d\mu=\mathcal R(V)^*\mathcal R(V) .
$$
Both follow by contracting the rows of $\mathcal R(V)$ against $\bar u$ and using (2). Set
$$
 N_u=B_u^{-1/2}S_u(I\otimes B_u),\qquad B_2^\Gamma=\int N_u^*N_u\,d\mu\succeq0.
$$
Its trace is bounded by
$$
 \mathrm{Tr}(B_2^\Gamma)
 \le(D/c)\int\sum_i\mathrm{Tr}[V_i(u)B_u V_i(u)^*]\,d\mu
 =(D/c)\,\mathrm{Tr}\,L\le\frac{D C^2}{2cd}, \tag{7}
$$
using $B_u^2\preceq D B_u$ and $\|J\|_{\rm F}^2\le C^2/2$.

For its operator norm we center $B_u$ at $\bar B=I-K_G/p$. The first two moments of $u$ yield
$$
 \int(B_u-\bar B)^2\,d\mu
 =(p+1)(K_{G^2}-K_G^2/p)\preceq p(p+1)b^2 I. \tag{8}
$$
In fact $\int(E_u^*G E_u)^2\,d\mu=(K_G^2+K_{G^2})/(p+1)$. The partial trace $K_{G^2}$ is the sum of $G_{\alpha\beta}^*G_{\alpha\beta}$ over both indices, hence at most $p b^2 I$ by the block columns of $\mathcal R(G)$. Also $\|\bar B\|\le1+b$.

For a unit vector $x$, use the triangle inequality in the space of square integrable vectors to get
$$
 \begin{aligned}
 \sqrt{c\,x^*B_2^\Gamma x}
 &\le\left(\int\|S_u(I\otimes\bar B)x\|^2\,d\mu\right)^{1/2}
   +\frac{b}{d}\left(\int\|(I\otimes(B_u-\bar B))x\|^2\,d\mu\right)^{1/2}\\
 &\le\frac b d\big(1+b+\sqrt{p(p+1)}\,b\big)\le\frac{3b}{2d} .
 \end{aligned} \tag{9}
$$
For the constant part it is important to use the integral of $S_u^*S_u$ in place of its pointwise bound. Since $\Gamma$ preserves Frobenius norm, (7)–(9) give
$$
 \mathrm{Tr}(Y'B_2)\le\|B_2^\Gamma\|_{\rm F}
 \le\sqrt{\mathrm{Tr}(B_2^\Gamma)\|B_2^\Gamma\|}
 \le\frac{3b C}{2cd}\sqrt{\frac D{2d}} . \tag{10}
$$

## 4. The residual matrix

The [Schur contraction](square-comparison.md#2-a-contraction-for-eliminating-rows) uses only $T\preceq I$ and $I-G\succ0$, so $\|Z\|_{\rm F}\le C$. As $Z=[F\ \ J]\binom{I}{RJ^*}$ we have
$$
 \|H_{Z^2}\|\le\delta=\left(1+\frac{C^2}{2d^2}\right)\frac{C^2}{r+1}.
$$
Also $\|K_{JJ^*}\|\le rb^2$ by summing the block row bounds for $\mathcal R(J)$. Thus the [partial transpose bound for positive matrices](quantitative-flat.md#1-a-second-moment-test-used-twice) gives $\|L^\Gamma\|\le\|K_L\|\le rb^2/d$ and
$$
 \|Z^\Gamma\|\le b+rb^2/d\le4b/3.
$$
The [square root estimate](square-comparison.md#1-a-single-square-root) implies
$$
 \mathrm{Tr}(Y' Z)\le1+(1+C/2)\delta+2bC/3.
$$
Use $(r+1)^{-1}\le4b$, $d\ge3/4$, $c\ge3/8$, $D\le13/8$ and $C\ge1$. The last two terms are at most $12 C^5 b$ in total. Equations (6) and (10) cost at most $24 C^2 b$ and $6Cb$, respectively. Inserting into (5) and using $\mathrm{Tr}\,Y_0+\mathrm{Tr}\,Y_1=1$ proves (1). Rescale by $s$ and apply cone duality for the two consequences.

The estimate gives a one-sided comparison. For $I-X$ itself near a singular partial transpose, a separate argument is still needed to certify separability without extra noise.
