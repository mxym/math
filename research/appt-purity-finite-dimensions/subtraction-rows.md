# Selecting rows for a positive semidefinite subtraction

**Yongxian Zhang** · AI-assisted proof draft. This note uses the [square root comparison](square-comparison.md) and the [adaptive Schur argument](adaptive-comparison.md). The [verification](alternating-compression-check.py) uses rational arithmetic. The result feeds into the [subtraction theorem](alternating-compression.md).

**Proposition 1.** Let $\Gamma$ be partial transpose on the first factor, and put
$$
 b=1/42,\qquad M=2+b,\qquad C=1.423>\sqrt M,\qquad s=0.857,\qquad n=21 .
$$
Let $0\preceq X\preceq bI$, $\|X\|_{\rm F}^2\le M$ in finite complex bipartite dimensions. If $W$ is block positive with $\mathrm{Tr}\,W=1$ and $\mathrm{Tr}(WX)\ge1$, then
$$
 \lambda_{\max}(X^\Gamma)>s .
$$
There is no trace bound on $X$ here.

Suppose to the contrary that $T=X^\Gamma\preceq sI$. Write $Y=W^\Gamma$. We will select $n$ orthogonal local directions on the first side. At each step a large row norm is necessary for the assumed pairing. A log determinant bounds the total of these norms.

## 1. The cost of the remaining block

After $j$ choices, $0\le j<n$, use the chosen local directions first. On $X$ use the conjugate basis. Set
$$
 T=\begin{pmatrix}G&J^*\\J&F\end{pmatrix},\quad
 L=J(sI-G)^{-1}J^*,\qquad Z=F+L,\qquad
 d=s-(j+1)b/2 .
