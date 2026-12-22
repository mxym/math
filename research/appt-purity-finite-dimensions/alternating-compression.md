# An odd power in Schmidt coordinates and a lower multiplicity bound for subtractions

**Yongxian Zhang** · AI-assisted proof draft. This strengthens the [trace-bounded subtraction result](bounded-subtractions.md). The proof uses an entry bound and a sum bound in alternating order. A [rational check](alternating-compression-check.py) verifies the numerical comparisons.

**Theorem 1.** In any finite complex bipartite dimensions let
$$
 0\preceq X\preceq bI,\qquad 0<b\le1/42,\qquad b\,\mathrm{Tr}\,X\le M=2+1/42.
$$
If $I-X$ is PPT it is separable. At a PPT point every trace-one block-positive supporting $W$ with $\mathrm{Tr}[W(I-X)]=0$ is a pure partial transpose, with $W^\Gamma$ projecting onto the kernel of $I-X^\Gamma$. A nonzero kernel has dimension one.

**Corollary 2.** For a two-level spectrum in dimensions $2\le m\le n$ with $l$ entries at the low level, APPT and AS coincide when $3486=J_{83}\le l<J_m$, where $J_r=r(r+1)/2$. In fact write $l=J_r+a$ with $0\le a\le r$. In units of the high level the operator is $I-bE$ with $E$ a projection of rank $l$, and APPT forces $b\le2/(r+1)$ by the uniform Schmidt rank $r$ test. Thus
$$
 b^2l\le2+\frac{2(r-1)}{(r+1)^2}<2+\frac1{42}.
$$
Apply Theorem 1 in every orientation. The [two-level formulas](en/extrema.md) give the exact threshold and the corresponding AS attainment results.

## 1. The first eigenvalue

Suppose $I-X$ is PPT and a trace-one block-positive $W$ satisfies $\mathrm{Tr}(WX)\ge1$. Let $T=X^\Gamma$, with first-factor partial transpose, and $f=\lambda_{\max}(T)$. Then
$$
 0.857<f\le1 . \tag{1}
$$
In fact $\mathrm{Tr}\,X^2\le M$. The lower bound follows from [the adaptive row estimate](subtraction-rows.md). The upper bound is the PPT hypothesis.

## 2. Bounding Schmidt weights by an alternating product

Let $\psi=\sum_i s_i|ii\rangle$ be a unit eigenvector of $T$ for $f$ in Schmidt coordinates, with nonnegative coefficients. Use conjugate coordinates on the transposed factor for $X$. Define the Hermitian matrix
$$
 B_{ij}=T_{ii,jj}=X_{ji,ij},\qquad C=B-(b/2)I .
$$
The eigenvector equation gives $B s=f s$ with $s=(s_i)_i$. Each entry of $C$ has magnitude at most $b/2$ by $\|X-(b/2)I\|\le b/2$. Also
$$
 \sum_{i,j}|B_{ij}|
 \le\sum_{i,j}(X_{ij,ij}+X_{ji,ji})/2
 \le\mathrm{Tr}\,X\le M/b,
$$
by positivity of the two-by-two submatrices. Hence $C$ maps $\ell_1$ to $\ell_\infty$ with norm at most $b/2$, while $B$ maps $\ell_\infty$ to $\ell_1$ with norm at most $M/b$.

We bound the bottom eigenvalue separately. Delete the diagonal of $B$ to obtain $B_0$. The two-by-two estimates $|B_{ij}|^2\le X_{ij,ij}X_{ji,ji}$ imply
$$
 2\|B_0\|_{\rm F}^2\le\|X\|_{\rm F}^2\le M .
$$
Indeed the diagonal squares on the distinct ordered pairs cover the squared norm of $B_0$, in addition to the off-diagonal entries themselves. Since $\lambda_{\max}(B_0)\ge f-b>0$ and $B\succeq B_0$,
$$
 \lambda_{\min}(B)\ge -z,\qquad z=\sqrt{M/2-(0.857-1/42)^2}.
$$

Take $\eta=0.0218$ and use
$$
 p(x)=(x-b/2)\big[(x(x-b/2))^3-\eta\big].
$$
Its matrix value is $C(BC)^3-\eta C$. For a unit vector $v$ supported on at most $j$ indices we have $\|v\|_1^2\le j$, so the preceding two operator bounds give
$$
 |v^*p(B)v|\le\frac{jb}{2}\big[(M/2)^3+\eta\big]. \tag{2}
