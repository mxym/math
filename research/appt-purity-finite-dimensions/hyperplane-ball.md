# Separable Frobenius balls inside a hyperplane

**Further bound.** The [sharp estimate for a large Schmidt coefficient](hyperplane-sharp.md) gives the exact radius for Schmidt rank two and $4/5\le h<1$, and a uniform lower bound of $4/17$ for all ranks when $h\le4/5$.

Fix a bipartite unit vector $\psi$ in finite complex dimensions $m,n\ge2$. Write $Q=\psi\psi^*$, $P=I-Q$, $U=\mathrm{Tr}_B Q$, $V=\mathrm{Tr}_A Q$,
$$
 h=\|U\|_\infty,\qquad d=\mathrm{Tr}\,U^2 .
$$
Thus $h$ is the largest squared Schmidt coefficient and $h^2\le d\le h$. In this note the center is the **unnormalized** projector $P$ and perturbations are Hermitian, with no trace constraint. Let $\rho(\psi)$ be the largest $r$ such that $P+E$ is separable for every $E=PEP$ with $\|E\|_{\rm F}\le r$.

[Chen and Đoković](https://arxiv.org/abs/1404.0738) studied the maximal faces supported on hyperplanes, including their [dimension formula](https://arxiv.org/abs/1501.00745). The classical [Gurvits–Barnum ball](https://arxiv.org/abs/quant-ph/0204159) has center $I$. Here we estimate radii inside the hyperplane after removing a direction from that center. These are research drafts with no priority claim.

## 1. Results

**Theorem 1.** The radius is positive exactly when $\psi$ is entangled. The following limits are uniform in both local dimensions and in the remaining Schmidt coefficients:
$$
 \begin{aligned}
 \rho(\psi)&\longrightarrow 1 &&(h\longrightarrow0),\\
 \rho(\psi)&=\sqrt{2(1-h)}\,\big(1+O(1-h)\big)
     &&(h\longrightarrow1,\ h<1).
 \end{aligned} \tag{1}
$$
The loss $1-\rho(\psi)$ in the first limit has order $h$, with uniform bounds in Section 3. For an explicit bound, whenever $\sqrt d\le H<1/2$, define $C$ to be the positive root of
$$
 (1-2H)C^2=1+4H(4+H^2)+8H^2+4H\sqrt{4+H^2}\,C . \tag{2}
$$
Then $\rho(\psi)\ge1/C$. In particular $\sqrt d\le0.12$ gives $\rho(\psi)\ge4/11$ by substitution.

**Corollary 2.** If $0\le\alpha\le1$, $E=PEP$ and $\|E\|_{\rm F}\le(1-\alpha)\rho(\psi)$, then
$$
 P+\alpha Q+E
$$
is separable. Indeed for $\alpha<1$ it is the convex combination of $I$ with weight $\alpha$ and $P+E/(1-\alpha)$ with weight $1-\alpha$. At $\alpha=1$ it is $I$.

## 2. Compression of arbitrary witnesses

By cone duality it suffices to consider block-positive $W$ of trace one. Such a $W$ is Hermitian with nonnegative quadratic form on all product vectors. Put
$$
 Y=PWP,\qquad t=\mathrm{Tr}\,Y=1-\langle\psi,W\psi\rangle,\qquad
 y=\|Y\|_{\rm F},\qquad A=\mathrm{Tr}_B Y,\qquad B=\mathrm{Tr}_A Y.
$$
The two partial traces of $W^2$ are bounded above in positive semidefinite order by the respective partial traces of $W$. For example, put an arbitrary first-factor vector of norm one in row one and sum $\|W_{1j}\|_{\rm F}^2\le\mathrm{Tr}(W_{11})\mathrm{Tr}(W_{jj})$ over $j$. This block bound is recalled in [the comparison proof](quantitative-flat.md#1-a-second-moment-test-used-twice). In particular $\|W\|_{\rm F}\le1$, $t\ge0$, and $t=0$ forces $W=Q$ by Cauchy–Schwarz. Thus
$$
 \rho(\psi)=\inf_{W:\,y>0}\frac t y .\tag{3}
$$
Indeed the minimum of $\mathrm{Tr}(W(P+E))$ over the stated perturbations is $t-r y$.

The key estimate holds without requiring $\psi$ to be an eigenvector of $W$. The identity
$$
 W-W^2=Y+tQ-(W-Q)^2
$$
follows by writing $W$ in the splitting $Q\oplus P$. Taking partial traces gives
$$
 A+tU\succeq0,\quad B+tV\succeq0,\qquad
 \|A\|_{\rm F},\|B\|_{\rm F}\le\sqrt{4+d}\,t . \tag{4}
$$
In fact the two positive matrices have trace $2t$. Subtract $tU$ or $tV$ and discard the nonpositive cross term in the squared norm. Also $Y$ is nonnegative on product vectors orthogonal to $\psi$ and $Y\psi=0$.

## 3. A second-order estimate at a pure state

For Hermitian $T$ set $H_T=\mathrm{Tr}_B T$, $K_T=\mathrm{Tr}_A T$ and use first-factor partial transpose $\Gamma$. Consider the cubic
$$
 \begin{aligned}
 G(T)={}&\mathrm{Tr}\,T^3+\mathrm{Tr}[(T^\Gamma)^3]
 +\mathrm{Tr}\,H_T^3+\mathrm{Tr}\,K_T^3-3\mathrm{Tr}[(H_T\otimes K_T)T]\\
 &-\tfrac12[3(\mathrm{Tr}\,T)\mathrm{Tr}\,T^2-(\mathrm{Tr}\,T)^3].
 \end{aligned}
$$
It is nonnegative for block-positive $T$. For clarity, compress on one factor by a standard complex Gaussian $g$ to get $T_g$, and average
$$
 2\mathrm{Tr}\,T_g^3-3(\mathrm{Tr}\,T_g)\mathrm{Tr}\,T_g^2+(\mathrm{Tr}\,T_g)^3 .
$$
This equals six times the third elementary symmetric polynomial of the eigenvalues before taking expectations. Average the two choices of factor. The result is $2G(T)$, by the six Gaussian pairings in [the cubic computation](uniform-ball.md#41-小乘积期望). The identity holds for every Hermitian $T$.

Since the cubic above on compressed matrices is a sum of three-by-three principal minors, its value and first derivative vanish at matrices of rank at most one. Hence $G$ and its gradient vanish at every pure projector and every positive multiple of one. Differentiating the gradient along the curve $(\psi+u v)(\psi+u v)^*$ shows that the Hessian at $Q$ kills every $\psi v^*+v\psi^*$. Now $G(Q+uW)\ge0$ for $u\ge0$, so its quadratic coefficient is nonnegative. The difference $W-Y$ has precisely the displayed tangent form, so the quadratic coefficient in $G(Q+uY)$ is the same. No block positivity of $Y$ on the entire space has been assumed.

Put $M=Q^\Gamma$. Expanding, using $QY=0$, gives
$$
 \begin{aligned}
 y^2\le t^2
 &+2\mathrm{Tr}(U A^2)+2\mathrm{Tr}(V B^2)
 -2\mathrm{Tr}[(A\otimes B)Q]\\
 &+2\mathrm{Tr}[M(Y^\Gamma)^2]
 -2\mathrm{Tr}[(A\otimes V+U\otimes B)Y]. \tag{5}
 \end{aligned}
$$
For example the two full cubic traces contribute $3\mathrm{Tr}[M(Y^\Gamma)^2]$, and the bracket in the second line of $G$ contributes $-3(y^2-t^2)/2$ after its prefactor. If $\sqrt d\le H$ then $\|M\|_\infty,\|U\|_\infty,\|V\|_\infty\le H$. With $A'=A+tU$ and $B'=B+tV$ as in (4),
$$
 -\mathrm{Tr}[(A\otimes B)Q]
 \le t\mathrm{Tr}[(A'\otimes V+U\otimes B')Q]\le4H^2t^2 .
$$
Use (4) in the other terms, and Frobenius Cauchy–Schwarz on the final trace, to get
$$
 (1-2H)y^2\le[1+4H(4+H^2)+8H^2]t^2+4H\sqrt{4+H^2}\,t y .
$$
This proves (2) and the first limit in (1), since $d\le h$.


The order of the loss in the first limit can be made sharp as well. For each unit vector $x$ the compression $\langle x|Y|x\rangle$ has at most one strictly negative eigenvalue, since it is nonnegative on a subspace of codimension at most one. Its negative eigenvalue has modulus at most $y$. Consequently
$$
 -\mathrm{Tr}[(A'\otimes V)Y]\le2h t y,\qquad
 |\mathrm{Tr}[(U\otimes V)Y]|\le d\, y\le h y.
$$
After expanding $A=A'-tU$, and likewise for $B$, the last term in (5) is bounded above by $12h t y$. Using the actual operator norms in the other terms, for $h<1/2$ we obtain
$$
 (1-2h)y^2\le[1+4h(4+h)+8h^2]t^2+12h\,t y .
$$
The positive quadratic root for $y/t$ is $1+15h+O(h^2)$ at zero. Conversely take a Schmidt basis and let $W$ be the partial transpose of the projector onto $(|00\rangle+|11\rangle)/\sqrt2$, using the first two Schmidt directions. If $z$ is the sum of the first two squared Schmidt coefficients, then $\langle\psi,W\psi\rangle=z/2$, $\langle\psi,W^2\psi\rangle=z/4$ and
$$
 \rho(\psi)\le\frac{1-z/2}{\sqrt{1-z/2+z^2/4}}\le1-z/4\le1-h/4 .
$$
The second inequality follows by squaring, with difference $z^2(z^2-10z+20)/64$ after clearing the denominator. Hence $1-\rho(\psi)$ is bounded above and below by positive absolute constants times $h$ as $h$ tends to zero.

## 4. The estimate near a product vector

It remains to give a uniform positive lower bound when $1/8\le h<1$ stays away from one, and to get the second limit in (1). Write
$$
 \psi=\sqrt h(|00\rangle+r),\qquad \sigma=\|r\|=\sqrt{(1-h)/h}\in(0,\sqrt7].
$$
Here the labels $0,1$ on either factor mean the leading Schmidt direction and its full orthogonal complement, respectively, so $r$ lies in $11$. Define the blocks
$$
 \ell=Y_{00,00},\quad A_1=Y_{10,10},\quad B_1=Y_{01,01},\quad
 a=\mathrm{Tr}\,A_1,\quad b=\mathrm{Tr}\,B_1,\quad D=Y_{01,10}.
$$
The blocks $A_1,B_1$ are positive semidefinite. By (4), $\ell+(a+b)/2\le2t$. Put
$$
 Jz=z-|00\rangle\langle r,z\rangle,\qquad
 Z=J^*YJ,\qquad E=Y_{01,\cdot}J,\qquad F=Y_{10,\cdot}J
$$
for the inclusion from $11$ and its associated blocks. From $Y\psi=0$ we get
$$
 \mathrm{Tr}\,Z=t+\ell/h-a-b,\qquad
 \ell=h^2 r^*Zr. \tag{6}
$$
In fact $Y_{00,11}r=-\ell$, and $Jr$ differs from $-|00\rangle/h$ by a multiple of $\psi$. The map $\mathrm{diag}(I_{01},I_{10},J)$ has range $\psi^\perp$ and smallest singular value at least one. Applying a left inverse to the resulting matrix of blocks gives
$$
 y^2\le a^2+b^2+\|Z\|_{\rm F}^2
       +2(\|D\|_{\rm F}^2+\|E\|_{\rm F}^2+\|F\|_{\rm F}^2). \tag{7}
$$

For $z=x\otimes y_1$ in $11$ write $c=r^*z$ and use quadratic-form notation $Z(z)=z^*Zz$. For every nonzero complex $s$ the product
$$
 (s|0\rangle+x)\otimes(-c|0\rangle/s+y_1)
$$
is perpendicular to $\psi$. Its expectation on $Y$ is nonnegative. Average the signs $s,-s$ to cancel the terms that involve $E,F$. At fixed $R=|s|$ choose the phase to minimize the $D$ term. Taking the infimum in $R$ gives
$$
 2|c|\,|y_1^*D x|
 \le Z(z)+2|c|\sqrt{A_1(x)B_1(y_1)} . \tag{8}
$$

We can sum this inequality **without losing a constant** in the term on the left. If $D\ne0$, choose an orthonormal basis of $x$ so that for every basis element
$$
 \sum_{y_1}\frac{|r^*(x\otimes y_1)|^2}{\sigma^2}
 =\frac{\|Dx\|^2}{\|D\|_{\rm F}^2}
$$
where the sum is over any orthonormal basis of the other factor. The difference is a traceless Hermitian form in $x$. A Fourier transform of an eigenbasis makes its diagonal zero. For each such $x$, choose the basis of $y_1$ separately by the same argument on the difference
$|r^*(x\otimes y_1)|^2/\sigma^2-|y_1^*Dx|^2/\|D\|_{\rm F}^2$.
These products still form an orthonormal basis. The two normalized moduli agree termwise. Summing (8) and applying Cauchy–Schwarz on the right gives
$$
 2\sigma\|D\|_{\rm F}\le\mathrm{Tr}\,Z+2\sigma\sqrt{ab} . \tag{9}
$$
If $D=0$, sum in any product basis. Also (8) implies block positivity of $Z+u rr^*+u^{-1} A_1\otimes B_1$ for every $u>0$. Its Frobenius norm is bounded by its trace. Use the triangle inequality and minimize in $u$ to get
$$
 \|Z\|_{\rm F}\le\mathrm{Tr}\,Z+4\sigma\sqrt{ab}. \tag{10}
$$

For completeness the other cross terms admit a uniform bound with no division by $\sigma$. For independent standard complex Gaussian vectors $x,y_1$, write
$e=y_1^*E z,\ f=x^*Fz$.
The modulus of the first Fourier coefficient of the nonnegative quadratic form, at $s=R e^{i\theta}$, is $|R e-(c/R)\bar f|$. It is at most the constant coefficient
$Z(z)+R^2 B_1(y_1)+|c|^2 R^{-2}A_1(x)$.
For $R=1,2$ its expectation is at most
$$
 L=\mathrm{Tr}\,Z+4(a+b)+2\sigma^2(a+b).
$$
Here $\mathbb E|c|^2A_1(x)\le2\sigma^2 a$ by Gaussian pairing. Combining twice the expression at 2 with the negative of that at 1 and dividing by 3 gives $\mathbb E|e|\le L$. Exchanging the factors gives $\mathbb E|f|\le L$. The [Gaussian moment estimate (8)](uniform-ball.md#2-几条高斯估计) gives
$$
 \|E\|_{\rm F},\|F\|_{\rm F}\le \sqrt{32}\,L . \tag{11}
$$
Briefly, conditioning on $y_1$ yields $\mathbb E|e|^2\ge\|E\|_{\rm F}^2$ and $\mathbb E|e|^4\le32(\mathbb E|e|^2)^2$ using the fourth moment of a Gaussian quadratic form. Interpolation gives (11).

By (6), (9), and $\ell+(a+b)/2\le2t$,
$$
 0\le 2\sigma\|D\|_{\rm F}
 \le(1+2/h)t-\big(1+1/(2h)-\sigma\big)(a+b).
$$
The coefficient of $a+b$ in parentheses is $1+(\sigma-1)^2/2$. Thus $a+b\le17t$ and $\mathrm{Tr}\,Z\le17t$. By (7), (9)–(11), $y/t$ stays bounded uniformly on every closed subinterval of $[1/8,1)$. This proves positivity for all entangled $\psi$ in view of Section 3.

Now take $\sigma\le1/2$. Since $\ell/h\le(1-h)\|Z\|_{\rm F}$, (6) and (10) give
$$
 \|Z\|_{\rm F}\le t+(1-h)\|Z\|_{\rm F}-(1-2\sigma)(a+b),
 \qquad \|Z\|_{\rm F}\le t/h .
$$
Hence $\mathrm{Tr}\,Z\le t/h-a-b$ and (9) implies
$2\sigma\|D\|_{\rm F}\le t/h$, $a+b\le2t/h$. Thus $L\le 10t/h$, and (7) gives
$$
 y^2\le(t/h)^2\big(1/(2\sigma^2)+12805\big).
$$
Together with (3) this gives
$$
 \rho(\psi)\ge\frac{\sqrt{2h(1-h)}}{\sqrt{1+25610\sigma^2}} . \tag{12}
$$
For an upper bound, take a real Schmidt basis and use $W=Q^\Gamma$. Then $\langle\psi,W\psi\rangle=d\ge h^2$. The $01,10$ block of $PWP$ has squared Frobenius norm $h(1-h)$ and so does its adjoint. Therefore
$$
 \rho(\psi)\le\frac{1-h^2}{\sqrt{2h(1-h)}} .
$$
This proves the second limit in (1) with matching leading constant.

If $h=1$ take $\psi=|00\rangle$. For every positive $\varepsilon$, the perturbation $\varepsilon(|01\rangle\langle10|+|10\rangle\langle01|)$ is supported on $P$, and the partial transpose of the perturbed projector has a principal two-by-two minor of determinant $-\varepsilon^2$. Thus the radius is zero.
