# A two-row separable allocation with a residual subspace

This auxiliary proof is used in [the disk theorem](disk.md). The [original version](../multirow-coupling.md) includes the coefficient tables. The only external sufficiency theorem used is the [PPT characterization of separability in two by two dimensions](https://arxiv.org/abs/quant-ph/9605038).

Split the first local factor into two chosen rows, spanning $A$, and the remaining rows $B$. Take orthonormal $u_1,u_2$ in the second factor, let $e_1,e_2$ be the chosen row basis, and put $u=\sum_{i=1,2}e_i\otimes u_i$, $U_i=u_i u_i^*$. For a unit vector $z$ on the remaining rows consider
$$
 \begin{pmatrix}
 \mathrm{diag}(U_1+\lambda^{-1}I,U_2+\lambda^{-1}I)&u z^*\\
 z u^*&\lambda I_B+zz^*
 \end{pmatrix}. \tag{1}
$$
Here $I_B$ includes the entire second factor.

**Lemma.** Equation (1) is separable for $\lambda\ge7/4$. If the largest squared Schmidt coefficient of $z$ is at least $17/20$, then $\lambda\ge6/5$ suffices.

For an application, write a unit vector $v=v_A+v_B$, fix a basis in $A$ giving orthogonal row vectors $v_1,v_2$, and let $k=\|v_B\|^2>0$. Use $z=v_B/\sqrt k$, $u_i=v_i/\|v_i\|$, completing arbitrarily if a row vanishes. Apply a local congruence to (1) with factors $\|v_1\|,\|v_2\|,\sqrt k I|_B$. The resulting separable operator equals $vv^*$ with the two off-diagonal blocks between rows 1 and 2 set to zero, plus
$$
 \lambda^{-1}\mathrm{diag}(\|v_1\|^2,\|v_2\|^2)\otimes I
 \quad\text{on }A,\qquad \lambda k I_B\quad\text{on }B . \tag{2}
$$

## 1. The general case

Write the Schmidt decomposition as $z=\sum_j\sqrt{p_j}\,h_j\otimes f_j$, omitting zero coefficients, and set $F_j=f_j f_j^*$. Work only on these residual rows, adding unused diagonal product terms at the end. Subtract the separable operator
$$
 zz^*+\sum_j h_jh_j^*\otimes\sum_{s\ne j}p_s F_s . \tag{3}
$$
It is the average outer product of $(\sum_j\zeta_j h_j)\otimes(\sum_s\sqrt{p_s}\,\bar\zeta_s f_s)$ for independent uniform cube roots of unity. The remaining diagonal block on row $h_j$ is $\lambda I-\sum_{s\ne j}p_s F_s$. It suffices to solve this residual problem for $\lambda=l=7/4$. Indeed, rescale $A$ by $\sqrt{l/\lambda}$ and $B$ by $\sqrt{\lambda/l}$. The cross terms stay fixed. One only has to add the positive diagonal corrections $(1-l/\lambda)U_i$ and $(\lambda/l-1)\sum_{s\ne j}p_s F_s$.

We allocate separable pair matrices between $e_i,h_j$ of the form
$$
 \begin{pmatrix}
 D_{ij}&\sqrt{p_j}\,u_i f_j^*\\
 \sqrt{p_j}\, f_j u_i^*&C_{ij}
 \end{pmatrix}. \tag{4}
$$
Each matrix reduces to the span of $u_i,f_j$ in the second factor, plus diagonal terms on its orthogonal complement. Thus positivity and positivity after transposing rows suffice. With $D=D_{ij}\succ0$, the two Schur tests are
$$
 C_{ij}\succeq p_j\langle u_i,D^{-1}u_i\rangle F_j,
 \qquad C_{ij}\succeq p_j\langle f_j,D^{-1}f_j\rangle U_i. \tag{5}
$$
We often use the bound, for $U=U_i,F=F_j,r=|f_j^*u_i|^2$,
$$
 QF+L(I-R F)U(I-R F)
 \succeq (1/L+R^2r/Q)^{-1}U \qquad (L,Q>0). \tag{6}
$$
This is Cauchy–Schwarz applied to $u_i=(I-RF)u_i+RFu_i$.

Take $h=\max(1/2,\max_j p_j)$. If $h>1/2$ let $x_j=h$ on the largest entry and $x_j=1-h$ elsewhere. Otherwise take all $x_j=1/2$. Then $p_j\le x_j$, $p_s\le1-x_j$ for $s\ne j$, $x_j(1-x_j)=h(1-h)$, and $\sum_j p_j x_j^2=1-3h(1-h)$. Fix a pair and write $p=p_j$, $x=x_j$. Set
$$
 \begin{gathered}
 v=1/3,\quad d=3h(1-h)/l,\quad c=3(1-x)/l,\quad b=x^2/l,\\
 a=1+1/l-d(1-v)^2,\quad L=l-1+x,\quad
 Q=1/a,\quad Z=l-2Q,\quad R=L/(L+4Z),\\
 D_{ij}=p[aU+b(I-U)]+d(I-vU)F(I-vU),\\
 C_{ij}=QF+L(I-RF)U(I-RF).
 \end{gathered}
$$
Here $a\ge29/21$ and $Z>0$. Using $\sum F_j\preceq I$ yields
$$
 \sum_j D_{ij}\preceq aU+(1/l-d)(I-U)+d(I-vU)^2=U+I/l .
$$
Since $L(1-R)^2\le Z$ by $(L-4Z)^2\ge0$, the inequality $U_1+U_2\preceq I$ gives
$$
 \sum_i C_{ij}\preceq l F+L(I-F)\preceq l I-\sum_{s\ne j}p_s F_s .
$$
The first test in (5) follows from $D_{ij}\succeq p[aU+b(I-U)]$. For the second use $d=xc\ge pc$ to bound $D_{ij}$ from below by $pG$ with $G=aU+b(I-U)+c(I-vU)F(I-vU)$. Direct two-dimensional inversion gives
$$
 f_j^*G^{-1}f_j=\frac{br+a(1-r)+cv^2r(1-r)}{ab+ca(1-r)+cb(1-v)^2r}.
$$
By (6) we need nonnegativity on $[0,1]^2$ of
$$
 H=ab+ca(1-r)+cb(1-v)^2r-
 [br+a(1-r)+cv^2r(1-r)]\,(1/L+aR^2r). \tag{7}
$$
Let $J=64x^3+432x^2-364x+351$, so $R=(4x+3)(16x^2-16x+33)/J$. Multiply (7) by the positive $441(4x+3)J^2$ and apply the coefficient test in Section 3 below with degrees $(11,9)$. All coefficients are nonnegative, proving (5). Sum (4) and add the unused positive diagonal blocks to complete the general case.

## 2. A large Schmidt coefficient

Let $6/5\le\lambda\le7/4$, $p_1=h\ge17/20$, $q=1-h$. Apply a congruence by $\sqrt\lambda I$ on $A$ and $\lambda^{-1/2} I$ on $B$. Now the diagonal blocks are $\lambda U_i+I$ and $I_B+zz^*/\lambda$.

Write $\rho=13/20$, $\gamma=13/12$, $\xi=(\sqrt{p_j})_j$ and
$$
 C=\xi\xi^*+\mathrm{diag}(-\rho h,q\rho/(1-\rho),q\rho/(1-\rho),\ldots).
$$
This is positive semidefinite since the Schur complement of $(1-\rho)h$ equals $\rho(qI-\xi'\xi'^*)/(1-\rho)$ with $\xi'$ the remaining part of $\xi$. Put $r_1=\gamma(1-\rho)$ and $r_j=1$ for $j>1$. Subtract $1/\lambda$ times the separable operator
$$
 \sum_{j,s} C_{js}(h_j\otimes f_j)(h_s\otimes f_s)^*
 +\sum_j h_j h_j^*\otimes\sum_{s\ne j}(r_j/r_s)C_{ss}F_s .
$$
For each term $w w^*$ in a decomposition of $C$ average the product $(\sum_j\sqrt{r_j}\zeta_j h_j)\otimes(\sum_s w_s\bar\zeta_s f_s/\sqrt{r_s})$ as before. This removes all off-diagonal terms between residual rows. On row $j$ the remaining diagonal block dominates
$\lambda^{-1}[M_\sigma F_j+L_\sigma(I-F_j)]$, where $\sigma=1$ for $j=1$ and $\sigma=2$ otherwise, with
$$
 M_1=\lambda+\rho h,\quad L_1=\lambda-\gamma q,\quad
 M_2=\lambda-q\rho/(1-\rho),\quad L_2=\lambda-h/\gamma.
$$
These bounds use $C_{ss}\le q/(1-\rho)\le h/\gamma$ for $s>1$.

For the allocations (4) redefine
$$
 \begin{gathered}
 d=27/50,\quad v=1/4,\quad A_0=16/5+(\lambda-6/5)/5,\\
 a=\lambda+1-d(1-v)^2-qA_0,\quad b=1-d,\\
 Q_1=h/a,\quad Q_2=1/A_0,\quad R_1=61/200+q,\quad R_2=9/25,\\
 D_{ij}=d(I-vU)F(I-vU)+
 \begin{cases}
 aU+b(I-U),& j=1,\\
 p_j A_0 U,& j>1 ,
 \end{cases}\\
 C_{ij}=Q_\sigma F+(L_\sigma/\lambda)(I-R_\sigma F)U(I-R_\sigma F).
 \end{gathered}
$$
Summing over $j$ gives $\sum_j D_{ij}\preceq\lambda U+I$. The corresponding condition for $C_{ij}$ follows from $2\lambda Q_\sigma+L_\sigma(1-R_\sigma)^2\le M_\sigma$. Positivity before transposition holds by $D_{ij}\succeq(p_j/Q_\sigma)U$ and $C_{ij}\succeq Q_\sigma F$. After transposition apply the inverse formula from Section 1 with $c=d$ when $j=1$. For $j>1$ use $f_j=(I-vU)f_j+vUf_j$ to obtain
$$
 D_{ij}\succeq\left(1/d+v^2r/(p_j A_0)\right)^{-1}F .
$$
With (6) and $p_j\le q$, it suffices in this case that $(q/d+v^2/A_0)(\lambda/L_2+A_0 R_2^2)\le1$. Thus the four polynomial conditions needed are nonnegativity of
$$
 \begin{aligned}
 B_1&=a[M_1-L_1(1-R_1)^2]-2\lambda h,\\
 B_2&=A_0[M_2-L_2(1-R_2)^2]-2\lambda,\\
 E_2&=A_0dL_2-(q A_0+v^2d)(\lambda+L_2 A_0 R_2^2),\\
 E_1&=L_1[ab+da(1-r)+db(1-v)^2r]\\
 &\quad-[br+a(1-r)+dv^2r(1-r)]\,(h\lambda+L_1aR_1^2r).
 \end{aligned}
$$

## 3. Finite coefficient test

In Section 1 use $x=X/(1+X)$ and $r=Y/(1+Y)$. In Section 2 use $q=3X/[20(1+X)]$, $\lambda=6/5+11Y/[20(1+Y)]$ and $r=Z/(1+Z)$. Multiply by the corresponding factors $(1+X)^i(1+Y)^j(1+Z)^k$ with the degrees below. These are upper bounds on the degrees of the original polynomials in each variable. Direct expansion yields nonnegative coefficients with the indicated minima after multiplying by the scale and rounding down.

| Polynomial | Degrees | Scale | Scaled minimum |
|---|---|---:|---:|
| $441(4x+3)J^2 H$ | $(11,9)$ | 1 | 0 |
| $B_1$ | $(4,2,0)$ | $10^7$ | 55416 |
| $B_2$ | $(1,2,0)$ | $10^7$ | 41185 |
| $E_2$ | $(2,3,0)$ | $10^7$ | 127817 |
| $E_1$ | $(5,3,7)$ | $10^7$ | 0 |

For the entire table use the [rational replay](../upper-end-check.py). Nonnegative arguments cover the intervals except for right endpoints, which follow by continuity. This establishes the two-row allocations in both cases, finishing the proof of the lemma.
