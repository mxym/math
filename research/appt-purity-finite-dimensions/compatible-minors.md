# A shared pure-state decomposition for all minors across a row partition

**Yongxian Zhang** · AI-assisted research draft. No claim of priority or independent verification. The general APPT versus AS question remains open here.

The [single-equation test](single-quadric.md) allows a different decomposition for each linear combination of minors. We now impose an entire family on every vector in one decomposition. Split the first factor of $\mathbb C^m\otimes\mathbb C^n$ orthogonally as $U\oplus V$ of dimensions $u,v>0$, and put $k=uv$. Use a basis respecting this split. For a vector $z$ with coefficient matrix $Z$, require
$$
 Z_{ij}Z_{hl}-Z_{il}Z_{hj}=0
 \qquad (i\in U,\ h\in V,\ j<l), \tag{1}
$$
using $i\in U$ as shorthand for a basis index in $U$. These $uv\binom n2$ equations hold simultaneously exactly when the vector is a product or is supported on one side of the split. Indeed if both sides have a nonzero row, each nonzero row is proportional to one on the opposite side.

## 1. A criterion in a fixed orientation

Let $Y\succeq0$ and write
$$
               Y=\begin{pmatrix}R&T\\ T^*&S\end{pmatrix}
$$
in the two groups of rows. Define $g_k(T)^2=\sum_{i=1}^k \sigma_i(T)^2$ using decreasing singular values padded with zeros.

**Theorem 1.** If
$$
                     g_k(T)^2\le\lambda_{\min}(R)\lambda_{\min}(S), \tag{2}
$$
there is a decomposition $Y=\sum_j z_jz_j^*$ in which **every** vector satisfies **all** the equations (1).

More precisely, whenever $a,b\ge0$ and $ab\ge g_k(T)^2$, the matrix with diagonal blocks $aI,bI$ and off-diagonal block $T$ is **separable**. In (2) the remaining positive diagonal blocks may be retained separately.

**Proof.** By (1) the cone in question is the sum of the separable cone and the two positive semidefinite cones supported on the separate sides. It is closed since the trace-one sections are compact and all summands are positive. Its dual consists exactly of block-positive matrices
$$
               W=\begin{pmatrix}A&C\\ C^*&B\end{pmatrix}
                 \quad\text{with}\quad A,B\succeq0.
$$
We can test the constant diagonal blocks against the entire block-positive cone, dropping $A,B\succeq0$. Set $c=\mathrm{Tr}\,A$ and $d=\mathrm{Tr}\,B$, both nonnegative by block positivity. The rectangular block $C$ has $uv$ individual row blocks $C_{ih}$. If $d_i$ denotes the trace of diagonal row block $i$ of $W$, then
$$
                  \|C_{ih}\|_1\le\sqrt{d_i d_h}
