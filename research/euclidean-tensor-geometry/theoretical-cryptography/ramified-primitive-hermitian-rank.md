# Primitive Hermitian embeddings in the standard dyadic host

Let \(F\) be a finite extension of \(\mathbb Q_2\) with residue field \(\mathbb F_2\), and let \(E/F\) be a ramified quadratic extension with relative different \(\mathfrak P^2\), where \(\mathfrak P\) is the maximal ideal of \(\mathcal O_E\). Write \(\mathfrak p\) for the maximal ideal of \(\mathcal O_F\), \(e=v_F(2)\), and \(\bar z\) for conjugation. The Hermitian convention is conjugate-linear in the first variable. A source is a nondegenerate Hermitian lattice whose Gram entries are all in \(\mathcal O_E\), not merely one with integral norms. Over \(\mathcal O_E\) it is free. An embedding is primitive when its image is saturated over \(\mathcal O_E\).

Let \(I_N(E/F)=\mathcal O_E^N\) with the standard Hermitian identity Gram matrix. Its metric is fixed. The least \(N\) in which **every** such source of rank \(d\) embeds primitively is
\[
  \begin{cases}
     2d+1,&d=1,2,\\
     2d+\mathbf 1_{\{e=1,\ d\ {\rm odd}\}},&d\ge3 .
  \end{cases}                                                           \tag{1}
\]
This is also the least \(N\) for the apparently weaker property that for every such source, **all sufficiently large positive integer multiples of its Gram** embed primitively. The obstruction below the threshold is witnessed by indefinitely many dilations of one source.

There are precise small-rank criteria inside the split equal-rank host. At rank \(d=2,N=4\), and at \(d=1,N=2\) when \(e\ge2\), primitive realizability is equivalent to having a primitive source vector of norm in
\[
                      \mathcal O_F^\times \ \cup\ \mathfrak p^2 .
                                                                         \tag{2}
\]
Zero is included in \(\mathfrak p^2\). At rank two every source scaled by an element of \(\mathfrak p\setminus\{0\}\) therefore embeds in \(I_4(E/F)\), whereas an explicit form fails at every unit scale.

