# A rank bound and the support of witnesses with three positive eigenvalues

**Yongxian Zhang** · AI-assisted proof draft. The lower bound of three positive eigenvalues for a bipartite entanglement witness is known. It was asked after Lemma 13 of [Shen, Chen and Zhao (2020)](https://arxiv.org/pdf/2007.13041v2#page=8) and proved in [Feng, Chen, Xu and Shen (2022), Lemma 11](https://arxiv.org/pdf/2204.09252#page=8). Here we bound the total rank in terms of the positive count and determine the local support at that minimum. No claim of priority or independent verification is made.

All spaces are finite-dimensional and complex, with both local dimensions at least two. A bipartite entanglement witness is a Hermitian $W$ nonnegative on product vectors with at least one strictly negative eigenvalue. Write $W=W_+-W_-$ for its positive and negative parts. Count eigenvalues with multiplicity.

**Theorem 1.** If a witness has $p$ strictly positive eigenvalues, then
$$
 \boxed{\qquad p+1\le\mathrm{rank}\,W\le (p-1)^2 .\qquad}
$$
Equality on the right forces the range to be a tensor product of two subspaces each of dimension $p-1$.

**Corollary 2.** If $p=3$, the witness has exactly one negative eigenvalue and is supported on a $2\times2$ tensor product. It cannot detect any PPT operator. In particular any witness separating APPT from AS must have at least four positive eigenvalues. In addition
$$
 \mathrm{Tr}\,W_+\le\tfrac32\mathrm{Tr}\,W ,
$$
with equality exactly at positive multiples of partial transposes of projectors onto pure states with two equal nonzero Schmidt coefficients.

**Update.** The [bilinear argument](bilinear-inertia.md) improves the negative count to $\lfloor(p-1)^2/4\rfloor$ and excludes all witnesses with $p\le4$ from detecting PPT. The [five-positive case](five-positive.md) reduces APPT detection to two qutrits.

## 1. Loss of one dimension in every local compression

For a vector $g$ on the second factor put $U_g=I\otimes g^*$ and $A_g=U_g A U_g^*$ for any bipartite operator $A$.

**Lemma 3.** If $W$ is a witness with $p$ strictly positive eigenvalues, then
$$
 \mathrm{rank}\,(|W|)_g\le p-1
$$
for every $g$, and likewise on interchanging the factors.

**Proof.** Factor $W_+=XX^*$ with $p$ independent columns and choose a nonzero vector $b$ in the negative eigenspace scaled so that $bb^*\preceq W_-$. For all $g$, block positivity gives
$$
 (U_g b)(U_g b)^*\preceq (W_-)_g\preceq (W_+)_g=(U_g X)(U_g X)^* . \tag{1}
$$
In particular $U_g b$ belongs to the column space of $U_g X$. If $U_g X$ has full column rank, write $U_g b=U_g X c$. The coefficient vector is unique and $\|c\|\le1$, by applying a left inverse and its adjoint to (1).

Suppose there is such a $g_0$. Fix a nonsingular $p$-row minor there. Regard $z=\bar g$ as the variable, so all entries in $U_g X$ and $U_g b$ are complex linear in $z$. On any complex line $z=\bar g_0+t v$ this minor is nonzero except at finitely many $t$. Away from those points each entry of $c$ is a rational function of $t$ by Cramer's rule. It is bounded by one, so has no nonremovable finite poles, and the resulting bounded polynomial is constant. The value is the same $c_0$ at $t=0$ on every line. By continuity $U_g b=U_g X c_0$ everywhere. Thus $b=Xc_0$, impossible by orthogonality of the positive and negative spaces.

Hence $\mathrm{rank}(U_g X)\le p-1$ everywhere. Inequality (1) gives $\mathrm{ran}(W_-)_g\subseteq\mathrm{ran}(W_+)_g$, proving the assertion for the sum of the two parts. The proof works on either side. $\square$

## 2. The support projection

Let $P$ project onto the range of $W$, write $k=\mathrm{rank}\,P$, $r=p-1$, $H=\mathrm{Tr}_B P$, $K=\mathrm{Tr}_A P$. As $P$ and $|W|$ are positive semidefinite with the same range, they dominate positive multiples of one another. Thus $\mathrm{rank}\,P_g\le r$ on both sides by Lemma 3. For a unit $g$, $0\preceq P_g\preceq I$, so $\mathrm{Tr}\,P_g\le r$. It follows that
$$
 0\preceq H\preceq r I,\qquad 0\preceq K\preceq r I,\qquad
 a=\mathrm{Tr}\,H^2\le rk,\qquad b=\mathrm{Tr}\,K^2\le rk. \tag{2}
$$

For a standard circular complex Gaussian $g$ on the second factor, the two pairings $\mathbb E[\bar g_i g_j\bar g_l g_s]=\delta_{ij}\delta_{ls}+\delta_{is}\delta_{jl}$ give
$$
 \mathbb E\,\mathrm{Tr}\,P_g^2=\mathrm{Tr}\,P^2+a=k+a,\qquad
 \mathbb E(\mathrm{Tr}\,P_g)^2=k^2+b .
$$
Use Cauchy–Schwarz on the at most $r$ nonzero eigenvalues of $P_g$, then exchange the factors. This yields
$$
 k^2+b\le r(k+a),\qquad k^2+a\le r(k+b).
$$
Here $r\ge1$ since otherwise (2) contradicts $\mathrm{Tr}\,H=k>0$. Adding gives
$$
 2k^2\le 2rk+(r-1)(a+b)\le2r^2k,
$$
so $k\le r^2$. The negative direction gives $k\ge p+1$. This recovers $p\ge3$ and thus $r\ge2$.

At $k=r^2$ we have $a=b=rk$. Equality in (2) forces both $H,K$ to be $r$ times rank-$r$ projections. The range of $P$ lies in $\mathrm{ran}(H)\otimes\mathrm{ran}(K)$, since the product rows over either marginal kernel have zero trace against the positive operator $P$. The dimensions agree, so the two spaces coincide. This proves Theorem 1. $\square$

## 3. Consequences when the positive count is three

At $p=3$ the two rank bounds agree at four. Thus $W$ is supported on a two-by-two tensor product with three positive eigenvalues and a single negative one. Compression of a PPT operator by local isometries is PPT, using the conjugate isometry on the transposed side after partial transpose. The compression is separable by the [two-qubit PPT theorem](https://arxiv.org/abs/quant-ph/9605038), so it pairs nonnegatively with the compressed witness. The original pairing is the same.

For the trace estimate normalize $\mathrm{Tr}\,W=1$ by the [Frobenius bound](en/triangular.md#1-local-marginals). If $-t$ is the negative eigenvalue, Cauchy–Schwarz on the three positive ones gives
$$
 1\ge\mathrm{Tr}\,W^2\ge t^2+(1+t)^2/3.
$$
Hence $t\le1/2$ and $\mathrm{Tr}\,W_+=1+t\le3/2$. At equality the [Frobenius equality argument](en/triangular.md#4-the-case-of-frobenius-norm-one) makes $W$ a pure partial transpose. Its two positive Schmidt coefficients have product $1/2$, so they are both $1/\sqrt2$. Conversely the swap divided by two on matched two-dimensional supports, extended by zero, attains the bound. $\square$

For the low-multiplicity problem the [three-slot estimates](positive-slots.md) still apply when the positive count is larger. Corollary 2 does not bound the first three positive eigenvalues in that remaining case.

## 4. Local compression preserving both signs

**Theorem 4.** For a witness with $p$ positive and $q$ negative eigenvalues, there exist local maps to spaces of dimensions at most $p-1$ whose tensor product sends $W$ by congruence to a witness with the same positive and negative counts. Consequently
$$
 q\le(p-2)^2,\qquad
 \mathrm{rank}\,W\le p+(p-2)^2 .
$$
For $p>3$ this improves the upper bound in Theorem 1. For example, a witness with four positive eigenvalues has at most four negative eigenvalues. The compression can change their sizes.

**Proof.** Let $S=\mathrm{ran}\,W$ and $r=p-1$. Lemma 3 implies $\dim U_g S\le r$ for every $g$, since the range of $U_g|W|U_g^*$ equals $U_g S$. The corresponding bound holds for contractions on the first factor.

Choose $g_0$ attaining the largest possible dimension $d=\dim U_{g_0}S$. Let $L$ on the first factor be the coordinate projection onto this $d$-dimensional subspace in an adapted orthonormal basis. Then $L$ is injective on $U_g S$ for all $g$ in a neighborhood of $g_0$. Indeed a nonzero minor of order $d$ for $L U_{g_0}$ applied to a basis of $S$ remains nonzero there, and $\dim U_g S\le d$. Thus $L\otimes I$ is injective on $S$. If it kills $v\in S$, then $L U_g v=0$ in that neighborhood, hence $U_g v=0$ there. Conjugate linearity in $g$ gives $v=0$.

On $S'=(L\otimes I)S$ all contractions on the first side still have dimension at most $r$, since contraction by $x$ there amounts to contraction by $L^*x$ before projection. Repeat the argument with the factors interchanged to obtain a map $M$ to dimension $e\le r$ on the second side. Then $C=L\otimes M$ is injective on $S$. In a spectral factorization $W=X J X^*$ with $J=\mathrm{diag}(I_p,-I_q)$, the matrix $CX$ still has full column rank. Hence $CWC^*$ has inertia counts $p,q$ for the two signs by completing these columns to a basis. It is block positive by locality.

Its negative subspace contains no nonzero product vector. The standard dimension bound is $(d-1)(e-1)$, as in [Sarbicki, Theorem 3](https://arxiv.org/pdf/0711.1936#page=8). Explicitly the projective product variety has dimension $d+e-2$ in dimension $de-1$. Disjointness from the projective negative space of dimension $q-1$ forces $(q-1)+(d+e-2)<de-1$. Hence $q\le(d-1)(e-1)\le(p-2)^2$. $\square$
