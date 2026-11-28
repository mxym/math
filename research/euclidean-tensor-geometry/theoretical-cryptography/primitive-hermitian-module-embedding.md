# Exact primitive embedding threshold with variable Hermitian place metrics

A subgroup of a lattice is **primitive** if its quotient is torsion-free. This is an additive, not an orthogonal, splitting condition. This note gives the exact universal dimension threshold for embedding a Euclidean lattice as a primitive isometric sublattice of a free CM module, when the positive Hermitian metric at each archimedean place is allowed to vary. The proof includes an exact generic rank formula for simultaneous Hermitian pullbacks. No statement here is about solving lattice problems, sample distributions, or a computational reduction.

## 1. Model and theorem

Let \(K\) be a CM field of degree \(2p\) with one embedding \(\sigma_j\) from each complex conjugate pair. Equip \(M=\mathcal O_K^r\) with a real Euclidean metric
\[
 B_H(x,y)=\sum_{j=1}^p\operatorname{Re}\big(\sigma_j(x)^*H_j\sigma_j(y)\big),
 \qquad H_j\in\operatorname{Herm}_r(\mathbb C),\ H_j\succ0 .
\tag{1}
\]
The matrices may depend on the input lattice. The term “primitive” will mean primitive over \(\mathbb Z\), not that the embedded subgroup is an \(\mathcal O_K\)-submodule.

Fix \(d,r\ge1\) and \(D=d(d+1)/2\).

**Theorem.** Every real Euclidean \(d\)-lattice embeds isometrically and primitively into some metric (1) on this same free module if and only if
\[
 \begin{cases}
 r\ge d,&p=1,\\
 p r^2\ge D,&p\ge2.
 \end{cases}
\tag{2}
\]
In the positive case the \(H_j\) can be made arbitrarily close to a common positive scalar multiple of the identity in relative operator norm. Every lattice with a rational Gram matrix embeds with \(H_j=\sigma_j(H)\) for a single Hermitian \(H\in K^{r\times r}\) positive at all places. In the negative case, even allowing arbitrary finite-rank torsion-free \(\mathcal O_K\)-modules of rank \(r\) and dropping primitivity, the realizable Gram matrices form a measure-zero subset of \(\operatorname{Sym}_d(\mathbb R)\).

For the dyadic field \(K=\mathbb Q(\zeta_{2N})\), \(N=2p\ge2\), the metrics (1) are exactly the positive Euclidean metrics invariant under multiplication by \(\zeta_{2N}\) in the real module space. Distinct conjugate pairs have different eigenvalues for the self-adjoint operator \(\zeta_{2N}+\zeta_{2N}^{-1}\), so they are orthogonal, and invariance on each rotation block means Hermitian compatibility. In particular \(N=2\) needs rank \(d\); \(N=4\) needs \(\lfloor d/2\rfloor+1\); and rank one for \(N\ge4\) is universal exactly when \(N\ge d(d+1)\). For \(N=1\) there is no CM place: arbitrary real metrics reduce the condition to \(r\ge d\).

The common scalar is not prescribed; this does not assert universality on the fixed rational module with the single metric \(H_j=I\), or with a fixed lower normalization bound, or for exact orthogonal direct factors. Equivalently, applying the positive square roots of the \(H_j\) realizes the same embeddings in real archimedean transforms of the fixed free module, using the standard ambient norm; those basis transforms are not asserted to lie in \(\operatorname{GL}_r(K)\). The distinction matters: the [orthogonal factor theorem](dyadic-module-orthogonal-induction.md) exhibits well-conditioned \(d\)-lattices whose minimum rank as an exact dyadic orthogonal direct factor is \(d\) for every \(N\).

## 2. Exact generic rank of the pullback map

Given \(p\) arbitrary matrices \(X_j\in\mathbb C^{r\times d}\), define the real linear map
\[
 \mathcal L_X:\ \bigoplus_{j=1}^p\operatorname{Herm}_r(\mathbb C)
 \longrightarrow\operatorname{Sym}_d(\mathbb R),\qquad
 \mathcal L_X(H)=\sum_j\operatorname{Re}(X_j^*H_jX_j).
\tag{3}
\]
Here generic means off the zero set of a nonzero real polynomial in the real and imaginary coordinates.

**Rank proposition.** For \(p\ge2\), the generic rank is \(\min(D,p r^2)\). For \(p=1\), it is \(D\) if \(d\le r\), \(r^2\) if \(d\ge2r\), and \(r^2-\binom{2r-d}{2}\) if \(r<d<2r\). In the one-place middle regime the upper bound is strict below \(D\) for every \(X\).

