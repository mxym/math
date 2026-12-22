# Two upper deviations in arbitrary dimensions

**Yongxian Zhang** · AI-assisted research draft with a finite coefficient calculation. The argument is open to independent review. It concerns a special case of [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum).

For a block-positive operator $W$, let $M\ge N$ be the two largest absolute values of negative eigenvalues, padded with zeros. Block positivity means that $W$ is Hermitian and nonnegative on every product vector.

**Theorem 1.** On every finite complex bipartite space,
$$
 M^2+N^2\le(\mathrm{Tr}\,W)^2/4 . \tag{1}
$$
If $N>0$ and equality holds, the two orthonormal negative eigenvectors can be written, after local unitaries and phases, as
$$
 (|12\rangle-|21\rangle)/\sqrt2,\qquad
 (|13\rangle-|31\rangle)/\sqrt2 . \tag{2}
$$

**Theorem 2.** For local dimensions at least three, orthonormal $x,y$ and $\alpha,\beta\ge0$,
$$
 I+\alpha xx^*+\beta yy^*\ \text{is APPT}
 \quad\Longleftrightarrow\quad \alpha^2+\beta^2\le4
 \quad\Longleftrightarrow\quad I+\alpha xx^*+\beta yy^*\ \text{is AS}.
$$
We use unnormalized positive operators. APPT means that the partial transpose stays positive semidefinite under all global unitary changes of the original operator. AS means separability under all such changes.

## 1. Maximization and row scaling

For the blocks in any local row basis let $d_i=\mathrm{Tr}\,W_{ii}$. Then $W_{ii}\succeq0$ and
$$
 \|W_{ij}\|_1\le\sqrt{d_i d_j}.
$$
Indeed $|v^*W_{ij}v|\le\sqrt{(v^*W_{ii}v)(v^*W_{jj}v)}$. Sum in the eigenbasis of an arbitrary unitary, use Cauchy–Schwarz and apply trace norm duality. This also gives $\|W\|_{\rm F}\le\mathrm{Tr}\,W$ by summing squared block norms. Thus the trace-one section is compact.

Use a descending eigenbasis of $H=\mathrm{Tr}_2 W$ with $d_1=a,d_2=b$. Set $t=1-a-b,\ P=\sqrt{ab},\ Q=\sqrt{at}$. Zero rows may be discarded. For every $r\ge1$,
$$
 W+\mathrm{diag}(a/r,rb,rd_3,\ldots)\otimes I\succeq0 . \tag{3}
$$
To see this, normalize the rows by $H^{-1/2}$ on both sides to obtain a block-positive operator $Z$ with first marginal $I$. For any vector $z$ take Schmidt coefficients $s_i$ in descending order and Schmidt bases $e_i,f_i$. Set $r_1=r$, $r_i=1$ otherwise. Average the outer product of
$$
 \Big(\sum_i s_i\zeta_i e_i/\sqrt{r_i}\Big)
 \otimes\Big(\sum_j\sqrt{r_j}\bar\zeta_j f_j\Big)
$$
over independent uniform cube roots of unity. The result is $zz^*$ plus the product terms in directions $e_i f_j$, $i\ne j$, with weights $s_i^2r_j/r_i$. Each Schmidt row has trace one, so
$-z^*Zz\le s_1^2/r+r(\|z\|^2-s_1^2)$.
The right side can only increase when $s_1^2$ is replaced by the squared norm in the original first row. Undo the normalization to obtain (3). A single occupied row is positive semidefinite.

Taking $r=\sqrt{a/b}$ gives $M\le P\le(1-t)/2$, which handles $N=0$. If $t=0$, the only off-diagonal pair of blocks has total negative magnitude $\|W_{12}\|_1\le P$. Adding the positive diagonal blocks can only decrease it, so equality in (1) with $N>0$ is impossible.

Take a trace-one maximizer of $\nu=\sqrt{M^2+N^2}$ and suppose $\nu\ge1/2$, $N>0$, $t>0$. Let $x,y$ be the corresponding orthonormal eigenvectors. Define
$$
 q=M/\nu,\quad p=N/\nu,\quad m=q/2,\quad n=p/2,\qquad
 T=qxx^*+pyy^*,\qquad \rho=T^2 .
$$
Here $m,n$ denote scaled amplitudes only. We have $WT=-\nu\rho$. For every block-positive $Y$, rearrangement and Cauchy–Schwarz give $-\mathrm{Tr}(YT)\le\nu\,\mathrm{Tr}\,Y$ with equality at $W$. Differentiating at zero with $Y=(I+vL)W(I+vL)$ for either local Hermitian $L$ shows that
$$
 \mathrm{Tr}_2\rho=H,\qquad \mathrm{Tr}_1\rho=\mathrm{Tr}_1 W . \tag{4}
