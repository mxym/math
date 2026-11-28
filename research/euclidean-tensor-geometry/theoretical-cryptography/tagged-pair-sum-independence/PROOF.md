# Exact independent geometry from tagged finite laws

A family of finite probability laws, presented in one affine space with known tags, has a canonically finest decomposition into subspaces on which the conditional laws factor. We identify its entire splitting algebra by exact rational linear algebra on pair-sum matrices; no algebraic eigenvalues, estimates of analytic functions, or searches over cuts are needed. Two additional conclusions concern the limitations of bounded moments and the penalty for a noncoordinate hidden subspace in an entropy–rank optimization.

## 1. Setting and statements

For a finite tag set \(\mathcal C\), let \(X\) given \(C=c\) have distinct points \(S_c\subset\mathbb R^n\) with strictly positive conditional masses \(p_c(x)\). Give \(C\) any strictly positive law \(\omega_c\). Translate each conditional law by a point of \(S_c\) and work on the within-tag space
\[
 V=\operatorname{span}_{\mathbb R}\bigcup_c(S_c-S_c),\qquad d=\dim V .
\]
Any directions missing from all the conditional variation have thereby been removed. A simultaneous independent decomposition is a direct sum \(V=\bigoplus_j V_j\) with nonzero spaces in which the coordinate projections of \(X\) are mutually independent for each fixed \(C=c\). Their distributions can change arbitrarily with \(c\); the tags are observed, not latent. The translations do not affect the definition.

**Theorem 1.** There is a unique finest simultaneous independent decomposition, as an unordered set of subspaces. All simultaneous decompositions are exactly its coarsenings by grouping blocks. If the finite points and masses are rational, an exact basis of every block and all conditional factor tables can be computed in deterministic polynomial bit time. The computation takes a commutant of at most \(\sum_c {|S_c|\choose 2}\) rational matrices, then makes only rational linear-algebra and grouping operations. In particular it neither guesses a dimension split nor needs to factor a characteristic polynomial. Given a candidate orthogonal cut, one can round it in the normalized coordinates to an exact cut at a controlled distance in terms of its commutation residual (§4).

**Theorem 2.** If \(|S_c|\le s\) for all \(c\), all exact conditional moments up to total degree \(2(s-1)\) determine whether a given splitting is simultaneous, and thus determine the finest decomposition (when \(V\) is fixed by the second moments, or directly supplied). The required degree has order \(s\) in the worst case: for every \(k\ge1\) two rational laws on the same \(2(k+1)\) planar points agree through degree \(k\), while one splits into two lines and the other has no nontrivial affine product splitting.

**Theorem 3.** For \(\tau>0\), set \(F_\tau(L)=\tau\dim L-H(X\mid C,X\bmod L)\) over linear subspaces \(L\le V\). For any simultaneous independent decomposition, the minimum is the sum of the corresponding block minima. Every minimizer is a direct sum of block minimizers. In fact, write
\[
 n_*=\max_{c,j}|\operatorname{supp}(X_j\mid c)|,\qquad
 \delta_*=\min_{c,j,y:\ \Pr[X_j=y\mid c]>0}\omega_c\Pr[X_j=y\mid c].
\]
Every noncoordinate \(L\) has excess over the minimum at least \(\min\{\tau,\delta_*/n_*^2\}\). This uses minimum **marginal** masses and does not depend on the size of any product support. For \(d=0\), there is the empty factorization and zero is the only subspace, so take \(d\ge1\) below.

## 2. The finite matrices and the test for a splitting

Choose coordinates on \(V\). Put \(G=\sum_c\omega_c\,\operatorname{Cov}(X\mid c)\), which is positive definite: if a functional has zero variance in all classes it is zero on every within-tag difference. Let \(Y=G^{-1/2}X\); the pooled conditional covariance of \(Y\) is the identity. In any simultaneous independent direct sum for \(Y\), the summands are orthogonal. Indeed, take an invertible matrix whose columns are bases for its summands. In these coordinates the pooled covariance is a positive definite block diagonal matrix \(D\). If the basis matrix is \(U\), then \(UDU^T=I\), so \(UD^{1/2}\) has orthonormal columns and the original summand spaces are pairwise orthogonal.

