# Affine-slice Arf invariants for a ten-variable bent stratum

We give an exact reduction of extended-affine equivalence for ten-variable bent functions of degree five, outside the completed Maiorana–McFarland class, with the maximal three-dimensional space of affine derivatives. After fixing the polar table, all linear and constant slice data reduce to one covector on a radical, with an additional Arf bit in exactly one case. This includes a sharp bound of eight on the radical dimension and hence a sharp bound of 257 on the number of lower-term classes **with the polar frame fixed**. The remaining, explicit polar stabilizer can identify some of these classes. We do not assert that 257 is the maximum after that identification.

All statements are about finite Boolean function equivalences and Walsh duality. They are not a classification of all ten-variable bent functions or an analysis of a cryptographic scheme.

## 1. Polar frames and the exact answer over each frame

The [maximal affine-derivative normal form](https://github.com/mxym/math/blob/fa47ae48b6b53bb9d033ad8aac7faf111d3ff55c/research/euclidean-tensor-geometry/theoretical-cryptography/bent-outside-mm-affine-derivative-extremum.md) writes every function in the specified stratum, up to extended-affine equivalence (EA), as
\[
          f_g(u,v,z)=u\cdot v+g_v(z),\quad
          u,v\in\mathbb F_2^3,\quad z\in\mathbb F_2^4,                   \tag{1}
\]
where every \(g_v\) is bent quadratic. Let \(A_v\) be its alternating polar with Pfaffian one. Use the six entries \(12,13,14,23,24,34\) as its bit-mask coordinates. On the six-space of such alternating matrices put
\[
         q(A)=a_{12}a_{34}+a_{13}a_{24}+a_{14}a_{23}
\]
and write \(\beta_q\) for the associated polar form. The admissible polar frames \(A=(A_v)_{v\in\mathbb F_2^3}\) are exactly those satisfying
\[
 \sum_v A_v\ne0,\qquad
 \big(\operatorname{span}\{A_v\}_v\big)^{\perp_{\beta_q}}
                      \text{ contains no nonzero }q\text{-zero}.       \tag{2}
\]
The first condition is degree five, by the coefficient of \(v_1v_2v_3\) in each quadratic \(z\)-coefficient. The second is nonmembership in the completed class: the common-isotropic-plane condition on the four-variable slices is equivalent to a decomposable nonzero two-vector annihilating every polar; in four dimensions decomposability is the Pfaffian-zero condition, up to interchanging opposite pairs. The maximal bound in the cited normal form ensures that the affine derivative directions of (1) are exactly its \(u\)-space when (2) holds.

Let \(E=(\mathbb F_2^4)^{\mathbb F_2^3}\) be the 32-dimensional space of vector arrays, and let \(L\le E\) be its 16-dimensional subspace of affine arrays \(v\mapsto t_v\). Pair elements of \(E\) by \(\langle s,t\rangle=\sum_v s_v\cdot t_v\). Each product of two affine functions of three Boolean variables has degree at most two and sums to zero, so \(L^\perp=L\) for this pairing. Define the alternating form and its radical
\[
 B_A(s,t)=\sum_v s_v^{\mathsf T}A_v t_v \quad(s,t\in L),
 \qquad R_A=\{t\in L:(A_vt_v)_v\in L\}.                               \tag{3}
\]
For a full slice table put
\[
 Q_g(t)=\sum_v[g_v(t_v)+g_v(0)],\qquad
 e_g=\sum_v g_v(0),\qquad
 \lambda_g=Q_g|_{R_A}.                                                \tag{4}
\]
The restriction \(\lambda_g\) is linear because the polar form of \(Q_g\) on \(L\) is \(B_A\). When \(\lambda_g=0\), \(Q_g\) induces a nonsingular quadratic form \(\bar Q_g\) on \(L/R_A\); in dimension zero its Arf invariant is zero.

**Classification.** The polar frames themselves are compared under common \(\mathrm{GL}_4(2)\) congruence and affine permutation of the eight labels. Over a fixed ordered frame and with these two changes fixed to the identity, the complete lower-term classification consists of:
* one class for each nonzero \(\lambda_g\in R_A^*\);
* two classes for \(\lambda_g=0\), distinguished by \(e_g+\operatorname{Arf}(\bar Q_g)\).

Every label in this classification is attained. For ordinary EA equivalence, let \(G_A\) be the stabilizer of the frame in \(\mathrm{GL}_4(2)\times\mathrm{AGL}_3(2)\). It acts by the induced linear action on the nonzero covectors and fixes each of the two exceptional classes. Thus the exact number of EA classes over the polar orbit of \(A\) is
\[
 2+\#\big((R_A^*\setminus\{0\})/G_A\big)
   =1+\frac1{|G_A|}\sum_{D\in G_A}2^{\dim\ker(D|_{R_A}-I)}.              \tag{5}
\]
In (5), \(D\) denotes the induced operator on affine arrays. In particular the total count in the stated ten-variable stratum can be expressed as the number of admissible polar orbits plus the number of orbits of pairs \((A,t)\) with \(t\in R_A\); the dual linear action has the same fixed-point counts as the original action. We do not evaluate that total orbit sum here.

The same equivalence classification remains valid after adjoining the same number of hyperbolic quadratic pairs to the two functions. Walsh duality sends the frame to \((A_v^{-1})_v\), transports the covector through the dual radical isomorphism, and preserves the exceptional bit.

## 2. Lower terms: proof of the orbit criterion

The necessity of the form of the allowed coordinate changes follows intrinsically. A change taking two functions (1) into EA equivalence preserves their \(u\)-direction subspace and the common kernel \(\{v=0\}\) of the linear parts of the derivatives along that subspace. Its restriction to \(u=0\) therefore takes \(v\) to an affine permutation \(\varphi(v)\), and \(z\) to \(Mz+t_v\), where \(M\) is fixed invertible and \(t\in L\). The remaining term arising from \(u'\cdot v'\) and the affine output addition has form \(\ell_v\cdot z+b(v)\), with \(\ell\in L\), \(\deg b\le2\). All such changes can be realized. For the label change \(\varphi(v)=Pv+a\), use \(u'=P^{-\mathsf T}u\) and cancel its extra affine term. With \(v\) then fixed, an affine shift of \(z\) gives \(t\); adding a linear function of \(z\) to \(u\) plus an affine output gives any \(\ell\); adding a linear function of \(v\) to \(u\) plus an affine output gives any \(b(v)\) of degree at most two. These modifications do not interfere because the shear in \(u\) can be evaluated on the original variables. The polar effect is solely common congruence and label permutation.

For a fixed ordered frame, write \(g_v=Q_{A_v}+b_v\cdot z+c_v\), with \(Q_A\) the squarefree quadratic represented by \(A\), and let \(b=(b_v)_v\). The action of an affine shift \(a=(a_v)_v\in L\) on \(g\) changes
\[
               Q_g \ \longmapsto\ Q_g+B_A(\,\cdot\,,a),\qquad
               e_g\ \longmapsto\ e_g+Q_g(a).                           \tag{6}
\]
Adding an affine \(\ell_v\cdot z\) with \(\ell\in L\) does not change \(Q_g\), because \(L^\perp=L\). Adding a quadratic polynomial of \(v\) does not change \(e_g\). Conversely the degree-at-most-two polynomials form exactly the kernel of the sum map on the eight Boolean values: they have dimension seven and each sums to zero. Thus once \(b\) is fixed, matching \(e_g\) is sufficient to match the constant arrays.

Every covector on \(R_A\) occurs by varying \(b\), because the pairing of \(E/L\) with \(L\) is nondegenerate. Two tables agreeing on \(\lambda_g\) have \(Q_g\)'s differing by a linear form vanishing on \(R_A\), hence by \(B_A(\cdot,a)\) for some \(a\in L\). By (6) make the \(Q_g\)'s agree. The remaining difference of the \(b\) arrays belongs to \(L^\perp=L\), so may likewise be removed. Shifting by \(r\in R_A\) and correcting its induced \(b\)-shift by an affine array keeps \(b\) fixed and changes \(e_g\) by \(\lambda_g(r)\). If \(\lambda_g\ne0\), this removes either difference in \(e_g\).

If \(\lambda_g=0\), the Arf shift identity
\(\operatorname{Arf}(\bar Q_g+B_A(\cdot,a))=\operatorname{Arf}(\bar Q_g)+\bar Q_g(a)\)
exactly compensates (6). This identity follows by translating the Gauss sum on \(L/R_A\). Thus the stated exceptional bit is invariant; it is complete since after matching \(b\), equal bits give equal \(e_g\). Its two values are attained by toggling one slice constant. A frame stabilizer acts on \(Q_g\) by the invertible linear substitution of affine arrays \((Dt)_{\varphi(v)}=Mt_v\), as follows by replacing \(g_v(z)\) by \(g_{\varphi(v)}(Mz)\) in (4). It preserves \(B_A\), moves the covector by the corresponding dual action, and preserves both \(e_g\) and the Arf invariant. This proves (5) by Burnside.

For stability under adding \(s\) hyperbolic pairs in variables \(w\), the affine-derivative space becomes the \(w,u\)-space and the common slope kernel becomes \(\{w=v=0\}\). Both are intrinsic. On the section \(u=w=0\), the new \(w'\) of any EA map can depend only affinely on \(v\) because it is constant on the slope kernel. Its quadratic contribution has degree at most two in \(v\), which is precisely the already allowed \(b(v)\). The induced \(z\)-matrix is invertible on the slope kernel modulo its intersection with the affine-derivative space. Thus there are no new equivalences. The original ones extend by the identity on \(w\).

## 3. Walsh duality and the exceptional bit

The dual of (1), after swapping the names \(u,v\), has slices \(g_v^*\). Let also \(A:E\to E\) denote the invertible block-diagonal operator with matrices \(A_v\). The dual polar operator is \(A^{-1}\): for \(q(A_v)=1\) inverse is the opposite-pair swap, so preserves (2). Because \(L^\perp=L\), the orthogonal complement of \(L\) for the ambient symplectic pairing
\(\mathcal B(s,t)=\langle s,At\rangle\)
is \(A^{-1}L\). In particular \(R_A=L\cap A^{-1}L\) and \(A\) maps it isomorphically to \(R_{A^{-1}}=L\cap A L\). The four-variable quadratic dual formula gives, for \(t'\in L\),
\[
      Q_{g^*}(t')=Q^{\rm amb}_g(A^{-1}t'),\qquad
      Q^{\rm amb}_g(x)=\sum_v[g_v(x_v)+g_v(0)]\quad(x\in E).
\]
Hence the covectors transport by the inverse of the stated radical isomorphism.

When \(\lambda_g=0\), \(Q^{\rm amb}_g\) is zero on \(R_A\). The quotient \(R_A^{\perp_\mathcal B}/R_A\) has the same Arf invariant as the full ambient quadratic form, because one can complete a totally singular basis of \(R_A\) by hyperbolic partners, which contribute Arf zero. In this quotient \(L/R_A\) and \((A^{-1}L)/R_A\) are nonsingular orthogonal complements. The latter is isometric to \(L/R_{A^{-1}}\) for the dual quadratic. Thus
\[
    \operatorname{Arf}(Q^{\rm amb}_g)
       =\operatorname{Arf}(\bar Q_g)+\operatorname{Arf}(\bar Q_{g^*}).
\]
But the ambient Arf is the sum of the slice Arf invariants of \(g_v-g_v(0)\), so equals \(\sum_v [g_v^*(0)+g_v(0)]=e_{g^*}+e_g\) by the zero-frequency Walsh sign. This proves invariance of the exceptional bit under duality. Adjoining self-dual quadratic pairs has no effect.

## 4. The sharp radical bound

For every frame (2) one has \(\operatorname{rank}B_A\ge8\), with equality attainable. We give an exact finite reduction and executable exhaustive certificate for the lower bound, not a statistical search.

The full orthogonal group of the split Pfaffian space is \(S_8\), acting on the even-weight subspace of \(\mathbb F_2^8\) modulo the all-one vector, with \(q=\operatorname{wt}/2\bmod2\). Its norm-one vectors are the 28 two-subsets. The orthogonal symmetries \(x\mapsto x+\beta_q(x,a)a\) for norm-one \(a\) correspond to their transpositions and generate it. These facts follow by the faithful permutation action and the order \(40320\) computed from hyperbolic bases, as in the [slice-density proof](https://github.com/mxym/math/blob/31855b764d934cb96a21c7ee8e0a52c5d5f0b678/research/euclidean-tensor-geometry/theoretical-cryptography/bent-max-affine-ea-duality-density.md). The congruence group is the index-two subgroup, and the other coset is obtained by multiplying by the opposite-pair swap. We may use the whole group for the rank test, **not** for EA equivalence: congruence preserves rank, and the opposite-pair swap takes \(A\) to \(A^{-1}\), preserving the radical dimension by Section 3.

Every admissible frame has at least four distinct polar entries: a span of dimension at most three has an orthogonal complement of dimension at least three, which always contains a nonzero quadratic zero (if three basis vectors and all their pairwise sums have value one, their triple sum has value zero). Select four distinct entries. After an affine label permutation their positions can be \(0,1,2,3\) or \(0,1,2,4\), with labels encoded by 3-bit vectors: the first three distinct labels are affinely independent as three points, and the fourth lies in or outside their plane. For each of these two cases it suffices to fill those positions by one representative of each **ordered** distinct quadruple orbit under the full orthogonal group, then fill the four remaining positions arbitrarily from the 28 polars. The certificate obtains all 70 quadruple orbits by generator traversal of exactly \(28\cdot27\cdot26\cdot25=491400\) ordered tuples.

For each filled tuple the certificate checks (2) using the XOR sum and intersection of the precomputed masks of singular vectors orthogonal to each entry. For those that pass, it forms the matrix of \(B_A\) in the 16 basis arrays that multiply each coordinate vector in \(\mathbb F_2^4\) by \(1,v_1,v_2,v_3\). The block indexed by two such monomials \(f_i,f_j\) is exactly \(\sum_v f_i(v)f_j(v)A_v\). Binary elimination can stop after eight pivots. There are 82,411,584 admissible instances in this cover, counting duplicates across the two placements and chosen distinct quadruples; zero have fewer than eight pivots. This reduction covers every frame without assuming that a generic or random table is representative.

For equality take the tuple, in label order \(0,\ldots,7\),
\[
                       (28,15,33,28,60,28,28,28).
\]
Its polar span complement is the anisotropic plane of masks \(12,22,26\) together with zero; its sum is 14. The constant baseline 28 contributes zero to \(B_A\) because products of the label affine functions sum to zero. The three anomalies occur at labels \(1,2,4\); evaluation at these three points maps \(L\) onto three independent copies of \(\mathbb F_2^4\). The three difference polars have ranks \(4,2,2\), from their nonzero/Pfaffian tests. Their direct sum pulled back under this surjection gives rank eight, as required. Thus \(\dim R_A=8\) can occur, and \(2^8+1=257\) is sharp before quotienting by the polar stabilizer.

## 5. Relation and reproducibility

The [earlier affine-derivative work](https://github.com/mxym/math/blob/fa47ae48b6b53bb9d033ad8aac7faf111d3ff55c/research/euclidean-tensor-geometry/theoretical-cryptography/bent-outside-mm-affine-derivative-extremum.md) gives a normal form, an extremal truth-table count, and complete EA classifications for the eight-variable absolute-extremum cores; these are different from a lower-term quotient on eight quadratic slices. The [previous asymptotic density](https://github.com/mxym/math/blob/31855b764d934cb96a21c7ee8e0a52c5d5f0b678/research/euclidean-tensor-geometry/theoretical-cryptography/bent-max-affine-ea-duality-density.md) counts the dominant growing-label schedules, and does not supply this finite orbit classification. [Carlet–Villa](https://doi.org/10.1007/s10801-025-01415-5) give the affine-derivative/dual relations, and [Carlet–Danielsen–Parker–Solé](https://yunes.informatique.univ-paris-diderot.fr/raw/bfca/books/BFCA08.pdf) treat literal self-duality and anti-self-duality, not the Arf label of the present EA quotient. The standard facts about Arf invariants used here are also proved by the indicated finite Gauss sums.

The two verifiers separately replay the finite rank certificate and check the lower-term orbit formula by constructing the finite translation action, including a check of the exceptional bit under actual Walsh duality. The analytic orbit classification is independent of the exhaustive rank bound.
