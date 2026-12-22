# Subtractions with a trace bound and the low multiplicity in a two-level spectrum

**Yongxian Zhang** · AI-assisted proof draft. This uses the [square root comparison](square-comparison.md) and [hyperplane estimate](hyperplane-diagonal.md). All decimals are exact rationals. A [standard-library check](bounded-subtractions-check.py) is provided for the constants.

**Theorem 1.** On any finite complex bipartite space suppose $0\preceq X\preceq bI$ and
$$
 0<b\le 1/400,\qquad b\,\mathrm{Tr}\,X\le 2.0025. \tag{1}
$$
Then PPT of $I-X$ implies separability. Consequently APPT implies AS. If $I-X$ is PPT and a trace-one block-positive $W$ has zero pairing with $I-X$, then $W^\Gamma$ is a pure projector onto the kernel of $I-X^\Gamma$. Such a kernel, if nonzero, is one-dimensional.

The [earlier estimate](flat-subtractions.md) allows an unrestricted trace with a stronger operator norm hypothesis. Here (1) may be tested with $b=\|X\|$ for $X\ne0$.

**Corollary 2.** Let $2\le m\le n$, $N=mn$, $J_r=r(r+1)/2$ and $K_r=r(r-1)/2$. Consider a spectrum with exactly two levels and multiplicities $k$ at the high end and $l=N-k$ at the low end. For
$$
 319600=J_{799}\le l<J_m