The proof uses the two-step trace filtration and the residue characteristic vector, not an integral Hermitian classification theorem. For context, [Jacobowitz](https://doi.org/10.2307/2372982) developed the local Hermitian structure theory; [Hu–Lourdeaux, §4.4](https://arxiv.org/html/2610.38831v1) work with ordinary representations and their broader norm-integral convention, and their global Hasse principle is for indefinite lattices. The fixed metric and integral-module condition here differ from both the [variable-metric \(\mathbb Z\)-embedding theorem](primitive-hermitian-module-embedding.md) and the [fixed cubic \(\mathbb Z\)-embedding theorem](https://github.com/mxym/math/blob/9beb598e970b798a0789058c6b54202d2f59194b/research/euclidean-tensor-geometry/theoretical-cryptography/cubic-eventual-primitive-rank.md).

## 1. Two local norm facts

Choose \(\Pi\) generating \(\mathfrak P\) and put \(\pi=\mathrm N_{E/F}(\Pi)\), a generator of \(\mathfrak p\). Since the codifferent is \(\mathfrak P^{-2}\), trace duality gives
\[
                       \mathrm{Tr}(\mathfrak P^k)
                       =\mathfrak p^{\lfloor(k+2)/2\rfloor} .             \tag{3}
\]
Indeed, inclusion of the left in \(\mathfrak p^s\) is equivalent to all traces of \(\mathfrak p^{-s}\mathfrak P^k\) against \(\mathcal O_E\) being integral (the ideal is closed under multiplication by \(\mathcal O_E\)), hence to \(k-2s\ge-2\). In particular \(\mathrm{Tr}(\mathfrak P)=\mathfrak p\), whereas \(\mathrm{Tr}(\mathfrak P^2)=\mathfrak p^2\). Modulo \(\mathfrak P^2\) a uniformizer is the unique nonzero element of \(\mathfrak P/\mathfrak P^2\), so its trace and norm are both congruent to \(\pi\bmod\mathfrak p^2\). The same holds for every element of valuation one in \(E\): its trace follows from (3), and its norm is \(\pi\) times an \(\mathcal O_F\) unit, congruent to \(\pi\bmod\mathfrak p^2\).

Every \(E\)-unit is \(1+w\) with \(w\in\mathfrak P\); the identity
\[
                   \mathrm N(1+w)=1+\mathrm{Tr}(w)+\mathrm N(w)
\]
therefore gives \(\mathrm N(1+w)=1\bmod\mathfrak p^2\). In the valuation-one case both added terms are \(\pi\bmod\mathfrak p^2\), and \(2\pi\in\mathfrak p^2\); in higher valuation both terms themselves are in \(\mathfrak p^2\).

Conversely every unit \(1\bmod\mathfrak p^2\) is a norm. At any step \(j\ge2\), take \(w\in\mathfrak P^{2j-1}\). Its trace ranges over \(\mathfrak p^j\) by (3) and its norm is in \(\mathfrak p^{2j-1}\subseteq\mathfrak p^{j+1}\). Such a factor \(\mathrm N(1+w)\) attains any prescribed next digit of the unit norm. Lift successively; the products of the \(1+w\)'s converge in \(\mathcal O_E^\times\). Thus the unit norm image is exactly \(1+\mathfrak p^2\), and \(-1\) is a norm if and only if \(e\ge2\).

Now let \(P\) be the odd split Hermitian plane with Gram \(\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)\). A vector \(x e_0+y f_0\) has norm \(\mathrm N(y)+\mathrm{Tr}(\bar x y)\). If \(y\) is a unit, its norm is a unit, and all unit values are attained by fixing \(y=1\) and using (3). If \(y\) is not a unit and the vector is primitive, \(x\) is a unit. For \(v_E(y)=1\), the two terms are both \(\pi\bmod\mathfrak p^2\); for \(v_E(y)\ge2\) both are zero modulo \(\mathfrak p^2\). Thus the resulting norm belongs to \(\mathfrak p^2\). Every value there is attained by fixing \(y=\Pi\) and letting \(x\) range over \(1+\mathfrak P\): the trace term ranges over \(\mathrm{Tr}(\Pi)+\mathfrak p^2\) by (3). This proves that the primitive norm set of \(P\) is exactly (2).

## 2. The standard host: field Witt index and integral splitting

If \(e\ge2\), a unit of norm \(-1\) gives an isotropic line in the standard binary space, so \(I_N(E/F)\otimes E\) has Witt index \(\lfloor N/2\rfloor\). If \(e=1\) then \(F=\mathbb Q_2\), the binary standard space is anisotropic since \(-1\) is not a norm, and the standard rank four is split. For the latter claim, \(\pi\) has valuation one and hence is \(2\bmod4\); the unit \(-1-\pi\) is a norm. So find \(u,v\in\mathcal O_E\) with \(\mathrm N(u)+\mathrm N(v)=-1\), taking \(u=\Pi\). The matrix
\[
                   M=\begin{pmatrix}u&-\bar v\\v&\bar u\end{pmatrix}
\]
has \(M^*M=-I_2\), and its graph is a totally isotropic plane in the standard rank four. The standard rank three also has an isotropic vector \((u,v,1)\). Thus for \(N=4b+r\), \(0\le r<4\), the Witt index if \(e=1\) is
\(2b+\max(0,r-2)\). In particular, the smallest \(N\) whose field index reaches \(d\) is
\[
                         2d+\mathbf 1_{\{e=1,\ d\ {\rm odd}\}} .          \tag{4}
\]