$$

Put $u=\|x_1\|^2,\ v=\|y_1\|^2,\ J_x=x_1^*W_{11}x_1,\ J_y=y_1^*W_{11}y_1$. With $V_i=[x_i,y_i]$, $D=\mathrm{diag}(q,p)$ and $G_i=V_i^*V_i$ we have
$$
 \sum_{j>1}\|V_1 D V_j^*\|_\infty^2
 \le\mathrm{Tr}\, G_1D(I-G_1)D
 =1/4-\|D^{1/2}(G_1-I/2)D^{1/2}\|_{\rm F}^2 .
$$
Indeed one can replace each operator norm by the Frobenius norm. By taking the trace of the first diagonal block of $WT=-\nu\rho$ and bounding all off-diagonal pairings by the row norm bound, we get
$$
 q^2u+p^2v=a,\qquad \nu a+qJ_x+pJ_y\le\tfrac12\sqrt{a(1-a)}\le1/4.
 \tag{5}
$$
Thus $h=1/2-a\ge0$ and $qJ_x+pJ_y\le h/2$. Applying the row estimate just to $y$ gives $Nv+J_y\le\sqrt{a(1-a)v(1-v)}$, so
$$
 \eta=v-1/2\le q^2/[2(1+p^2)] . \tag{6}
$$

## 2. Projecting the first direction

If $P=m$ and $a=1/2$ we already have $\nu=1/2$. Otherwise
$$
 \Delta=P^2-m^2+h^2=n^2-Q^2>0,\qquad
 M\ge m>Q^2/P .
$$
Here $m\ge1/\sqrt8$, $n\le m$, and $P\ge M$. Let $A$ consist of the first two rows and $B$ of all remaining rows. Put $R=\sqrt{a/b}$, so $Rt=Q^2/P$. Let $g=\|x_B\|^2$. Apply Cauchy–Schwarz to $x,x_B$ in the positive semidefinite form in (3) at $r=R$. Since $\|W_{BB}\|_\infty\le t$, this gives
$$
 (M-Rt)^2g^2\le [P-M-(P-Rt)g]\,(1+R)t g .
$$
The left side comes from applying (3)'s matrix to $x$, then restricting to $B$. Hence $g<1$ and $g/(1-g)\le(P-M)(1+R)t/[(M-Rt)(M+t)]$. Put $\hat x=x_A/\sqrt{1-g}$ and $\hat M=-\hat x^*W\hat x$. By the eigenvector equation $(1-g)\hat M=M(1-2g)-x_B^*W_{BB} x_B$, so
$$
 P-\hat M\le P-M+(M+t)g/(1-g)
       \le(P-M)(M+t)/(M-Rt). \tag{7}
$$

## 3. The second direction

Write $w_0=\sqrt{1/4-M^2}$. We show for $w=n$ and for $w=w_0$ that
$$
 w^2-at\le w(P-\hat M). \tag{8}
$$
Both satisfy $w_0\le w\le N$, and since $t\le1-2M$,
$$
 w/t\ge\tfrac12\sqrt{(1+2M)/(1-2M)}\ge (1+\sqrt2)/2>6/5 .
$$
Choose a unit vector $z$ in the span of $x,y$ perpendicular to $\hat x$. We have $-z^*Wz\ge N$, so $k=\|z_B\|^2<1$, as otherwise $N\le t<w$. If $k>0$ let $H_0$ be the largest squared Schmidt coefficient of $z_B/\sqrt k$.

Choose an orthonormal basis within $A$ making $z_1,z_2$ orthogonal. The diagonal entries of the first marginal on these rows are now $a'\ge b'$, with $a'\le a$, $a'+b'=1-t$, $P'=\sqrt{a'b'}\ge P$. Put $L(z)=-2\mathrm{Re}\,z_1^*W_{12}z_2$. Pairing [the allocation lemma, (2)](allocation.md) with $W$ gives
$$
 N\le L(z)+a'(1-k)/\lambda+\lambda t k
$$
for $\lambda\ge l=7/4$, or $\lambda\ge6/5$ when $H_0\ge17/20$. If $k=0$ the same inequality holds for every positive $\lambda$ by diagonal positivity. Also $\hat M\le L(\hat x)$. The orthogonal projector $\hat x\hat x^*+z_Az_A^*/(1-k)$ has off-diagonal block norm at most $1/2$, since subtracting $I/2$ gives a matrix of norm $1/2$. Hence $L(\hat x)+L(z)/(1-k)\le\|W_{12}\|_1\le P'$ and
$$
 N\le (1-k)(P'-\hat M+a'/\lambda)+\lambda t k . \tag{9}
