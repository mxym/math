# Products of edge-minor ideals: normality, rational singularities, and valuation walls

Let \(G=(V,E)\) be a finite simple graph, \(k\) a field, and \(d\ge2\). In the polynomial ring \(S\) on \(d+1\) independent coordinates \(X_v\) for each \(v\in V\), put
\[
J_{uv}=I_2([X_u,X_v]),\qquad
P_{\boldsymbol a}=\prod_{e\in E}J_e^{a_e},\qquad
b_v=\sum_{e\ni v}a_e.
\]
Throughout, edges of weight zero are removed when working with a particular product. The empty product is the unit ideal. Write \(r(A)=|V|-c(V,A)\) for graphic rank. A flat \(F\subseteq E\) contains exactly the edges of \(E\) whose ends belong to the same connected component of \((V,F)\). Put \(a(F)=\sum_{e\in F}a_e\). Write \(M_v=(X_v)\) and
\[
D_F=\sum_{\substack{B\text{ component of }(V,F)\\ |B|\ge 2}}I_2([X_v]_{v\in B}).
\]
Thus \(D_F\) is a prime, imposing rank at most one separately on each indicated block; the blocks use disjoint variables and each generic rank-one coordinate ring is geometrically integral. Write \(D_F^{(s)}\) for a symbolic power, \(S\) if \(s=0\). Ordinary powers of \(M_v\) coincide with its symbolic powers.

**Theorem A (arbitrary graphs and fields).** Let \(M=\prod_v M_v\). Then
\[
\overline{P_{\boldsymbol a}}=
 (P_{\boldsymbol a}:M^\infty)\ \cap\ \bigcap_v M_v^{b_v}
 =\bigcap_v M_v^{b_v}\ \cap\ \bigcap_{F\ne\varnothing\ {\rm flat}}D_F^{(a(F))}.       \tag{1}
\]
The list of Rees valuations without repetitions is the order at \(M_v\) for vertices of degree at least two, together with the order at \(D_F\) for the nonempty flats satisfying
\[
\rho_d(F):=\min_{\mathcal A\ {\rm partition\ of}\ F}
                 \sum_{A\in\mathcal A}\bigl(d\,r(A)-1\bigr)
             =d\,r(F)-1.                                                   \tag{2}
\]
The list depends on the support graph, not the positive edge weights. Equivalently, these are the irredundant tests from (1), after dropping all other conditions; this works simultaneously for every positive power of \(P_{\boldsymbol a}\).

**Theorem B (ordinary products).** Suppose the support graph satisfies
\[
              (d-1)|A|\le d\,r(A)-1 \quad(\varnothing\ne A\subseteq E).       \tag{3}
\]
Then \(P_{\boldsymbol a}=\overline{P_{\boldsymbol a}}\) for every choice of nonnegative weights, over every field. In particular the multi-Rees ring of the \(J_e\) of a graph satisfying (3) is normal and, over \(\mathbb C\), has rational singularities. In a support graph satisfying (3), the directional Rees flats in (2) are exactly the tight flats \((d-1)|F|=d\,r(F)-1\).

The projective input to the proof is itself sharp: for positive weights the natural tensor product of the individual edge-power hook resolutions, augmented to the structure sheaf (Section 3 below), resolves the quotient by the product ideal sheaf if and only if (3) holds. This last statement does not assert that the ordinary product is nonnormal whenever (3) fails.

**Theorem C (multiplier ideals, over \(\mathbb C\)).** For weights \(c_e\ge0\) real, set \(c(v)=\sum_{e\ni v}c_e\), \(c(F)=\sum_{e\in F}c_e\). The mixed multiplier ideal is
\[
\mathcal J\!\left(\prod_e J_e^{c_e}\right)
 =\bigcap_v M_v^{\max(0,\lfloor c(v)\rfloor-d)}
       \ \cap\
   \bigcap_{F\ne\varnothing\ {\rm flat}}
       D_F^{(\max(0,\lfloor c(F)\rfloor-d r(F)+1))}.                         \tag{4}
\]
These are mixed multiplier ideals of a product, not of the sum of the edge ideals. For a cycle of length \(\ell>d+1\), on the open locus of nonzero columns and at the common-direction collision, the first multiplier wall of the unit-weight product is \(d(\ell-1)/\ell\). The flat supplying it is not a Rees valuation; the directional Rees valuations of that cycle are only the single-edge orders.

