# A residue-tangent test for exact local-ring matrix lifting

When a supplied random matrix has a structured reduction over a residue field, matching the residue rank law alone does not determine its cokernel over thicker rings. We give an exact finite test for when the higher-order randomness becomes fully uniform after eliminating the invertible rank part. Under a strict balance of supplied subspaces it holds with high probability, uniformly over every finite local ring having the fixed residue field, even when the ring changes or its length grows.

All models are forward laws of given matrices. No hidden element, empirical attack, or deployment is involved.

## 1. Exact lifting on a fixed residue fiber

Let \(R\) be a finite commutative local ring, \(\mathfrak m\) its maximal ideal, and \(F=R/\mathfrak m\) of order \(q\). Let \(\Phi:R^N\to\operatorname{Mat}_{u,v}(R)\) be specified by polynomials over \(R\). Sample \(x\) uniformly on the full fiber of a fixed \(\bar x\in F^N\). Write \(\bar M=\overline{\Phi}(\bar x)\), \(r_0=\operatorname{rank}\bar M\), and set \(K=\ker\bar M\), \(C=\operatorname{coker}\bar M\), of dimensions \(d=v-r_0\) and \(a=u-r_0\). Consider the residue-field linear map
\[
   \mathcal T_{\bar x}:F^N\longrightarrow\operatorname{Hom}_F(K,C),
               \qquad z\longmapsto
             \pi_C\,(D\overline\Phi(\bar x)[z])|_K .                    \tag{1}
\]
Here the derivative is the formal derivative of the specified reduced polynomials, not a derivative of arbitrary function tables on a finite field.

Choose any fixed invertible operations over \(R\) lifting row and column maps that put \(\bar M\) in form \(\operatorname{diag}(I_{r_0},0)\), and denote the resulting matrix at \(x\) by
\[
   \begin{pmatrix}A&B\\E&D\end{pmatrix},\qquad
             S(x)=D-EA^{-1}B\in\operatorname{Mat}_{a,d}(\mathfrak m).
\]
The matrix has the same left-right equivalence class as \(\operatorname{diag}(I_{r_0},S(x))\).

**Lifting test.** If (1) is onto, \(S(x)\) is exactly uniform on \(\operatorname{Mat}_{a,d}(\mathfrak m)\). In particular the conditional equivalence class, or its kernel and both transpose and ordinary cokernels, has the same law as that of an iid uniform \(R\)-matrix given residue rank \(r_0\). If \(\mathfrak m\ne0\) and (1) is not onto, the full residual matrix cannot have this uniform law. More precisely let \(h=\operatorname{rank}\mathcal T_{\bar x}\) and \(b_1=\dim_F(\mathfrak m/\mathfrak m^2)\). The TV distance of the first residual layer \(S\bmod\mathfrak m^2\) from uniform on that layer is exactly
\[
                               1-q^{-(ad-h)b_1}.                     \tag{2}
\]
This is an iff test for uniformity of the **residual matrix in the fixed normalization**, not an iff test for the coarser cokernel isomorphism law.

**Proof.** For \(j\ge1\), condition on any \(x\bmod\mathfrak m^j\) compatible with \(\bar x\). Its lift increment \(\delta x\bmod\mathfrak m^{j+1}\) is uniform in \((\mathfrak m^j/\mathfrak m^{j+1})^N\). Taylor expansion shows that the increment of the normalized matrix at this level is the formal residue derivative evaluated on \(\delta x\): second-order errors belong to \(\mathfrak m^{2j}\subseteq\mathfrak m^{j+1}\), and coefficients multiplying the increments reduce to the residue field. For the same reason, the term \(EA^{-1}B\) does not change modulo \(\mathfrak m^{j+1}\), since \(E,B\in\mathfrak m\) and \(A\) stays invertible. For instance the change of \(A^{-1}\) lies in \(\mathfrak m^j\) by the difference-of-inverses identity. Thus the increment of \(S\) is exactly the linear map (1) tensored over \(F\) with \(\mathfrak m^j/\mathfrak m^{j+1}\), in fixed coordinates of \(K,C\). The \(\mathfrak m\) action on this quotient is zero, so no choice of a coefficient-field embedding into \(R\) is needed.

