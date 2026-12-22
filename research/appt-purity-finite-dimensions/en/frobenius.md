# PPT implies separability for a positive perturbation with squared Frobenius norm up to 2.04

**Yongxian Zhang** · AI-assisted research draft. English proof of the [squared norm theorem](../frobenius-204.md). All finite decimals are exact rational numbers. The inequalities are analytic and a [short script](../frobenius-204-check.py) verifies the numerical comparisons.

**Theorem.** On any finite complex bipartite space let
$$
 Z=I+X+E,\qquad X\succeq0,\quad \|X\|_{\rm F}^2\le2.04,\quad
 E=E^*,\quad \|E\|_{\rm F}\le0.0001.
$$
Then PPT implies separability, and APPT implies absolute separability. More precisely, if $Z$ is PPT and a trace-one block-positive $W$ satisfies $\mathrm{Tr}(WZ)\le0$, then for first-factor partial transpose $\Gamma$,
$$
 W=(\psi\psi^*)^\Gamma,\qquad \|\psi\|=1,\qquad Z^\Gamma\psi=0. \tag{1}
$$

When $E=0$ this covers $I+bP$ for any projection $P$ with $b\ge0$ and $b^2\mathrm{rank}\,P\le2.04$. Large individual eigenvalues and rank growing with the dimension are both allowed. The PPT hypothesis is needed. See the [rank-restricted radii](rank.md) for an application.

## 1. Large negative part implies low marginal purities

For a trace-one block-positive $W$ with marginals $H,K$ put $v=\mathrm{Tr}\,W_-^2$ and $z=\mathrm{Tr}\,W^2\le1$. We claim
$$
 2v>3/4\quad\Longrightarrow\quad\max(\mathrm{Tr}\,H^2,\mathrm{Tr}\,K^2)\le1-2v . \tag{2}
$$
By the [half-marginal estimate](half.md) it suffices to prove that a largest marginal eigenvalue $a\ge1/2$ implies $v\le3/8$.

Take an eigenbasis of this marginal as the row basis and let $b=1-a$. If $b=0$, only one positive semidefinite block remains. Otherwise set $t=\sqrt{a/b}\ge1$ and divide the first block row and column by $t$, obtaining
$$
 W_0=\begin{pmatrix}A&C\\ C^*&B\end{pmatrix}.
$$
It is block positive with $\mathrm{Tr}\,A=\mathrm{Tr}\,B=b,\ A\succeq0$ and the corresponding marginal has largest eigenvalue $b$. The [block norm bound](triangular.md) gives $\|C\|_{\rm F}\le b$. Normalize and apply the half-marginal estimate keeping just the first marginal eigenvalue in the purity. This gives $\|(W_0)_-\|_{\rm F}\le\sqrt{3/2}\,b$. By
$$
 \|D_-\|_{\rm F}=\max_{T\succeq0,\ \|T\|_{\rm F}\le1}-\mathrm{Tr}(DT),
$$
this quantity is subadditive and cannot increase upon adding a positive semidefinite matrix. The Hermitian matrix with only the cross blocks $C,C^*$ has negative part of norm $\|C\|_{\rm F}$. Thus
$$
 \sqrt v\le\sqrt{3/2}\,b+(t-1)b
 =\sqrt{ab}+(\sqrt{3/2}-1)b\le\sqrt{3/8}.
$$
This proves (2).

Now suppose $W$ is as in the theorem. Put $\eta=0.0001,\ \varepsilon=0.0199$. Since
$$
 1-\eta\le-\mathrm{Tr}(WX)\le\sqrt{2.04\,v},
$$
we obtain $2v\ge1-\varepsilon=0.9801$. Thus by (2) and the [square root bound](triangular.md),
$$
 \mathrm{Tr}\,H^2,\mathrm{Tr}\,K^2\le\varepsilon,\qquad
 \sqrt z\ge2v+\mathrm{Tr}[W(\sqrt H\otimes\sqrt K)]\ge0.9801 . \tag{3}