For a host with Witt index at least \(d\), intersect an isotropic \(d\)-plane with \(\mathcal O_E^N\) to get a saturated lattice \(U\). Choose basis vectors \(e_i\) for \(U\) and dual partners \(f_i\) with \(h(e_i,f_j)=\delta_{ij}\), possible by unimodularity of the host. Reduction modulo \(\mathfrak P\) gives an isotropic space \(\overline U\) for the dot product over \(\mathbb F_2\). The vector \(w=(1,\ldots,1)\) represents norm modulo \(\mathfrak p\): for any \(z\), \(\mathrm N(z_j)\bmod\mathfrak p\) is its \(j\)-th residue in \(\mathbb F_2\). Also the cross terms of an integral Hermitian Gram lie in \(\mathfrak p\) after trace, by (3).

For odd \(N=2d+1\), \(w\notin\overline U\) because \(w\) has nonzero self-pairing. Thus there is a vector in \(\overline U^\perp\) pairing nontrivially with \(w\). Lift it and subtract combinations of \(f_i\) with coefficients in \(\mathfrak P\), to get \(t\in U^\perp\) of unit norm. Add \(t\) to the \(f_i\)'s whose norms are units, making all these norms zero modulo \(\mathfrak p\). The cross terms from this change do not affect those residues. Adding combinations of \(e_j\) to the \(f_i\)'s then changes their Gram by an arbitrary matrix \(A+A^*\), which can be any Hermitian matrix with diagonals in \(\mathfrak p=\mathrm{Tr}(\mathcal O_E)\). Thus we may make their Gram zero and split off \(d\) hyperbolic planes \(H\) (Gram \(\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\)). The integral projection of \(t\) onto their orthogonal complement has unit norm \(u\), since norms in \(H^d\) are in \(\mathfrak p\). The resulting host \(H^d\perp\langle u\rangle\) is primitively universal for rank \(d\): pick \(z_i\in\{0,1\}\) to match the diagonal residues of the prescribed \(G\), subtract \(u\,\bar z_i z_j\), realize the residual as \(A+A^*\), and use columns with identity in the first hyperbolic coordinates, \(A\) in the second, and \(z\) in the line.

If \(N=2d\) attains (4), then \(\bar U=\bar U^\perp\) and \(w\in\bar U\). Choose \(e_d\) reducing to \(w\). The norm residues of the \(f_i\)'s are then 0 except for the last, whose norm is a unit. The same additions of the \(e_j\)'s remove all off-diagonal Gram entries of the \(f_i\)'s, kill the first \(d-1\) diagonal entries and make the last one equal to 1, using (3). Consequently
\[
                            I_{2d}(E/F)\simeq H^{d-1}\perp P .            \tag{5}
\]

## 3. The last-column criterion

If a rank-\(d\) source has a primitive vector of norm in (2), extend that vector to a basis, as its last member. In (5) give its last embedding column a primitive vector of the same norm in \(P\), by Section 1. Put the identity in the \(e\)-coordinates of the first \(d-1\) columns, and zero in these coordinates in the last column. Give the first \(d-1\) columns \(P\)-components with the right norm residues modulo \(\mathfrak p\); vectors of norms zero and one suffice. Then use \(A+A^*\) on the available \(f\)-coordinates to fit their Hermitian Gram block. The last column's \(f\)-coordinates fit its cross terms with the first columns, without changing its own norm. The identity block and the primitive last \(P\)-component certify saturation. This proves sufficiency of the norm criterion for the split host in all ranks.

For \(d\ge3\) the criterion is automatic. If any diagonal entry is a unit, its coordinate vector works. Otherwise all norms of the source are in \(\mathfrak p\). If some off-diagonal \(G_{ij}\) is a unit of \(\mathcal O_E\), compare \(x=e_i\) and \(x+\Pi e_j\). The norm change is \(\mathrm{Tr}(\Pi G_{ij})+\pi G_{jj}\), whose first term is \(\pi\bmod\mathfrak p^2\), and whose second term is zero modulo \(\mathfrak p^2\). So one of these primitive vectors has norm in \(\mathfrak p^2\).