For \(p=1\), the first and second generic ranks follow by choosing the real image of \(X\) to be a totally real \(d\)-space or all of \(\mathbb C^r\), respectively. In the middle regime, a generic real \(d\)-plane \(U\) in \(\mathbb C^r\) spans \(\mathbb C^r\) over \(\mathbb C\); \(\dim_{\mathbb C}(U\cap iU)=d-r\). In a suitable complex basis, \(U\) then has the form \(\mathbb C^{d-r}\oplus\mathbb R^{2r-d}\): choose a complex basis for \(U\cap iU\), then a real basis of \(U\) modulo it, which is complex independent modulo it. Hermitian metrics restrict freely on the complex block and on the mixed block; on the remaining real block the imaginary skew part disappears. This gives the stated rank. For any real-injective \(X\) with \(d>r\), there is a complex line contained in its real image. The restriction to that line imposes equal norms on \(z,iz\) and zero real cross term; pulling back therefore cannot span all real metrics. If \(X\) is not injective, its pullbacks trivially cannot span them.

For \(p\ge2\) the upper bound follows from dimensions. To prove sharpness, a real symmetric \(Q\) annihilates the image of (3) under the trace pairing exactly when
\[
 X_j Q X_j^*=0 \qquad (1\le j\le p).
\tag{4}
\]
Indeed \(X_j Q X_j^*\) is Hermitian and pairing it against all Hermitian matrices is nondegenerate. When the real and imaginary matrix coordinates are complexified, \(E_j=X_j\) and \(F_j=\overline{X_j}\) become independent \(\mathbb C^{r\times d}\) matrices by an invertible linear variable change. Thus the incidence equations are \(E_j Q F_j^{\mathsf T}=0\), with \(Q\) now arbitrary complex symmetric.

For each nonzero \(Q\) of rank \(s\), change coordinates so that it is \(\operatorname{diag}(I_s,0)\). If the relevant \(r\times s\) block of \(E_j\) has rank \(a\le\min(r,s)\), this has codimension \((r-a)(s-a)\), and the \(F_j\)-rows satisfy \(ra\) independent linear equations. One derives the usual determinantal codimension here by choosing the \(a\)-dimensional image of the block and then a surjection onto it. The smallest possible codimension of the single-pair incidence locus over all \(a\) is
\[
 c_s=\min_a \{(r-a)(s-a)+ra\} =
 \begin{cases}
 rs-\lfloor s^2/4\rfloor,&s\le2r,\\
 r^2,&s\ge2r .
 \end{cases}
\tag{5}
\]
The projective rank-\(s\) stratum of \(Q\) has dimension \(v_s=s(2d-s+1)/2-1\): choose its radical, then a nondegenerate symmetric form on the quotient, then quotient by nonzero scalars. The combined incidence over that stratum has dimension at most
\[
 2prd+v_s-pc_s .
\tag{6}
\]
This can be applied stratum by stratum, since the ranks of all blocks are stratified into finitely many algebraic conditions.

**If \(p r^2\ge D\):** We have \(p c_s>v_s\) for every \(s\). For \(s\ge2r\) this is immediate from (5). For \(s\le2r\), use \(c_s\ge rs-s^2/4\); it suffices that \(d+1/2\le (p/2+1)r\), since the relevant inequality after dividing by \(s\) is \(pr-d-1/2\ge (p/4-1/2)s\). For \(p=2\), \(D\le2r^2\) forces \(d\le2r-1\). For \(p\ge3\),
\[
 (d+1/2)^2=2D+1/4\le 2pr^2+1/4
       \le (p/2+1)^2r^2
\]
by \((p/2+1)^2-2p=(p-2)^2/4\). Thus all dimensions in (6) lie strictly below the dimension \(2prd\) of the parameter space; a generic parameter choice has no nonzero annihilator \(Q\).

**If \(p r^2<D\):** Then \(d\ge2r\). For \(s\ge2r\) we have \(v_s-pc_s\le D-1-pr^2\). For \(s<2r\), put \(u=d-2r\ge0\) and \(t=2r-s>0\). The inequality needed is
\[
 D-1-v_s=\frac{(u+t)(u+t+1)}2
    \ \ge\ p(r^2-c_s)=p\lfloor t^2/4\rfloor .
\]
The left-hand side divided by \(t^2\) is nonincreasing for \(t>0\) (expand in \(1/t\)). At \(t=2r\), the left-hand side before dividing is \(D>pr^2\), so the inequality holds throughout. Over each of the finitely many strata, (6) now shows that the dimension of the generic projective kernel is at most \(D-1-pr^2\) (an incidence component not dominating the parameter space has no generic contribution; for dominating components use the fiber dimension bound). The dimension upper bound on rank gives the reverse kernel inequality, hence the generic rank is \(pr^2\).

