# Keeping both ends of a Schmidt compression

**Yongxian Zhang** · AI-assisted proof draft with a [rational check](two-modes-check.py). This sharpens the low-multiplicity cutoff in the [odd power argument](alternating-compression.md). We use two eigenvectors of a compression when its bottom eigenvalue is sufficiently negative. A smaller negative eigenvalue in magnitude permits a better estimate from odd powers.

**Theorem 1.** Let $0\preceq X\preceq bI$, $0<b\le b_0$, $b\,\mathrm{Tr}\,X\le M$, with either row of the table. In any finite complex bipartite dimensions at least two, PPT of $I-X$ implies separability. If a trace-one block-positive $W$ pairs to zero at such a PPT point, then $W^\Gamma$ is the pure projector onto the kernel of $I-X^\Gamma$. The nullity is at most one. Here $\Gamma$ denotes first-factor partial transpose.

| $b_0$ | $M$ | $s$ | $(u_0,u_1,u_2)$ |
|---|---|---|---|
| $1/32$ | $2$ | $0.821$ | $(1893,-363,-977)$ |
| $1/31$ | $1.985$ | $0.8165$ | $(1925,-350,-1083)$ |

**Corollary 2.** For $2\le m\le n$, $J_r=r(r+1)/2$, APPT and AS coincide for a two-level spectrum with $1891=J_{61}\le l<J_m$ copies of the lower level.

Indeed write $l=J_r+a$, $0\le a\le r$. Scale a nonzero spectrum to high value one. In $I-bE$, with $E$ a rank-$l$ projection, APPT gives $b\le 2/\lambda$ for $\lambda=L_+(r,a)=r+1+u$ by the [two-level calculation](en/extrema.md). A zero subtraction needs no proof. Since $u[\lambda(\lambda-1)-a]=a^2$ and $\lambda\le r+2$, we have
$$
 \lambda^2-2l\ge r+1-2a+2a^2/(r+2)\ge r/2 .
$$
Consequently $b^2 l\le 2-r/(r+2)^2$. For $r\ge63$ use the first row, and for $r=61,62$ use the second. This applies to all orientations.

## 1. A shorter determinant estimate for positive subtractions

Suppose a trace-one block-positive $W$ has $\mathrm{Tr}(WX)\ge1$. We first prove $f=\lambda_{\max}(T)>s$ for $T=X^\Gamma$. Assume $T\preceq sI$. Since $\|X\|_{\rm F}^2\le M$, use [Sections 1–2 of the row argument](subtraction-rows.md) with $b_0$ in place of its norm bound, $C$ the upper rounding of $\sqrt M$ and $n=16$. In step $j=0,\ldots,15$ take
$$
 x=j/n,\qquad a=s+(1-s)(u_0+u_1 x+u_2 x^2)/10000 .