If the map is onto, given the full preceding parameter layer, the output uniform lift is therefore uniform on all \(S\)-lifts of its preceding value. Induction gives uniformity at every layer, and the maximal ideal of a finite local ring is nilpotent. In a uniform iid matrix ensemble, the parameter derivative is all matrices, so the same law holds conditional on each residue matrix of this rank and hence on rank alone. If (1) is not onto, the first output layer, given \(\bar x\), is uniform on an affine subspace of codimension \((ad-h)b_1\), giving (2). Here \(b_1>0\) if \(\mathfrak m\ne0\), by Nakayama's lemma. This proves the test. The same counting on all finite quotients gives exact additive Haar uniformity on the corresponding residual matrix space when \(R=\mathbb Z_p\), by passage to the inverse limit.

## 2. A structured ensemble covered uniformly in the ring

Fix a finite field \(F\), a fixed finite-dimensional space \(W=F^r\), and a fixed family \(U_e\le W\) of nonzero subspaces spanning \(W\) together. Let \(s_e=\dim U_e\). Assume widths \(m_e=m_e(n)\) satisfy
\[
       m_e/n\to\gamma_e>0,\qquad
       \sum_e\gamma_e=r,\qquad
       \sum_{e\in J}\gamma_e<\dim\sum_{e\in J}U_e
                           \quad(\varnothing\ne J\subsetneq I),       \tag{3}
\]
and \(\ell=\sum_e m_e-nr\) is an eventually fixed integer. At each \(n\), choose **any** finite commutative local \(R_n\) with residue field \(F\), and for each \(e\) choose arbitrary lifts \(u_{e,1},\ldots,u_{e,s_e}\in R_n^r\) of a basis of \(U_e\). Each lifted list is a free direct-summand basis, because it has a unit minor. Let \(G_{e,j}\) be independent uniform \(n\times m_e\) matrices over \(R_n\), and define the supplied structured map
\[
      M(x)=\sum_{e,j}u_{e,j}\otimes G_{e,j}x_e:
                    \bigoplus_e R_n^{m_e}\longrightarrow R_n^{rn}.    \tag{4}
\]
An output column of group \(e\) is uniform on its prescribed lifted subspace tensored with the \(n\) copy coordinates; its entries in the full ambient coordinate basis generally are not independent.

**Uniform local-ring universality.** The TV distance between the left-right equivalence class of (4) and that of an iid uniform \(rn\times(rn+\ell)\) matrix over \(R_n\) tends to zero, uniformly in the entire choice of \(R_n\) and lifted directions. This gives, in particular, joint matching of the kernel and both cokernel laws. The same comparison holds for \(\mathbb Z_p\) and arbitrary lifted vectors there when the residue field is \(F_p\).

When the rings are discrete valuation ring quotients, the conclusion includes the full Smith data, not just the first corank. For general local rings no Smith form is assumed. For a completely supplied finite \(R_n\), the forward image of a uniform vector under the transpose map is uniform on its image, with distance \(1-|\operatorname{coker}(M^{\mathsf T})|^{-1}\) from uniform; its law is also compared by the theorem.

## 3. The residue mechanism for subspace groups