In the remaining case **all** the Gram entries belong to \(\mathfrak P\). For this case \(\mathrm{norm}_G(x)/\pi\bmod\mathfrak p\) is a quadratic form on \((\mathbb F_2)^d\) as a function of \(x\bmod\mathfrak P\). To verify well-definedness, change \(x\) by \(\Pi y\). The norm difference involves \(\mathrm{Tr}(\mathfrak P^2)\subseteq\mathfrak p^2\) and \(\pi\mathrm{norm}_G(y)\in\mathfrak p^2\). On representatives with coordinates 0 or 1, the diagonal terms and the traces of off-diagonal terms exhibit the quadratic polynomial directly. In at least three binary variables this polynomial has a nonzero zero: if it is 1 on each of three coordinate vectors and on their pairwise sums, evaluating the sum of all three gives zero. A lift provides the required primitive vector. This proves universality in the split case for all \(d\ge3\).

For \(d=2,N=4\) or \(d=1,N=2,e\ge2\), suppose the norm criterion fails. The preceding diagonal and unit-off-diagonal arguments imply \(G\bmod\mathfrak P=0\). If the source embeds primitively, its reduction in the standard ambient space is a totally isotropic \(d\)-plane equal to its orthogonal complement, hence containing \(w\). Lift the preimage of \(w\) to a primitive source vector. Each of its ambient coordinates is a unit, and each has norm \(1\bmod\mathfrak p^2\) by Section 1. The total norm is \(2d\bmod\mathfrak p^2=0\) in the cases under consideration, a contradiction. This gives necessity of (2).

At rank one, \([\pi]\) is an obstruction at every unit scale in the split rank two. At rank two take
\[
                    G=\begin{pmatrix}c\pi&\Pi\\\bar\Pi&c\pi\end{pmatrix}
                    \qquad(c\ \text{any odd integer with }c^2\pi\ne1).
                                                                         \tag{6}
\]
Its reduced quadratic polynomial in Section 3 is \(x_1^2+x_1x_2+x_2^2\), with no nonzero zero. This proves failure in standard rank four at every unit scale. In contrast, the norm of any rank-two source reduced modulo \(\mathfrak p\) is linear on its binary residue coordinates, so it has a nonzero zero. A lift is primitive with norm in \(\mathfrak p\), and scaling the form by any nonzero element of \(\mathfrak p\) brings this norm into \(\mathfrak p^2\).

Finally, if \(N\) is below (4), the single source \(I_d(E/F)\) cannot embed primitively at infinitely many scales \(2^j\): compactness of the \(\mathcal O_E^{N\times d}\) embedding matrices would give a limit of full residue rank and zero Gram. It would be a totally isotropic \(d\)-plane, contradicting the Witt index. Combined with the small-rank obstructions and the upper constructions, this proves (1) and its eventual version.

## 4. Cyclotomic specialization and obstruction to preserving module structure

For \(K=\mathbb Q(\zeta_{2^m})\), \(m\ge2\), with maximal real subfield \(K^+\), the unique dyadic completion of the pair \(K/K^+\) satisfies the assumptions above. Indeed \(\Pi=1-\zeta_{2^m}\) is a uniformizer, the residue field is \(\mathbb F_2\), and \(\pi=\mathrm N(\Pi)=2-\zeta_{2^m}-\zeta_{2^m}^{-1}\) is a uniformizer of the real local field. The relative integral power basis \(1,\zeta_{2^m}\) follows from \(\mathcal O_K=\mathbb Z[\zeta_{2^m}]\), or after localization from the corresponding local equality. If \(s=\zeta_{2^m}+\zeta_{2^m}^{-1}=2-\pi\), then \(1,\zeta_{2^m}\) has relative polynomial \(X^2-sX+1\): the derivative \(2\zeta_{2^m}-s\) at the root generates the different and has \(E\)-valuation exactly two, since \(v_E(2)\ge2\) and \(s=2-\pi\). For \(m\ge3\), \(v_E(2)\ge4\) and \(v_E(s)=2\). For \(m=2\), \(s=0\) and \(v_E(2)=2\) directly.

