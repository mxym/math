# A uniform radius of 2/5 inside a hyperplane

**Yongxian Zhang** · AI-assisted research draft. We combine a [pairwise calculation](hyperplane-pairs.md), a conditional product estimate using complex Gaussian variables, and the [reciprocal scale argument](hyperplane-sharp.md). A [Python script](hyperplane-uniform-check.py) checks the numerical inequalities using integer and rational arithmetic.

**Theorem 1.** Let $\psi$ be a unit vector in a finite complex bipartite space with local dimensions at least two. Let $h$ be its largest squared Schmidt coefficient. If $h\le4/5$, then for $P=I-\psi\psi^*$,
$$
 \boxed{\quad E=E^*=PEP,\qquad \|E\|_{\rm F}\le2/5
                \quad\Longrightarrow\quad P+E\text{ is separable}.\quad}
$$
Equivalently, every block-positive $W$ satisfies
$$
 Y=PWP,\qquad \|Y\|_{\rm F}\le (5/2)\mathrm{Tr}\,Y. \tag{1}
$$
This improves $4/17$ to $2/5$ in the first range of [the earlier bound](hyperplane-sharp.md). For $4/5\le h<1$ the sharp lower bound there still applies. The equivalence follows by duality as in [the compression argument](hyperplane-ball.md#2-compression-of-arbitrary-witnesses).

## 1. A conditional product estimate

Use an auxiliary bipartite space $\mathcal X\otimes\mathcal Y$, with unit vector $e$ and largest squared Schmidt coefficient $m<1$. Put $P_e=I-ee^*$ and write $U,V$ for the two marginals of $ee^*$. Let $Z'=P_e W' P_e$ with $W'$ block positive, and set
$$
 b_0=\mathrm{Tr}\,Z',\qquad
 \delta=\mathrm{Tr}[(I\otimes V-U\otimes I)Z'] .
$$
Take $B\succeq0$ of trace $b$ on $\mathcal Y$, and let $E$ map the tensor product into $\mathcal Y$. Assume
$$
 |v^*E(u\otimes v)|^2\le (v^*Bv)(u\otimes v)^* Z'(u\otimes v)
         \qquad\text{when } e^*(u\otimes v)=0.
$$
Then
$$
 \|E P_e\|_{\rm F}^2\le
       \frac{2+\sqrt2}{1-m}\,b(b_0+\delta),\qquad
 |\delta|\le2m b_0 . \tag{2}
$$
The second assertion follows from the [marginal bounds (4)](hyperplane-ball.md#2-compression-of-arbitrary-witnesses). The two marginals of $Z'$ plus $b_0 U,b_0 V$ respectively are positive of trace $2b_0$. The corrections cancel from the difference since $\mathrm{Tr}\,U^2=\mathrm{Tr}\,V^2$.

Use Schmidt coordinates $e=\sum_i s_i|ii\rangle$, padding by zeros as needed. For a vector $v$ on the second factor and $i<j$ put
$$
 w_{ij}=(s_i v_i e_j-s_j v_j e_i)\otimes v,\qquad
 p(v)=\sum_{i<j} w_{ij}^*Z'w_{ij}\ge0 .
$$
The products are orthogonal to $e$. Take $v$ standard circular complex Gaussian. For $f=(s_i\bar v_i)_i$ we have
$$
 \sum_{i<j} w_{ij}w_{ij}^*=(\|f\|^2 I-ff^*)\otimes vv^*.
$$
Pairing coordinates gives $\mathbb E\|f\|^2 vv^*=I+V$ and $\mathbb E(ff^*\otimes vv^*)=U\otimes I+ee^*$. Hence $\mathbb E p=b_0+\delta$.

For every nonnegative polynomial $p$ of bidegree $(2,2)$ in $v,\bar v$,
$$
 \mathbb E[(v^*Bv)p(v)]\le (2+\sqrt2)b\,\mathbb E p(v). \tag{3}
$$
By linearity and unitary invariance it suffices to take $v^*Bv=|v_1|^2$. Conditional on the other coordinates, average the phase of $v_1$ to obtain $\alpha t^2+\beta t+\gamma\ge0$ for $t=|v_1|^2\ge0$. Thus $\alpha,\gamma\ge0$, $\beta\ge-2\sqrt{\alpha\gamma}$. Now $t$ is exponential with mean one, and
$$
 6\alpha+2\beta+\gamma\le(2+\sqrt2)(2\alpha+\beta+\gamma)
$$
by substitution of the lower bound on $\beta$ and the arithmetic-geometric mean inequality. This proves (3).

Write $E P_e(e_i\otimes v)=E_i v$, so $\sum_i s_i E_i e_i=0$. For each $i<j$ we have
$$
 \begin{aligned}
 \mathbb E|v^*E w_{ij}|^2
 &\ge s_i^2(\|E_j\|_{\rm F}^2+\|E_j e_i\|^2)
       +s_j^2(\|E_i\|_{\rm F}^2+\|E_i e_j\|^2)\\
 &\quad-2s_i s_j\mathrm{Re}\,\langle E_j e_j,E_i e_i\rangle .
 \end{aligned} \tag{4}
$$
To see this, expand $s_i v_i(v^*E_jv)-s_j v_j(v^*E_iv)$. In the absolute square of $\sum T_{abc}\bar v_a v_b v_c$, the pairings entirely between the two factors give $\sum_{abc}\bar T_{abc}(T_{abc}+T_{acb})$. The other pairings give $\sum_c|\sum_a(T_{aac}+T_{aca})|^2\ge0$. The first sum is exactly the right side of (4).

Summing (4) gives
$$
 \sum_{i<j}\mathbb E|v^*E w_{ij}|^2
 \ge\sum_j(1-s_j^2)\|E_j\|_{\rm F}^2+\sum_{i,j}s_i^2\|E_j e_i\|^2
 \ge (1-m)\|E P_e\|_{\rm F}^2 ,
$$
using $\sum_i s_i E_i e_i=0$ to supply the diagonal terms of the second sum. The assumed product estimate and (3) now prove (2).

## 2. The cross blocks after separating one Schmidt term

We use [the notation and formulas (2)–(5) of the reciprocal scale argument](hyperplane-sharp.md#2-compression-to-the-hyperplane). In particular write
$$
 \psi=\sqrt h(|00\rangle+x e),\qquad x=\sqrt{(1-h)/h},
$$
where $e$ lies in the tensor product $11$ of the two local complements. The compression using the identity on $01,10$ and $Jz=z-x|00\rangle e^*z$ on $11$ is
$$
 \begin{pmatrix}B&D&E\\D^*&A&F\\E^*&F^*&Z\end{pmatrix}.
$$
Here $E$ denotes a block, independent of the perturbation in Theorem 1. Put
$$
 \begin{gathered}
 a=\mathrm{Tr}\,A,\quad b=\mathrm{Tr}\,B,\quad L=a+b,\quad r=2\sqrt{ab},\quad
 c=e^*Ze,\quad b_0=\mathrm{Tr}\,Z-c,\quad g=\mathrm{Tr}\,Z+x r,\\
 \Lambda=I-(1-\sqrt h)ee^*,\qquad t=\mathrm{Tr}\,Y,\quad y=\|Y\|_{\rm F}.
 \end{gathered}
$$
Then $L\ge r\ge0,\ b_0,g\ge0$ and
$$
 \begin{aligned}
 c&=g-xr-b_0,\qquad t=h g+(1-h)b_0+L-hxr,\\
 y^2&\le L^2-r^2/2+(1+1/(2x^2))g^2-xrc-(1-h^2)c^2+\mathcal E,\\
 \mathcal E&=2\|E\Lambda\|_{\rm F}^2+2\|F\Lambda\|_{\rm F}^2\le4 Lg . \tag{5}
 \end{aligned}
$$
These are the cited estimates with the norm after multiplying the cross blocks by $\Lambda$ retained.

Suppose $1<x\le9/5$. The largest Schmidt weight $m$ of $e$ is at most $h/(1-h)=1/x^2$. On $e^\perp$ in $11$, $Z'=P_e ZP_e$ equals the compression by $P_e$ of the original $11$ block of $W$. For $u\otimes v\perp e$, all products $(s|0\rangle+u)\otimes v$ are orthogonal to $\psi$. The quadratic inequality for all complex $s$ gives precisely the hypothesis of (2). For $F$ use the interchanged factors, changing the sign of $\delta$.

Since $\|E\Lambda\|_{\rm F}^2=h\|E\|_{\rm F}^2+(1-h)\|EP_e\|_{\rm F}^2$, (2) and (5), using the individual bounds $\|E\|_{\rm F}^2\le2bg,\ \|F\|_{\rm F}^2\le2ag$, yield
$$
 \mathcal E\le4h Lg+
 2(1-h)\frac{683}{200}\frac{x^2 L+2\sqrt{L^2-r^2}}{x^2-1}\, b_0 . \tag{6}
$$
Here $683/200>2+\sqrt2$, and $|a-b|=\sqrt{L^2-r^2}$.

## 3. Three scalar comparisons

For $1<x\le9/5$ use $0\le z\le1$ with
$$
 v=\frac{1-z^2}{1+z^2},\qquad w=\frac{2z}{1+z^2},\qquad
 r=v L,\qquad \sqrt{L^2-r^2}=w L .
$$
When $L=0$ take $z=0$. Define
$$
 K=25/4,\qquad l=1-hxv,\qquad j=\frac{400(x^2-1)}{683(x^2+2w)} .
$$
Use scalar letters in the rest of this section. Subtract the upper bound in (5) with $\mathcal E=4Lg$ from $Kt^2$. The resulting expression is
$$
 A g^2+2B g b_0+C b_0^2+D L^2+2E gL+2F b_0 L,
$$
where
$$
 \begin{aligned}
 A&=(K-1)h^2-1/(2x^2),&B&=(1-h)((K-1)h-1),\\
 C&=K(1-h)^2+1-h^2,&D&=K l^2-1+(1/2-h^2 x^2)v^2,\\
 E&=K h l-2-(1/2-h^2)xv,&F&=K(1-h)l+(1/2-h^2)xv.
 \end{aligned}
$$
Here $B,C,F>0$ and $D>0$ by $h\ge25/106,\ h\le1/2,\ hx\le1/2$. If $b_0\ge jg$, it suffices to prove the bound at $b_0=jg$ by monotonicity. When $b_0\le jg$ write $g=u+p,\ b_0=jp$ for $u,p\ge0$. Use (6), which adds $4(1-h)uL$ to the difference. This includes $b_0=jg$. We need nonnegativity of
$$
 D L^2+2(Tu+Rp)L+A u^2+2(A+jB)up+(A+2jB+j^2C)p^2,
 \qquad T=E+2(1-h),\quad R=E+jF .
$$

Here are three strictly positive expressions on $1\le x\le9/5,\ 0\le z\le1$,
$$
 \left.(D A-T^2)\right|_{z=0},\qquad
 D(A+jB)-TR,\qquad D(A+2jB+j^2C)-R^2 . \tag{7}
$$
In particular $A>0$. As $v$ increases to one, $T$ decreases and $D$ decreases, since $K h x(1-hxv)>1/2$ and $v(1/2-h^2x^2)\le1/2$. Therefore the first comparison gives $D A-\min(T,0)^2>0$ everywhere. Replacing $T,R$ by their minima with zero also preserves positivity in the other two comparisons, using $A+jB>0$ if the original signs differ. Complete the square in $L$ with the replaced coefficients. The three remaining coefficients of $u^2,2up,p^2$ are positive by (7) with those replacements. This proves $y^2\le Kt^2$ throughout this range.

**Integer verification of (7).** The [script](hyperplane-uniform-check.py) uses $H=1+x^2,\ J=1+z^2,\ V=1-z^2$, so $h=1/H,\ v=V/J,\ w=2z/J$. It clears denominators in $A,B,C,D,E,F$ using $4H^2 x^2,\ 4H^2,\ 4H^2,\ 4H^2 J^2,\ 4H^2 J,\ 4H^2 J$ respectively and writes $j=n/m$ with $n=400(x^2-1)J,\ m=683(x^2J+4z)$. For the three tests it multiplies by $16 H^4 J^2 x^2$ times $1,m,m^2$, respectively, applying $z=0$ in the first.

For a polynomial of degrees $a,b$ in $x,z$ and a $z$ interval $[i/d,k/d]$, substitute
$$
 x=\frac{5+9u}{5(1+u)},\qquad z=\frac{i+kv}{d(1+v)}
$$
with two new nonnegative variables, then multiply by $5^a(1+u)^a d^b(1+v)^b$. The minimum coefficients are as follows.

| Test | $z$ range | $(a,b)$ | Minimum integer coefficient |
|---|---|---|---:|
| 1 | fixed at 0 | $(12,0)$ | 35156250000 |
| 2 | $[0,1/2]$ | $(14,6)$ | 59762500000000000 |
| 2 | $[1/2,1]$ | $(14,6)$ | 593089453125000000 |
| 3 | $[0,1]$ | $(16,8)$ | 3416667480468750000 |

All coefficients are positive, including those at the maximal powers, so positivity holds also at the upper endpoints by taking the leading coefficients.

## 4. The other Schmidt ranges

When $x\ge9/5$ one has $h\le25/106<0.236$, so the [pairwise estimate, Section 4](hyperplane-pairs.md#4-an-improvement-from-triples-of-edges) proves (1).

When $1/2\le x\le1$, use the [coefficient table](hyperplane-sharp.md#3-comparing-the-quadratic-coefficients) in the four nonnegative variables $g,b_0,r,L-r$. If $t=0$ then $Y=0$. Otherwise put $p=hg/t$. The coefficient ratio for $g^2$ is $1+1/(2h(1-h))$, the ratios for the terms without $g$ are at most three. For the three mixed terms with $g$ the largest is bounded by $\max(4,M(x))$ with $M$ increasing as proved there, $M(4/5)<7,\ M(1)=9$. Thus
$$
 \frac{y^2}{t^2}\le
 \begin{cases}
 (33/8)p^2+14p(1-p)+3(1-p)^2,&1/2\le x\le4/5,\\
 (13/4)p^2+18p(1-p)+3(1-p)^2,&4/5\le x\le1 .
 \end{cases}
$$
Both quadratics have maximum less than $25/4$ by completing the square. This finishes the proof of Theorem 1.