Before normalization, form the symmetric matrices
\[
 B_{c,a}=\sum_{\substack{\{x,y\}\subset S_c\\ x\ne y,\;x+y=a}}
               p_c(x)p_c(y)(x-y)(x-y)^T .                       \tag{1}
\]
Group equal pair sums only within a tag. Write \(K_{c,a}=G^{-1/2} B_{c,a}G^{-1/2}\) and let \(\mathcal A\) be the real commutant of all \(K_{c,a}\). The equivalent exact rational system in original coordinates has generating matrices \(B_{c,a}G^{-1}\), because these are similar to \(K_{c,a}\) through \(G^{1/2}\).

For the normalized law write \(Z_c(t)=\mathbb E[e^{\langle t,Y\rangle}\mid c]\) and \(H_c(t)=\nabla^2\log Z_c(t)\). Differentiating the finite sum, grouping the two oriented terms of each unordered pair, gives
\[
 Z_c(t)^2 H_c(t)=\sum_a e^{\langle t,G^{-1/2}a\rangle}K_{c,a}.     \tag{2}
\]
Conversely, a matrix commuting with every \(H_c(t)\) commutes with every coefficient \(K_{c,a}\). For each tag restrict (2) to a real line along which the finitely many distinct sums have distinct scalar products; such a line avoids a finite union of proper hyperplanes. Differentiation in this scalar variable at zero through one less than the number of sums gives an invertible Vandermonde system. Thus \(\mathcal A\) is also the commutant of all tilted Hessians. Coincident pair sums are not separated: they yield exactly the combined coefficient (1), which matters even for a rectangle.

An orthogonal projector \(P\) belongs to \(\mathcal A\) if and only if its image and kernel are an independent split in every class. In one direction independence gives a factorization of \(Z_c\), and the off-block Hessian vanishes. In the other direction \([P,H_c]=0\) means that all mixed second derivatives along the two complementary spaces vanish. Integrating (or integrating along the two directions of a rectangle) yields \(\log Z_c(u+v)=\log Z_c(u)+\log Z_c(v)\) for \(u\) in one block and \(v\) in the other, since \(Z_c(0)=1\). Exponentiating gives the equality with the product of its marginals' generating functions. Their finite laws are equal by another separating-direction Vandermonde argument, applied to the union of their two finite supports. The same argument applies jointly to any finite direct sum of orthogonal blocks with all mixed Hessians zero.

## 3. Why there is one finest decomposition and why it is rational

The following argument removes the multiplicity ambiguity possible for generic families of symmetric matrices. Suppose a nonzero skew-symmetric \(A\) lies in \(\mathcal A\). A nonzero negative eigenspace \(W\) of \(A^2\), for eigenvalue \(-b^2\), is invariant under every \(H_c(t)\), as is its orthogonal complement. On \(W\), \(J=A/b\) satisfies \(J^2=-I\), is orthogonal and commutes with every restricted Hessian. For \(u,v,w\in W\) put \(T(u,v,w)=\nabla^3\log Z_c(t)[u,v,w]\). Differentiating the invariance of the Hessian gives \(T(Ju,Jv,w)=T(u,v,w)\), with the corresponding version for any two slots by symmetry. But applying the invariance in slots two and three to \((Ju,Jv,w)\) gives
\[
 T(u,v,w)=T(Ju,Jv,w)=-T(Ju,v,Jw)=-T(u,v,w).
\]
So \(T|_{W^3}=0\) for every tag and every \(t\). Orthogonal Hessian splitting implies that along any line \(t=su\) with \(u\in W\), the log generating function is a polynomial of degree at most two in \(s\). It grows at most linearly in absolute value as \(|s|\to\infty\), by finite support. Its quadratic coefficient must be zero, i.e. \(u^T H_c(0)u=0\) for every tag. Their positive weighted sum is \(\|u\|^2\), a contradiction for nonzero \(u\). This argument allows singular individual covariances: only the pooled one must be positive definite.