Finally, \(\operatorname{rank}\mathcal L_X\) is tested by minors of a matrix with real polynomial entries in the original real and imaginary coordinates. The complex argument gives one minor which is not the zero polynomial; it cannot vanish at all real tuples. This proves the rank proposition over \(\mathbb R\) and its stated generic interpretation.

## 3. Transferring full rank to exact primitive embeddings

For necessity in the theorem, choose a \(K\)-basis of the rational module space of any possible ambient lattice of rank \(r\); every ordered source frame is then a \(d\)-tuple of points of \(K^r\). There are countably many such tuples, even allowing all ambient modules. For each tuple its set of Gram matrices is contained in the linear image (3) with \(X_j\) obtained by embedding the tuple. If (2) fails, these images are all proper by the dimension bound or the one-place obstruction. Their countable union has measure zero. For the same reason there can be no open set of universal Grams in the negative case. This argument refers to **all real** Grams, not to counting rational Grams below the threshold.

Suppose (2) holds and choose a full-rank \(\mathcal L_X\). The matrix \(G_0=\mathcal L_X(I,\ldots,I)\) is positive definite: otherwise the \(X_j\) share a nonzero real kernel direction and no tuple of metrics can give a quadratic form nonzero in that direction. For any target \(G\succ0\), choose an invertible real \(C\) with \(C^{\mathsf T}G_0C=G\), and replace \(X_j\) by \(Y_j=X_j C\). Still \(\mathcal L_Y\) is onto, and \(G=\mathcal L_Y(I,\ldots,I)\).

This solution by positive metrics persists for all tuples \(Z\) sufficiently close to \(Y\). Fix \(D\) real metric coordinates whose columns in (3) form a nonsingular minor at \(Y\); the same minor stays nonsingular nearby. Solve for a correction in those \(D\) coordinates to the identity-metric tuple, with right-hand side \(G-\mathcal L_Z(I,\ldots,I)\). The unique chosen correction tends to zero as \(Z\to Y\). Hence all resulting \(H_j(Z)\) stay positive definite, and their pullback Gram is exactly \(G\), not just close.

To realize such \(Z\) by primitive integer frames, fix a \(\mathbb Z\)-basis of \(\mathcal O_K^r\). Its real Minkowski map is a linear isomorphism of real dimension \(2pr\) onto the product of complex places, so it suffices to approximate the real \((2pr)\times d\) frame up to scale by a primitive integer one. Here \(2pr>d\) in every positive case. The following elementary fact removes any requirement for a probabilistic sieve.

**Primitive approximation lemma.** If \(n>d\), for every real \(n\times d\) matrix \(T\) and every neighborhood of \(T\), some rescaled primitive integral \(n\times d\) matrix lies in that neighborhood.

First approximate \(T\) by \(A/b\) with \(A\) an integer matrix and \(b>0\) an integer. Choose Smith matrices \(U,V\) with \(UAV=\left(\begin{smallmatrix}S\\0\end{smallmatrix}\right)\), where \(S\) is diagonal. For a positive integer \(h\), form \(B_h\) by putting \(hS\) in the first \(d\) rows, adding ones at all superdiagonal positions in these rows, and putting the row \(e_1^{\mathsf T}\) in row \(d+1\). All other rows vanish. The submatrix with rows \((d+1,1,\ldots,d-1)\) has determinant one, by lower triangularity with unit diagonal. Thus its columns have an integral left inverse and span a primitive sublattice. This is also true of \(A_h=U^{-1}B_hV^{-1}\), and \(A_h/(hb)\to A/b\). This proves the lemma. Primitivity here has its usual integer meaning independent of the Euclidean metric.

Apply it to get a primitive integral frame with its embeddings divided by a common scale \(\tau>0\) arbitrarily close to \(Y\). Solve for the positive metric at this divided tuple as just described. On the non-divided actual frame use \(H_j/\tau^2\). This gives exactly \(G\), preserves primitivity, and uses only the free module \(\mathcal O_K^r\). Since the corrections on the divided frame tend to zero, for every prescribed \(\varepsilon\in(0,1)\) the final metrics can be chosen to satisfy \((1-\varepsilon)c I\preceq H_j\preceq(1+\varepsilon)c I\) simultaneously, with an unrestricted common scalar \(c>0\).

