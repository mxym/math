# A sharp hyperplane bound for a large Schmidt coefficient

**Yongxian Zhang** · AI-assisted research draft. This note strengthens the [hyperplane ball estimates](hyperplane-ball.md). The argument also supplies a useful estimate for the [dimension-independent purity bound](uniform-purity.md).

Let $\psi$ be a unit vector on a finite complex bipartite space with local dimensions at least two. Write $P=I-\psi\psi^*$ and let $h$ be the largest **squared** Schmidt coefficient of $\psi$. Define $\rho(\psi)$ as the largest $r$ such that every $P+E$ with $E=E^*=PEP$ and $\|E\|_{\rm F}\le r$ is separable. Overall normalization is free.

**Theorem 1.** In arbitrary local dimensions,
$$
 \begin{aligned}
 \rho(\psi)&\ge 4/17 &&(0<h\le4/5),\\
 \rho(\psi)&\ge\left(1+\frac1{2h(1-h)}\right)^{-1/2}
                  &&(4/5\le h<1).
 \end{aligned} \tag{1}
$$
The second inequality is an equality precisely when $\psi$ has Schmidt rank two. Thus the second lower bound is sharp for every $h$ in its range. For $h=1$ the radius is zero as shown in the [earlier argument](hyperplane-ball.md#4-the-estimate-near-a-product-vector).

## 1. Two reciprocal choices of scale

This section concerns a general inequality on a product of spaces $\mathcal X,\mathcal Y$. Let $A,B$ be positive semidefinite on the two spaces respectively, with traces $a,b$. Let $Z$ be Hermitian on their tensor product and $r$ be a vector there with $\|r\|=x>0$. Let $D:\mathcal X\to\mathcal Y$ and let $E,F$ take the tensor product into $\mathcal Y,\mathcal X$ respectively. For $u\in\mathcal X,\ v\in\mathcal Y$, write
$$
 z=u\otimes v,\quad c_0=r^*z,\quad d_0=v^*D u,\quad e_0=v^*E z,\quad f_0=u^*F z.
$$
Write $A(u)=u^*Au$, and likewise for the other quadratic forms. Assume for all such $u,v$ and all complex $s\ne0$ that
$$
 Z(z)+|s|^2B(v)+|c_0/s|^2A(u)
 +2\mathrm{Re}\left[\bar s e_0-\frac{\bar c_0}{\bar s}f_0
                    -\frac{\bar s}{s}c_0d_0\right]\ge0. \tag{2}
$$
Define
$$
 r_0=2\sqrt{ab},\qquad g=\mathrm{Tr}\,Z+x r_0 .
$$

**Lemma 2.** Under (2),
$$
 \boxed{\quad
 2x\|D\|_{\rm F}\le g,\qquad
 \|E\|_{\rm F}^2\le2b g,\qquad \|F\|_{\rm F}^2\le2a g .\quad} \tag{3}
$$
In particular $g\ge0$. If $e=r/x$ and $c=e^*Ze$, we also have
$$
 \mathrm{Tr}\,Z\ge c,\qquad
 \|Z\|_{\rm F}^2\le g^2-x r_0 c . \tag{4}
$$

First average $s,-s$, minimize over phase and then modulus. This gives
$$
 2|c_0 d_0|\le G(z):=Z(z)+2|c_0|\sqrt{A(u)B(v)} .
$$
For $D\ne0$ take a product basis in which $|c_0|/x=|d_0|/\|D\|_{\rm F}$ termwise. Indeed, summing the difference of their normalized squares over any orthonormal basis of $v$ gives a traceless Hermitian form in $u$. A Fourier transform of an eigenbasis of that form makes its diagonal zero. For each resulting $u$, a separate choice of basis of $v$ by the same procedure equalizes the normalized squares. All products together still form an orthonormal basis. Summing the inequality and using Cauchy–Schwarz gives the first bound in (3). For $D=0$ sum in any product basis.

To control $E$, choose the phase at $|s|=R$ to minimize the first harmonic in (2) and bound the second harmonic above by $2|c_0 d_0|$. Then
$$
 2|R e_0-c_0\bar f_0/R|
 \le 2G(z)+\left(R\sqrt{B(v)}-|c_0|\sqrt{A(u)}/R\right)^2 .
$$
If $B(v)>0$ and $|c_0|^2A(u)>0$, take $R>R'>0$ with $RR'=|c_0|\sqrt{A(u)/B(v)}$. The right sides at $R,R'$ coincide. Multiply the left expressions inside the moduli by $R,R'$ respectively and subtract, eliminating $f_0$. Divide by $R+R'$ to obtain
$$
 2(R-R')|e_0|\le2G(z)+B(v)(R-R')^2.
$$
The difference may be any positive number, so $|e_0|^2\le2B(v)G(z)$. If $B(v)=0$ let $R$ tend to infinity. If $|c_0|^2 A(u)=0$, first take $R$ to zero to get $c_0\bar f_0=0$, and then vary $R$. This covers all cases.

For every $\theta>0$ the operator
$$
 R_\theta=Z+\theta ee^*+(x^2/\theta)A\otimes B
$$
is block positive since $R_\theta(z)\ge G(z)$. For fixed unit $u$, let $E_u$ take $v$ to $E(u\otimes v)$ and $R_{\theta,u}$ denote the compression of $R_\theta$ at $u$. In an eigenbasis of any unitary on $\mathcal Y$ sum the bound $|v^*E_u v|\le\sqrt{2B(v)R_{\theta,u}(v)}$ and apply Cauchy–Schwarz. Trace norm duality yields
$$
 \|E_u\|_{\rm F}^2\le\|E_u\|_1^2\le2b\,\mathrm{Tr}\,R_{\theta,u}.
$$
Sum over a basis of $u$ and take $\inf_{\theta>0}\mathrm{Tr}\,R_\theta=g$. Interchanging the two factors gives the bound for $F$.

Finally $\mathrm{Tr}\,R_\theta\ge\|R_\theta\|_{\rm F}\ge e^*R_\theta e\ge c+\theta$ by [the block norm inequality](en/triangular.md). Letting $\theta\to\infty$ proves the first part of (4). For the second, set $S=(x^2/\theta)A\otimes B$. Then
$$
 \begin{aligned}
 \|Z\|_{\rm F}^2
 &=\|R_\theta\|_{\rm F}^2-2\theta c-\theta^2
    -2\mathrm{Tr}(R_\theta S)+\|S\|_{\rm F}^2\\
 &\le(\mathrm{Tr}\,R_\theta)^2-2\theta c-\theta^2+(x^2ab/\theta)^2
 \end{aligned}
$$
by separability of $S$. Take $\theta=x\sqrt{ab}$ when $ab>0$, and use the limit $\theta\downarrow0$ when $ab=0$. This proves the lemma.

## 2. Compression to the hyperplane

Take a trace-one block-positive $W$ and put $Y=PWP,\ t=\mathrm{Tr}\,Y,\ y=\|Y\|_{\rm F}$. By [cone duality](hyperplane-ball.md#2-compression-of-arbitrary-witnesses), $\rho(\psi)=\inf_{y>0}t/y$. We have $t\ge0$, with $t=0$ forcing $W=\psi\psi^*$ and $Y=0$. Write in Schmidt coordinates
$$
 \psi=\sqrt h(|00\rangle+r),\qquad x=\|r\|=\sqrt{(1-h)/h},\qquad e=r/x .
$$
Let $0,1$ on each factor denote the leading direction and its full orthogonal complement, respectively. Thus $11=\mathcal X\otimes\mathcal Y$ contains $r$. Let $J:11\to\psi^\perp$ be $Jz=z-|00\rangle r^*z$. The compression of $Y$ by $\mathrm{diag}(I_{01},I_{10},J)$ has the blocks
$$
 \begin{pmatrix} B&D&E\\D^*&A&F\\E^*&F^*&Z\end{pmatrix}.
$$
Both $A,B$ are positive semidefinite by product positivity. Testing the product vector
$$
 (s|0\rangle+u)\otimes(-c_0|0\rangle/s+v)
$$
in $\psi^\perp$ gives exactly (2), so Lemma 2 applies.

Write $\Lambda=(J^*J)^{-1/2}=I-(1-\sqrt h)ee^*$. Replacing $J$ by $J\Lambda$ gives an isometry onto the last summand of $\psi^\perp$. Consequently, with $c=e^*Ze$,
$$
 \begin{aligned}
 t&=a+b+\mathrm{Tr}\,Z-(1-h)c,\\
 \|\Lambda Z\Lambda\|_{\rm F}^2
 &=\|Z\|_{\rm F}^2-2(1-h)\|Ze\|^2+(1-h)^2c^2\\
 &\le\|Z\|_{\rm F}^2-(1-h^2)c^2 .
 \end{aligned}
$$
In the other two off-diagonal blocks $\|\Lambda\|_\infty\le1$ suffices. Put $L=a+b$, $u_0=L-r_0$ and $b_0=\mathrm{Tr}\,Z-c$. The four real numbers $g,b_0,r_0,u_0$ are nonnegative by the lemma. We have
$$
 \begin{gathered}
 c=g-xr_0-b_0,\qquad L=r_0+u_0,\qquad
 t=h g+(1-h)b_0+(1-hx)r_0+u_0,\\
 y^2\le \mathcal P=
 L^2-r_0^2/2+(1+1/(2x^2))g^2+4Lg-xr_0c-(1-h^2)c^2 . \tag{5}
 \end{gathered}
$$

## 3. Comparing the quadratic coefficients

Write $D_x=1-x+x^2$ and $K=1+1/(2h(1-h))=(x^4+4x^2+1)/(2x^2)$. Substituting $h=1/(1+x^2)$ into (5), the coefficients of $\mathcal P$ divided by those of $t^2$ are as follows. Each denominator coefficient is positive.

| Monomial | Ratio |
|---|---|
| $g^2$ | $K$ |
| $g b_0$ | $x^2+2$ |
| $g r_0$ | $M(x)=(x^5+4x^4+2x^3+8x^2-x+4)/(2D_x)$ |
| $g u_0$ | $2(x^2+1)$ |
| $b_0^2$ | $-(x^2+2)/x^2$ |
| $b_0 r_0$ | $(1-2x^2-x^4)/(2xD_x)$ |
| $b_0 u_0$ | $0$ |
| $r_0^2$ | $(x^4+4x^2+1)/(2D_x^2)$ |
| $r_0 u_0$ | $(x^2+1)/D_x$ |
| $u_0^2$ | $1$ |

For $0<x\le1/2$, all ratios other than the first are strictly below $K$. In detail, $K\ge33/8$ on this interval. For $M(x)<K$ the required sign is $x^5+3x^4+2x^3+x<1$, which holds at $1/2$ and hence throughout. For $b_0 r_0$ the difference has the sign of $x^4+4x^2-2x+1>0$. The $r_0^2$ and $r_0 u_0$ ratios are at most three and two respectively, since
$$
 6D_x^2-(x^4+4x^2+1)=(x-1)^2(5x^2-2x+5),\qquad
 2D_x-(x^2+1)=(x-1)^2 .
$$
The other entries are immediate. This proves the second inequality in (1).

For $1/2\le x\le23/10$, all ratios except the three products of $g$ with a different variable are at most five. Indeed $K\le5$ by the endpoints, and $D_x\ge3/4$ suffices for $b_0 r_0$. Each of the three exceptional ratios is at most 31. For $M(x)$ the derivative times $2D_x^2$ is
$$
 3x^6+4x^5-5x^4+12x^3-x^2+8x+3.
$$
Its coefficients in powers of $x-1/2$ are positive and $M(23/10)=24465383/798000<31$. The exceptional monomials in $t^2$ have sum $2h g(t-h g)\le t^2/2$. Hence $y^2\le18t^2$ and $y\le(17/4)t$.

For $x\ge23/10$ we have $h\le100/629$. The [second-order bound at a pure projector](hyperplane-ball.md#3-a-second-order-estimate-at-a-pure-state) gives
$$
 (1-2h)y^2\le(1+4h(4+h)+8h^2)t^2+12h\,t y .
$$
Substituting $y/t=17/4$ makes the left side strictly larger even at $h=100/629$. Thus $y\le(17/4)t$ throughout this range. This proves the first inequality of (1).

## 4. Sharpness and equality

If $\psi=\sqrt h|00\rangle+\sqrt{1-h}|11\rangle$ take $W=(\psi\psi^*)^\Gamma$. On the complement of $\psi$ in the span of $|00\rangle,|11\rangle$, the compression has expectation $2h(1-h)$, while the $01,10$ cross entry is $\sqrt{h(1-h)}$. All other blocks vanish. Hence $y^2/t^2=K$, giving equality for Schmidt rank two in the second range.

Conversely suppose $\rho(\psi)=1/\sqrt K$ in the second range. Normalize a sequence of compressions by $t$ and pass to a convergent subsequence, which exists by (5) and the bound just proved in fixed dimensions. Its limit on $\psi^\perp$ has trace one, norm $\sqrt K$ and is nonnegative on every product vector in $\psi^\perp$. These properties suffice for (2)–(5), irrespective of the existence of an ambient limiting witness. The strict coefficient comparisons force $b_0=r_0=u_0=0$. Thus $A=B=0$ and $c=g>0$. Equation (4) and $e^*Ze=g$ imply $Z=gee^*$. Equality is also necessary in $2x\|D\|_{\rm F}\le g$, so $D\ne0$. The pointwise bound before (3), followed by continuity, gives
$$
 |v^*Du|\le\frac g{2x}|e^*(u\otimes v)|\quad\text{for all }u,v .
$$
In coordinates the modulus on the right is $|v^*S\bar u|$ for a matrix $S$ of rank equal to the Schmidt rank of $e$. Consequently $Du$ is collinear with $S\bar u$ and vanishes when $S\bar u=0$. If $S$ had rank at least two, take two vectors with linearly independent images under $S$ after conjugation. Applying collinearity to their sum and then to the first plus $i$ times the second forces both proportionality constants to vanish. Every nonzero image can be paired with an independent one, so this would give $D=0$. Hence $e$ has Schmidt rank one and $\psi$ has Schmidt rank two.