The commutant of symmetric matrices is transpose-closed and is an algebra. If it contained a nonsymmetric member, its skew part would contradict the preceding argument. Thus every member is symmetric; the product of any two members is symmetric, so the members commute. Simultaneously diagonalize a vector-space basis, and group common eigenvectors that have the same whole eigenvalue tuple. These joint eigenspaces are the images of the minimal nonzero idempotents of \(\mathcal A\). To see that their projectors really belong to the algebra, choose a real linear combination of the basis with different values on all the distinct tuples and interpolate a polynomial on that finite set of values. Conversely every orthogonal projector in the algebra selects a union of whole joint eigenspaces. Section 2 proves the claims of uniqueness, joint independence, and exact classification. The existence of a simultaneous decomposition and its finest blocks depends only on the tagged laws, not the auxiliary weights \(\omega_c>0\).

In a factorization, for each tag the positive support is the full product of the supports of its factors. Thus the differences of support points contained in one block span that block as we range over tags: the support product lets us change just that block, and the projected within-tag differences of all tags span the block. For rational input this also proves each block, in the original unnormalized coordinates, has a rational basis.

Here is the extraction algorithm without eigenvalue computation:

1. Find a basis of \(V\) from the input differences and work in rational coordinates. Translate in each tag, and form \(G\) and the grouped \(B_{c,a}\). Take any fixed positive rational choice of tag weights (uniform if only the conditional tables are supplied).
2. Solve the homogeneous linear system \([M,B_{c,a}G^{-1}]=0\) for a rational matrix basis \(M_1,\ldots,M_r\). Its real span is the full original-coordinate commutant, since the linear system is rational.
3. For each nonzero within-tag difference \(v\) test proportionality \(M_\ell v=\lambda_\ell v\) for every \(\ell\). If true, group it by the rational tuple of scalars. Keep a spanning-basis subset in each group. A simultaneous eigenvector of the basis lies in exactly one joint eigenspace; all the eigenspaces have enough such differences by the product-support argument. Therefore the groups return exactly the desired spaces.
4. Invert a block basis to read off the factor coordinate of each original letter. Add masses on equal projections for each tag and block to get the conditional marginal tables; the original means/translations supply the affine origins.

All data use rational operations. The number of pair sums and difference tests is quadratic in the tabulated number of letters; the commutant system has \(d^2\) unknowns. Bit sizes of these coefficients are polynomial: coordinate changes, inversion and nullspace bases have the usual determinant bounds, and pair terms and their sums have common denominators of polynomial bit size from the input (one may clear denominators before elimination). Scalar tuple tests and grouping add only polynomial work. The factor tables collectively have at most \(d\) times the number of input letters. No expanded product table is needed.

## 4. Rounding a commutation residual

In normalized coordinates use the Frobenius inner product and the linear operator \(\mathcal T(P)=([P,K_{c,a}])_{c,a}\) with squared norm summing over all the entries and matrices. Let \(\gamma\) be its smallest nonzero singular value if the map is nonzero. Its kernel is \(\mathcal A\). For an orthogonal projector \(P\), the orthogonal projection of \(P\) onto \(\mathcal A\) is \(\sum_j a_j E_j\), where \(E_j\) is the block projector, \(r_j=\operatorname{rank}E_j\), and \(a_j=\operatorname{tr}(PE_j)/r_j\in[0,1]\). Set \(Q=\sum_{a_j\ge1/2}E_j\). Then \(Q\) is an exact simultaneous independent cut, and
\[
 \|P-Q\|_F^2=\sum_j r_j\min(a_j,1-a_j)
    \le 2\sum_j r_j a_j(1-a_j)
    =2\,\operatorname{dist}_F(P,\mathcal A)^2
    \le 2\|\mathcal T(P)\|_F^2/\gamma^2 .
\]
The two identities follow by expanding trace and using \(P^2=P\), \(\sum_jE_j=I\). If \(\mathcal T=0\), take \(Q=P\). A distance strictly below 1 preserves rank, because for different ranks a nonzero vector lies in the image of one projector and the kernel of the other. This is a conditioning claim for an explicit matrix family, not recovery from a random sample or a uniform bound on \(\gamma\).