$$
by the [block trace norm inequality](en/triangular.md#1-local-marginals). Each block is a convex combination of rank-at-most-one matrices of Frobenius norm at most $\sqrt{d_i d_h}$ by singular value decomposition. Combine all these choices independently. The resulting rectangular matrices have rank at most $k$ and squared Frobenius norm at most $\sum_{i\in U,h\in V}d_i d_h=cd$. Their average is $C$. The singular-value trace inequality gives
$$
                   |\mathrm{Tr}(C^*T)|\le\sqrt{cd}\,g_k(T).
$$
Therefore the pairing with the specified constant diagonal blocks and $T$ is at least $ac+bd-2\sqrt{cd}\,g_k(T)\ge0$. This proves separability of the matrix with constant diagonal blocks by cone duality. For (2) subtract the two separate positive remainders after taking the minima as $a,b$. $\square$

## 2. A condition in every orientation

Let $\lambda_1\ge\cdots\ge\lambda_N\ge0$ be the eigenvalues of $Y$ with $N=mn$. Set $t=\min(k,un,vn)$.

**Corollary 2.** The following condition suffices for (2) in every global orientation and for every split of the given sizes.
$$
               \sum_{i=1}^{t}(\lambda_i-\lambda_{N+1-i})^2
                    \le4\lambda_N^2 . \tag{3}
$$
Each split may use its own decomposition.

Take the first $j\le t$ pairs of singular vectors of $T$. The normalized sums and differences of each pair, embedded in the respective sides, give two orthonormal families. The difference between the sums of expectations of $Y$ on the two families is $2\sum_{i\le j}\sigma_i(T)$. By the variational eigenvalue principle this is at most $\sum_{i\le j}(\lambda_i-\lambda_{N+1-i})$. Multiply these partial-sum inequalities by successive differences of the singular values truncated at $t$, sum and use Cauchy–Schwarz. This gives $2g_k(T)\le(\sum_{i\le t}(\lambda_i-\lambda_{N+1-i})^2)^{1/2}$. Both diagonal minima are at least $\lambda_N$.

**Corollary 3.** Put $d=\min(m,n)\ge2$ and $Y=cI+X$ with $X\succeq0$ and $c\ge0$. Suppose $Y$ is APPT.

* If at least $d(d+1)/2$ eigenvalues are equal to $c$, then on the smaller factor every split isolating one row admits a shared decomposition for all its cross minors.
* If $\mathrm{rank}\,X\le d-1$, **every** two-part split on **either** factor admits a shared decomposition for all its cross minors.

**Proof.** Let $x_i$ be the decreasing eigenvalues of $X$. The rank-$d$ pure partial transpose test with Schmidt vector $(1,z_1,\ldots,z_{d-1})$, without normalization, gives
$$
                 c(1+\|z\|^2)\ge\sum_{i=1}^{d-1} x_i z_i
                      \qquad(z_i\ge0).
$$
Indeed allocate the $d-1$ largest deviations to the negative slots joining the first Schmidt coordinate to the rest. Put only zero deviations on every positive slot and allocate all remaining deviations to negative or zero slots. This is possible in both cases. Vanishing coefficients may be handled by continuity. Thus $\sum_{i\le d-1} x_i^2\le4c^2$, also when $c=0$. For the first claim use $k=d-1$ in (3). For the second the bound covers the full sum of squares of the deviations, so (3) holds for any split, since $0\le\lambda_i-\lambda_{N+1-i}\le x_i$ for $i\le t$. $\square$

Equivalently, a detecting witness under either hypothesis must have a strictly negative direction in at least one of the two diagonal compressions for **each** permitted split. When isolating one row this must occur in the complementary compression, since block positivity makes each single row positive semidefinite.

## 3. The compatibility gap

On $3\times3$ take the unnormalized spectrum $(1+\sqrt2,1+\sqrt2,1+\sqrt2,1,\ldots,1)$. Every split of either factor satisfies (3) since the first two squared gaps sum to four. Nevertheless a pure state with three equal Schmidt coefficients has a partial transpose with three negative eigenvalues $-1/3$. Aligning the three deviations with these modes gives pairing $1-\sqrt2<0$.

So even a decomposition for each separate split in each orientation need not give a common decomposition across the splits. The example fails APPT. It diagnoses the loss in retaining only the split conditions, and gives no counterexample to the conjecture.

## 4. Using the same estimates for full separability

There is a sharp sufficient condition for a common decomposition over every row split. This condition applies to a given orientation. Put
$$
 \eta=\min_{\|a\|=\|b\|=1} (a\otimes b)^*Y(a\otimes b),\quad
 K=\mathrm{Tr}_A Y,\qquad
 D^2=\left\|Y-\frac{I_m}{m}\otimes K\right\|_{\rm F}^2 .
$$

**Theorem 4.** For $2\le m\le n$ and $Y\succeq0$,
$$
              D^2\le\frac{m+1}{m-1}\eta^2
              \quad\Longrightarrow\quad Y\ \text{is separable}. \tag{4}
$$
In particular $Y$ is AS if its spectrum satisfies
$$
       \sum_i(\lambda_i-\bar\lambda)^2
          \le\frac{m+1}{m-1}\lambda_N^2,\qquad
          \bar\lambda=\frac1N\sum_i\lambda_i . \tag{5}
$$
The factor in both (4) and (5) is best possible for each pair of dimensions.

**Proof.** In any local row basis use a block-positive $W$ of trace one and row traces $d_i$ as above. Cauchy–Schwarz and the individual trace norm inequalities give
$$
 \begin{aligned}
 \mathrm{Tr}(WY)&\ge \eta-\sum_{i\ne j}\sqrt{d_i d_j}\|Y_{ij}\|\\
 &\ge\eta-\sqrt{1-1/m}\left(\sum_{i\ne j}\|Y_{ij}\|_{\rm F}^2\right)^{1/2}.
 \end{aligned}
$$
Here the first norm is the operator norm. The squared Frobenius sum in a Haar random row basis has expectation
$$
 \mathrm{Tr}\,Y^2-\frac{\mathrm{Tr}\,Y^2+\mathrm{Tr}\,K^2}{m+1}
 =\frac m{m+1}D^2.
$$
Indeed the expectation of $(aa^*)^{\otimes2}$ for a random unit row $a$ is $(I+\mathrm{Swap})/[m(m+1)]$. Apply this to each diagonal block and subtract their total from $\mathrm{Tr}\,Y^2$. Choosing a basis at or below this expectation proves (4). The best matrix approximation of the form $I_m\otimes B$ is attained at $B=K/m$ by orthogonal projection in Frobenius norm. Taking $B=\bar\lambda I_n$ gives (5), since $\eta\ge\lambda_N$.

For sharpness embed a matched $m\times m$ space and let $F$ exchange the two factors on it, extended by zero outside. On that square take $Y=I-tF$, $1/m\le t<1$, and on the complementary rows of the second factor take $(1-t/m)I$, with no coupling. Then $K=(m-t)I_n$, $\eta=\lambda_N=1-t$, $D^2=t^2(m^2-1)$ and $Y^\Gamma$ has eigenvalue $1-mt$. At $t=1/m$ there is equality in both (4) and (5), and any increase gives a non-PPT operator. $\square$

A second way to use the constant-block assertion in Theorem 1 is to define $s(R)$ as the largest real number such that $R-s(R)I$ is separable on its smaller system, and similarly for $S$. Such numbers exist by the separable ball at the identity and closedness of the cone. Then
$$
 s(R),s(S)\ge0,\qquad g_k(T)^2\le s(R)s(S)
                  \quad\Longrightarrow\quad Y\text{ is separable}.
$$
This follows by keeping the two separable diagonal remainders. On a $3\times3$ system split into one and two rows, these two numbers are $\lambda_{\min}(R)$ and $\min(\lambda_{\min}(S),\lambda_{\min}(S^\Gamma))$ by the [two-by-three PPT criterion](https://arxiv.org/abs/quant-ph/9605038).

## 5. All boundary spectra of the variance criterion

**Theorem 5.** Suppose (4) holds with $\eta>0$. If a trace-one block-positive $W$ satisfies $\mathrm{Tr}(WY)=0$, then $W$ is a projector onto a maximally entangled unit vector of Schmidt rank $m$, or the partial transpose of such a projector. Up to local coordinates, let $P$ project onto the associated $m$-dimensional second support. With $s=m\eta/(m-1)$, one has
$$
                  Y=s(I_m\otimes P-W)+I_m\otimes B_\perp ,
 \qquad B_\perp=(I-P)B_\perp(I-P)\succeq\eta(I-P). \tag{6}
$$
Conversely these forms satisfy (4) with equality and are annihilated by $W$.

For (5) the only nonzero ordered spectrum meeting the boundary of the AS cone, up to multiplication by a positive scalar, is
$$
 \boxed{\quad
 (m+1)^{[m(m-1)/2]},\quad (m-1/m)^{[mn-m^2]},\quad
 (m-1)^{[m(m+1)/2]} .\quad} \tag{7}
$$
In particular it lies on the APPT boundary as well. The square brackets indicate multiplicity.

**Proof.** In the proof of (4), zero pairing forces the off-diagonal squared Frobenius sum in every row basis to be at least $\eta^2/(1-1/m)$. Its Haar average is at most that number. By continuity equality holds in every basis and at every step in the estimate. In particular $d_i=1/m$ in every basis, so $\mathrm{Tr}_B W=I_m/m$. Every off-diagonal $Y_{ij}$ has rank one and the same nonzero norm $\eta/(m-1)$. Equality in the trace norm pairing forces
$$
          \|W_{ij}\|_{\rm F}=\|W_{ij}\|_1=1/m,\qquad
          Y_{ij}=-sW_{ij}\quad(i\ne j).
$$
Indeed an attaining matrix must map the right singular line to the left singular line, with the whole trace norm spent on these lines. The phase is fixed by the negative real pairing. Thus $Y+sW=I_m\otimes B$ for a Hermitian $B$, since every row basis makes it block diagonal.

We include a short check that the diagonal blocks of $W$ must also be pure. For $i\ne j$, write $C=W_{ij}$ and $D_0=W_{ii}-W_{jj}$. The rank-one matrix $C$ has trace zero, hence $C^2=0$ and $\|C-C^*\|_{\rm F}^2=2/m^2$. After a real $45$ degree rotation of these rows the new off-diagonal block is $(D_0+C^*-C)/2$ up to signs. The Hermitian and skew-Hermitian parts are orthogonal in the real Frobenius pairing. The rotated norm is again $1/m$, giving $\|D_0\|_{\rm F}^2=2/m^2$. This requires both diagonal blocks to have rank one and orthogonal ranges, since they are positive of trace $1/m$. Thus $\mathrm{Tr}\,W^2=1$. Apply the [classification at Frobenius equality](en/triangular.md#4-the-case-of-frobenius-norm-one) and the scalar first marginal.

Write $W_{ii}=g_i g_i^*/m$ for orthonormal $g_i$. Equality in the diagonal pairings and $Y_{ii}\succeq\eta I$ imply $Y_{ii}g_i=\eta g_i$, so $B g_i=(\eta+s/m)g_i=s g_i$. On the orthogonal complement $B$ is bounded below by $\eta I$. This gives (6). Conversely the maximal product expectation of either $W$ on the square support is $1/m$, so (6) has product minimum $\eta$. Substitution gives $D^2=s^2(1-1/m^2)$ and $\mathrm{Tr}(WY)=0$.

If a nonzero spectrum satisfying (5) meets the AS boundary, some orientation has a trace-one block-positive supporting functional with zero pairing. Indeed otherwise compactness of the unitary group and the trace-one block-positive section gives a strictly positive uniform margin. Condition (5) forces $\lambda_N>0$. Every inequality in passing from (4) to (5) must be equality, so $K$ is scalar and $\eta=\lambda_N$. This excludes the projector case of (6) as it has a kernel. In the partial transpose case the scalar marginal fixes $B_\perp=s(1-1/m^2)(I-P)$, giving (7). The sharpness example in Section 4 verifies the converse. $\square$
