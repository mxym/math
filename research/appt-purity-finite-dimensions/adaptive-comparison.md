# A quadratic Frobenius factor in the linear comparison

**Yongxian Zhang** · AI-assisted research draft. We use the [Gaussian block construction](linear-comparison.md) on both factors, choosing the rows one at a time. The cost of the choices is controlled by a log determinant. The exponent of the Frobenius factor decreases from five to two. A consequence is a polynomial rank bound for a uniform approximation of block-positive operators.

We work in any finite complex bipartite dimensions. Write $\|\cdot\|,\|\cdot\|_{\rm F},\|\cdot\|_1$ for operator, Frobenius and trace norm, respectively, and $H_T=\mathrm{Tr}_B T,\ K_T=\mathrm{Tr}_A T$. The partial transpose $\Gamma$ is on the first factor. Transposing the other factor gives the same operator norm after partial transpose.

**Theorem 1.** Suppose $X=X^*$, $s>0$, $\lambda_{\max}(X^\Gamma)\le s$. For every trace-one block-positive $W$,
$$
 \boxed{\qquad \mathrm{Tr}(WX)\le s+38\,\frac{\|X\|_{\rm F}^2}{s^2}\|X\| .\qquad} \tag{1}
$$
In particular if $I-X$ is PPT, adding $38\|X\|_{\rm F}^2\|X\|$ times the identity gives a separable operator. For APPT input this yields absolute separability. The bound allows either sign of each eigenvalue of $X$.

## 1. One group of rows

We normalize $s=1$ and state a reduction for a Hermitian $T\preceq I$ with $\|T\|_{\rm F}\le C$, $\|T^\Gamma\|\le b$, where $C\ge1,\ 0<b\le1/20$. Put
$$
 r=\lfloor 1/(5b)\rfloor,\qquad \rho=7/3 .
$$
For a group of $p\le r$ orthonormal first-factor directions write
$$
 T=\begin{pmatrix}G&J^*\\J&F\end{pmatrix},\quad
 L=J(I-G)^{-1}J^*,\qquad Z=F+L .
$$
The empty group gives $L=0,\ Z=T$. Use subscripts 0 and 1 for compressions to the selected group and its complement. For any block-positive $Y$,
$$
 \begin{aligned}
 \mathrm{Tr}(YT)&\le\mathrm{Tr}\,Y_0+\mathrm{Tr}(Y_1 Z)
                   +\rho\,\mathrm{Tr}(H_{Y_1} H_L)+3Cb\,\mathrm{Tr}\,Y_1,\\
 Z&\preceq I,\qquad \|Z\|_{\rm F}\le C,\qquad
 \|Z^\Gamma\|\le 5b/4,\qquad \|K_L\|\le b/4 . \tag{2}
 \end{aligned}
$$
Here and below empty complements terminate the argument with no remaining cost.

