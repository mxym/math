# Relative two-sided separation and finite block masks in ordered group series

## 1. Results

In an ordered group-series division ring, a simultaneous change of coordinates can put commuting observations in an abelian support group. Two-sided multiplication then has a different coefficient field on each double coset: the field of series on the subgroup shared by its left and right coordinates. We prove that the **full Hahn fields are linearly disjoint over this common field**, not just that monomial evaluation respects the quotient. It follows that every two-sided polynomial relation is obtained by gluing the two one-sided relations over that field.

For a finite-vertex right-angled Artin group (RAAG), one may choose disjoint cyclic root blocks as coordinates so that the common subgroup is a coordinate subproduct, indexed by the blocks that commute with the observed group element. Thus even a probe with infinite series support gives only a finite inclusion-minimal mask list. For \(d\) root coordinates at most \(\binom d{\lfloor d/2\rfloor}\) primes are needed, and this bound is attained. If the probe is a finite group polynomial and the multipliers are explicitly given Laurent monomials in these root coordinates, the masks and membership in the annihilator ideal can be computed in polynomial bit time, including binary exponents in the supplied polynomial relation; validity of the block chart can itself be tested in polynomial time.

There is a relative form of the single-multiplier consequence. If \(C\) is any common commuting coefficient field for \(F,X\) in the full RAAG series division ring and \(FX\ne XF\), then
\[
               \{F^i X F^j:i,j\ge0\}
\]
is \(C\)-linearly independent. In particular every element of a division subring is either central in that subring or transcendental over its own centre. The conclusion is not limited to centrally finite subrings, rational series, or coefficients in the centre of the ambient division ring. The PI consequence in the usual rational group division subring has earlier antecedents and is not the main assertion.

This work concerns abstract group algebras and polynomial identities. It does not give a finite algorithm for a formal ordered-series conjugator or ideal membership for arbitrary encoded infinite series.

## 2. The common field of an ordered double coset

