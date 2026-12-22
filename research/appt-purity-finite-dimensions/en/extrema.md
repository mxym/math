# Ordered APPT eigenvalues, two spectral levels and partial-transpose kernels

**Yongxian Zhang** · AI-assisted research draft. All spaces are finite-dimensional over $\mathbb C$. See also the [two-level formulas](../two-level-exact.md) and [kernel proofs](../singular-transpose.md). We make no priority claim.

Let $2\le m\le n$, $N=mn$, $K_r=r(r-1)/2$, $J_r=r(r+1)/2$, $R=K_m$, $J=J_m$. A positive operator is APPT if each global unitary conjugate is PPT, and AS if each is separable. We use [Hildebrand's spectral test](https://arxiv.org/abs/quant-ph/0502170). A pure projector with nonnegative Schmidt coefficients $x_i$ has partial transpose with slots
$$
 -x_i x_j\ (i<j),\qquad x_i x_j\ (i\le j),
 \qquad N-m^2\text{ further zeros}.
$$
Zero coefficients are allowed. For each such list, the minimum pairing on a unitary orbit is given by reverse spectral order. Nonnegativity of these minima characterizes APPT.

## 1. One matrix of order at most three

For $\sigma=\pm1$ and $0\le s\le r$ let $L_\sigma(r,s)$ be the largest eigenvalue of the matrix with core $\mathbf1\mathbf1^\top+\sigma I_r$ and one extra index with diagonal zero and unit entries to the first $s$ core indices. When $s=0$ use the core alone and get $L_\sigma(r,0)=r+\sigma$. Otherwise average a nonnegative leading eigenvector within each group. It suffices to take the largest real eigenvalue of
$$
 \begin{pmatrix}
 s+\sigma&r-s&1\\
 s&r-s+\sigma&0\\
 s&0&0
 \end{pmatrix}
$$
with row and column two omitted when $s=r$.

Fix $1\le k<N$, $l=N-k$, and define $c_k$ by the following table.

| Range | Integer parameters | $c_k$ |
|---|---|---|
| $k<R$ | $k=K_r+s,\quad 0\le s<r$ | $L_-(r,s)/(L_-(r,s)+2)$ |
| $R\le k\le N-J$ | | $(m-1)/(m+1)$ |
| $l<J$ | $l=J_r+s,\quad 0\le s\le r$ | $1-2/L_+(r,s)$ |

**Theorem 1.** A nonzero two-level spectrum $(a^{[k]},b^{[l]})$ with $a\ge b\ge0$ is APPT exactly when $b\ge c_k a$. Brackets denote multiplicities.

**Theorem 2.** For trace-one APPT states with decreasing eigenvalues $\lambda_i$, write $A_k=1/(k+l c_k)$ and $B_k=c_k A_k$. Then
$$
 \boxed{\quad\lambda_{k+1}\ge c_k\lambda_k,\qquad
 \sum_{i=1}^k\lambda_i\le k A_k,\qquad
 \lambda_k\le A_k,\qquad \lambda_{k+1}\ge B_k.\quad} \tag{1}
$$
Equality in any one is equivalent to the ordered spectrum $(A_k^{[k]},B_k^{[l]})$. Together with the elementary $\lambda_1\ge1/N$ and $\lambda_N\le1/N$, this gives the upper and lower extrema at every position. Equality in either elementary bound forces the uniform state.

Use the [rational interval calculator](../two-level-extrema.py) with three positional arguments $m,n,k$ and optionally the desired number of digits. For example, from the parent directory,

~~~sh
python3 -B two-level-extrema.py 4 7 4 --digits 15
~~~

gives $0.060644846240811\le A_4\le0.060644846240812$. For $s>0$ the program bisects the unique root in $[r+\sigma,r+\sigma+1]$ of
$$
 (x-r-\sigma)[x(x-\sigma)-s]-s^2=0.
$$
This is the Schur equation at the extra index. The two factors on the left before subtraction are nonnegative and increasing in the indicated interval. The right endpoint bound also follows from the largest row sum.

## 2. The extremum with diagonal products included

For $1\le l\le J_m$ write $l=J_r+s,\ 0\le s\le r$. For $x_i\ge0$ with $\sum_i x_i^2=1$, take the sum of the largest $l$ products $x_i x_j$ for $i\le j$. We claim its maximum is $L_+(r,s)/2$.

Sort $x_i$ in descending order, breaking product ties by lexicographic order of index pairs. The selected set is closed under decreasing an index and reordering. If $t$ diagonals are selected these are the first $t$, their entire core is selected, and no product within the remaining vertices is selected. Twice the objective is the quadratic form of
$$
 D=\begin{pmatrix}I_t+\mathbf1\mathbf1^\top&C\\ C^\top&0\end{pmatrix}.
$$
Column $j$ of $C$ has $a_j$ leading ones followed by zeros, $0\le a_j\le t$, $\sum a_j=e=l-J_t$, and $1\le t\le r$. The matrix defining $L_+$ is an available choice, so it suffices to upper bound $\lambda=\lambda_{\max}(D)$ by $\Lambda=L_+(r,s)$.

For $e=0$ this holds immediately. Otherwise $\lambda>t+1$, by adding a small positive entry to the constant core vector in the Rayleigh quotient. Eliminating the core gives
$$
 \lambda(\lambda-1)y=[C^\top C+aa^\top/(\lambda-t-1)]y,\qquad
 a=(a_j)_j,\quad y\ne0 .
$$
Since $\|C^\top C\|_\infty\le e$ in operator norm,
$$
 (\lambda-t-1)[\lambda(\lambda-1)-e]\le\sum_j a_j^2. \tag{2}
$$
Write $\Lambda=r+1+u$. The one-column candidate satisfies
$u[\Lambda(\Lambda-1)-s]=s^2$, also valid when $s=u=0$. With $h=r-s,\ z=s/(r+u),\ v=(s+u)/(r+u)$ this gives
$$
 \Lambda u=s v,\qquad 1-u=(1-z)(1+v),\qquad 0\le v\le1 .
$$
Set $b=r-t$, $H=b(b+1)/2$, so $e=bt+H+s$. Substitution and expansion give
$$
 \begin{aligned}
 &(\Lambda-t-1)[\Lambda(\Lambda-1)-e]-te\\
 &=(r+u)[\Lambda(b+u)-e]=(r+u)[H+bu-zh]\\
 &=(r+u)[z(b+H-h)+(1-z)(H-bv)] .
 \end{aligned}
$$
If $h\le b+H$ this is nonnegative as $H\ge b$, and $\sum a_j^2\le te$. If $h>b+H$, then $H+s<t$. Concentrating mass into entries capped at $t$ gives $\sum a_j^2\le bt^2+(H+s)^2$. Put $w=h-b-H=t-H-s>0$. Adding $te-bt^2-(H+s)^2=(H+s)w$ back to the last display gives $H w+(h+u)(H-bv)\ge0$. Thus the left side of (2) at $\Lambda$ dominates the right side. Its two factors are then positive since $e>0$, and it strictly increases thereafter. This proves the claim.

## 3. The two levels

If $k\le R$, the minimum pairing is $b$ minus $(a-b)$ times the largest possible sum of $k$ off-diagonal products $x_i x_j$ with $i<j$. This is half the maximal spectral radius of a simple graph on $m$ vertices with $k$ edges. By [Rowlinson's theorem](https://www.sciencedirect.com/science/article/pii/0024379583901313) an extremal graph is the $r$-clique with one additional vertex adjacent to $s$ clique vertices, omitting the extra vertex when $s=0$. This gives the first row of the table, and the middle value when $k=R$.

If $R\le k\le N-J$, all negative slots and some zeros can receive the high value, with all positive slots receiving the low value. The maximum of $\sum_{i<j}x_i x_j$ is $(m-1)/2$, attained by uniform Schmidt coefficients. This proves the middle row. Finally for $l<J$ the minimum is $a$ minus $(a-b)$ times the largest possible sum of $l$ positive slots. Section 2 yields the last row.

## 4. A zero pairing fixes the tied blocks

Let a nonzero APPT operator $Z$ have a unit vector $\psi$ in the kernel of $Z^\Gamma$. If $Z$ itself is singular, testing Schmidt coefficients $(1,t)$ with $t>0$ gives
$$
 0\le\lambda_N+(\lambda_{N-1}-\lambda_1)t+\lambda_{N-2}t^2 .
$$
Consequently $\lambda_{N-1}=\lambda_1$ and $Z$ is proportional to $I-zz^*$ for a unit vector $z$. Its partial transpose has nullity at most one by the pure-state spectrum. The operator is separable by the [Gurvits–Barnum ball](https://arxiv.org/abs/quant-ph/0204159).

Now suppose $Z$ is positive definite. Use a Schmidt basis with $\psi=\sum_{i=1}^r q_i |ii\rangle$, $q_i>0$. Then $r\ge2$. The operator $W=(\psi\psi^*)^\Gamma$ has zero pairing with $Z$, minimal on the orbit. Hence $Z$ commutes with $W$ by differentiation along all unitary directions, and their eigenvalues are oppositely ordered by pairwise swaps.

**Lemma.** On each nonzero eigenspace of $W$, the operator $Z$ is scalar. When $r<m$ it is also scalar on the zero eigenspace of $W$.

Inside nonzero ties, distribute the assigned spectrum in any order onto the standard eigenvectors $|ii\rangle$ and $(|ij\rangle\pm |ji\rangle)/\sqrt2$. Write the assigned values as $d_i,u_{ij},v_{ij}$ in that order, with $v_{ij}\ge u_{ij}$. Each distribution still gives zero pairing. For each of them the form
$$
 f(x)=\sum_i d_i x_i^2+\sum_{i<j}(u_{ij}-v_{ij})x_i x_j
$$
is nonnegative for positive $x$ by APPT and vanishes at $q$. Thus $\nabla f(q)=0$. Swapping two unequal values within one tie would change the gradient by a nonzero multiple of the difference of gradients of two distinct monomials. These have different supports at the strictly positive $q$, and the signs in a nonzero tie agree. This is impossible.

For $r<m$ append a Schmidt coefficient $t>0$. The new slots are $r$ pairs of opposite signs linear in $t$ and one quadratic diagonal. If the remaining spectrum were nonconstant, assign its largest and smallest entries respectively to the negative and positive slots of one pair, and the other pairs in the same order. The linear coefficient is strictly negative, contradicting APPT for small $t$.

## 5. Ordered-eigenvalue bounds and uniqueness

Average all permutations within the first $k$ and last $l$ entries of a trace-one APPT spectrum. The two group averages $a,b$ give another APPT spectrum by convexity and unitary invariance. Hence
$$
 \lambda_{k+1}\ge b\ge c_k a\ge c_k\lambda_k,\qquad ka+lb=1 .
$$
This proves (1). Equality in any of the four bounds forces $a=A_k,\ b=B_k$, including the case $c_k=0$. The latter occurs only for $l=1$ and is settled by the singular argument in Section 4.

If $c_k>0$, choose a pure partial transpose attaining zero pairing on the averaged spectrum, as in Theorem 1. In its eigenbasis, every permutation of the original spectrum within the two groups has nonnegative pairing and their average is zero. Thus all are zero. If the partial transpose has two distinct eigenvalues within a group, swapping any two assigned values shows they must agree. If it is constant within that group, the constant is nonzero, since the first group contains a negative eigenvalue and the second contains a positive one. The lemma then forces equality in the group. This proves uniqueness. The converse follows by substituting the two-level spectrum.

The bounds are attained by AS states exactly when this unique spectrum is AS. Otherwise they are strict for AS by compactness. Sufficient cases for attainment are as follows.

* For $R\le k\le N-J$ use the [operator norm bound](../joint-bound.md). This also follows from $\|W\|_1\le m$ for trace-one block-positive $W$, by summing the block trace norm bounds. Dividing the two-level spectrum by its midpoint puts it within operator norm $1/m$ of $I$.
* For $k<R$ it suffices that $k$ is triangular, $k=2$, or $4k/L_-(r,s)^2\le2.04$. See the [rank-restricted proof](rank.md). The stronger [trace and Frobenius criterion](../trace-radius.md) covers all $k\ge1035$ and some smaller values. At the cutoff put $\Lambda=L_-(r,s)$. Apply its Theorem 1 with $\epsilon=1-\Lambda^2/(2k)$ and $\Delta=1-(\Lambda^2+\Lambda)/(2k)$, since the perturbation is $2P_k/\Lambda$. The [calculator](../two-level-extrema.py) uses a lower bound for $\Lambda$ from 64 rational bisections for this last test. A missed sufficient test leaves AS undetermined.
* For $l<J$ it suffices that $l=1,2$ by the [two-deficit theorem](../deficit-disk/README.md), or $l\ge799980000$ by the [subtraction theorem](../flat-subtractions.md).
* These statements cover all positions when $m=2$.

In particular, the formula for the APPT extremum alone does not decide the AS question at $m\ge4$, $k=4$.

## 6. Kernel multiplicity

**Theorem 3.** If a nonzero APPT operator $Z$ has $\dim\ker Z^\Gamma\ge2$, then its spectrum satisfies
$$
 \lambda_1=\lambda_R,\quad \lambda_N=\lambda_{N-J+1},
 \quad \lambda_1/\lambda_N=(m+1)/(m-1). \tag{3}
$$
Every spectrum satisfying (3) is AS. If the high and low endpoint multiplicities are $k,l$, respectively, the maximum nullity of the partial transpose over this orbit is
$$
 \min\{\lfloor k/R\rfloor,\lfloor l/J\rfloor\}. \tag{4}
$$
Only the endpoint plateaus are prescribed, and middle entries can be arbitrary subject to order.

Let $\mathcal L=\ker Z^\Gamma$. First suppose that a fixed nonzero subspace $E$ satisfies $W_z E=E$ for every $0\ne z\in\mathcal L$, where $W_z=(zz^*)^\Gamma$. Then $\dim\mathcal L=1$. Indeed represent $z$ and vectors in $E$ by $n\times m$ matrices $X,Y$ whose columns are the second-factor vectors. The action of $W_z$ is $Y\mapsto X(X^*Y)^\top$. Let $A$ be the span of the ranges of $Y^\top$ and $B$ the span of the ranges of $Y$. By surjectivity $B\subset\mathrm{ran}\,X$ and $A\subset\mathrm{ran}\,X^*$. Thus $X^*$ is injective on $B$ and $(X^*Y)^\top$ has the same range as $Y^\top$. Surjectivity now gives $XA=B$, and $X$ is injective on $A$. Every nonzero $X$ arising from $\mathcal L$ would therefore be an isomorphism from $A$ to $B$. Two independent matrices would have a nonzero singular linear combination on $A$ by the existence of a complex eigenvalue, proving the observation.

Let $r$ be the least Schmidt rank of a nonzero vector of $\mathcal L$. If $k\le K_r$, the top eigenspace of $Z$ would supply such an $E$ by reverse order and commutation. Similarly the bottom eigenspace works if $l\le J_r$. Thus nullity at least two requires $k>K_r$ and $l>J_r$. If $r<m$, both distinct endpoints would remain on the zero eigenspace for a rank-$r$ kernel vector, contradicting the lemma. Hence $r=m$.

A uniform Schmidt test gives $R\lambda_R\le J\lambda_{N-J+1}$. Thus for any unit kernel vector with Schmidt coefficients $q_i$,
$$
 0=\lambda_N-(\lambda_1-\lambda_N)\sum_{i<j}q_iq_j
 \ge\lambda_N-(\lambda_1-\lambda_N)(m-1)/2\ge0 .
$$
This forces (3) and uniform coefficients. The operator norm bound in Section 5 gives AS. For any spectrum satisfying (3), the same argument, allowing zero Schmidt coefficients, implies $X^*X=\|z\|^2 I_m/m$ for every kernel vector. By polarization, orthogonal vectors in the kernel have orthogonal column spaces. Each such space requires $R$ high and $J$ low entries by reverse pairing, proving the upper bound (4). Conversely take the specified number of orthogonal $m$-dimensional column spaces. There is room since $R+J=m^2$ and $k+l\le mn$. On each block put the high and low entries on its antisymmetric and symmetric spaces, respectively. Fill all remaining positions arbitrarily. Each block supplies a uniform Schmidt kernel vector, giving equality.

For context, separability at a direction attaining the minimum partial-transpose eigenvalue on an APPT orbit is covered by [Mergen's local minimum result, Theorem 4](https://www.gokhanmergen.com/agentic-information-theory/papers/absolute-separability-povm-bounds.html). The [companion note](../singular-transpose.md) includes a direct argument for global minima and discusses this attribution. Such a claim about minimizing directions alone does not imply absolute separability.