$$
When $\lambda=w/t$ is allowed, $w^2\le w(P'-\hat M)+a't$. Since $a'\le a\le1/2$,
$$
 a't-at\le -(P'^2-P^2),\qquad P'+P\ge w ,
$$
which proves (8).

In the remaining case $k>0,\ H_0<17/20,\ lt>w$. Write $z=\alpha_0x+\beta_0 y$. Orthogonality to $x_A$ implies
$$
 z_B^*Wz=-Nk-(M-N)|\alpha_0|^2\le-wk .
$$
Also $z_B^*(H\otimes I)z_B\le H_0 tk$. Apply Cauchy–Schwarz to $z,z_B$ in the form $W+H\otimes I$ from (3). This gives
$$
 (w-H_0 t)^2k^2\le [a-w-(a-H_0t)k]\,(1+H_0)t k .
$$
Set $\xi=w/a\le1$. Since $at\le w_0^2\le w^2$,
$$
 \frac k{1-k}
 \le\frac{(a-w)(1+H_0)t}{(w-H_0t)(w+t)}
 \le\frac{(1-\xi)(1+H_0)}{(1-H_0\xi)(1+\xi)}
 \le\frac1{l\xi}.
$$
The middle bound uses monotonicity in $t$ up to $w^2/a$. The last follows since $1-[l(1+H_0)+H_0-1]\xi+[l(1+H_0)-H_0]\xi^2$ has discriminant $(1+H_0)(121H_0-103)/16<0$.

Also $P'+a'/l\le P+a/l$. Indeed $P'-P=(a-a')(a'-b)/(P'+P)$ and $a-b\le2P/l$ because
$$
 (a-b)^2=(1-t)^2-4P^2
 \le(4+l^{-2})w_0^2-2w_0/l\le1/(2l^2)\le4P^2/l^2 .
$$
Use $t>w_0/l$ and check the middle convex quadratic at $0,1/\sqrt8$. In (9) take $\lambda=l$ to obtain
$w\le P-\hat M+a/l+(lt-w)k/(1-k)\le P-\hat M+at/w$.
This finishes (8).

If $M\ge0.41$ then
$$
 (P+M)(M-Rt)\ge 4M^2-1/2>w_0(1-M)\ge w_0(M+t).
$$
The strict inequality holds at $0.41$ by squaring and improves as $M$ increases. Equations (7)–(8) with $w=w_0$ imply
$$
 (P^2-M^2+h^2)(M-Rt)\le w_0(P-M)(M+t),
$$
so $P=M$, $h=0$. Equation (7) gives $P-\hat M\le0$, and (8) at $w=n$ now gives $\Delta\le0$, a contradiction.

## 4. Three scalar constraints

It remains to consider $M\le0.41$, so $0.3276\le p^2\le1/2$. Put
$$
 d=P^2-m^2,\quad U=(d+q^2 h^2)/a,\quad B_0=\Delta/n-(P-m).
$$
We have $b=q^2/2+h q^2+U,\ t=p^2/2+h p^2-U$, so $b\ge t$. Also $B_0\ge0$ by $P-m=d/(P+m)$. From (7) and (8) at $w=n$,
$$
 \Delta(m-Q^2/P)\le n(P-m)(m+t),\qquad
 g\ge g_0=B_0/(m+t+B_0). \tag{10}
$$
For the first inequality replace $M$ by $m$ in the decreasing upper bound on the right of (7). For the second use the middle expression there and rearrange to obtain
$g\ge (\Delta/n-P+M)/(\Delta/n-P+2M+t)$.
This fraction increases in $M$ since $P+t-\Delta/n\ge P+t-n>0$.

Set $j=\|y_2\|^2$. Taking $r=\sqrt{a/t}$ in (3) bounds the diagonal penalties by $Q$ except in row 2 where the penalty is $rb$. Hence $n\le N\le Q+r(b-t)j$ and
$$
 (b-t)j\ge L_0=\Delta Q/[(n+Q)a].
$$
Define
$$
 X=1/q-1-2h-U/q^2,\quad Y=1/p-1-2h+U/p^2,\quad
 c_x=(1-q)^2/(2q),\quad c_y=(1-p)^2/(2p).
$$
In $W+H\otimes I$ test $x$ with its first row multiplied by $q$. The contribution of $W$ is $-M[1-2(1-q)u]+(1-q)^2J_x$ by the eigenvector equation. For $H$ the upper bound is $a q^2u+b(1-u-g)+t g$. Use $q>1/2$ to lower $M$ to $m$ in the resulting necessary inequality. For $y$ similarly multiply the first row by $p>1/2$ and lower $N$ to $n$. Substituting the formulas for $b,t$ and using $q^2(1/2-u)=h+p^2\eta$ gives
$$
 \begin{aligned}
 X(h+p^2\eta)+(b-t)g &\le U/2+(1-q)^2 J_x,\\
 p^2Y\eta &\ge U/2+(b-t)j-(1-p)^2 J_y .
 \end{aligned} \tag{11}
