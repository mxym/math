# A bound from the diagonal in Schmidt bases

**Yongxian Zhang** · AI-assisted research draft. We use the conditional product tests inside a hyperplane and the [quadratic term at a pure state](hyperplane-ball.md#3-a-second-order-estimate-at-a-pure-state). The bounds here are useful when the largest Schmidt weight is small.

Let $Q=\psi\psi^*$ be a unit pure projector in a finite-dimensional complex bipartite space, $P=I-Q$, and use Schmidt coordinates $\psi=\sum_i s_i|ii\rangle$ with $s_i\ge0$. Put
$$
 u_i=s_i^2,\qquad h=\max_i u_i,\qquad d=\sum_i u_i^2,\qquad
 U=\mathrm{Tr}_B Q,\qquad V=\mathrm{Tr}_A Q,\qquad
 D=\sqrt U\otimes\sqrt V .
$$
The two local dimensions can be made equal by zero padding, including the operator being tested. Such padding preserves block positivity by local compression.

**Theorem 1.** Let $W$ be a block-positive operator, $Y=PWP$, $t=\mathrm{Tr}\,Y$, $y=\|Y\|_{\rm F}$. If $h<1/3$, set $c=1/(1-h)$. Then
$$
 \begin{aligned}
 \mathrm{Tr}(YD)&\le\left(h+\frac{h(h-d)}{1-h}\right)t\le hc\,t,\\
 (1-3h)y^2&\le(1+8h^2+4hc^2+4h^2c)t^2+4hc\,ty . \tag{1}
 \end{aligned}
$$
Thus if $C$ is the positive root of the quadratic equality in $y/t$, the separable Frobenius ball centered at $P$ within the hyperplane has radius at least $1/C$ by [duality](hyperplane-ball.md#2-compression-of-arbitrary-witnesses).

## 1. A trace on the off-diagonal entries

One has $t\ge0$, with $Y=0$ if $t=0$, by $\|W\|_{\rm F}\le\mathrm{Tr}\,W$ and equality in Cauchy–Schwarz against $Q$. Normalize $t=1$. Write
$$
 d_i=Y_{ii,ii},\qquad w_{ij}=Y_{ij,ij}\quad (i\ne j),\qquad
 O=\sum_{i\ne j}w_{ij}.
$$
Each $w_{ij}\ge0$ by product positivity. For every vector $v\perp s$ of diagonal coefficients, writing $\widehat v=\sum_i v_i|ii\rangle$, we have
$$
 \widehat v^*Y\widehat v\ge-\sum_{i\ne j}|v_i v_j|w_{ij}. \tag{2}
$$
Indeed the [phase average](en/triangular.md#1-local-marginals) with factors of modulus $\sqrt{|v_i|}$ and phases chosen to have product $v_i$ at each diagonal position uses only product vectors orthogonal to $\psi$. All pair nonnegatively with $Y$.

The sum of the outer products of $s_j e_i-s_i e_j$ over $i<j$ equals $I-ss^*$. Applying (2) to this family and using $Y\psi=0$ gives
$$
 \sum_i d_i\ge-\sum_{i\ne j}s_i s_j w_{ij},\qquad
 O=1-\sum_i d_i\le1+hO .
$$
Hence $O\le c$.

Next apply (2) to $e_k-s_k s$ with weight $h-u_k$, for each $k$. The left side sums to $\sum_k(h-u_k)d_k$. At a fixed $i\ne j$ put $q=s_i s_j$. The coefficient of $w_{ij}$ in the cost is
$$
 \begin{aligned}
 q\bigg[(h-u_i)(1-u_i)+(h-u_j)(1-u_j)
       +\sum_{k\ne i,j}(h-u_k)u_k\bigg]
 &\le q(3h-u_i-u_j-d)\\
 &\le q(3h-2q-d).
 \end{aligned}
$$
After subtracting $h-q$ the last expression becomes $q(1+3h-2q-d)-h$, increasing for $0\le q\le h$ since $1-h-d>0$. It is therefore at most $h(h-d)$. Summing gives $\mathrm{Tr}(YD)-h\le h(h-d)O$, as required.

## 2. Completing squares in the marginal terms

Write $A=\mathrm{Tr}_B Y$, $B=\mathrm{Tr}_A Y$, $M=Q^\Gamma$. From [the hyperplane compression identities (4) and (5)](hyperplane-ball.md#2-compression-of-arbitrary-witnesses) we have $A+U,B+V\succeq0$ and
$$
 y^2\le1+2F_A+2F_B-2\mathrm{Tr}[(A\otimes B)Q]
                               +2\mathrm{Tr}[M(Y^\Gamma)^2], \tag{3}
$$
where
$$
 F_A=\mathrm{Tr}(UA^2)-\mathrm{Tr}[(A\otimes V)Y],\qquad
 F_B=\mathrm{Tr}(VB^2)-\mathrm{Tr}[(U\otimes B)Y].
$$
The key is to keep the subtraction within each $F$.

Compress $Y$ at the second coordinate $j$, obtaining the matrix $Y^{(j)}$ with entries $Y_{ij,kj}$. Its compression $R_j=(I-e_j e_j^*)Y^{(j)}(I-e_j e_j^*)$ is positive semidefinite since the corresponding products are perpendicular to $\psi$. Put
$$
 A_0=\sum_j R_j,\quad A_1=\sum_j u_j R_j,\quad
 (C_A)_{ij}=Y_{ij,jj},\quad D_0=\mathrm{diag}(d_i),\quad E_A=C_A-D_0 .
$$
Thus $A_0,A_1\succeq0$, $\mathrm{Tr}\,A_0=O$, $\mathrm{Tr}\,A_1\le hO$, and
$$
 A=A_0+C_A+C_A^*-D_0,\qquad
 \sum_j u_j Y^{(j)}=A_1+C_A U+U C_A^*-U D_0 .
$$
Inserting these identities yields
$$
 \begin{aligned}
 F_A={}&\mathrm{Tr}[U(A-C_A)^*(A-C_A)]-\mathrm{Tr}(U C_A^* C_A)\\
       &+\mathrm{Tr}(A U D_0)-\mathrm{Tr}(A A_1).
 \end{aligned} \tag{4}
$$
Here $A-C_A=A_0+E_A^*$. In the second term retain the negative diagonal squares $-\sum_i u_i d_i^2$ and drop the other nonpositive contributions. These squares cancel the corresponding part of the third term. Since $A\succeq-U$, the final term is at most $h^2 O$. We obtain
$$
 F_A\le hO^2+h\|E_A\|_{\rm F}^2+h^2O+
 2\mathrm{Re}\,\mathrm{Tr}(U A_0 E_A^*)+\sum_i u_i d_i(A_0)_{ii}.
$$
Use the same notation with $A$ and $B$ interchanged for the other factor.

The matrices $E_A,E_B$ consist of disjoint off-diagonal entries of $Y$ joining a diagonal position to an off-diagonal one. Neither includes their conjugate transposes as entries of $Y$. Therefore
$$
 2\|E_A\|_{\rm F}^2+2\|E_B\|_{\rm F}^2+\sum_i d_i^2\le y^2.
$$
Cauchy–Schwarz bounds the last two terms in the preceding estimate, summed over both factors, by $y$ times the square root of
$$
 \begin{aligned}
 2\sum_{i\ne j} u_i^2(|(A_0)_{ij}|^2+|(B_0)_{ij}|^2)
 +\sum_i u_i^2((A_0)_{ii}+(B_0)_{ii})^2
 &\le 2h^2(\|A_0\|_{\rm F}^2+\|B_0\|_{\rm F}^2)\\
 &\le4h^2 O^2 .
 \end{aligned}
$$
Consequently
$$
 F_A+F_B\le 2hO^2+h y^2/2+2h^2O+2hO y .
$$

Finally $\|M\|=h$, and $-\mathrm{Tr}[(A\otimes B)Q]\le4h^2$ by expanding $A=(A+U)-U$, $B=(B+V)-V$. Indeed the two mixed terms are each at most $2h^2$ since $A+U,B+V$ are positive of trace two. Insert the bounds in (3) and use $O\le c$ to get (1).

## 3. Using the two largest Schmidt weights

Let $h\ge k$ be the two largest $u_i$, put $q=\sqrt{hk}$ and $c_2=1/(1-q)$. In the normalization $t=1$, $O\le c_2$ follows from Section 1 since $q$ bounds every product with two different indices. The second inequality of (1) sharpens to
$$
 (1-3h)y^2\le 1+8h^2+2(h+k)c_2^2+4h^2 c_2
              +2\sqrt{2h(h+k)}\,c_2 y . \tag{5}
$$
Indeed in Section 2 use
$$
 \begin{aligned}
 \mathrm{Tr}(U A_0^2)+\mathrm{Tr}(V B_0^2)
 &\le O\big(\mathrm{Tr}(U A_0)+\mathrm{Tr}(V B_0)\big)\\
 &=O\sum_{i\ne j}(u_i+u_j)w_{ij}\le (h+k)O^2.
 \end{aligned}
$$
This replaces $2hO^2$ in the bound on $F_A+F_B$. The squared norm in the Cauchy–Schwarz estimate there is at most
$2h(\mathrm{Tr}(UA_0^2)+\mathrm{Tr}(VB_0^2))\le 2h(h+k)O^2$, replacing $4h^2O^2$. Inserting both improvements and $O\le c_2$ into (3) proves (5).