Let \(G\) be a biordered group, \(K\) any field, and \(D=K((G))\) the untwisted Mal'cev–Neumann division ring of well-ordered series. Fix an abelian subgroup \(A\le G\) and \(b\in G\). Put
\[
 \begin{aligned}
 B_L&=A\cap bAb^{-1},&B_R&=A\cap b^{-1}Ab,\\
 \tau(c)&=b^{-1}cb\quad(c\in B_L),&
 J_b&=(A\times A)/\{(c,\tau(c)^{-1}):c\in B_L\}.
 \end{aligned}                                                            \tag{1}
\]
Conjugation \(\tau:B_L\to B_R\) is an order isomorphism. The quotient \(J_b\) is ordered by the bijection \([(a,a')]\mapsto aba'\) onto \(AbA\). Indeed translation of either coordinate is simultaneous left and right multiplication in \(G\) and preserves order. The two maps \(\ell,r:A\to J_b\) are order embeddings, with common image
\[
                 B^\flat=\ell(B_L)=r(B_R),\qquad \ell(c)=r(\tau(c)).
\]
These statements follow directly by comparing \(ab=ba'\). They do not require \(B_L=B_R\), nor that either group be convex. The two ordered embeddings induce embeddings of \(L=K((A))\) and \(R=K((A))\) into the commutative field \(K((J_b))\), indexed separately as left and right. Their common coefficient field is \(E=K((B^\flat))\), identified with the two possibly different subfields \(K((B_L))\subset L\) and \(K((B_R))\subset R\) using \(\tau\).

**Relative tensor lemma.** The map
\[
             L\otimes_E R\ \longrightarrow\ K((J_b)),
             \qquad f\otimes g\longmapsto\ell(f)r(g),                         \tag{2}
\]
is injective.

To prove it, choose one representative \(a_\rho\) of each coset \(\rho\in A/B_L\), and one representative \(a'_\sigma\) of each \(\sigma\in A/B_R\). For a left series \(f\), its subseries on \(a_\rho B_L\), shifted by \(a_\rho^{-1}\), is a well-ordered series in \(B_L\); via \(\ell\) denote it by \(f_\rho\in E\). Define \(g_\sigma\) on the right in exactly the same way via \(r\). The coordinate maps are injective \(E\)-linear maps into products of copies of \(E\). Linearity holds because multiplication by a series supported in the subgroup preserves each of its cosets and shifting commutes with this multiplication.

The quotient of \(J_b\) by \(B^\flat\) is \((A/B_L)\times(A/B_R)\): reducing in the two groups gives this map, and its kernel is their common image. The \((\rho,\sigma)\) coset subseries of \(\ell(f)r(g)\), shifted by \((\ell(a_\rho)r(a'_\sigma))^{-1}\), is therefore precisely \(f_\rho g_\sigma\). Only that particular pair of input cosets contributes, so there is no rearrangement of an infinite scalar sum. Within that pair the usual well-ordered convolution agrees.

Write a finite tensor as \(\sum_{i,j}c_{ij}f_i\otimes g_j\), with each of the two lists linearly independent, and \(c_{ij}\in E\). There is a finite selection of left coordinate rows such that the resulting square matrix \(M\) of the \(f_i\) coordinates is invertible. Otherwise the row span would be proper, giving a nonzero linear combination of all \(f_i\) with every coordinate zero. Similarly choose an invertible right coordinate matrix \(N\). In the selected pairs the product has coefficient matrix \(M(c_{ij})N^{\mathsf T}\). It is nonzero unless every \(c_{ij}\) is zero. This proves (2) even for infinite support, arbitrary rank and nonconvex subgroups.

In particular the two fields intersect exactly in \(E\). The same linear-disjointness conclusion holds for every pair of their subfields obtained by adjoining finite lists to \(E\). In the special case that \(B_L=B_R=B\) and \(\tau\) is the identity on \(B\), \(K((B))\) is relatively algebraically closed in \(K((A))\). For otherwise a minimal polynomial \(m(T)\in E[T]\) of degree greater than one of a left/right common abstract element \(f\) would give
\[
                 E[f]\otimes_E E[f]\simeq E[f][T]/(m(T)).
\]
This ring has zero divisors because \(m(T)\) has the factor \(T-f\) and a positive-degree complement over \(E[f]\), including the repeated-root case. It embeds in (2) by field linear algebra, a contradiction.

## 3. The local polynomial kernel and its rank

Let \(F_1,\ldots,F_m\in K((A))\), and let \(X_b\ne0\) be the subseries of a probe \(X\in D\) on \(AbA\). Transport that subseries to \(K((J_b))\) using (1). Acting on it by \(L_{F_i}\) or \(R_{F_i}\) means multiplying by \(\ell(F_i)\) or \(r(F_i)\), respectively, as follows termwise from the convolution on \(AbA\). In particular a polynomial in the left/right multipliers vanishes on \(X_b\) if and only if its field evaluation at those elements is zero. This is the basic double-coset observation; the additional computation is the following.

For the coefficient field \(E\) of this coset, let
\[
       P_L=\ker(E[\mathbf u]\to E[\ell(F_1),\ldots,\ell(F_m)]),
       \qquad
       P_R=\ker(E[\mathbf v]\to E[r(F_1),\ldots,r(F_m)]) .
\]
Then the ideal of all two-sided polynomial relations on this coset, with coefficients evaluated in \(E\), is exactly
\[
                           P_L E[\mathbf u,\mathbf v]
                         + P_R E[\mathbf u,\mathbf v].                       \tag{3}
\]
Indeed after quotienting by the displayed sum, the ring is the tensor product of the two one-sided subalgebras over the field \(E\). It injects into the tensor of the full fields (tensoring inclusions over a field is injective) and therefore into \(K((J_b))\) by (2). Conversely the two one-sided ideals vanish. This also proves the version with different tuples of multipliers on the two sides.

The transcendence degree over \(E\) of all the measured values together is exactly the sum of the left and right transcendence degrees. One can take a transcendence basis from each finite tuple. A nonzero polynomial in their union would be a nontrivial linear dependence of tensor monomials in two independent lists, contrary to (2). The remaining elements are algebraic over the combined basis. In the untwisted common-subgroup case \(B_L=B_R=B,\tau=1\), the two one-sided ideals in (3) are renamed copies of one ideal, and the transcendence degree is exactly
\[
                 2\operatorname{trdeg}_{K((B))}
                                   K((B))(F_1,\ldots,F_m).                   \tag{4}
\]

A coefficient field \(C\subseteq K((A))\) commuting pointwise with \(X\) can be used simultaneously on every active coset. For each \(c\in C\) and each active coset, \((L_c-R_c)X_b=0\), hence \(\ell(c)=r(c)\). Equivalently conjugation by \(b^{-1}\) takes the well-ordered support of \(c\) bijectively onto itself and preserves its coefficients. Any order-preserving bijection of a well-ordered set is the identity (its first moved point would have no preimage there, or no possible lower image). So \(c\) is supported in \(A\cap C_G(b)\), and the two evaluations indeed coincide. The actual polynomial annihilator on \(X\) in \(C[\mathbf u,\mathbf v]\) is the intersection of (3) contracted to that ring over all nonzero \(X_b\). Every term is a prime ideal, as the target is a field. This also accounts for any cancellation within \(X_b\): only its being zero or nonzero matters.

There is a genuine reason for the left and right twists in a general ordered group. In the biorderable solvable group \(\mathbb Z[1/2]\rtimes\mathbb Z\) with multiplication action by \(2\), take \(a=(1,0)\), \(b=(0,1)\) so that \(a^2b=ba\), and \(A=\langle a\rangle\). It is biordered, for instance by the \(\mathbb Z\)-coordinate first and the dyadic coordinate second; simultaneous left and right comparisons preserve each. On \(AbA\) one has \(B_L=\langle a^2\rangle,B_R=A\), and the relation \(u^2-v\) when the multiplier is \(F=a\), but \(FX\ne XF\) for \(X=b\). The centralizer of \(a\) is all of the dyadic subgroup, and any other noncentral element has abelian centralizer as well: for \((x,n)\) with \(n\ne0\) a commuting \((y,m)\) satisfies \((1-2^n)y=(1-2^m)x\), so its second coordinate specifies it uniquely. Thus a centralizer descent condition alone cannot erase this twist.

## 4. Root blocks make a finite catalogue

Take \(G=G_\Gamma\) for a finite graph \(\Gamma\), where adjacent vertices commute. Such groups admit biorders [DT]. For a cyclically reduced group element, the centralizer theorem of Servatius [S] uses the connected components of the *dependence* graph induced on its support, where distinct noncommuting vertices are joined. It says that the centralizer is the direct product of the cyclic groups generated by the primitive roots of those blocks and the graph group on the vertices outside the support commuting with all of it. For a general element this description holds after group conjugation to cyclically reduced form.

Two consequences will be useful. First, the condition of no infinite proper centralizer descent holds for finite-vertex RAAGs. Taking the centralizer of a noncentral element loses at least one noncentral vertex from the graph part, while its cyclic factors are central; universal vertices retained in the link remain central. Each centralizer is again of RAAG form, up to group isomorphism and conjugation, and the number of noncentral vertices in its presentation strictly decreases. Second, an arbitrary abelian subgroup is group-conjugate into a group
\[
                    A=\langle a_1\rangle\times\cdots\times\langle a_d\rangle,  \tag{5}
\]
where the \(a_i\) are cyclically reduced primitive single-block roots on disjoint supports \(S_i\), and all vertices in different supports commute. To obtain it, choose a nonidentity element of the subgroup, cyclically reduce it and use the centralizer description. Project the conjugated abelian subgroup to the graph link factor, and apply induction there; its conjugating element commutes with the already obtained cyclic factors. The empty subgroup is allowed. This proof never assumes the subgroup is finitely generated. Choosing one vertex per block shows \(d\le\omega(\Gamma)\), the clique number.

For (5), an element of \(A\) conjugate in \(G\) to another element of \(A\) must equal it. Indeed erasing all letters outside \(S_i\) is a group retraction. If two powers \(a_i^n,a_i^m\) are conjugate in \(G_{S_i}\), either both are trivial, or their nonzero powers have cyclic centralizer generated by \(a_i\) there. A conjugator sends \(a_i\) to such a centralizer element \(a_i^k\), and \(k=\pm1\) since \(a_i\) is primitive; conjugation preserves the sign of elements in a biorder, so \(k=1\) and \(n=m\). Applying this to each coordinate proves equality. Thus \(B_L=B_R=A\cap C_G(b)\) in (1) and \(\tau=1\). More strongly, applying the centralizer formula to the product of any nonzero powers of a subset of these roots says that its centralizer is the intersection of the centralizers of the individual roots in the subset. To see this from the formula, such a product is cyclically reduced (its disjoint factor words are cyclically reduced and only commute across supports), and its active dependence blocks are exactly that subset. The single-block descriptions intersect to the product of those cyclic factors and the joint link, as is also seen by restricting reduced word support to each block and to the complement. Consequently
\[
                   A\cap C_G(b)=A_{I(b)},\quad
 I(b)=\{i:\,a_i b=b a_i\},\quad
                   A_I=\prod_{i\in I}\langle a_i\rangle .                   \tag{6}
\]
Because the \(a_i\) commute with all of \(A\), \(I(b)\) is constant on \(AbA\).

The full-series reduction to this chart uses the known leading-support normal form of Bergman, as in Cohn [C, Theorem 1.5.11]. Here are the details to clarify the simultaneous quantifier. In a current subgroup \(H\), subtract the central-support subseries from one member of a commuting family not supported in \(Z(H)\). Its new leading group \(a\) is noncentral. Formal inner conjugation in \(K((H))\) with leading group one puts its support in \(H'=C_H(a)\), leaving the leading group unchanged. Any commuting series is also supported in \(H'\): its outside-group subseries would otherwise have leading term \(b\notin H'\) and distinct leading groups \(ab,ba\) for its two products independently of the inside subgroup. The subtracted central part is unchanged by conjugation. Repeat with the entire family in \(K((H'))\). The strict descent just proved forces termination in finitely many steps even for an infinite commuting family. Its supports are then all within the centre of the last subgroup. Apply the group conjugation and enlargement (5) to that abelian subgroup. The probe is changed by the same inner maps. This uses formal conjugation only, not a rational or computable normalizer.

In these coordinates every coset with mask \(I\) yields the identical ideal \(\mathcal J_I\) in \(C[\mathbf u,\mathbf v]\): take the two copies of the one-sided ideal over \(K((A_I))\) in (3) and contract. If \(I\subseteq J\) are two active masks, \(\mathcal J_I\subseteq\mathcal J_J\). Indeed the naturally defined map from the tensor over \(K((A_I))\) to the tensor over the larger \(K((A_J))\) preserves the imposed operator polynomial, and kills every new scalar identification, never creates a new nonzero tensor from zero. The two multiplier fields are the same full field \(K((A))\), and the common coefficient field \(C\) lies in every such \(K((A_I))\), so this comparison is valid on the contracted ideals as well.

It follows that the complete annihilator is the intersection of the \(\mathcal J_I\) for the **inclusion-minimal active masks**. There are at most \(\binom d{\lfloor d/2\rfloor}\) by the antichain bound: the \(d!\) maximal chains of subsets meet an antichain at most once, and a fixed subset of size \(k\) occurs in \(k!(d-k)!\) of those chains. The criterion is finite even if axis support and probe support are both infinite after normalization. Zero probe has the empty mask list and annihilator the whole polynomial ring.

The bound is sharp and every nonempty antichain pattern is realizable. Use commuting vertex generators \(a_1,\ldots,a_d\); for each desired mask \(I\) add a new vertex \(z_I\) commuting with exactly those \(a_i\) in \(I\). Choose \(X=\sum_I z_I\), \(F_i=a_i\), and \(C=K\). Each \(Az_I A\) is distinct (the count of each \(z_J\) in the group abelianization distinguishes them). Then
\[
                        \mathcal J_I=(u_i-v_i:\ i\in I).                     \tag{7}
\]
This holds by substituting the shared axes and leaving the other monomial axes free in \(J_{z_I}\). For fixed \(I\) and each other \(J\), pick \(j_J\in J\setminus I\). The product of \(u_{j_J}-v_{j_J}\) over the other \(J\)'s lies in all other primes but not in (7) for \(I\). Thus no branch can be omitted. The independence of distinct coordinate monomials is valid in any characteristic.

## 5. Effective finite inputs and why the base matters

Suppose the graph and the basis words (5) are given explicitly, the probe \(X\) is a finite group polynomial given by signed words with explicit rational coefficients (or coefficients over a supplied finite field with exact polynomial-time arithmetic), and the multiplier list consists of monomials
\[
                          F_i=\prod_{j=1}^d a_j^{e_{ji}},
                          \qquad e_{ji}\in\mathbb Z
\]
specified by binary exponents. The given axes only have to be nontrivial, cyclically reduced, and supported on disjoint dependence-connected blocks that commute across blocks. They need not be primitive: replace them in the theorem by their primitive roots, which have the same supports. Commuting with a nonzero power is equivalent to commuting with its root by uniqueness of powers in a biorder. In the exponent formula below changing to the primitive roots just multiplies each separate coordinate by a fixed positive integer, so it does not change equality of labels.

These input conditions can be checked using the ordinary reduced word rule: reduce each axis, compute its support, and test block connectivity, disjointness, and cross-block adjacency in the graph. A nontrivial reduced axis word \(w\) is cyclically reduced exactly when its doubled word is reduced. If the doubled word admits cancellation, an inverse pair crosses between its two copies. The suffix letter of the first copy and the prefix letter of the second can be commuted to the respective boundary, so in \(w\) the corresponding endpoint letters conjugate off, giving a shorter conjugate. The corresponding positions in \(w\) are distinct. If the second-copy position were after the first-copy position, all letters between them in the original word would commute with the generator (they lie in the crossed suffix and prefix), so \(w\) would already be reducible. Hence the boundary reduction shortens a conjugate of \(w\). Conversely a noncyclically reduced element has the reduced factorization \(g=c h c^{-1}\) with \(c\ne1\) and shorter cyclically reduced \(h\); then its square has a representative at least \(2|c|\) letters shorter than twice its length. This is also the usual graph-group cyclic reduction criterion [S, KAM].

Combine equal group words and discard zero coefficients of \(X\). For each remaining word \(b\) compute its mask by ordinary group word tests on \(a_j b a_j^{-1}b^{-1}\). These take polynomial time in explicit word length. For example the graph-product reduced word rule deletes inverse letters whose intervening letters all commute with that generator, iterating until no further cancellation; testing identity is then testing the empty word. Equality uses the same test on the corresponding product. Pairwise comparisons suffice for combining equal words and for taking inclusion-minimal masks, and duplicate cosets need not be recognized. No compressed group power is used in these tests.

For each such mask compute the image of a supplied sparse polynomial \(P(\mathbf u,\mathbf v)\) over \(K\) term by term. A monomial of bidegree \((\lambda,\rho)\) has abstract left/right exponent vectors \(e\lambda,e\rho\). Add their coordinates \(j\in I\) and keep the two coordinates separate for \(j\notin I\). The resulting integer label is its exact group monomial in \(J_b\simeq\mathbb Z^{2d-|I|}\). Each label can be computed in polynomial bit complexity with binary exponents, and one folds equal labels and tests whether all resulting field coefficients are zero. This is polynomial time in total input bit length (number of masks no more than the number of nonzero probe words, and the exponent arithmetic grows only by sums and products of explicit integers). For exact rationals, the product of all input denominators has bit length at most the sum of their input lengths, so exact coefficient combining stays polynomial. The tensor theorem or direct monomial convolution proves correctness. Formula (7) is the special case \(e\) the identity. No expansion of large powers in the group is needed.

The shared Hahn field cannot in general be replaced by its intersection with the field generated by the observed tuple. For a simple counterexample use a graph with central vertex \(x\) and noncommuting vertices \(y,b\). Set \(A=\langle x,y\rangle\), \(X=b\), and observe \(s=x+y,\ t=xy\). The shared field is \(E=K((\langle x\rangle))\). The rational symmetric field \(K(s,t)\) meets \(E\) only in \(K\). Indeed an element \(P(x,y)/Q(x,y)\) in \(E\), in the equality \(P=fQ\), can be compared by the coefficients of a power \(y^j\) for which \(Q\)'s coefficient is nonzero. These are different cosets modulo \(\langle x\rangle\), so \(f\in K(x)\). As \(f\) is fixed by interchanging \(x,y\), it also lies in \(K(y)\), hence in \(K\). Nonetheless, with independent \(y_L,y_R\), the shared \(x\) gives
\[
    (t_L-t_R)^2
      -s_L(t_L-t_R)(s_L-s_R)+t_L(s_L-s_R)^2=0.                                \tag{8}
\]
This follows by using \(t_L-t_R=x(s_L-s_R)\) and \(x^2-s_Lx+t_L=0\). The expression is a nonzero polynomial in four independent indeterminates over every field (the coefficient of \(t_L^2\) is one), and \(s,t\) are algebraically independent over \(K\) since \(K(x,y)\) is algebraic over \(K(s,t)\). Thus tensoring the two observed rational fields merely over their shared intersection does not recover (8). It is recovered from (3) using the actual shared coordinate field. This is a two-dimensional illustration of the distinction between rank of observations and rank transverse to the subgroup that commutes with the probe.

## 6. Relative freeness and subring consequences

Let \(C\) be any commutative field in the full \(D=K((G_\Gamma))\) whose elements commute with both \(F\) and \(X\). Adjoining \(K\) if necessary gives a larger common field. Simultaneously normalize \(F\) and \(C\) as in §4. If \([F,X]\ne0\), then at least one active coset has unequal left and right evaluations of \(F\). By (6) this means \(F\notin E=K((A_I))\). By relative algebraic closedness in §2, \(F\) is transcendental over this \(E\). Formula (3), or linear disjointness directly, makes the two images algebraically independent over \(E\), and \(C\) embeds in \(E\). Therefore no nonzero polynomial over \(C\) annihilates \(X\) in the two multipliers. If \([F,X]=0\) the relation \(u-v\) is immediate.

Equivalently in the centralizer \(C_D(C)\), every \(F\) algebraic over \(C\) lies in its centre. For a division subring \(D_0\) of \(D\), take \(C=Z(D_0)\). Any element \(F\) algebraic over this field commutes with every \(X\in D_0\), hence is already in \(C\). This includes any noncentrally-finite division subring and makes no finite-generation assumption. As a separate corollary a PI domain contained in \(D\) is commutative: Posner's central localization theorem [BR, Theorem 5.1] gives a centrally finite division subring after inverting the nonzero centre, which is allowed within \(D\). Its every element is algebraic over its centre, so it is commutative. We do not extend this corollary to matrices. In particular for the rational group division closure the \(n=1\) case of Lichtman's matrix theorem [LI] is already strong precedent for PI commutativity; the new mechanism here is a statement about relative multipliers and arbitrary full-series subrings, not a priority claim about PI commutativity alone.

There is also conjugacy rigidity inside any commutative part of \(D\).
Suppose that \(F,G\) commute and \(FX=XG\), where \(X\ne0\).
Normalize the commuting pair to the same group (5). On any active double coset, cancellation of its nonzero series gives
\(\ell(F)=r(G)\). The two Hahn fields intersect there exactly in the common field \(E\) from §2, and the transition between their common subgroup coordinates is the identity by §4. Therefore \(F=G\) already, and \(X\) commutes with both.
In particular, for every commutative subfield \(C\) and nonzero \(X\),
\[
                   C\cap X C X^{-1}=C\cap C_D(X).
\]
The right-to-left inclusion is immediate; if \(F=XGX^{-1}\) with \(F,G\in C\) the established claim gives \(F=G\). Thus an inner map normalizing a commutative subfield acts trivially on it; when the subfield is maximal, its normalizer is precisely its own multiplicative group. The maximal-subfield conclusion is known for the full ordered-series division ring of a nontrivial free group with the Magnus order (Aaghabali and Bien [AB], Theorem 4.4). Here the intersection and element-level statements hold for all the finite-vertex RAAGs with any fixed biorder; the previously known free-group maximal case is not a novelty claim.

Finally if a finite tuple has \(d_0>0\) independent directions over \(E=K((A_I))\) on one active coset of a probe \(X\), some \(d_0\)-element subtuple is algebraically independent over \(E\). Its left and right products together with one insertion of \(X\) give at least \(\binom{n+2d_0}{2d_0}\) linearly independent vectors of word length at most \(n+1\) in those generators and \(X\), by (2). This is a lower bound on subalgebra growth and does not assert exponential growth or the existence of a rank-two free subalgebra.