## 1. Passing to directions; all-field integral closure

We may first work over an algebraic closure. For a field extension, integral closure of an extended ideal contracts to the integral closure of the original ideal: if an integral equation for an original element has coefficients in the extended powers, apply a \(k\)-linear functional on the extension that sends \(1\) to \(1\), to the coefficients entrywise. That functional sends each extended ideal power into the original power. For ordinary ideals the analogous contraction follows from flatness. The homogeneous symbolic-power tests also commute with scalar extension and contract: they may be expressed, in one chart where the first coordinate of each column is a unit, by the vanishing of coefficients of too-low normal degree after an invertible linear change in the affine direction variables. All the primes \(D_F\) meet this chart densely. These observations can alternatively be used to check (1) after passing to an algebraic closure and then descend it without any assertion about arbitrary scalar extension of integral closure.

Let \(B=(\mathbb P^d)^V\) parametrize column directions, and let
\[
Y=\prod_{v\in V}\operatorname{Bl}_0\mathbb A^{d+1}
\]
over \(X=\operatorname{Spec}S\). The map \(Y\to X\) is proper birational. The variety \(Y\) over \(B\) is the total space of the direct sum of the vertex tautological lines. For each edge \(e\) let \(\Delta_e\) in \(B\) be its equality diagonal and \(\mathscr I_e\) its ideal. At any geometric point of \(B\) choose one linear functional nonzero on all the directions; this gives a common affine chart at that point. There are variables \(t_v,z_{v,1},\ldots,z_{v,d}\) on the chart of \(Y\), with \(X_v=t_v(1,z_v)\) after a common change of row coordinates. The pullback ideal of the edge \(uv\) is
\[
(t_u t_v)(z_{u,i}-z_{v,i} : 1\le i\le d).
\]
Indeed the minors involving the first row give the differences, and every other minor is a linear combination of those differences in this chart. In particular, if \(\mathscr Q=\prod_e\mathscr I_e^{a_e}\) on \(B\), the pullback of \(P_{\boldsymbol a}\) to \(Y\) is \((\prod_v t_v^{b_v})\mathscr Q\). In the direction chart \(\mathscr Q\) is a product of nonzero linear-subspace ideals. Conca--Herzog's prime-power decomposition of such a product applied to the repeated family of factors gives
\[
       \mathscr Q=\bigcap_{F\ne\varnothing\ {\rm flat}}
          \mathscr I(\Delta_F)^{a(F)},                                      \tag{5}
\]
where \(\Delta_F=\bigcap_{e\in F}\Delta_e\); this is an identity of ideal sheaves, checked in the charts. In those charts a sum of difference subspaces has dimension \(d r(A)\), and adding any edge inside its connected components adds no linear forms, which explains the passage to flats and their full exponent \(a(F)\). A power of each linear-subspace prime is primary and integrally closed. For example, the order in the variables of a complementary coordinate block is a valuation; the ideal power is its corresponding valuation ideal. Hence \(\mathscr Q\) is integrally closed. Multiplying by a principal nonzero factor preserves integral closure of an ideal in a normal domain: an element integral over \(gI\), after division by \(g\), is integral over \(I\) with coefficients in the domain and so belongs to the domain and to \(\overline I\). In particular the pullback ideal is integrally closed on \(Y\).

If \(f\) is integral over \(P_{\boldsymbol a}\), its image is integral over the pullback ideal, hence lies in that ideal. Conversely if it lies in the pullback, then every valuation ring of \(\operatorname{Frac}S\) containing \(S\) admits a center over \(Y\) by properness. The resulting extension of the ideal to the valuation ring contains \(f\). The valuative criterion for integral closure yields \(f\in\overline{P_{\boldsymbol a}}\). Thus \(\overline{P_{\boldsymbol a}}\) is exactly the contraction of the pullback ideal.

