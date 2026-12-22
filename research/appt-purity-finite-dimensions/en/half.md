# Bounding the negative part by one marginal purity

**Yongxian Zhang** · AI-assisted research draft. English version of the [two-row estimate](../half-purity.md). Write $\|\cdot\|_{\rm F}$ for the Frobenius norm.

**Theorem.** For any trace-one block-positive $W$ on a finite complex bipartite space let $H$ be either marginal. If $\lambda_{\max}(H)\le1/2$, then
$$
 \boxed{\quad 2\mathrm{Tr}\,W_-^2\le1-\mathrm{Tr}\,H^2.\quad} \tag{1}
$$
Equality holds precisely for pure partial transposes. For a given such $H$, a pure state with the square roots of its positive eigenvalues as Schmidt coefficients attains equality if the other dimension is at least the rank of $H$.

In fact, writing $K$ for the other marginal, $D=\sqrt H\otimes\sqrt K$ in the appropriate order and $z=\mathrm{Tr}\,W^2$, we have
$$
 1-z\ge 2[\mathrm{Tr}\,H^2-\mathrm{Tr}(WD)],\qquad
 2\mathrm{Tr}\,W_-^2\le1-\mathrm{Tr}\,H^2-\tfrac12(1-\sqrt z)^2. \tag{2}
$$
By [the marginal lower bound](triangular.md), $W+D\succeq0$, so
$$
 2\mathrm{Tr}\,W_-^2\le\mathrm{Tr}(D|W|)-\mathrm{Tr}(DW)
 \le\sqrt z-\mathrm{Tr}(DW).