$$
On $[-z,\infty)$ we have $p(x)\ge-D$ with $D=0.00715$. For negative $x$ the possible loss is at most
$$
 (z+1/84)\big[(z(z+1/84))^3-\eta\big]_+ .
$$
On $[0,b/2]$ the polynomial is nonnegative. Above $b/2$ use $w=x-b/2$ and minimize $w^7-\eta w$. The minimum is $-(6\eta/7)(\eta/7)^{1/6}$. Both bounds are checked by integer powers.

By (1) we have $p(f)\ge L=(0.857-1/84)[(0.857(0.857-1/84))^3-\eta]>0$. Taking the contribution of the one specified eigenvector gives
$$
 (L+D)|v^*s|^2-D\le v^*p(B)v .
$$
Choose $v$ proportional to the first $j$ coordinates of $s$ for $j=1,2$. For the two largest squared Schmidt weights $h,k$ in decreasing order, with zero padding if needed, (2) gives
$$
 h<0.0643,\qquad h+k<0.1055 .
$$
This does not assume simplicity of $f$.

## 3. The cost on the orthogonal hyperplane

Put $Q=\psi\psi^*$, $P=I-Q$, $Y=PW^\Gamma P$, $t=\mathrm{Tr}\,Y=1-\mathrm{Tr}(QW^\Gamma)$. The Frobenius norm of $W^\Gamma$ is at most one. Thus $t\ge0$, and $t=0$ implies $W^\Gamma=Q$. Suppose $t>0$ and put $y=\|Y\|_{\rm F}/t$. Orthogonal compression and the [pair estimate with triples of edges](hyperplane-pairs.md#4-an-improvement-from-triples-of-edges) give
$$
 t\le\frac{2}{1+y^2},\qquad
 O:=\sum_{i\ne j}Y_{ij,ij}\le ct,\qquad y<1.32,\qquad c=1/(1-0.1055/2).
$$
Indeed $(1-t)^2+t^2y^2\le1$. Put $H=0.0643$ and $m_0=0.1055$. In the pair estimate use $v=(1-\sqrt{hk})O/t\in[0,1]$. Since $v^3(1-v)\le27/256$ and $\sqrt{hk}\le m_0/2$,
$$
 (1-2H)y^2\le 1+2m_0 c^2+m_0^2c+
               2\sqrt{(4m_0/3)c^3(27/256)} .
$$

Write $L_0=Q^\Gamma$, $G=\sum_i s_i^2|ii\rangle\langle ii|$ and
$$
 R=L_0+|L_0|-G,\qquad a=f-b/2.
$$
As in [the diagonal subtraction argument](bounded-subtractions.md#3-removing-a-diagonal-term), $\|R\|_{\rm F}^2=2-\sum s_i^4\le2$ and $\mathrm{Tr}(RX)\ge 2f-b=2a$. Hence $\|X-aR\|_{\rm F}\le\sqrt{M-2a^2}$. There is an additional saving. The operator $R^\Gamma-Q$ is diagonal on the product directions $|ij\rangle$, $i\ne j$, and zero elsewhere. As $YQ=0$ and $Y_{ij,ij}\ge0$ on these directions, use the **original entries of $X$** there, at cost at most $bO$. On all other entries use Cauchy–Schwarz on the residual $(X-aR)^\Gamma$. This gives
$$
 \mathrm{Tr}(YT)\le bO+t y\sqrt{M-2a^2}. \tag{3}
$$

The eigenvector equation removes the cross terms between $Q$ and $P$ in the full pairing. From $1\le\mathrm{Tr}(WX)=f(1-t)+\mathrm{Tr}(YT)$ it follows that
$$
 f+(1-f)(1+y^2)/2\le bc+y\sqrt{M-2a^2}. \tag{4}
$$
To see the contradiction, increase $b$ on the right to $1/42$. The difference of the left and right sides increases with $f$ in the range (1). Its derivative is at least
$$
 (1-y^2)/2+2(0.857-1/84)y/0.772>0
$$
since the square root is less than $0.772$ and $0\le y\le1.32$. At $f=0.857$ the difference is bounded below by
$$
 0.857+(1-0.857)(1+y^2)/2-c/42-0.772y,
$$
decreasing through $1.32$ where it is still positive.

We conclude $t=0$, $W^\Gamma=Q$ and $f=1$. This proves separability by duality and identifies all zero pairings. Every unit kernel vector of $I-X^\Gamma$ supplies such a pairing via its pure partial transpose. The argument using any fixed leading eigenvector identifies them all, proving uniqueness of the kernel direction. $\square$