Away from two this CM quadratic extension is unramified or split. At unramified nonsplit places, the standard host for \(N\ge2d\) contains \(d\) integral hyperbolic planes, by finite-field Hermitian Witt decomposition and lifting paired isotropic vectors, as the residue characteristic is odd. Equivalently, the determinant-one identity Hermitian form has the split Witt index \(\lfloor N/2\rfloor\) over the unramified field, and in the integral primitive construction one can make all dual partners' norms zero because the trace contains 1. In either approach the graph with identity first coordinates and residual \(A+A^*\) proves local universality. At a split place write the conjugate ring as a product of two copies of the base DVR. A Hermitian matrix is specified by one component \(G_1\) and transpose in the other; use \(X_1=\binom{I_d}{0}\) and \(X_2=\binom{G_1^{T}}{I_d}\) in \(2d\) coordinates so \(X_2^T X_1=G_1\). Both components have unit minors. At all complex places of \(K\) a positive definite prescribed source embeds as soon as \(N\ge d\). Thus for \(m\ge3\) the sharp threshold for **all-local** standard primitive module embeddings is \(2d+1\) for \(d=1,2\), and \(2d\) for \(d\ge3\); for \(m=2\) it is (1) with \(e=1\). The result is not a primitive local-to-global theorem for definite Hermitian lattices. For instance, the definite large-minimum theorem of [Hsia–Prieto-Cox](https://doi.org/10.1006/jnth.1994.1032) uses a larger-rank hypothesis and has an exempt finite place in its primitive conclusion; it does not supply the all-local to all-prime primitive step required here.

There is a strict contrast with retaining only a \(\mathbb Z\)-linear map. For \(m\ge3\) take the rank-two global Gram (6) and choose a large odd \(c\). The generator \(\pi\) is totally positive, and \(c^2\sigma(\pi)>1\) at every real embedding for large \(c\), so this source is positive definite at all places. Put \(D=[K:\mathbb Q]\ge4\). The associated normalized trace lattice \(\operatorname{Tr}_{K/\mathbb Q} h/D\) is a classical integral \(\mathbb Z\)-lattice of rank \(2D\), because the trace of every element of \(\mathcal O_K\) is in \(D\mathbb Z\) for this cyclotomic ring. The normalized standard trace host \(\mathcal O_K^4\) is the cubic lattice \(I_{4D}\). The fixed [cubic threshold](https://github.com/mxym/math/blob/9beb598e970b798a0789058c6b54202d2f59194b/research/euclidean-tensor-geometry/theoretical-cryptography/cubic-eventual-primitive-rank.md) is \(4D\) for source rank \(2D\), so for all sufficiently large integer dilations a primitive \(\mathbb Z\)-linear isometry into this host exists. Nevertheless for **every odd** dilation there is no primitive \(\mathcal O_K\)-linear isometry: the dyadic obstruction (6) applies. An \(\mathcal O_K\)-linear trace isometry would necessarily preserve the Hermitian Gram, since testing \(h(x,b y)\) for all \(b\in\mathcal O_K\) detects a Hermitian difference by the nondegeneracy of the field trace. For an \(\mathcal O_K\)-submodule saturation as an abelian group also implies saturation over \(\mathcal O_K\) (the inverse of a nonzero integral scalar has a rational integer denominator), so the same obstruction holds if one merely asks for \(\mathbb Z\)-primitivity of such an \(\mathcal O_K\)-linear map.

This is a statement about exact classical Hermitian Gram embeddings and a geometric obstruction to interchanging notions of linearity. It asserts neither an efficient global construction nor a reduction between computational or cryptographic problems.