$$
Thus the first assertion of (2) implies the second. Equality in (1) forces $z=1$ with a nonzero negative part. Apply [Frobenius equality](triangular.md#4-the-case-of-frobenius-norm-one) and the pure partial transpose formula. We prove the first assertion of (2).

## 1. Two losses for a pair of rows

Use an eigenbasis of $H$ and discard rows of eigenvalue zero. Let
$$
 h_i=H_{ii},\quad P_i=W_{ii}=h_i A_i,\quad
 s_i=\|A_i\|_{\rm F},\quad r_i=\sqrt{1-s_i^2},\quad y_i=\frac{h_i}{1-h_i}.
$$
Then $A_i$ is positive semidefinite of trace one and $0<y_i\le1$. For $i\ne j$ put
$$
 o_{ij}=\mathrm{Tr}(A_iA_j),\qquad d_{ij}=1-\|W_{ij}\|_{\rm F}^2/(h_i h_j).
$$
We have
$$
 d_{ij}\ge\max\{0,\ 1-s_i s_j-o_{ij},\ o_{ij}-r_i r_j\}. \tag{3}
$$
The first two bounds follow from the [off-diagonal block estimates](moments.md#2-a-fractional-power-estimate-in-a-row). For the last bound put $C=W_{ij}/\sqrt{h_i h_j}$. The choice of basis gives $\mathrm{Tr}\,C=0$. For any $t>0$ and unit phase $\zeta$ the matrix
$$
 Q=tA_i+t^{-1}A_j+\zeta C+\bar\zeta C^*
$$
is positive semidefinite of trace $t+t^{-1}$ by block positivity. Average $\mathrm{Tr}\,Q^2\le(t+t^{-1})^2$ over the circle to get
$$
 2\|C\|_{\rm F}^2+2o_{ij}\le2+t^2r_i^2+t^{-2}r_j^2.
$$
Taking the infimum over $t$ gives (3), including $r_i r_j=0$.

## 2. Allocating the diagonal loss

Set
$$
 L(s)=1+s^2-2s^{3/2},\qquad c(s)=\frac{\sqrt s+2}{(\sqrt s+1)^2}.
$$
Then
$$
 F_i=\mathrm{Tr}(A_i\sqrt{K/h_i})
 \ge s_i^{3/2}+\frac{y_i c(s_i)}2\sum_{j\ne i}\frac{h_j}{h_i}\,o_{ij}. \tag{4}
$$
Indeed use the [resolvent argument](moments.md#2-a-fractional-power-estimate-in-a-row) at $\theta=1/2$, $A=A_i$, $B=(K-P_i)/h_i$, $a=s_i$ and $b=1/y_i\ge1$. The integral proof there applies to any $b>0$ including coincident arguments by continuity. For $x=\sqrt{s_i}$ and $w=\sqrt b$ the second divided difference of $t^{3/2}$ at $s_i,s_i,b$ equals $(x+2w)/(2(x+w)^2)$. The function $w^2(x+2w)/(x+w)^2$ increases in $w$, so bounding it below by its value at one yields (4).

Now $\mathrm{Tr}(WD)=\sum_i h_i^2F_i$ and
$$
 1-z=\sum_i h_i^2(1-s_i^2)+2\sum_{i<j}h_i h_j d_{ij}.
$$
By (4) it suffices to prove
$$
 \sum_i h_i^2L(s_i)\le
 \sum_{i<j}h_i h_j[2d_{ij}+(y_i c(s_i)+y_j c(s_j))o_{ij}].
$$
The left side is $\sum_{i<j}h_i h_j[y_i L(s_i)+y_j L(s_j)]$. We verify for each pair
$$
 y_i L(s_i)+y_j L(s_j)\le2d_{ij}+[y_i c(s_i)+y_j c(s_j)]o_{ij}. \tag{5}
$$

## 3. Four corners

Fix $s=s_i,\ t=s_j,\ d=d_{ij},\ o=o_{ij}$. Test (5) at the four corners of $[0,1]^2$ in $y_i,y_j$, which suffices by affinity. Write
$$
 A=1-st,\qquad B=\sqrt{(1-s^2)(1-t^2)}.
$$
Since $A\ge B$ and $d\ge\max(0,A-o,o-B)$, for $c\ge0$ we get
$$
 2d+co\ge
 \begin{cases}
 (1+c/2)A-(1-c/2)B,&0\le c\le2,\\
 2A,&c\ge2.
 \end{cases} \tag{6}
$$
For the first line use $d\ge A-o$ below $o=(A+B)/2$ and $d\ge o-B$ above it. For the second use $d+o\ge A$.

**One entry equal to one.** The zero corner is immediate. Take $y_i=1,\ y_j=0$ and $c=c(s)\le2$. Applying Cauchy–Schwarz to $t,\sqrt{1-t^2}$ bounds the first line of (6) below by
$$
 1+c/2-\sqrt{(1-c/2)^2+2cs^2}.
$$
This is at least $L(s)$. In fact set $x=\sqrt s$. Since $L(s)\le1$, we can rearrange and square. The difference of squares equals
$$
 \frac{1-x}{(1+x)^2}P(x),\qquad
 P(x)=1-x^2+3x^3-x^4-4x^5+4x^7+x^8-x^9 .
$$
The coefficients of $(1+u)^9 P(u/(1+u))$ in ascending order are
$$
 1,\ 9,\ 35,\ 80,\ 122,\ 127,\ 83,\ 30,\ 8,\ 2,
$$
proving the claim on the closed interval by continuity. The other single-entry case follows by symmetry.

**Both entries equal to one.** Take $c=c(s)+c(t)$. For $c\ge2$, use $L(s)\le1-s^2$ and $L(t)\le1-t^2$, whose sum is at most $2A$. For $c<2$, $B\le A$ bounds the first line of (6) below by $cA$. We have
$$
 L(s)\le c(s)(1-s^2),\qquad
 c(s)(1-s^2)+c(t)(1-t^2)\le[c(s)+c(t)]\,(1-st).
$$
The first difference is $(1-x)(x^4+x^3+1-x)/(1+x)$ with $x=\sqrt s$. The second is $(s-t)[s c(s)-t c(t)]\ge0$, since the derivative of $x^2c(x^2)$ is $x(x^2+3x+4)/(1+x)^3$. This proves (5) and the theorem.

The argument uses $y_i\le1$. For a largest marginal eigenvalue above one half at most one row can violate this condition.
