# A pairwise estimate for the separable ball in a hyperplane

**Yongxian Zhang** · AI-assisted research draft. We keep the cancellation between the two marginals and the transposed square in the [hyperplane inequality](hyperplane-ball.md#3-a-second-order-estimate-at-a-pure-state). The new terms can be estimated in dimension two and summed without a dimension factor.

Use the notation of the [diagonal estimate](hyperplane-diagonal.md). Thus $\psi=\sum_i s_i|ii\rangle$ is a unit vector in Schmidt coordinates, $Q=\psi\psi^*$, $P=I-Q$, and $Y=PWP$ for a block-positive $W$ in finite complex dimensions. Zero padding permits equal local dimensions. Put $u_i=s_i^2$, let $h\ge k$ be the largest two weights, and put $q=\sqrt{hk}$. If $\mathrm{Tr}\,Y=0$ we already have $Y=0$. Otherwise rescale to $\mathrm{Tr}\,Y=1$ and set
$$
 y=\|Y\|_{\rm F},\quad w_{ij}=Y_{ij,ij}\quad(i\ne j),\quad
 O=\sum_{i\ne j} w_{ij}.
$$
Here $w_{ij}\ge0$ by positivity on products orthogonal to $\psi$.

**Theorem 1.** One has $0\le O\le1/(1-q)$ and
$$
 \boxed{\quad (1-2h)y^2\le 1+2(h+k)O^2+4hk O
        +2\sqrt{2(h+k)O^3(1-(1-q)O)} .\quad} \tag{1}
$$
The bound is useful for $h<1/2$. It needs only the second-order inequality, the marginal lower bounds, and the product tests in the hyperplane. The same proof therefore works on the closure of the cone of compressions.

## 1. A sum of nonnegative quantities

For $i\ne j$ write
$$
 z_{ij}=s_j|ii\rangle-s_i|jj\rangle,\quad
 G_{ij}=z_{ij}^*Yz_{ij}+2s_i s_j\sqrt{w_{ij}w_{ji}},\qquad
 v_{ij}=-\langle ij|Y z_{ij}\rangle .
$$
Then
$$
 G_{ij}=G_{ji}\ge0,\qquad |v_{ij}|^2\le 2w_{ij}G_{ij}. \tag{2}
$$
To see this when $s_i s_j>0$, test on $z_{ij}+a|ij\rangle-(s_i s_j/a)|ji\rangle$ for nonzero complex $a$. These are product vectors in $\psi^\perp$, by the two-by-two determinant. This is exactly the scalar test of [Lemma 2 in the reciprocal scale argument](hyperplane-sharp.md#1-two-reciprocal-choices-of-scale), with $B=w_{ij},\ A=w_{ji}$ and $x=s_i s_j$. The two first harmonics are the cross entries with $z_{ij}$. If $s_i s_j=0$, both $z_{ij}+a|ij\rangle$ and $z_{ij}+a|ji\rangle$ are product vectors or zero, so the claim follows directly from quadratic positivity.

The sum of $z_{ij}z_{ij}^*$ over $i<j$ equals the projection onto the diagonal subspace minus $Q$. As $Y\psi=0$,
$$
 0\le\sum_{i<j}G_{ij}
 =1-O+2\sum_{i<j}s_i s_j\sqrt{w_{ij}w_{ji}}\le1-(1-q)O . \tag{3}
$$

## 2. An identity for the quadratic terms

Let $U=V=\mathrm{diag}(u_i)$ in the two Schmidt bases, $M=Q^\Gamma$,
$A=\mathrm{Tr}_B Y,\ B=\mathrm{Tr}_A Y$. Define
$$
 \begin{aligned}
 R_l&=[Y_{il,jl}]_{ij}\ \text{with row and column }l\text{ set to zero},\\
 S_l&=[Y_{li,lj}]_{ij}\ \text{with row and column }l\text{ set to zero},\\
 A_0&=\sum_l R_l,\quad A_1=\sum_l u_l R_l,\qquad
 B_0=\sum_l S_l,\quad B_1=\sum_l u_l S_l .
 \end{aligned}
$$
All four matrices are positive semidefinite by product positivity in the hyperplane. Write $C_{ij}=s_i(A_0)_{ij}-s_j(B_0)_{ji}$ for $i\ne j$. Let $Y_0$ be obtained from $Y$ by deleting the entries $Y_{ii,ii}$ and $Y_{ij,ii},Y_{ij,jj}$ for $i\ne j$, along with their adjoints. Define
$$
 \begin{aligned}
 \mathcal F={}&\mathrm{Tr}(UA^2+VB^2)-\mathrm{Tr}[(A\otimes V+U\otimes B)Y]\\
 &-\mathrm{Tr}[(A\otimes B)Q]+\mathrm{Tr}[M(Y^\Gamma)^2].
 \end{aligned}
$$
The [second-order inequality (5)](hyperplane-ball.md#3-a-second-order-estimate-at-a-pure-state) reads $y^2\le 1+2\mathcal F$. We claim
$$
 \begin{aligned}
 \mathcal F={}&\mathrm{Tr}(UA_0^2+VB_0^2)-\mathrm{Tr}[(A_0\otimes B_0)Q]
             -\mathrm{Tr}(A A_1+B B_1)\\
 &+\mathrm{Tr}[M(Y_0^\Gamma)^2]
 +\sum_{i\ne j}\left(|v_{ij}|^2+2\mathrm{Re}(\overline{C_{ij}}v_{ij})\right). \tag{4}
 \end{aligned}
$$

Here are details of the cancellation. In the formula for the $A$ marginal in [the diagonal estimate, (4)](hyperplane-diagonal.md#2-completing-squares-in-the-marginal-terms), put $d_i=Y_{ii,ii}$ and $a_{ij}=Y_{ij,jj}$ for $i\ne j$. Expanding gives
$$
 \begin{aligned}
 \mathrm{Tr}(UA^2)-\mathrm{Tr}[(A\otimes V)Y]
 &=\mathrm{Tr}(UA_0^2)-\mathrm{Tr}(A A_1)+\sum_i u_i d_i(A_0)_{ii}\\
 &\quad+\sum_{i\ne j}\big[(u_i-u_j)|a_{ij}|^2+
                 2u_i\mathrm{Re}(\overline{(A_0)_{ij}}a_{ij})\big].
 \end{aligned}
$$
For the other factor replace $a_{ij}$ by $b_{ij}=Y_{ji,jj}$. In $\mathrm{Tr}[M(Y^\Gamma)^2]$ the deleted entries contribute
$$
 \sum_i u_i d_i^2+\sum_{i\ne j}
 \left[u_j(|a_{ij}|^2+|b_{ij}|^2)+2s_i s_j\mathrm{Re}(a_{ij} b_{ij})\right]
$$
without mixed terms with $Y_0$, since $M$ exchanges $|ij\rangle$ and $|ji\rangle$ with weight $s_i s_j$. Finally subtract $\sum_{ij}s_i s_j A_{ij} B_{ij}$. On the diagonal the $d_i$ terms cancel. Off the diagonal insert $A_{ij}=(A_0)_{ij}+a_{ij}+\bar a_{ji}$ and the corresponding $B$ formula. The terms with $a_{ij}b_{ij}$ cancel, leaving the squares and linear terms in (4) with $v_{ij}=s_i a_{ij}-s_j b_{ji}$.

## 3. Estimating the remaining terms

Since $\mathrm{Tr}\,A_0=\mathrm{Tr}\,B_0=O$,
$$
 \mathrm{Tr}(UA_0^2+VB_0^2)\le O\sum_{i\ne j}(u_i+u_j)w_{ij}
 \le(h+k)O^2 .
$$
The term $-\mathrm{Tr}[(A_0\otimes B_0)Q]$ is nonpositive. By $A\succeq-U,\ B\succeq-V$ from [the compression identities](hyperplane-ball.md#2-compression-of-arbitrary-witnesses),
$$
 -\mathrm{Tr}(A A_1+B B_1)\le2\sum_{i\ne j}u_i u_j w_{ij}\le 2hk O.
$$
Each $|v_{ij}|^2\le(u_i+u_j)(|Y_{ij,jj}|^2+|Y_{ij,ii}|^2)$. The entries on the right and their adjoints are disjoint in the sum. Thus $\sum |v_{ij}|^2\le h(y^2-\|Y_0\|_{\rm F}^2)$, and $\mathrm{Tr}[M(Y_0^\Gamma)^2]\le h\|Y_0\|_{\rm F}^2$.

For the remaining cross terms put $m_{ij}=w_{ij}+w_{ji}$. By positivity of $R_l,S_l$ and the arithmetic-geometric mean inequality,
$$
 |(A_0)_{ij}|+|(B_0)_{ji}|
 \le\tfrac12\sum_{l\ne i,j}(w_{il}+w_{jl}+w_{li}+w_{lj})
 \le (O-m_{ij})/2 .
$$
It follows from Cauchy–Schwarz that
$$
 |C_{ij}|\sqrt{w_{ij}}+|C_{ji}|\sqrt{w_{ji}}
 \le\sqrt{(h+k)m_{ij}}\,(O-m_{ij})/2 .
$$
Indeed the coefficients of $|(A_0)_{ij}|$ and $|(B_0)_{ji}|$ are at most $\sqrt{(u_i+u_j)m_{ij}}$. By (2), (3) and $\sum_{i<j}m_{ij}=O$,
$$
 \sum_{i\ne j}|C_{ij} v_{ij}|
 \le\frac12\sqrt{2(h+k)O^3(1-(1-q)O)} .
$$
Substituting these bounds into (4) proves (1).

## 4. An improvement from triples of edges

In (1) the radicand may be multiplied by $2/3$. In fact keep the geometric mean in the last step of Section 3. Then
$$
 |(A_0)_{ij}|+|(B_0)_{ji}|
 \le\sum_{l\ne i,j}\sqrt{m_{il}m_{jl}}
 \le\sqrt{(d_i'-m_{ij})(d_j'-m_{ij})},
 \qquad d_i'=\sum_{j\ne i}m_{ij}.
$$
Here the first inequality uses Cauchy–Schwarz on the two orientations of each edge. The squared sum needed after applying (2) and Cauchy–Schwarz over $i<j$ is bounded using
$$
 \sum_{i<j}m_{ij}(d_i'-m_{ij})(d_j'-m_{ij})\le O^3/6 . \tag{5}
$$
Indeed regard the $m_{ij}$ as undirected edge weights of total $O$. The left side counts a three-edge path once and a triangle three times. Every other triple of distinct edges contributes zero. Thus it is at most the third elementary symmetric function of the weights plus twice the sum $T$ of triangle products. By $2ab\le a^2+b^2$ on the two other edges at each distinguished edge of a triangle,
$$
 3T\le\tfrac12\sum_e m_e^2(O-m_e).
$$
Each pair of distinct edges belongs to at most one triangle. Expanding the elementary symmetric function as $(O^3-3O\sum_e m_e^2+2\sum_e m_e^3)/6$ proves (5). Consequently $\sum_{i\ne j}|C_{ij}v_{ij}|$ is at most
$\sqrt{2(h+k)(1-(1-q)O)O^3/6}$, which proves the improvement.

For $h\le H=0.236$, in particular, we get $y<5/2$. Set $w=(1-H)O\in[0,1]$. The improved upper bound is at most
$$
 1+a w^2+b w+2\sqrt{c w^3(1-w)},\qquad
 a=\frac{4H}{(1-H)^2},\quad b=\frac{4H^2}{1-H},\quad c=\frac{8H}{3(1-H)^3}.
$$
Use $2\sqrt{c w^3(1-w)}\le p w^2+(c/p)w(1-w)$ with $p=0.32$. Then $c/p>a+p$ and
$$
 1+\frac{(b+c/p)^2}{4(c/p-a-p)}<\frac{25}{4}(1-2H).
$$
This scalar comparison is included in the [uniform bound check](hyperplane-uniform-check.py).