We give the finite-field argument, extending the [line-direction result](https://github.com/mxym/math/blob/75467043121e92b6c271c110fbb3413a4a2bb494/research/euclidean-tensor-geometry/theoretical-cryptography/finite-field-tensor-direction-rank-window.md) to arbitrary fixed subspaces. For fixed test dimension \(t\), let \(L_e\le F^t\). Then
\[
                      \dim\sum_e U_e\otimes L_e
                                  \ \ge\ \sum_e\gamma_e\dim L_e.      \tag{5}
\]
Equality forces all \(L_e\)'s to be the same. To see this, fix the vector list of the chosen bases of all \(U_e\)'s, keeping its group labels. The possible grouped incidence counts of vector-list bases have convex hull
\[
       \{z\ge0:z(I)=r,\quad z(J)\le\dim\sum_{e\in J}U_e\}.
\]
Indeed maximum weight, with one supplied weight per group, is achieved by greedy rank growth through the groups in weight order, so both polyhedra have the same supporting linear objectives. The strict loads (3) make \(\gamma\) a convex mixture giving positive mass to every vector-list basis: one can subtract a sufficiently small multiple of any one grouped basis count and renormalize, staying in the polyhedron, and average over bases. Each basis represents the direct sum of its vector lines tensored with their group \(L_e\), a subspace of the left-hand side of (5).

If equality holds, the dimensions of all such direct sums are the same, equal to the left-hand dimension. Fix one vector-list basis, and compare it to exchanges of a vector in that basis with a nonbasis vector having nonzero coordinate at that basis vector. Their two group \(L\)'s have equal dimensions. Also projecting the tensor span on that basis coordinate gives inclusion of the nonbasis vector's group \(L\) into its basis neighbor's group \(L\), so the two are equal. This propagates along the graph on listed vectors given by nonzero exchange coordinates, together with edges within each group. The graph is connected, since a disconnection splits the groups into nonempty collections whose spans are direct (each nonbasis vector uses only its same-component basis coordinates), contradicting (3) and total equality. Thus all \(L_e\) agree, and the full span in (5) is \(W\otimes L_e\), as asserted.

There are two useful consequences of this equality rule:

* **Right regularity and nullity.** For an independent \(t\)-tuple in the domain of the residue map, let \(T_e\) be its \(m_e\times t\) matrix in group \(e\), and let \(L_e\) be its row span. The probability the tuple is in the right kernel is \(q^{-n\dim\sum U_e\otimes L_e}\): the primitive coefficient rows, one for each basis vector and each copy, are independently uniform on the indicated \(L_e\). There are \(J_{\dim L_e}(m_e)=\prod_{i<\dim L_e}(q^{m_e}-q^i)\) choices for each component of given row span. By (5), for fixed \(t\) every nonequality type has exponentially small expected count. Equality and tuple independence force \(L_e=F^t\) for all \(e\). The full-type expected count tends to \(q^{t\ell}\). These are the iid nullity moments, which determine the same limit by the \(q\)-binomial generating-function inversion in Section 3 of the linked line result. In detail the first moment gives tightness, the next moment gives uniform integrability, and the coefficients \(q^{t(t-1)/2}q^{t\ell}/|GL_t(q)|\) of the binomial generating function are entire; its values at \(z=-q^{-k}\) recover the probabilities recursively. The same expected counts also show that for fixed \(t\), with probability tending to one every independent \(t\)-tuple in the right kernel has full rank in **each** group.
* **Left tensor regularity.** For \(t\) independent annihilating forms, let \(S\le W\otimes F^t\) be the kernel of their map to \((F^n)^*\) by evaluation on the copy coordinate. For group \(e\), put \(L_e=\{z:U_e\otimes z\subset S\}\). The rank of the projection of its primitive random column to the \(t\)-dimensional dual space is \(t-\dim L_e\). Thus the annealed count for type \(S\) is at most \(q^{n(rt-\dim S)-\sum_e m_e(t-\dim L_e)}\). Since \(S\) contains \(\sum_e U_e\otimes L_e\), (5) bounds its leading exponent by zero. Equality forces \(S=W\otimes L\), with \(L_e=L\) for all \(e\), and independence of the forms forces \(L=0\). The nonzero \(S\) types therefore have exponentially small total expected count for fixed \(t\). Consequently the copy-evaluation map of every fixed-size independent left tuple is injective on \(W\otimes F^t\) with probability tending to one.

Both regularity statements hold for the complete left and right kernel bases with probability \(1-o(1)\), by first bounding their dimensions using the tight nullity law and \(\ell\) fixed, and then using the preceding finite union of fixed-\(t\) statements. This is the **good residue** event. It depends only on \(F,U_e,m_e\), not on any aspect of lifting to \(R_n\).

## 4. Applying the lifting test

Fix a good residue realization of (4); denote the dimensions of its right kernel and cokernel by \(d,a\). Use an arbitrary basis of each, and let \(T_e:F^d\to F^{m_e}\) be the component of the right-kernel inclusion. By right regularity it is injective for each \(e\). For each nonzero \(w\in U_e\), the map \(L_w:F^n\to F^a\) given by taking the cokernel coordinates of \(w\otimes z\) is onto, by left regularity: a nonzero linear combination of left-kernel forms cannot vanish on the copy words in that direction. Varying only the primitive input matrix associated with one chosen basis vector \(w\) produces the projected derivative
\[
                           \delta G\longmapsto L_w\,\delta G\,T_e.
\]
It is onto all \(a\times d\) matrices because \(L_w\) is onto and \(T_e\) injective (choose a right inverse and a left inverse). If either \(a\) or \(d\) is zero, onto is automatic. Thus (1) is onto on every good residue.

The structured and the iid residue rank laws converge to the same integer-valued law, so their TV distance tends to zero. Conditional on any good structured residue, the exact lifting test gives the iid conditional equivalence-class law at its rank, independent of the ring. The discrepancy between the full laws is at most the probability of a bad structured residue plus the TV distance between the residue rank laws, both independent of \(R_n\) and the lifts. This proves the claimed uniformity. For \(\mathbb Z_p\), the good-residue conditional lift works at every finite precision and gives Haar residual entries in the inverse limit; the same mixture comparison applies. In particular standard iid \(p\)-adic results such as [Wood's rectangular Cohen–Lenstra law](https://arxiv.org/abs/1504.04391) apply for \(\ell\ge0\); for \(\ell<0\) transposing the iid comparison gives the torsion part of the same law with parameter \(|\ell|\) and a deterministic free rank \(-\ell\).

## 5. What residue rank alone misses

Take \(R=F[\varepsilon]/(\varepsilon^2)\) and apply the polynomial \(x\mapsto x^q\) to each independent uniform entry of a supplied square matrix. This preserves the iid residue law **exactly** but puts every entry in the scalar subfield \(F\), since \((a+b\varepsilon)^q=a\). Its residue derivative is zero. The cokernel is consequently always free over \(R\), as seen by eliminating over the scalar subfield. For an ordinary iid \(R\)-matrix conditional on residue corank one, the residual scalar is uniform on \(\mathfrak m\); it is nonzero with probability \(1-q^{-1}\), in which case the cokernel is \(R/(\varepsilon)\), not free. The iid residue corank-one probability tends to a positive constant by the finite-field rank law, so the two cokernel laws stay a positive distance apart despite identical residue ranks.

The comparison with [Jang–Kaplan–Lee–Yu](https://arxiv.org/html/2606.06993v1) is pertinent: their determinant criterion and rank obstructions concern independent entries on prescribed zero patterns over \(\mathbb Z_p\), rather than the conditional normal derivative of a supplied polynomial ensemble. [Rajagopal, Thm. 1.6](https://arxiv.org/html/2607.06952v1) allows dependence within each column through a change of basis subject to dense support conditions. For example, in (4) with \(r=2\), the three distinct lines \(e_1,e_2,e_1+e_2\) with equal limiting loads \(2/3\) have at most half their coordinates random in any such adapted column basis, and any common ambient basis vector belongs to at most one of the three allowed line-tensor spaces; the two dense-support thresholds in that theorem cannot both hold. Our argument uses uniform primitive entries at each local layer, not a claim of universality under arbitrary biased lift noise.

The local derivative step is the usual formal Taylor and uniform-fiber mechanism of simple-root lifting, applied here to the normal block of a rank stratum. The new structured conclusion is that this test becomes valid with high probability by a strictly balanced subspace arrangement and is uniform across thick, possibly nonprincipal local rings. The checker replays finite exact examples in both principal and nonprincipal rings, as well as the finite-field type counts; it does not replace the asymptotic proof.