$$
APPT and AS are equivalent. The common ratio test is the [two-level formula](en/extrema.md#1-one-matrix-of-order-at-most-three). Thus in this range the bounds there on the $k$-th and $(k+1)$-st ordered eigenvalues and the first $k$ eigenvalues together are all attained by AS states.

## 1. A nearly singular partial transpose

Suppose $I-X$ is PPT and $\mathrm{Tr}(WX)\ge1$ with a trace-one block-positive $W$. Use first-factor partial transpose and let
$$
 T=X^\Gamma,\qquad f=\lambda_{\max}(T),\qquad \sigma=0.944,\qquad M=2.0025 .
$$
We have $\mathrm{Tr}\,X^2\le M$ by (1). Then
$$
 \sigma<f\le1 . \tag{2}
$$
Indeed $f\le1$ is immediate. If $f\le\sigma$, apply [the square root comparison, Theorem 1](square-comparison.md#2-a-contraction-for-eliminating-rows) with $s=\sigma$, operator bound $1/400$, $C=1.416\ge\sqrt M$ in the estimate (1) there, and $r=185$. In its notation $E+p_0<0.0424$ and $j^2<0.000758$. Since
$(1-\sigma)(1-\sigma-0.0424)>0.000758$, this gives $\mathrm{Tr}(WX)<1$, impossible.

## 2. The largest Schmidt weight from a nearly optimal graph

Take a unit eigenvector $\psi$ of $T$ for $f$ and put $Q=\psi\psi^*$, $L=Q^\Gamma$. In Schmidt coordinates write its coefficients as $s_i\ge0$, $\sum s_i^2=1$ in decreasing order. Put $u_i=s_i^2$, $h=\max u_i$.

We claim
$$
 h<0.09 . \tag{3}
$$
The nonnegative products $s_i s_j$ with $i\le j$ include all strictly positive eigenvalues of $L$. With $l_0=\lceil M/b^2\rceil$ one has
$$
 f=\mathrm{Tr}(LX)\le b\sum_{\text{largest }l_0} s_i s_j .
$$
Indeed the diagonal entries of $X$ in an eigenbasis of $L$ are between zero and $b$, of sum at most $M/b$. Pad the coefficient list with zeros to supply enough pairs. Break ties lexicographically so the selected pairs are closed under decreasing an index and reordering.

Let $G$ be the symmetric matrix with an off-diagonal one for each selected off-diagonal pair, a two for each selected diagonal, and zeros elsewhere. If $q$ diagonals are selected, the first $q$ indices form a full core, so $q\le\sqrt{2l_0}$. Set $\tau=b/2$. Then $\tau s^\top Gs\ge f$ and
$$
 \begin{aligned}
 E_*=\|\tau G-ss^\top\|_{\rm F}^2
 &\le 1-2f+\tau^2(2l_0+2q)\\
 &<1-2\sigma+\tfrac12(M+b^2)+b\sqrt{(M+b^2)/2}<0.116. \tag{4}
 \end{aligned}
$$

Let $a=\sum_{u_j\ge b/4}u_j$. For indices both outside this set the distance from $s_i s_j$ to either zero or any of $\tau,2\tau$ is at least $s_i s_j$. Thus $E_*\ge(1-a)^2$ and $a>0.65$. Suppose $h\ge0.09$, choose $i$ with $u_i=h$, and write $w=(\sqrt h-\sqrt b)^2$. For every other $j$ in this set,
$$
 (\tau G_{ij}-s_i s_j)^2\ge u_j w
$$
because $G_{ij}\le1$ and $\tau\le\sqrt b\,s_j$. The cost at $i,i$ is at least $(h-b)^2\ge h w$. Counting both off-diagonal copies gives
$$
 E_*\ge (1-a)^2+2(a-h)w+(h-b)^2\ge a w .
$$
In particular $w<1/2$. Completing the square in $1-a$ now gives
$$
 E_*\ge 2(1-h)w-w^2+(h-b)^2
      =2w(1+b-w)\ge 2w(1-w).
$$
But $w\ge(0.3-0.05)^2=1/16$, so $E_*\ge30/256>0.116$. This proves (3).

## 3. Removing a diagonal term

Write $P=I-Q$, $Y=PW^\Gamma P$, $t=\mathrm{Tr}\,Y$. By [the diagonal estimate](hyperplane-diagonal.md), with $h\le0.09$ and $1/(1-h)<1.1$ we have
$$
 \|Y\|_{\rm F}\le1.75t,\qquad
 O:=\sum_{i\ne j} Y_{ij,ij}\le1.1t . \tag{5}
$$
The first inequality follows by substitution in (1) of that proof, the second from its off-diagonal trace bound before normalization.

In Schmidt bases let $D=|L|^\Gamma$ and $G_0=\sum_i u_i |ii\rangle\langle ii|$ in the coordinates of $Q$. Thus $D$ is diagonal with entries $s_i s_j$. Define
$$
 R=L+|L|-G_0^\Gamma,\qquad \alpha=\sigma-\frac1{800}.
$$
The positive slots of $L$ give $R$ eigenvalues $2s_i s_j$ for $i<j$ and $u_i$ on the diagonal positions. All other slots vanish. Consequently
$$
 \|R\|_{\rm F}^2=2-\sum_i u_i^2\le2,\qquad
 \mathrm{Tr}(RX)\ge 2f-b>2\alpha .
$$
Here $|L|\succeq L$, and $G_0^\Gamma$ is positive of trace one. Hence
$$
 \|X-\alpha R\|_{\rm F}\le\sqrt{M-2\alpha^2}<0.475. \tag{6}
$$
Subtracting $G_0^\Gamma$ also removes all diagonal positions from the cost on the hyperplane. Indeed $YQ=0$, so $\mathrm{Tr}(YR^\Gamma)=\mathrm{Tr}[Y(D-G_0)]\le hO$ since the entries in (5) are nonnegative.

As $T$ has no cross terms between $Q$ and $P$, (5)–(6) imply
$$
 \begin{aligned}
 0\ge\mathrm{Tr}[W(I-X)]
 &=1-f+ft-\mathrm{Tr}(YT)\\
 &\ge1-f+t\,[\sigma-\alpha\cdot0.09\cdot1.1-0.475\cdot1.75]
 \ge 1-f+0.019t .
 \end{aligned}
$$
It follows that $f=1$ and $t=0$. Since $\|W^\Gamma\|_{\rm F}\le1$, the equality $\mathrm{Tr}(QW^\Gamma)=1$ forces $W^\Gamma=Q$. Thus no negative pairing is possible, which proves separability by duality. Every eigenvector for $f=1$ gives the same conclusion for this $W$. If the kernel is nonzero, the partial transpose of any pure projector on it is such a supporting $W$, proving the kernel assertion. Applying the argument to all orientations gives the absolute statement.

## 4. The multiplicity bound

Write $l=J_r+s$ with $0\le s\le r$. Divide the two-level operator by its larger eigenvalue to obtain $I-bP_l$ for a rank-$l$ projection. For an APPT spectrum $b\le2/(r+1)$, either by the [ratio formula](en/extrema.md) or by testing a uniform Schmidt vector of rank $r$ with all $J_r$ positive slots assigned to the low level. If $r\ge799$ then
$$
 b\le1/400,\qquad b^2l\le\frac{2r(r+3)}{(r+1)^2}
      =2+\frac{2(r-1)}{(r+1)^2}<2.0025 .
$$
Theorem 1 proves Corollary 2. This threshold is sufficient and no optimality claim is made.