$$
Use the same square root roundings on the grid of step $10^{-8}$. The resulting lower bound on
$\sum_i(0.4\|D_i\|_{\rm F}^2+\|B_i\|_{\rm F}^2)$ is [equation (5) of the signed calculation](joint-compression.md#4-selecting-rows-with-either-sign) with $\ell=0$, using the parameters just stated.

Here we can estimate the determinant of the entire block $G$ on the chosen rows directly. Write $J$ for the rectangle to the remaining space, $c=(n+1)b_0/2$, $v=c/s<1$, $p(z)=-\log(1-z)-z$. With the pivot notation of [the cumulative estimate](subtraction-rows.md#3-the-cumulative-cost),
$$
 \mathrm{Tr}\,p(G/s)=\sum_i\left[\mathrm{Tr}\,p(D_i/s)+\ell_i/s\right].
$$
This follows by the determinant factorization and $\sum_i\mathrm{Tr}\,D_i=\mathrm{Tr}\,G+\sum_i\ell_i$. Each $D_i\succeq0$, so its term bounds $\|D_i\|_{\rm F}^2/(2s^2)$ from below. For $|z|\le v$, the series gives $p(z)\le A z^2$ with $A=1/2+v/3+v^2/4+v^3/[5(1-v)]$. Thus equation (4) of the row argument gives
$$
 \sum_i(0.4\|D_i\|_{\rm F}^2+\|B_i\|_{\rm F}^2)
 \le A\|G\|_{\rm F}^2+B\|J\|_{\rm F}^2,\qquad B=s/(s-c).
$$
Use $U=0.423$, $x_0=(1-U)(1-c)$ in the [last compression bound](subtraction-rows.md#4-accounting-for-the-last-compression). The remaining compression has Frobenius norm greater than $U$ since $2U^2<M-2x_0$ and $U^2(M-2x_0-U^2)<x_0^2$. As $\|J\|_{\rm F}^2\le M/4$, our upper bound is at most $A(M-U^2)+(B-2A)_+M/4$. The [check](two-modes-check.py) gives a gap of more than $0.005$ below the required lower bound in both rows. This proves $s<f\le1$, where the second inequality is PPT.

## 2. Odd powers conditional on the bottom eigenvalue

Use a leading unit eigenvector $\psi=\sum s_i|ii\rangle$ of $T$ in Schmidt bases with $s_i$ nonnegative and decreasing, padding with zeros. Write $u=(s_i)_i$, $h=s_1^2$, $k=s_2^2$, and
$$
 B_{ij}=T_{ii,jj}=X_{ji,ij},\quad C=B-(b/2)I,\quad
 g=\max(0,-\lambda_{\min}(B)).
$$
Use the conjugate basis on the first factor for $X$. Here $B$ denotes the Schmidt compression. By the [off-diagonal norm argument](alternating-compression.md#2-bounding-schmidt-weights-by-an-alternating-product), $Bu=fu$, $g\le\sqrt{M/2-(s-b_0)^2}<0.63$. We also have $|C_{ij}|\le b/2$ and $\sum_{ij}|B_{ij}|\le M/b$. It is important to use $b$ itself in these last two bounds.

Take an interval $l\le g\le G$ inside $[0,0.63]$. For $m=1,2,3$ use
$$
 p_m(z)=(z-b/2)\left[(z(z-b/2))^m-\eta\right],\qquad
 \eta=(2m+1)t^{2m},\qquad D=2m t^{2m+1}.
$$
Choose $t\in[0,1]$ by 20 bisections, retaining the upper endpoint for
$$
 (G+b_0/2)\left[(G(G+b_0/2))^m-\eta\right]\le D .
$$
This assures $p_m\ge-D$ on $[-G,0]$. Skip any choice with $\eta<(b_0^2/16)^m$. On $[0,b/2]$ we then have $p_m(z)\ge0$ since $|z(z-b/2)|\le b_0^2/16$. On $[b/2,\infty)$ use $w=z-b/2$ and minimize $w^{2m+1}-\eta w$.

With $L=(s-b_0/2)[(s(s-b_0/2))^m-\eta]>0$ we have $p_m(f)\ge L$. Skip a choice with $L\le0$. Since $p_m(B)=C(BC)^m-\eta C$, the [alternating norm estimate](alternating-compression.md#2-bounding-schmidt-weights-by-an-alternating-product) applied to the first $j$ entries of the leading eigenvector gives
$$
 \sum_{i=1}^j s_i^2\le \frac{(j b_0/2)[(M/2)^m+\eta]+D}{L+D},
 \qquad j=1,2 . \tag{1}
$$
Take the smallest available bound on each sum, rounded up to the next multiple of $10^{-7}$, denoted $H,U$.

## 3. The second eigenvector in the residual

Take a unit eigenvector $v$ for $-g$ if $g>0$ and omit its terms otherwise. Let
$$
 a=(l-0.17)_+,\qquad L_0=fuu^*-avv^* .
$$
For the comparison matrix $R$ put $L_{0,ii}$ on the scalar slot $|ii\rangle$. On each pair $i<j$ assign $R_{ji,ij}=L_{0,ij}$ and its conjugate at the reverse position, with both diagonal entries $|L_{0,ij}|$. All other entries are zero. The pair matrices are positive semidefinite. As in [the Frobenius estimate](joint-compression.md#2-a-signed-frobenius-estimate), using $X\succeq0$,
$$
 \mathrm{Tr}(RX)\ge2\mathrm{Tr}(L_0 B)-\sum_i L_{0,ii} B_{ii},\qquad
 \|R\|_{\rm F}^2=2\|L_0\|_{\rm F}^2-\sum_i L_{0,ii}^2 .
$$
Indeed on each pair the contribution of the diagonal entries is at least the off-diagonal contribution by the positive minor of $X$. Since $L_{0,ii}\le f s_i^2$ and $0\le B_{ii}\le b_0$, we get
$$
 \|X-R\|_{\rm F}^2\le M-2f(f-b_0)-4la+2a^2=:\mathcal R(f). \tag{2}
$$

With $Q=\psi\psi^*$, $P=I-Q$, $Y=PW^\Gamma P$, let $\tau=\mathrm{Tr}\,Y$. Suppose $\tau>0$. Set $y=\|Y\|_{\rm F}/\tau$, $c=1/(1-U/2)$. We have $\tau\le2/(1+y^2)$ and $\sum_{i\ne j}Y_{ij,ij}\le c\tau$. On these nonnegative entries use the original diagonal entries of $X$. The remainder of $R^\Gamma$ is $L_0$ on the diagonal subspace. Its first term pairs to zero with $Y$. The second costs at most $ac\tau/2$ by the [phase bound](hyperplane-diagonal.md#1-a-trace-on-the-off-diagonal-entries), since $v\perp u$ and $|v_i v_j|\le1/2$ for $i\ne j$. Cauchy–Schwarz and (2) now give
$$
 f+(1-f)(1+y^2)/2\le (b_0+a/2)c+y\sqrt{\mathcal R(f)} . \tag{3}
$$

## 4. Rational interval comparison

The [pair estimate with triples](hyperplane-pairs.md#4-an-improvement-from-triples-of-edges) gives, for some $w\in[0,1]$,
$$
 (1-2H)y^2\le1+2Uc^2w^2+U^2cw+2\sqrt{(4U/3)c^3w^3(1-w)} .
$$
Bound the last term by $pw^2+[(4U/3)c^3/p]w(1-w)$ for $p=0.12,0.14,\ldots,0.24$ and maximize each quadratic on $[0,1]$. Their minimum gives an upper bound $Y_*$ for $y$ after division and square root. The script checks $Y_*<2$ and $M-2s(s-b_0)<(2s-b_0)^2$. Thus the left side of (3) minus the right side increases with $f$ wherever the square root is defined, since its derivative is at least $(1-y^2)/2+y>0$ in the interior.

Discard $\mathcal R(s)<0$. Otherwise maximize $y\sqrt{\mathcal R(s)}-(1-s)y^2/2$ over $[0,Y_*]$ to exclude (3). Start at $[0,0.63]$ and bisect on failure to certify a strict inequality. The [script](two-modes-check.py) uses upper square roots rounded outwards on the grid of step $10^{-8}$. The rows take 10 and 23 terminal intervals, respectively, at depths at most 5 and 7.

Therefore $\tau=0$ by the trace-one Frobenius bound. This forces $W^\Gamma=Q$ and $f=1$. Duality gives separability. As in [the one-eigenvector proof](alternating-compression.md), considering all pure kernel projectors with the same fixed $\psi$ shows that the kernel of $I-X^\Gamma$ has dimension at most one. $\square$