$$
We have $Y>0$ since $2h\le1-q$. Using (5) and (6) in the second inequality gives
$$
 U/2+L_0-c_yh\le p^2 Y q^2/[2(1+p^2)] . \tag{12}
$$
If $X>0$, eliminate $\eta$ between the two inequalities, using (5) again and (10), to get
$$
 XYh+(X-Y)U/2+Y(b-t)g_0+X L_0
 \le h\max(Yc_x,Xc_y). \tag{13}
$$
The [fixed coefficient calculation](../upper-coefficients.md) proves that (10) and (12) force $X>0$ when $h+P-m>0$, and that the three inequalities are then incompatible. The calculation uses three polynomials over eight fixed boxes. An [independent interval calculation](../upper-disk.md#4-三个标量参数的闭区间检验) uses 46,327 terminal boxes. Either suffices. This completes (1).

## 5. Equality and the spectrum

Any equality case with $N>0$ is a maximizer with $a=1/2$. All estimates in (5) must then be equalities. Thus $G_1=I_2/2$, and for any unitary change of the other rows all $V_1 D V_j^*$, $j>1$, have equal operator and Frobenius norms. As $V_1D$ has rank two, all linear combinations of $V_j$ for $j>1$ have rank at most one. They have a common image line. Indeed two nonzero rank-one matrices whose sum has rank at most one have a common image or common adjoint image. Comparing with one fixed matrix, both types of strict agreement cannot occur, since their sum would have rank two. A common adjoint image is excluded by $\sum_{j>1}V_j^*V_j=I_2/2$.

Rotate the remaining rows so that outside row 1 only row 2 of $x$ and row 3 of $y$ survive, with both in that common second-factor line. By (4) the first row of $H$ has no off-diagonal entries, so the line is orthogonal to $x_1$ and $y_1$. This proves (2).

In fact the entire equality witness is determined. Put $M_2=M,\ M_3=N$. By (4) its first marginal has entries $d_1=1/2,\ d_2=2M^2,\ d_3=2N^2$ and all other rows vanish. For $j=2,3$, the expectation on the antisymmetric vector gives
$$
 M_j\le \mathrm{Re}\langle j|W_{1j}|1\rangle
 \le \|W_{1j}\|_{\rm F}\le\sqrt{d_1d_j}=M_j,
$$
since both product diagonal terms are nonnegative. Thus $W_{1j}=M_j|j\rangle\langle1|$ and $\langle1|W_{jj}|1\rangle=0$. In the block positivity inequality
$|z^* W_{1j}z|\le\sqrt{(z^*W_{11}z)(z^*W_{jj}z)}$
take $z=e_1+\zeta e_j$ for a uniform phase $\zeta$. Averaging and applying Cauchy–Schwarz bounds $M_j$ by the geometric mean of the traces of the two diagonal blocks on the span of $e_1,e_j$. These traces are at most $d_1,d_j$. Equality forces support in that span. Intersecting the two spans for $W_{11}$ and using the vanishing entry for $W_{jj}$ yields $W_{ii}=d_i|i\rangle\langle i|$ for every occupied row. For arbitrary $z$, the positive matrix $(z^*W_{ij}z)_{ij}$ now has all principal minors of order two involving the first row equal to zero. When $z_1\ne0$ it is determined by its first row and column, so $z^*W_{23}z=\sqrt{d_2d_3}\,\bar z_3 z_2$. Use continuity and polarization. In these coordinates $W$ is precisely the partial transpose of the projector onto $\sum_{i=1}^3\sqrt{d_i}|ii\rangle$.

For $\alpha^2+\beta^2\le4$, the bound (1), rearrangement and Cauchy–Schwarz make the pairing of every unitary conjugate with every block-positive $W$ nonnegative. Cone duality proves AS. If the disk condition fails, set $(q,p)=(\alpha,\beta)/\sqrt{\alpha^2+\beta^2}$ after sorting the two weights in descending order. The partial transpose of the pure projector with Schmidt coefficients $(1,q,p)/\sqrt2$ has negative amplitudes $q/2,p/2,pq/2$, including possible zeros. Aligning the two largest with the two weights gives the negative pairing $1-\sqrt{\alpha^2+\beta^2}/2$. Hence APPT fails. The reverse implication from AS to APPT holds for every positive operator.

To reproduce the finite calculations from the parent directory run the following with Python 3.10 or later. The third line is optional.

~~~sh
python3 -B upper-end-check.py
python3 -B upper-coefficients-check.py
python3 -B upper-disk-check.py
~~~