Indeed $\|G\|\le rb\le1/5$ by the block bounds. Apply [the Gaussian construction, (2)–(10)](linear-comparison.md#1-a-rectangular-block-transposition-estimate) with $d\ge4/5$. In its (4) one can use $c=3/5,\ D=7/5$ because in a basis starting with $u$ the deviation of $B_u$ from $I$ is the sum of the other $p-1$ compressions minus $p$ times the compression at $u$. Each has norm at most $b$. In (6) there keep the pairing with $H_L$ before taking an operator norm. This gives the factor $D/c=\rho$ and requires no particular choice of group. In (9) there $1+b+\sqrt{p(p+1)}b\le 3/2$, so (10) costs at most $3Cb$ at trace one. The bounds for $Z$ follow from the Schur complement, the [Frobenius contraction](square-comparison.md#2-a-contraction-for-eliminating-rows), and $\|K_L\|\le rb^2/(1-rb)\le b/4$ as in the last section of the Gaussian construction.

## 2. Choosing the group

**Lemma 2.** There is a group of at most $r$ directions such that
$$
 \rho H_L+H_{Z^2}\preceq 12 C^2 b I . \tag{3}
$$

Start with no directions. Whenever (3) fails, choose a unit vector of the remaining first factor on which the left side exceeds the bound, and append it to the group. We show that $n=r+1$ such choices are impossible. For this argument only, suppose they have been made, and use the chosen vectors in order as the first $n$ basis vectors. The original compression $G_*$ to these directions has $\|G_*\|\le nb\le a=1/4$. Write $J_*$ for the original rectangle from these directions to the rest.

Use $L_i,Z_i$ for the matrices $L,Z$ just **before** choice $i$. On the remaining space starting at $i$ put
$$
 Z_i=\begin{pmatrix}D_i&B_i^*\\ B_i&F_i\end{pmatrix},
 \qquad \ell_i=\mathrm{Tr}[(L_i)_{ii}] .
$$
The first block denotes one local direction tensored with the entire second space. By successive Schur complementation,
$$
 Z_{i+1}=F_i+B_i(I-D_i)^{-1}B_i^* .
$$
The updates of $L_i$ are the same positive increments added to its remaining compression. This follows by factoring $I-T$ in the eliminated variables or by completing the square in them. All inverses in the first $n$ steps exist since $I-G_*\succeq (1-a)I$. In particular $-a I\preceq D_i\preceq a I$, since the pivot $I-D_i$ is at most the original diagonal block of $I-G_*$ and at least $(1-a)I$ by minimizing its quadratic form over the previous variables.

Put $g(D)=-\log(I-D)-D$ by functional calculus. The determinant of $I-G_*$ is the product of the determinants of the pivots $I-D_i$. Since $D_i=T_{ii}+(L_i)_{ii}$ we obtain
$$
 \sum_{i=1}^n\big(\mathrm{Tr}\,g(D_i)+\ell_i\big)=\mathrm{Tr}\,g(G_*) .
$$
For $|x|\le a$ we have $x^2/[2(1+a)]\le g(x)\le x^2/[2(1-a)]$ by integration of $x/(1-x)$. Thus
$$
 \sum_i\left(\frac{\|D_i\|_{\rm F}^2}{2(1+a)}+\ell_i\right)
 \le\frac{\|G_*\|_{\rm F}^2}{2(1-a)} . \tag{4}
$$

Now sum the traces of the increments $B_i(I-D_i)^{-1}B_i^*$. On rows among the chosen $n$, they add up to $\sum_i\ell_i$. On the remaining rows they add up to $\mathrm{Tr}[J_*(I-G_*)^{-1}J_*^*]$. Hence
$$
 \sum_i\|B_i\|_{\rm F}^2
 \le(1+a)\left(\sum_i\ell_i+\frac{\|J_*\|_{\rm F}^2}{1-a}\right).
$$
For the selected direction $i$ the tested quantity is exactly $\rho\ell_i+\|D_i\|_{\rm F}^2+\|B_i\|_{\rm F}^2$. Since $\rho\ge1+a$, (4) gives
$$
 \begin{aligned}
 \sum_i\big(\rho\ell_i+\|D_i\|_{\rm F}^2+\|B_i\|_{\rm F}^2\big)
 &\le \frac{\rho+1+a}{2(1-a)}\|G_*\|_{\rm F}^2
                  +\frac{1+a}{1-a}\|J_*\|_{\rm F}^2\\
 &\le\frac{43}{18} C^2 .
 \end{aligned}
$$
But the sum would exceed $12 n C^2 b>(12/5)C^2$. This contradiction proves the lemma.

## 3. A two-marginal bound for the square

**Lemma 3.** If $A\succeq0$ and $U$ is block positive of trace one, then
$$
 \big|\mathrm{Tr}[U(A^\Gamma)^2]\big|\le\|H_A\|\,\|K_A\| . \tag{5}
$$

Write $A=\sum_l v_l v_l^*$, with coefficient matrices $(X_l)_{\alpha i}=(v_l)_{i\alpha}$. Then $H_A^T=\sum X_l^*X_l$, $K_A=\sum X_l X_l^*$, and multiplication of blocks gives
$$
 (A^\Gamma)^2=\sum_{l,m} R_{lm}\otimes S_{lm},
 \qquad R_{lm}=X_l^* X_m,\qquad S_{lm}=X_l X_m^* .
$$
The pairs with indices $(l,m)$ and $(m,l)$ are adjoints. Writing $\mathrm{Re}\,R=(R+R^*)/2$ and $\mathrm{Im}\,R=(R-R^*)/(2\mathrm i)$, the sum is unchanged upon replacing each term by $\mathrm{Re}\,R\otimes\mathrm{Re}\,S-\mathrm{Im}\,R\otimes\mathrm{Im}\,S$. For Hermitian $E,F$,
$$
 2|\mathrm{Tr}[U(E\otimes F)]|\le\mathrm{Tr}(H_U E^2)+\mathrm{Tr}(K_U F^2)
$$
by pairing $U$ with $(E\otimes I\pm I\otimes F)^2$, diagonal in a product basis. The sum of the squares of all the real and imaginary parts in the first factor is
$$
 \sum_{l,m}R_{lm}^*R_{lm}=\sum_m X_m^* K_A X_m\preceq\|K_A\|H_A^T .
$$
The corresponding sum in the second is at most $\|H_A\|K_A$. Both marginals of $U$ have trace one, proving (5).

For $Z\preceq I$, $\|Z\|_{\rm F}\le C$, $\|Z^\Gamma\|\le e$, put $D=I-\sqrt{I-Z}$ and $A=D^2$. The scalar formula gives $A\preceq Z^2$ and $A\preceq|Z|$. In particular $\|A\|_{\rm F}\le C$. Since $2D^\Gamma=Z^\Gamma+A^\Gamma$, (5) and $\|U\|_{\rm F}\le1$ imply
$$
 \mathrm{Tr}[U(D^\Gamma)^2]\le
 \frac{3 e C+\|H_{Z^2}\|\,\|K_{Z^2}\|}{4}. \tag{6}
$$
Indeed each of $(Z^\Gamma)^2,Z^\Gamma A^\Gamma,A^\Gamma Z^\Gamma$ has Frobenius norm at most $eC$.

## 4. Applying the construction on both factors

It is enough to prove (1) for $s=1$, $C=\|X\|_{\rm F}\ge1$, $b=\|X\|>0$. The smaller Frobenius norms follow by Cauchy–Schwarz. First suppose $x=C^2 b\le1/25$.

Start with $T=X^\Gamma,\ Y=W^\Gamma$. Apply Lemma 2 and (2) on the first factor. Denote the residual by $T'$. Then
$$
 \|H_{(T')^2}\|\le12x,\quad \|T'\|_{\rm F}\le C,\quad
 T'\preceq I,\quad\|(T')^\Gamma\|\le b'=5b/4\le1/20 .
$$
Apply Lemma 2 and (2) to $T'$ on the second factor, using $b'$ and the remaining compression of $Y$. Denote the final residual by $Z=F+L$, with $F$ the compression of $T'$. We obtain
$$
 \rho K_L+K_{Z^2}\preceq15x I,\quad \|H_L\|\le b'/4,\quad
 \|Z^\Gamma\|\le e=25b/16,\quad \|Z\|_{\rm F}\le C,\quad Z\preceq I .
$$
The bound $\|L\|\le1+C$ follows from $L\preceq I-F$. Also $H_{F^2}\preceq H_{(T')^2}$ since $F$ is a local compression on the second side. Thus
$$
 \begin{aligned}
 \sqrt{\|H_{Z^2}\|}&\le\sqrt{\|H_{F^2}\|}+\sqrt{\|H_{L^2}\|}\\
 &\le \sqrt{12x}+\sqrt{(1+C)5b/16}\le\sqrt{19x} .
 \end{aligned}
$$
The first inequality is the triangle inequality for the Frobenius norms of block rows in any first-factor direction.

For a normalization $Y'$ of the last compression, use [the square root test](square-comparison.md#1-a-single-square-root) with the Gaussian on the first factor. Before bounding its final terms, that test and (6) give
$$
 \begin{aligned}
 \mathrm{Tr}(Y' Z)&\le1+\mathrm{Tr}(K_{Y'} K_{Z^2})
   +\mathrm{Tr}[(Y')^\Gamma(D^\Gamma)^2]\\
 &\le 1+\mathrm{Tr}(K_{Y'} K_{Z^2})+\frac{3eC+285x^2}{4}.
 \end{aligned}
$$
Now restore the trace of that compression. A zero-trace compression is zero and incurs no cost. Its $K_{Z^2}$ term combines with the $\rho K_L$ term in the second use of (2), costing at most $15x$. The corresponding first use costs at most $12x$ by (3). The two $3Cb$ terms together cost at most $3C(b+b')$. The compression traces in the main terms sum to one, and each trace multiplying an error term is at most one. Hence
$$
 \mathrm{Tr}(WX)\le1+27x+3C(b+b')+\frac{3eC+285x^2}{4}
 \le 1+\left(27+\frac{27}{4}+\frac{75}{64}+\frac{285}{100}\right)x
 <1+38x .
$$

If $x>1/25$, choose $a=(25x)^{1/3}>1$. Then $X/a$ still satisfies the partial transpose bound and its product of squared Frobenius and operator norms is $1/25$. Thus $\mathrm{Tr}(WX)\le a+38x/a^2$, also valid if $C/a<1$. The function $u+38x/u^2$ is decreasing on $[1,a]$, proving (1). Scaling by $s$ completes the general case. Duality with block positivity proves the two separability assertions.

## 5. Uniform approximation with polynomial rank

**Corollary 4.** Let $W$ be block positive of trace one. For $0<\epsilon\le1$ there are $Q\succeq0$ with $\mathrm{Tr}\,Q\le1$ and Hermitian $R,E$ such that
$$
 W=Q^\Gamma+R+E,\qquad
 \|R\|_1\le38\epsilon^{-2},\qquad \|E\|_{\rm F}\le\epsilon . \tag{7}
$$
Moreover there is a decomposition $W=Q^\Gamma+R_0+E_0$ with the same $Q$ and
$$
 \mathrm{rank}\,R_0\le\lceil361\epsilon^{-6}\rceil,\qquad
 \|R_0\|_{\rm F}\le 2,\qquad \|E_0\|_{\rm F}\le2\epsilon . \tag{8}
$$
Thus the [finite rank approximation](gaussian-witness.md#1-三个结论) has an explicit dimension-independent polynomial bound. The rank bound concerns the correction, with no rank restriction on $Q$.

Indeed for any nonzero Hermitian $X$ set $s=\max(\lambda_{\max}(X^\Gamma),\epsilon\|X\|_{\rm F})$ in (1). Then
$$
 \mathrm{Tr}(WX)\le\max(0,\lambda_{\max}(X^\Gamma))
               +38\epsilon^{-2}\|X\|+\epsilon\|X\|_{\rm F}.
$$
The right side is the support function of the compact convex sum of the three sets in (7). Separation proves (7). We can take $R$ to have Frobenius norm at most two. In fact replace it by the spectral soft threshold of $W-Q^\Gamma$ at the least nonnegative cutoff giving trace norm at most $38\epsilon^{-2}$. This is the nearest point in Frobenius norm in that trace norm ball, by diagonalizing in the same basis and projecting the vector of absolute eigenvalues onto the nonnegative simplex with the given sum bound. Hence the residual does not grow and $\|R\|_{\rm F}\le\|W-Q^\Gamma\|_{\rm F}\le2$.

Keep the $k=\lceil361\epsilon^{-6}\rceil$ largest singular values of this $R$ with their original signs to form $R_0$, or keep all if fewer. If $u$ is the largest omitted singular value, the omitted squared sum is at most
$$
 u(\|R\|_1-ku)\le\|R\|_1^2/(4k)\le\epsilon^2 .
$$
With a zero tail the same estimate holds. Adding the tail to $E$ proves (8).