On each chart the multihomogeneous piece of \(f\) of column degrees \(\boldsymbol\beta\) is \(t^{\boldsymbol\beta}f_{\boldsymbol\beta}(1,z_v)\). The \(t\)'s are independent of the direction coordinates. Membership in the pullback is exactly \(\beta_v\ge b_v\) and \(f_{\boldsymbol\beta}(1,z_v)\in\mathscr Q\), for each nonzero piece and all direction charts. The degrees are the tests at \(M_v\). On the open locus \(U=X\setminus V(M)\) of nonzero columns \(Y\to X\) is an isomorphism, so the direction test is exactly membership in \(P_{\boldsymbol a}\) on \(U\). Contraction of that restriction is the ideal \(P_{\boldsymbol a}:M^\infty\). The generic points of every \(D_F\) lie in \(U\), and their normal parameters on a common chart are the linear differences defining \(\Delta_F\). Localizing their polynomial ring at the prime makes its adic order a discrete valuation: the associated graded ring is a polynomial ring over its residue field. The symbolic power is the contraction of that local valuation ideal. The chart ideals in (5) are primary, so the generic-order test imposes exactly the chart condition, not only a pointwise test on a smaller open set. This proves (1), including for nonhomogeneous elements and after descent.

## 2. Which tests are actually Rees valuations?

Conca--Tsakiris, Theorem 3.2, identifies exactly the irredundant prime powers for a product of linear-subspace ideals: for a flat, minimize over partitions of its family the sum of the dimensions of the spans minus one per part, and retain the flat just when the minimum is the flat dimension minus one. Here for distinct edges the dimension of a span is \(d r(A)\). Repeated factors do not change this test. If copies of an edge occur in distinct parts, merge those parts. Their spans have an intersection of dimension at least \(d\), so the new contribution is at most their old contribution minus \(d-1\); repeating this shows one may keep all copies of any edge together. Conversely any partition of the edge set gives a partition with copies together and with the same dimensions. Flats in the repeated family are also unions of all copies. Thus the criterion is precisely (2), in every power and with the original exponent sums.

For irredundance in \(S\), localize the proposed intersection at \(D_F\). All column primes become units. In such a localization invert a common first-row entry of each column, as is possible at the generic point, and write the direction variables as in (5). Tests of flats not contained in \(F\) become units, and the others are exactly the flat tests for the restriction to \(F\), with independent transverse variables and coefficients localized. The retained top-flat constraint is irredundant there: in the linear chart it is among the associated prime powers, with support the local maximal ideal after localization at this flat. Equivalently, a witness remaining when the top-flat component is removed survives localization at that prime, since that power is primary. Hence removing it globally enlarges the intersection. All omitted directional tests are redundant already on the charts of \(B\), and can be omitted in (1) while retaining the vertex bounds.

For a vertex \(v\), localize at \(M_v\). The other columns are coordinates in a rational function coefficient field. Directions of distinct other columns are pairwise unequal there, so the only nonunit \(D_F\) tests are for singleton edges incident with \(v\). For such an edge, \(J_e\) becomes the linear ideal in the variables \(X_v\) of the line along its other endpoint. Its powers are primary to this ideal in the localization and agree with the corresponding symbolic tests. A degree-one vertex bound follows from its single incident edge power: alternatively, globally \(J_e^{(a)}=J_e^a\), the generic maximal-minor case of Bruns--Vetter, Theorem 10.4, so that \(J_e^{(a)}\subset M_v^a\). Vertices of degree zero impose no bound. If there are at least two incident edges, choose a nonzero common linear form in two of their line ideals (the form space has dimension at least \((d+1)-2=d-1>0\)). Select one factor from each occurrence of each incident edge except that the common form counts for one occurrence of each of the chosen edges. Their product belongs to the intersection of the edge tests but has order exactly \(b_v-1\) at \(M_v\). This works for any positive weights. Therefore the degree-at-least-two vertex tests are irredundant.