$$
With no choices take $Z=T$, $L=0$. We have $\|G\|\le(j+1)b/2<s$ by bounding the blocks of $G-(b/2)I$ by $b/2$, so these expressions are well-defined. By [the square root comparison, Sections 2–3](square-comparison.md#2-a-contraction-for-eliminating-rows),
$$
 \begin{gathered}
 Z\preceq sI,\quad \|Z\|_{\rm F}\le C,\quad
 \|\mathrm{Tr}_A L\|\le p:=jb^2/(4d),\quad
 \|Z^\Gamma\|\le e:=b+p,\\
 1\le\mathrm{Tr}(YT)
 \le s(1-\tau)+\mathrm{Tr}(Y_1 Z)+p\tau+2q\sqrt{(1-\tau)\tau},
 \qquad q^2=\frac{s(s+(j-1)b)jb^2}{4d^2}.
 \end{gathered} \tag{1}
$$
Here $Y_1$ is the remaining compression and $\tau=\mathrm{Tr}\,Y_1$. At $j=0$ this is immediate. Since $\tau=0$ forces $Y_1=0$, it follows that $\tau>0$, in particular there is another local direction. By completing the square put $U=Y_1/\tau$ to obtain
$$
 \mathrm{Tr}(UZ)\ge 1-p-q^2/(1-s).
$$

For this step take
$$
 a=0.8795-0.00023j-0.00003j^2,\qquad
 D=I-\sqrt{I-Z/a},\qquad A=D^2 .
$$
Let $z,r$ be the downward roundings to multiples of $10^{-8}$ of $\sqrt{1-s/a},\sqrt{1-e/a}$, respectively. Set $w=(1-z)/(1+z)$. We have $0<e<s<a<1$ and
$$
 \|A\|_{\rm F}\le w C/a.
$$
Indeed the ratio $(1-\sqrt{1-x})^2/|x|$ extended at zero is $|1-\sqrt{1-x}|/(1+\sqrt{1-x})$. On $[-C/a,s/a]$ the two endpoints are bounded by $w$ since $1+C/a<[(1+w)/(1-w)]^2$.

Write $H_R=\mathrm{Tr}_B R$. Before taking norm bounds in [the Gaussian square identity](square-comparison.md#1-a-single-square-root), we get
$$
 \mathrm{Tr}(UZ)\le a+a\|H_A\|+a\,\mathrm{Tr}[U^\Gamma(D^\Gamma)^2].
$$
Here $2D^\Gamma=Z^\Gamma/a+A^\Gamma$ and $\|A^\Gamma\|\le\|H_A\|$ by positivity of $A$. Bound the four products in the expansion of the square in Frobenius norm, using the operator norm for $Z^\Gamma$ whenever present. Since $\|U^\Gamma\|_{\rm F}\le1$, this gives
$$
 1-p-\frac{q^2}{1-s}\le a+\frac{(1+2w)e C}{4a}
                      +(a+w C/4)\|H_A\|. \tag{2}
$$

## 2. Choosing a new row

Take a unit eigenvector for the largest eigenvalue of $H_A$ as the next direction. Write
$$
 Z=\begin{pmatrix}D_i&B_i^*\\B_i&F_i\end{pmatrix},\qquad i=j+1 .
$$
Here $0\preceq D_i\preceq eI$ since the corresponding block of $T$ is between zero and $bI$, and $L\succeq0$ with $\|\mathrm{Tr}_A L\|\le p$. We claim
$$
 \|H_A\|\le
 \frac{\|D_i\|_{\rm F}^2}{a^2(1+r)^2}
 +\frac{\|B_i\|_{\rm F}^2}{a^2 r(r+z)^2}. \tag{3}
$$

Take a unit eigenvector of $D_i$ for $u$ in this row, and use the spectral measure of $Z$ in this vector. Its mean is $u$ and its variance is the squared norm of $B_i$ applied to the vector. For $\phi(x)=(1-\sqrt{1-x/a})^2$,
$$
 \phi(x)-\phi(u)-\phi'(u)(x-u)
 =\frac{(x-u)^2}
 {a^2\sqrt{1-u/a}\,(\sqrt{1-x/a}+\sqrt{1-u/a})^2}.
$$
In the expectation the linear term vanishes. Use $x\le s$, $0\le u\le e$ and $\phi(u)\le u^2/[a^2(1+r)^2]$, then sum in an eigenbasis of $D_i$. The sum on the left before subtracting the constant and linear terms is the trace of the selected block of $A$, proving (3).

Since $r(r+z)^2/(1+r)^2<0.4$, equations (2)–(3) imply
$$
 0.4\|D_i\|_{\rm F}^2+\|B_i\|_{\rm F}^2
 \ge \left(1-a-p-\frac{q^2}{1-s}-\frac{(1+2w)e C}{4a}\right)
     \frac{a r(r+z)^2}{1+wC/(4a)} .
$$
The [finite check](alternating-compression-check.py) gives a sum on the right strictly exceeding $1.332$ over $j=0,\ldots,20$.

## 3. The cumulative cost

Now use $G,J,F,L$ for the split after all $n$ choices. Put $c=(n+1)b/2$, $d_*=s-c$. Write $G=D_0+O$ with $D_0$ the original block diagonal. Denote its blocks by $D_i^0$, and set
$$
 L_i=D_i-D_i^0\succeq0,\qquad \ell_i=\mathrm{Tr}\,L_i,\qquad
 p_*=(n-1)b^2/(4d_*).
$$
We have $\|L_i\|\le p_*$ by (1). By successive Schur complementation the increment made by the $i$-th elimination is $B_i(sI-D_i)^{-1}B_i^*$. Each increment splits in trace over the later chosen rows and the final remaining rows. Thus
$$
 \sum_{i=1}^n\|B_i\|_{\rm F}^2
 \le s\left(\sum_i\ell_i+\mathrm{Tr}\,L\right),\qquad
 \mathrm{Tr}\,L\le\|J\|_{\rm F}^2/d_* . \tag{4}
$$
In fact the increases in the yet unchosen diagonal blocks telescope to $L_i$ on the $i$-th chosen row and to the diagonal blocks of $L$ on the final complement. We used $D_i\succeq0$. Also
$$
 \sum_i\|D_i\|_{\rm F}^2\le\|D_0\|_{\rm F}^2+(2b+p_*)\sum_i\ell_i .
$$

Set $Q=(sI-D_0)^{-1/2}O(sI-D_0)^{-1/2}$. It has trace zero and norm at most $v=(n-1)b/[2(s-b)]<1$ by the off-diagonal block bounds. The pivots $sI-D_i$ factor the determinant of $sI-G$. Hence
$$
 \begin{aligned}
 \frac{\sum_i\ell_i}{s}
 &\le\sum_i\big(\log\det(sI-D_i^0)-\log\det(sI-D_i)\big)\\
 &=-\log\det(I-Q)\le g\|Q\|_{\rm F}^2
 \le\frac{g}{(s-b)^2}\|O\|_{\rm F}^2,\qquad
 g=\frac12+\frac v3+\frac{v^2}{4(1-v)} .
 \end{aligned}
$$
The first inequality follows by integrating the inverse along the segment between the two pivots, where the inverse dominates $I/s$. The upper bound follows by expanding $-\log(1-x)$, canceling the trace term and taking absolute values from the third power onward.

By (4), the coefficient on $\|O\|_{\rm F}^2$ in the sum from Section 2 is at most $(s+2b+p_*)s g/(s-b)^2<0.701$. The coefficient on $\|D_0\|_{\rm F}^2$ is only $0.4$. Also $s/d_*<1.441$. We obtain
$$
 \sum_i(0.4\|D_i\|_{\rm F}^2+\|B_i\|_{\rm F}^2)
 \le 0.701\|G\|_{\rm F}^2+1.441 x,\qquad x=\|J\|_{\rm F}^2. \tag{5}
$$

## 4. Accounting for the last compression

Put $u=\|F\|_{\rm F}$. The positivity of $X$ implies $x\le u\|G\|_{\rm F}$. Indeed on the same split in conjugate coordinates factor $X$ by two block rows $A_0,A_1$ of a square root. Then $x=\mathrm{Tr}(A_0^*A_0 A_1^*A_1)$, and the Frobenius norms of the two factors are $\|G\|_{\rm F}$ and $u$ since partial transpose preserves the squared norms of corresponding rectangles. In particular $x\le M/4$.

There is a second constraint from the assumed pairing. Write $\beta$ for the trace of the first compression of $Y$. On the chosen $n$ rows the trace norm of the corresponding compression of $W$ is at most $n\beta$ by summing the row trace norm bounds. Center $X$ at $(b/2)I$ on these rows to bound their contribution by $c\beta$. On the other rows use the Frobenius norm. The cross block of $Y$ has squared norm at most $\beta(1-\beta)$ by the same row bounds. Therefore
$$
 1\le c\beta+u(1-\beta)+2\sqrt{x\beta(1-\beta)},\qquad
 u\ge1-\frac{x}{1-c}.
$$
The second inequality follows by completing the square, since $\beta=1$ is impossible. For $x\le0.42$ this gives $u>0.41$. For $x\ge0.42$ use $x^2\le u^2(M-2x-u^2)$. At $u\le0.41$ the right side is at most $0.41^2(M-0.84-0.41^2)<0.42^2$, again forcing $u>0.41$.

Substituting in (5) gives the upper bound
$$
 0.701(M-0.41^2)+0.039 M/4<1.321,
$$
contradicting the lower bound $1.332$. This proves the proposition. $\square$