$$
The last trace is nonnegative by separability of the tensor product.

## 2. Extracting a pure direction from a cubic inequality

For any block-positive $T$ let $H_T,K_T$ be its marginals. Then
$$
 \begin{aligned}
 \mathrm{Tr}\,T^3+\mathrm{Tr}[(T^\Gamma)^3]\ \ge\
 &\ [3(\mathrm{Tr}\,T)\mathrm{Tr}\,T^2-(\mathrm{Tr}\,T)^3]/2\\
 &+3\mathrm{Tr}[(H_T\otimes K_T)T]-\mathrm{Tr}\,H_T^3-\mathrm{Tr}\,K_T^3 . \tag{4}
 \end{aligned}
$$
Here is a derivation. Use the normalization $\mathrm{Tr}\,T=1$, write $H'=H_T,\ K'=K_T$ and let $S$ be the left side of (4). For a vector $g$ of independent standard complex Gaussians on the first factor set $T_g=(g^*\otimes I)T(g\otimes I)\succeq0$. Its third elementary symmetric function is nonnegative, so
$$
 2\mathrm{Tr}(T_g^3)\ge3(\mathrm{Tr}\,T_g)\mathrm{Tr}(T_g^2)-(\mathrm{Tr}\,T_g)^3.
$$
Expanding in blocks and pairing the three Gaussian coordinates against their conjugates in all six permutations gives
$$
 \begin{aligned}
 \mathbb E\mathrm{Tr}(T_g^3)
 &=\mathrm{Tr}(K')^3+3\mathrm{Tr}[(I\otimes K')T^2]+S,\\
 \mathbb E[(\mathrm{Tr}\,T_g)\mathrm{Tr}(T_g^2)]
 &=\mathrm{Tr}(K')^2+\mathrm{Tr}\,T^2+2\mathrm{Tr}[(H'\otimes K')T]
   +2\mathrm{Tr}[(H'\otimes I)T^2],\\
 \mathbb E(\mathrm{Tr}\,T_g)^3
 &=1+3\mathrm{Tr}(H')^2+2\mathrm{Tr}(H')^3 .
 \end{aligned}
$$
Here $\mathrm{Tr}(K')^j$ denotes the trace of the power, and likewise for $H'$. Repeat with the other factor and average the two inequalities. The mixed terms involving $T^2$ cancel. Homogeneity yields (4), including the zero trace case since then $T=0$.

Let $s$ be the sum of the cubes of all positive eigenvalues of $W$ and $W^\Gamma$ together, with $\lambda$ the largest of these eigenvalues. Then
$$
 s\ge(3z-1)/2-2\varepsilon^{3/2}>0.935,\qquad
 s^2\le z(\lambda s+2\varepsilon).
$$
The first inequality uses (4), (3) and positivity on $H\otimes K$. For the second set $C=W_+^2,\ F=((W^\Gamma)_+)^2$. We have $s=\mathrm{Tr}[W(C+F^\Gamma)]$ and $\mathrm{Tr}(C^2+F^2)\le\lambda s$. For positive $C,F$,
$$
 |\mathrm{Tr}(CF^\Gamma)|\le\mathrm{Tr}[(\mathrm{Tr}_A C)(\mathrm{Tr}_A F)].
$$
Indeed take $C=uu^*,F=vv^*$ by spectral decomposition. The left side is $|\sum_{ij}\langle u_i,v_j\rangle\langle v_i,u_j\rangle|$ in row notation, so Cauchy–Schwarz suffices. Both second marginals in the trace on the right are bounded above by $K$. In fact $C\preceq W^2$ and $F\preceq(W^\Gamma)^2$, and either marginal of the square of a trace-one block-positive operator is bounded above by the corresponding marginal of that operator. To see this, choose any first row in the desired factor and sum $\|W_{1j}\|_{\rm F}^2\le\mathrm{Tr}(W_{11})\mathrm{Tr}(W_{jj})$ over $j$. This proves the second inequality for $s$.

Consequently
$$
 \lambda\ge\frac32-\frac{1/2+0.00562}{0.9801^2}-\frac{2\varepsilon}{0.935}>0.931 .
$$
Since $\lambda^2+v>1$, this eigenvalue belongs to $W^\Gamma$. Write
$$
 W^\Gamma=\lambda Q+Y,\quad Q=\psi\psi^*,\quad Y\psi=0,\quad
 t=1-\lambda=\mathrm{Tr}\,Y,\quad y=\|Y\|_{\rm F},\quad M=Q^\Gamma.
$$
We have $0\le t<0.069$. When $t=0$, $z\le1$ gives $Y=0$ and PPT gives (1). Suppose henceforth that $t>0$.

Let $U,V$ be the marginals of $Q$ and $A,B$ those of $Y$. Put $d=\mathrm{Tr}\,U^2=\mathrm{Tr}\,V^2$. The marginal bound on the square of $W^\Gamma$ gives
$$
 A+\lambda tU,\ B+\lambda tV\succeq0,\qquad
 d\le\varepsilon/\lambda^4,\quad
 \|A\|_{\rm F},\|B\|_{\rm F}\le\sqrt{4+d}\,t . \tag{5}
$$
Indeed the marginals $\bar H,K$ dominate $\lambda^2 U,\lambda^2 V$, yielding the purity bound. The two positive matrices on the left have trace $(1+\lambda)t\le2t$. Subtract $\lambda tU$ or $\lambda tV$ and discard the nonpositive cross term in the squared norm.

## 3. A second-order bound for the residual

For $0\le u\le1/\lambda$ the matrix $Q+uY=(1-\lambda u)Q+uW^\Gamma$ is block positive. Apply (4). The constant and linear terms agree on both sides, so comparison of second-order terms gives
$$
 \begin{aligned}
 y^2\le t^2
 &+2\mathrm{Tr}(U A^2)+2\mathrm{Tr}(V B^2)-2\mathrm{Tr}[(A\otimes B)Q]\\
 &+2\mathrm{Tr}[M(Y^\Gamma)^2]-2\mathrm{Tr}[(A\otimes V+U\otimes B)Y]. \tag{6}
 \end{aligned}
$$
Indeed the two cubic traces on the left of (4) have combined constant $1+\mathrm{Tr}\,U^3$, linear coefficient $3\mathrm{Tr}[(U\otimes V)Y]$ and quadratic coefficient $3\mathrm{Tr}[M(Y^\Gamma)^2]$, using $(M^2)^\Gamma=U\otimes V$ and $QY=0$. The first line on the right of (4) gives quadratic coefficient $3(y^2-t^2)/2$. Substitute $H_T=U+uA,\ K_T=V+uB$ in its second line to obtain (6).

Take $h\ge\sqrt d$ so that the operator norms of $U,V,M$ are at most $h$. In the third trace on the right of (6) write $A=A'-\lambda t U,\ B=B'-\lambda t V$. By (5) both $A',B'$ are positive with trace at most $2t$. The product term has nonnegative expectation on $Q$, and
$$
 \mathrm{Tr}[(A'\otimes V)Q]\le h\,\mathrm{Tr}(A'U)\le2h^2t
$$
with the same bound after swapping the factors. Thus $-\mathrm{Tr}[(A\otimes B)Q]\le4h^2t^2$. Use Frobenius norms on the last trace to get
$$
 (1-2h)y^2\le[1+4h(4+h^2)+8h^2]t^2+4h\sqrt{4+h^2}\,ty. \tag{7}
$$

Each row below takes $t\le a$ to $\sqrt d\le h,\ y\le Ct,\ t\le b$.

| $a$ | $h$ | $C$ | $b$ |
|---:|---:|---:|---:|
| 0.069 | 0.163 | 3.55 | 0.052 |
| 0.052 | 0.157 | 3.43 | 0.037 |
| 0.037 | 0.153 | 3.35 | 0.028 |
| 0.028 | 0.150 | 3.29 | 0.025 |

Specifically $h^2(1-a)^4\ge\varepsilon$. For $L=(1-2h)C^2-1-4h(4+h^2)-8h^2$ we have $L>0,\ L^2\ge16h^2(4+h^2)C^2$, so (7) gives $y\le Ct$. Then $\lambda^2=z-y^2\ge0.9801^2-C^2a^2\ge(1-b)^2$. The comparisons can be checked [using rational arithmetic](../frobenius-204-check.py).

## 4. Preserving diagonal terms in the orthogonal complement

We need
$$
 \mathrm{Tr}(Y^\Gamma |M|)\ge-d^{3/2}y . \tag{8}
$$
Use Schmidt coordinates $\psi=\sum_i s_i|ii\rangle$ with $s_i>0$, taking conjugate coordinates after the appropriate partial transpose. We have $|M|^\Gamma=\sqrt U\otimes\sqrt V$. In the span of $|ii\rangle$ regard $s=(s_i)$ as a unit column and put $P=I-ss^*$ and $D_0=\mathrm{diag}(s_i^2)$. The $i$-th diagonal entry of $P D_0 P$ is $s_i^2(1-2s_i^2+d)$. Decompose $P D_0 P/(1+d)$ as a sum of terms $vv^*$ with $v\perp s$. Regard each term as the projector with vector $\sum_i v_i |ii\rangle$, without normalizing. Add weight $|v_i v_j|$ at $|ij\rangle$ for every $i\ne j$ using the [phase average](triangular.md) with the phase of $v_i$ retained on one factor. This gives a separable operator whose product vectors are all orthogonal to $\psi$, since their diagonal projection is precisely $\sum_i v_i|ii\rangle$.

By Cauchy–Schwarz the total added weight at $|ij\rangle$ is at most $s_i s_j$ from the diagonal formula above. Fill any shortfall with product projectors $|ij\rangle\langle ij|$. The resulting operator pairs nonnegatively with $Y$ since $Y$ is nonnegative on product vectors orthogonal to $\psi$. In this pairing $P D_0 P$ may be replaced by $D_0$ because $YQ=0$. Hence
$$
 \mathrm{Tr}(Y^\Gamma |M|)
 \ge\frac{d}{1+d}\sum_i s_i^2\langle ii|Y|ii\rangle
 \ge-d^{3/2}y .
$$

## 5. Applying the PPT condition

Set $w=\mathrm{Tr}(MZ)=\psi^*Z^\Gamma\psi\ge0$. Then $w\le1+\sqrt{2.04}+\eta$. Since $X\succeq0$,
$$
 \mathrm{Tr}(M_- X)\ge-\mathrm{Tr}(MX)\ge1-w-\eta .
$$
Using $\|2M_-\|_{\rm F}^2=2(1-d)$ gives
$$
 \|X-2M_-\|_{\rm F}^2\le0.04+4\eta+4w-2d=:T-2d .
$$
Here $T\le10,\ \sqrt d\le0.15$, so $d^{3/2}+\sqrt{T-2d}\le\sqrt T$ by bounding the difference of the square roots below by $d/\sqrt T$. Use $2M_-=|M|-M$, $\mathrm{Tr}(Y^\Gamma M)=0$ and (8) to obtain
$$
 \begin{aligned}
 \mathrm{Tr}(WZ)
 &\ge\lambda w+t-y\big[\eta+\sqrt{0.04+4\eta+4w}\big]\\
 &\ge t-y(\eta+0.201)-y^2/\lambda .
 \end{aligned}
$$
The last step uses $\sqrt{0.04+4\eta}<0.201$ and completes the square in $\lambda w-2y\sqrt w$. By Section 3,
$$
 \mathrm{Tr}(WZ)\ge t[1-3.29(0.2011)-3.29^2(0.025)/0.975]>0 ,
$$
a contradiction. This proves (1). Cone duality gives separability. For APPT apply the same argument after every global unitary conjugation.