For either order in (1), the value on \(P_{\boldsymbol a}\) is precisely the bound in (1): the value on an edge ideal is one if the flat contains that edge, or if the vertex is incident to it, respectively, and zero otherwise. The values one follow directly from the generic linear directions (for a zero column, the other is generic and reduces the minors to linear forms). These discrete valuations are rank one and nonnegative on \(S\); (1) for all positive powers gives the required intersection of valuation ideals. Since the retained functions cannot be omitted even at the first power, the uniqueness theorem for Rees valuations identifies them with the Rees list.

For interpretation of (2), let \(U_e\) be the \(d\)-dimensional subspace of linear forms in the (unscaled) direction positions \(z\), spanned by the coordinate differences for \(e\). At a generic placement \(z\), the equation defining the fixed edge direction for a varying placement \(z'\) has row space \(U_e\cap z^\perp\), where \(z\) is the functional giving evaluation. Their summed rank is the generic hyperplane-section rank of this family, namely \(\rho_d(F)\) by Lovász's Dilworth truncation theorem. Thus retained flat means that generic parallel redrawings have only independent block translations and one overall scale; disconnected nonempty blocks already force additional independent scales and cannot satisfy (2). On a support graph satisfying (3), any partition has sum at least \((d-1)|F|\), achieved by partition into singletons. This gives the tight-flat assertion.

## 3. A characteristic-free exact tensor resolution

We now work on \(B\). Use \(Q\) for the rank-\(d\) quotient bundle of \(W\otimes\mathcal O\) by \(\mathcal O(-1)\), where \(\mathbb P^d=\mathbb P(W)\) parametrizes lines; then \(Q^\vee\) is the kernel of \(W^\vee\otimes\mathcal O\to\mathcal O(1)\). Orient each edge arbitrarily, from \(u\) to \(v\). The morphism from the tautological line over \(u\) to the quotient over \(v\) has zero scheme \(\Delta_e\) with its usual scheme structure and is a regular codimension-\(d\) section (the direction differences in an affine chart are \(d\) independent regular parameters). The associated power complex is
\[
C^e_j=\mathcal O_u(-a_e-j)\otimes
       \mathbb S_{(a_e,1^j)} Q_v^\vee,\qquad 0\le j\le d-1.                  \tag{6}
\]
It is a locally free resolution of \(\mathscr I_e^{a_e}\), with complex degree \(-j\), by the characteristic-free Buchsbaum--Eisenbud resolution of powers of the image of a regular row. More explicitly, its degree-\(j\) functor is the Koszul kernel
\[
  \ker\!\left(\operatorname{Sym}^{a_e}U\otimes\bigwedge^j U
        \longrightarrow \operatorname{Sym}^{a_e+1}U\otimes\bigwedge^{j-1}U\right)
\]
on \(U=\mathcal O_u(-1)\otimes Q_v^\vee\). The image description from the previous Koszul term identifies this with the ordinary Schur hook (symmetric rows, alternating columns), not the dual divided-power Weyl hook. This is also the Buchsbaum--Eisenbud functor \(L_{a_e}^{j+1}\). Its weight is \(a_e+j\), giving the indicated twist. At \(j=0\) the index means the full symmetric power, and \(j=d-1\) is nonzero. At a local point on the diagonal, the resolution augmented into \(\mathcal O\) has all differentials with entries in the maximal ideal, because the defining row vanishes. At a point off the diagonal, the resolving complex of the ideal splits up to a chain homotopy into \(\mathcal O\) in degree zero and a contractible complex. This follows either by splitting the finite free resolution of the free module \(\mathcal O\) over the local ring, or from the split row case.

Tensor the complexes in (6), and augment by their multiplication map into \(\mathcal O_B\). Index the augmented complex so that \(\mathcal O_B\) is in homological degree zero. Its zeroth homology is \(\mathcal O_B/\mathscr Q\). Suppose a positive homology is nonzero. Localize at a prime point minimal in the support union of the positive homologies. All these localized positive homologies have finite length. Remove the unit edges by the local chain homotopy just described; this preserves the augmented homology, using the augmentation to identify a unit edge resolution with the ring. Let \(A\) be the remaining edges. The codimension of the prime point is at least \(d r(A)\) because it lies in the closed polydiagonal for \(A\). The local regular ring thus has depth at least \(d r(A)\); the shortened free complex has length \(1+(d-1)|A|\) if \(A\ne\varnothing\), and if \(A=\varnothing\) it is already exact. Condition (3) bounds this length by the depth. The Peskine--Szpiro acyclicity lemma rules out the finite-length nonzero positive homology. Consequently the original tensor total resolves \(\mathscr Q\) (before augmentation).

Conversely, fail (3) at \(A\) and let \(F\) be its closure. At the generic point of \(\Delta_F\), the unit-edge removal leaves just \(F\). This nonempty tensor complex augmented into the regular local ring is minimal: the individual differentials vanish modulo its maximal ideal, and the augmentation uses a nonunit product. The top term at degree \(1+(d-1)|F|\) is nonzero, but this degree is greater than \(d r(F)=d r(A)\), the dimension of the local ring. If the complex were a resolution of the quotient, it would make its projective dimension greater than that dimension, impossible over a regular local ring. This proves sharpness of the tensor resolution criterion.

## 4. Multihomogeneous global sections and ordinary normality

Assume (3). Write \(C_j=\bigoplus_{\sum j_e=j}\bigotimes_e C^e_{j_e}\) for the total resolution before augmentation. Take a multidegree \(\boldsymbol\beta\ge\boldsymbol b\), put \(\eta_v=\beta_v-b_v\ge0\), and twist by \(\mathcal O_B(\boldsymbol\beta)\). In the term identified by the \(j_e\), put \(r_v=\sum_{e\ {\rm outgoing\ at}\ v} j_e\). The factor over \(v\) in that term is exactly
\[
 \mathcal O_v(\eta_v-r_v)\otimes
    \bigotimes_{e\ {\rm incoming\ at}\ v}
       \bigl(\mathbb S_{(a_e,1^{j_e})}Q_v^\vee(a_e)\bigr).                   \tag{7}
\]
This uses all incident weights, so the formula works for any orientation, with arbitrarily many incident edges.

VandeBogert's characteristic-free linear resolution of Schur bundles on projective space, Theorem 6.30, (6.30.1) in the published version, gives a resolution of \(\mathbb S_\lambda Q^\vee(\lambda_1)\) by direct sums of \(\mathcal O(-i)\) in homological degree \(i\); apply it with \(\lambda=(a_e,1^{j_e})\). Resolving the tensor on one vertex using the tensor of these resolutions is valid since the bundles and resolving terms are locally free. Thus (7) has a resolution with terms of twist \(\eta_v-r_v-i\) in degree \(i\). On \(\mathbb P^d\) the only possible cohomologies of a line bundle are \(H^0\) and \(H^d\). An \(H^0\)-entry in the resolution spectral sequence has total degree \(-i\le0\). An \(H^d\)-entry has negative twist at most \(-d-1\), so \(r_v+i\ge \eta_v+d+1\); its total degree \(d-i\) is at most \(r_v-1\). Therefore all cohomologies over \(v\) vanish above \(\max(0,r_v-1)\). By external Künneth, whenever \(j>0\) the cohomology of the indicated term over \(B\) is zero in degree \(q\ge j\): the sum of the bounds is \(j-|\{v:r_v>0\}|\le j-1\). For \(j=0\) only degree zero can appear. These arguments use only line-bundle cohomology, not semisimplicity or Borel--Weil--Bott in positive characteristic.

In the hypercohomology spectral sequence for \(C_\bullet(\boldsymbol\beta)\), the terms are \(H^q(C_j(\boldsymbol\beta))\) at total degree \(q-j\). Only \((j,q)=(0,0)\) can contribute to total degree zero, and nothing contributes to positive total degree. The edge map
\[
   H^0(B,C_0(\boldsymbol\beta))\longrightarrow
                       H^0(B,\mathscr Q(\boldsymbol\beta))                \tag{8}
\]
is surjective (the degree-zero column is a subcomplex and its boundary maps realize the edge map). This also proves \(H^q(B,\mathscr Q(\boldsymbol\beta))=0\) for \(q>0\).

We identify the image of (8) without any representation-theoretic generation assumption. At a vertex in \(C_0\), tensor the linear resolutions of the incoming bundles \(H_e=\operatorname{Sym}^{a_e}Q^\vee(a_e)\), and twist by \(\eta_v\ge0\). Their degree-zero terms are constant vector spaces times \(\mathcal O_v(\eta_v)\). For a single untwisted bundle the map from the constant vector space in degree zero onto its global sections is surjective: by the same line computation, the higher terms \(\mathcal O(-i)\) contribute only in negative total degrees (or not at all). The same computation with \(\eta_v\ge0\) for the tensor gives surjectivity from the degree-zero term, and its map factors through the product of the constant-term sections of the individual bundles. Consequently (8) is spanned by products of the one-edge \(H^0(H_e)\)'s and of the ordinary vertex coordinate forms of degree \(\eta_v\).

For one edge, twist (6) by \((a_e,a_e)\). All higher terms contain \(\mathcal O_u(-j)\) with \(1\le j\le d-1\), which has no cohomology. Therefore \(H^0(H_e)\) maps isomorphically onto the bidegree-\((a_e,a_e)\) sections of \(\mathscr I_e^{a_e}\) in the product of the two projective spaces. In that bidegree these are exactly \((J_e^{(a_e)})_{(a_e,a_e)}=(J_e^{a_e})_{(a_e,a_e)}\): the equality of symbolic and ordinary powers is the generic maximal-minor case used above. This space is spanned by products of \(a_e\) edge minors. It follows that
\[
 H^0(B,\mathscr Q(\boldsymbol\beta))=(P_{\boldsymbol a})_{\boldsymbol\beta}
                    \quad\text{for all }\boldsymbol\beta\ge\boldsymbol b,  \tag{9}
\]
under the usual identification of global sections of the ambient line bundle with multihomogeneous polynomials. Below these degrees neither the product nor its integral closure has a nonzero component. Equations (1) and (9) give ordinary normality.

Condition (3) is hereditary on deleting edges. Thus all products with zero weights are included. The normalization of a multi-Rees algebra has its nonnegative multigraded coefficient ideals given by the integral closures of the corresponding products. To see this directly, the normalization lies inside \(S[T_e:e\in E]\), since this polynomial ring is normal and contains the multi-Rees ring with the same fraction field, and integral closure of a graded domain in this graded extension is graded. A homogeneous term \(fT^{\boldsymbol a}\) is integral precisely when the coefficients in a monic relation may be taken of degrees \(i\boldsymbol a\) in its \(i\)-th place, by projecting the equation to its homogeneous degree; this says precisely that \(f\) is integral over \(P_{\boldsymbol a}\). The converse uses the same relation multiplied by a power of \(T^{\boldsymbol a}\). So (9) for all weights implies the asserted ring normality.

## 5. Rational singularities of the ordinary multi-Rees space

Here work over \(\mathbb C\) and assume (3). First recall why a multi-Rees ring of arbitrary ideals of linear forms \(L_i=(U_i)\) in a polynomial ring \(A=\operatorname{Sym}W\) has rational singularities. Introduce a full block \(U_0=W\). The ring \(R(A;L_1,\ldots,L_s)\) is isomorphic to the multiview subalgebra
\[
  \mathbb C[U_0 T_0,U_1 T_1,\ldots,U_s T_s]\subset A[T_0,T_1,\ldots,T_s].
\]
In fact the map \(T_0\mapsto1\) is surjective onto the multi-Rees ring and injective on the displayed subalgebra: for a fixed \(T_1^{a_1}\cdots T_s^{a_s}\), the exponent of \(T_0\) is recovered as the degree in \(A\) minus \(\sum a_i\). This is the full-block construction of Bruns--Conca, Theorem 6.9. The associated multiview variety \(Z\) in the product of projective spaces is multiplicity-free by the Cartwright--Sturmfels theorem of Conca--De Negri--Gorla, Theorem 4.1 and the multidegree description preceding their corollary of Brion's theorem. Thus \(Z\) has rational singularities by Brion's characteristic-zero multiplicity-free result, and
\[
H^i(Z,\mathcal O_Z(\boldsymbol a))=0\quad(i>0,\ \boldsymbol a\ge0)
\]
by his Theorem 1, since the indicated ambient twists are globally generated. His accompanying restriction-surjectivity also identifies the multiview ring with the corresponding full nonnegative section algebra. For clarity, the passage from \(Z\) to the affine multicone in this application has no unresolved vertex singularity: take a resolution \(\widehat Z\to Z\) and the total space of the direct sum of the pullbacks of \(\mathcal O_Z(-\mathbf e_i)\). Its map to the affine multicone is proper (the incidence total space is closed in the product of \(\widehat Z\) with the ambient affine column blocks), birational over the locus of nonzero blocks, and smooth in its source. Higher structure-sheaf cohomology on the total space is the direct sum over \(\boldsymbol a\ge0\) of the cohomologies of the pulled-back \(\mathcal O_Z(\boldsymbol a)\); all are zero by rationality of \(Z\), the projection formula, and the displayed vanishing. Since the target is affine and normal, the resolution criterion gives rational singularities of this linear-ideal multi-Rees ring.

Return to the edge-minor multi-Rees space \(X_R=\operatorname{Spec}R(S;(J_e))\), normal by Section 4. On the proper column blowup \(Y\to X\), form the relative affine spectrum
\[
  \widetilde X_R=\operatorname{Spec}_Y\!\left(
       \bigoplus_{\boldsymbol a\ge0}P_{\boldsymbol a}\mathcal O_Y\ T^{\boldsymbol a}\right).
\]
The natural graded algebra surjection from the pullback of the original multi-Rees algebra identifies this with a closed subscheme of \(X_R\times_XY\); hence its map \(h:\widetilde X_R\to X_R\) is proper. It is an isomorphism over the nonzero-column open set and is birational. On the common direction charts, the factor \(\prod_v t_v^{b_v}\) can be removed from each graded coefficient, giving an *isomorphism* with the multi-Rees algebra of the linear direction ideals extended by the independent affine \(t_v\)'s. Multiplicativity holds because the \(b_v\)'s are additive under addition of \(\boldsymbol a\); the isomorphism does not invert any \(t_v\) in the base. The preceding argument, stability under affine-space factors, and locality give rational singularities of \(\widetilde X_R\).

Finally the map \(\widetilde X_R\to Y\to B\) is affine. Its sheaf of functions on \(B\) is
\[
  \bigoplus_{\boldsymbol a\ge0}\ \bigoplus_{\boldsymbol\eta\ge0}
       \mathscr Q_{\boldsymbol a}(\boldsymbol b(\boldsymbol a)+\boldsymbol\eta),
\]
where \(\mathscr Q_{\boldsymbol a}=\prod_e\mathscr I_e^{a_e}\). Indeed the \(t\)-degree-\(\boldsymbol\beta\) coefficient for weight \(\boldsymbol a\) is exactly \(\mathscr Q_{\boldsymbol a}(\boldsymbol\beta)\) for \(\boldsymbol\beta\ge\boldsymbol b(\boldsymbol a)\) by the vertex line bundles. Higher cohomology commutes with these direct sums by a finite affine cover of \(B\). Every summand has zero higher cohomology by Section 4, including the unit product. Since \(X_R\) is affine, this shows \(R^i h_*\mathcal O_{\widetilde X_R}=0\) for \(i>0\). Normality of the target gives \(h_*\mathcal O_{\widetilde X_R}=\mathcal O_{X_R}\). Compose \(h\) with a resolution of its source; applying Leray and rationality of that source gives a rational resolution of \(X_R\).

This affine claim is different from the rationality of the usual projective **picture variety** of a graph. On a common affine chart for its vertex points the latter is just the graph closure of their edge differences up to scalar, hence an open chart of a multiview variety with the full base position block and the linear difference blocks. Brion's existing theorem applies to that chart without (3). This explains the picture-variety comparison mentioned by Martin; it is not an assertion that the ordinary affine multi-Rees algebra is normal without (3).

## 6. Log resolution and a first wall missed by the Rees list

Work now over \(\mathbb C\). The graphical polydiagonals \(\Delta_F\) form a clean arrangement: in the common affine charts of \(B\) they are ordinary linear subspaces, intersections corresponding to closing unions of edge sets. The full set of nonempty flats is a building set. Blow up its centers in increasing dimension, with their transforms, to obtain the wonderful model of this arrangement. This is the maximal building-set version of the De Concini--Procesi/Li resolution; Li also treats the smaller graph building set in Section 4.3. All edge ideals pull back to principal ideals and the exceptional divisors are simple normal crossings. This can be seen from the wonderful model construction (it blows up the product of the flat ideals and hence makes each factor invertible); for the last implication, in a local domain a finite product of nonzero ideals being invertible implies each factor is invertible as a fractional ideal. Taking the pullback total space of the same vertex line bundles gives a resolution over \(Y\) on which the zero-section divisors \(t_v=0\) are also simple normal crossings with the directional divisors. It is a common log resolution of the \(J_e\) over \(X\).

At the generic point of the zero-column center the blowup has log discrepancy \(d+1\), and the order of \(J_e\) is one for incident edges and zero otherwise. At the generic point of a direction flat \(F\) the log discrepancy is \(d r(F)\), its codimension in \(B\); previous strictly smaller-dimension centers do not contain that generic point, and the generic column scales are independent and nonzero. Its order on \(J_e\) is one exactly for \(e\in F\) by the linear local equation. Later blowups preserve these valuations and their discrepancies. The same two classes of orders appeared in (1). Applying the defining formula \(\pi_*\mathcal O(K_{Y'/X}-\lfloor\sum_e c_e\,F_e\rfloor)\), where \(F_e\) is the divisor of the pulled-back \(J_e\), gives exactly (4). All potentially nonautomatic inequalities arise at these exceptional divisors; for \(d\ge2\) the original edge rank-one centers have codimension at least two. We use the maximal set to exhibit every term and do not assert that (4) is irredundant at each choice of weights.

Take \(G=C_\ell\) and keep the full-column-nonzero open set. Each proper subset of its edges is a forest; for a proper flat, its ratio of log discrepancy to product order is therefore \(d\). For the full flat the ratio is \(d(\ell-1)/\ell\), smaller, and the full flat meets any fixed common-direction point in this open set. Thus this is the first local multiplier wall there. Formula (2) at the full flat is \(\min\{d(\ell-1)-1,(d-1)\ell\}\), since every part of a proper partition is a forest and singletons minimize over proper partitions. When \(\ell>d+1\) the full flat fails (2); a forest flat with more than one edge also fails (2), and a singleton satisfies it. There are no vertex Rees conditions on the nonzero-column open. This separates the two roles of the flats even for products already proved ordinary normal by (3).

## Scope and finite checks

An ideal generated by the edge minors is normally the **sum** of the \(J_e\). This work instead concerns their separately weighted **products**. It does not characterize ordinary product normality beyond (3), establish a converse to Theorem B's normality conclusion, or identify positive-characteristic test ideals with (4). Neither the graphic wonderful model, the linear-ideal decomposition, the Dilworth theorem, nor the hook-bundle resolution is claimed as new; the new comparison is the combination of the affine vertex tests with exact directional Rees tests and the independent ordinary-product and affine rationality statements.

The paired finite checks use two different exact computations. First, in fixed column degrees, expand all minor products and compare their weight-space ranks with the independent homogeneous coefficient conditions obtained by expansion at all connected direction collisions. Tests in characteristic zero and three finite characteristics give small consistency checks only; the few nonsparse controls assert nothing at other degrees. Second, compare the minimum-over-partitions formula with direct exact ranks of parallel redrawings in explicit finite-field placements, and check the cycle-wall arithmetic. Neither computation replaces the proofs above.