The third-derivative argument also identifies the analogous issue for a single law with moment generating function finite on a neighborhood of zero and nonsingular covariance. After whitening, put \(G_0=\bigcap_{t}\ker(H(t)-I)\) for \(t\) in a ball around zero. Every Hessian preserves \(G_0\) and acts there as the identity, so it splits that subspace off as a standard Gaussian up to translation. Any skew in the commutant has its nonzero frequency subspaces inside \(G_0\): they reduce every Hessian, their log generating functions have zero third derivatives there, and mixed Hessian entries with the orthogonal complements vanish. The Hessian block is therefore constant also when the tilt varies off the subspace, and it is the identity at zero. In particular the commutant restricted to \(G_0^\perp\) is symmetric and commutative, whereas on \(G_0\) the commutant is the full endomorphism algebra. The two spaces cannot mix in the commutant since \(G_0\), defined as a joint kernel, is preserved by it and by its transposes. This observation is only for a **single** general law; a tagged family need not have identical covariance on its common Gaussian directions. We have used finite support for the tagged bit algorithm and for the exclusion of any such nonzero frequency space in Theorem 1.

## 5. Moment degree: upper test and a linear lower bound

Fix a cut into two subspaces and a tag. Each marginal of the projected law has at most \(s\) distinct points. Choose a linear functional separately on each block that distinguishes its distinct points. Each point indicator on its marginal support is a polynomial in that functional of degree at most the number of points minus one, by Lagrange interpolation. The joint law and the product of the marginals are both supported on the same marginal grid, and their masses are determined by expectations of products of these polynomials. All such products have total degree at most \(2(s-1)\). Consequently independence is equivalent to matching the moments of the two measures through that degree. The necessary pure moments are computed from the input moments, and the product measure's mixed moments are products. A multiple split is equivalent to independence of each block from its complement (apply those independences successively). The covariance can also recover \(V\) as the range of the positive pooled covariance when the second moments are among the observations. A support size bound \(s=1\) forces \(V=0\) even without those moments.

For the lower construction, start with the uniform product on \(\{0,\dots,k\}\times\{0,1\}\) and perturb its masses by
\[
 \eta (-1)^i {k\choose i}(-1)^j,\qquad \eta>0 \text{ rational sufficiently small}.
\]
The kth finite differences of degree \(<k\) polynomials summed with these binomial weights vanish, and both marginals are unchanged (\(k\ge1\)). For a moment \(i^a j^b\) of total degree \(\le k\), either \(b=0\), and the binary sign sums to zero, or \(a<k\), and the binomial sum vanishes. The moment \(i^k j\) changes, so the altered law is not a product in the coordinate lines. It cannot be a product in any other pair of lines: its convex hull is the same nondegenerate rectangle, and the convex hull of a full product on a direct sum of two nonzero lines is a parallelogram with sides parallel to those lines. Thus the two exact moment data sets through order \(k\) agree, with different genuine splittings, even at fixed support and fixed marginals. No claim is made that the constant in the upper order is optimal.

## 6. Entropy–rank tensorization with a positive cost for tilting