If \(G\) is rational, the actual frame is in \(K^r\) and the Gram equations for a single \(K\)-Hermitian form \(H\) have rational coefficients: they are \(\tfrac12\operatorname{Tr}_{K/\mathbb Q}(\bar x_i^{\mathsf T} H x_\ell)=G_{i\ell}\) in a fixed rational basis of the \(K\)-Hermitian matrix space. Its extension to \(\mathbb R\) is exactly the product of the independent complex-place Hermitian spaces, by the standard real decomposition at all embeddings. The equations already have a real solution in the open positive cone (and, if desired, the strict near-scalar inequalities just proved); Gaussian elimination makes the rational solutions dense in that affine solution space. A rational-coordinate solution stays positive at every place. This establishes the additional trace-form assertion, without imposing a common scalar weight or an integral form.

## 4. Elementary templates and context

When \(r=1\), an explicit continuous full-rank positive template uses no incidence argument. On the \(d\)-space \(\sum_{i=1}^{d+1} x_i=0\), the \(D\) rank-one outer products of \(e_i-e_j\), \(i<j\), span all real symmetric forms: their off-diagonal entries give independent coefficients in the symmetric row-sum-zero matrices. Their sum acts as \((d+1)I\). Use these real rows at \(D\) places and zero rows at any extras. The identity-weight Gram is positive and the pullback has full rank. This also gives the threshold \(p\ge D\) directly. The density argument is not invoked, and the preceding Smith construction works even with only one extra additive coordinate.

For \(p=2\), there is also a direct full-rank template at the threshold \(r>d/2\). If \(r\ge d\), use real coordinates at one place. Otherwise let \(k=d-r\ge1\). At each place map \(2k\) real coordinate directions in pairs to \(k\) complex axes; map the other directions to the real lines of the remaining axes. Use the coordinate intervals \(\{1,\ldots,2k\}\) and \(\{2,\ldots,2k+1\}\) at the two places, with consecutive pairing within each interval. The complement of each pullback image in \(\operatorname{Sym}_d(\mathbb R)\) consists of matrices supported on the chosen interval, anticommuting there with the signed complex structure \(J\). Indeed all cross terms and real-line-block terms are free, and on the interval exactly the \(J\)-invariant symmetric forms are Hermitian pullbacks. A common annihilator would thus have image supported in the overlap and invariant under both signed pairing operations in it. The union of the pairings gives one alternating path between the two unshared endpoints. A vector with any nonzero coordinate in the overlap can be shifted by a sequence of these signed permutations to an endpoint, contradicting invariance and support. Thus the common annihilator is zero. The condition \(2k+1\le d\) is exactly \(r>d/2\).

As a rational rank-one fixture, take \(K=\mathbb Q(\zeta_{16})\), \(\zeta=\zeta_{16}\), \(t=\zeta+\zeta^{-1}\), and primitive columns \(1,1+\zeta+\zeta^2\) in the power basis (their first two rows give a unit minor). Use the totally positive weight \(1+t^2\). The real part of the second column at each place is \((t^2+t)/2\) and the squared norm is \((1+t)^2\), evaluated at that place. The trace of \(1,t,t^2,t^3,t^4\) in the real subfield is \(4,0,8,0,24\), giving the Gram \(\left(\begin{smallmatrix}12&16\\16&44\end{smallmatrix}\right)\). This example only checks the normalization and has no role in the general theorem.

Metrics of type (1) are the usual archimedean Hermitian framework for module lattices; see, for example, [de Boer–Page–Toma–Wesolowski, *Average hardness of SIVP for module lattices of fixed rank*, §2.3](https://www.normalesup.org/~page/Recherche/Documents/articles/wcac.pdf) for the ambient Euclidean-module and field-embedding definitions, and [Lemire Paquin, *Ideal Lattices in Cyclotomic Fields*](https://central.bac-lac.gc.ca/.item?app=Library&id=TC-QMM-123244&oclc_number=911042918&op=pdf) for related rank-one metrics and orthogonal decomposition. For primitive integer matrices, the density theorem of [Maze–Rosenthal–Wagner](https://arxiv.org/abs/1005.3967) is related; only the explicit one-extra-row resolution above is needed here. [Carlini–Catalisano–Geramita, *Subspace arrangements, configurations of linear spaces and the quadrics containing them*](https://arxiv.org/abs/0909.3802) study the Hilbert function for quadrics vanishing on linear spaces; the incidence condition used here is the cross-bilinear constraint \(E Q F^{\mathsf T}=0\), not vanishing on a single space. We do not use or claim a new determinantal-dimension formula for a single block.

The finite verifier checks rank certificates by modular integer linear algebra on explicit complex coordinates, the rank-stratum inequalities, and exact unimodular minors in the Smith perturbation. Neither proof nor checker addresses a fixed canonical metric, a quantitative bit bound for constructing a positive form, or an algorithm on unknown lattice samples.