Fix a simultaneous direct sum \(V=\bigoplus_{i=1}^m V_i\). Let \(L_i=L\cap(V_1\oplus\cdots\oplus V_i)\), \(L_0=0\), and let \(J_i\subseteq V_i\) be the projection of \(L_i\). In \( (V_1\oplus\cdots\oplus V_{i-1})/L_{i-1}\oplus V_i\), \(L_i/L_{i-1}\) is the graph of a linear map \(A_i\) from \(J_i\) into the first quotient. Thus \(\dim L=\sum_i\dim J_i\). Write \(X_{<i}=Z\), \(X_i=Y\). After observing \(C\) and \(Y\bmod J_i\), choose a representative \(y_0\) of that affine class. The remaining label in the quotient by \(L_i\) can be written
\[
 R_i=Z\bmod L_{i-1}-A_i(Y-y_0).
\]
Using conditional independence of \(Z,Y\), the entropy chain rule gives
\[
 H(Z,Y\mid C,(Z,Y)\bmod L_i)
   =H(Z\mid C,Z\bmod L_{i-1})+H(Y\mid C,Y\bmod J_i)-I_i ,
 \quad I_i=I(Y;R_i\mid C,Y\bmod J_i)\ge0.
\]
Indeed after also knowing \(Y\), \(R_i\) specifies \(Z\bmod L_{i-1}\) and does not change its conditional law otherwise; the loss in remaining \(Y\)-entropy from \(R_i\) is exactly \(I_i\). Iteration proves the exact score identity
\[
 F_\tau(L)=\sum_i\bigl[\tau\dim J_i-H(X_i\mid C,X_i\bmod J_i)\bigr]+\sum_i I_i . \tag{3}
\]

For each block, let \(J_i^0\) be the span of all its within-tag differences lying inside \(J_i\). Replacing \(J_i\) by \(J_i^0\) gives exactly the same fiber partition separately in every tag. The dimension cost is \(\tau(\dim J_i-\dim J_i^0)\); thus the block minima exist, being attained on finitely many spans. Formula (3) bounds the global minimum from below by their sum, and a direct sum of independently chosen block minimizers attains it. If any \(J_i\ne J_i^0\), (3) bounds the excess by at least \(\tau\).

Consider otherwise a noncoordinate \(L\) and its first index \(i\) for which \(A_i\ne0\); then \(L_{i-1}=\bigoplus_{j<i}J_j\). Since \(J_i=J_i^0\), there exist two points \(y,y'\) in a common tag having \(y-y'\in J_i\) and \(A_i(y-y')\ne0\). They have the same coarse quotient label. In at least one preceding quotient block \(V_j/J_j\), their two distributions of the \(R_i\)-coordinate are nonzero translates of each other. If \(\mu\) has support size at most \(n_*\), then \(d_{\rm TV}(\mu,\mu(\cdot-u))\ge1/n_*\) for \(u\ne0\): take an orbit of the translation containing a heaviest point, and use telescoping to zero at both ends of that orbit in the sum of absolute differences. Projection can only decrease total variation, so the two full conditional distributions are that far apart as well.

Both rows occur with unconditional mass at least \(\delta_*\). If \(\nu\) is the conditional reference law of \(R_i\) given their shared tag and coarse label, write \(\mu_y,\mu_{y'}\) for the two rows. Pinsker and the triangle inequality give
\[
 I_i\ge 2\delta_*\!\left[d_{\rm TV}(\mu_y,\nu)^2+
                        d_{\rm TV}(\mu_{y'},\nu)^2\right]
     \ge \delta_*d_{\rm TV}(\mu_y,\mu_{y'})^2
     \ge \delta_*/n_*^2 .
\]
This is the promised positive rationally expressible scale for geometric tilting. If every \(A_i=0\), the subspace is coordinate and all losses in (3) vanish; it minimizes exactly when each block does. The theorem does not solve the general problem of finding a block minimizer of \(F_\tau\) on an irreducible block from its tabulated probabilities, or assert an entropy estimation guarantee.
