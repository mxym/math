# Even orthogonal congruence characters in residue characteristic two

## 1. Statements

Let \(S\) be a commutative local ring with maximal ideal \(I\), \(I^2=0\), and residue field \(k=S/I\) of characteristic two. A quadratic form here is a homogeneous quadratic polynomial. Let \(Q\) be a quadratic form on \(S^{2n}\), \(n\ge1\), whose polar matrix \(J\) is invertible. Its reduction \(Q_0\) is regular, not necessarily split. Use
\[
O(Q)(S)=\{A\in\mathrm{GL}_{2n}(S):Q(Av)=Q(v)\},\qquad
GO(Q)(S)=\{A:Q(Av)=\mu(A)Q(v),\ \mu(A)\in S^\times\}.
\]
The equalities are polynomial equalities. One polar coefficient is a unit, so \(\mu\) is unique. Write \(GO^1(Q)(S)=\mu^{-1}(1+I)\).

**Theorem A.** Assume \(k\) and \(I\) are finite. In \(O(Q)(S)\), \(GO(Q)(S)\), and \(GO^1(Q)(S)\), every linear character of the reduction kernel extends to its full inertia group. There is no assumption that \(Q_0\) is split, nor on the coadjoint component group.

**Corollary B.** Fix \(Q_0\) over a finite field \(k\) and \(h=\dim_k I\). The complex irreducible-degree multiset of each group is independent of \(S,Q\), and equals that of the corresponding group for \(Q_0\) over the split square-zero extension \(k\oplus k^h\). This comparison is valid separately over each orbit of reduction-kernel characters. It also holds for inverse images of any fixed subgroup of the residue group, or quotients of such inverse images by a fixed stable subgroup of the reduction kernel. This includes the inverse image of the residual Dickson-kernel subgroup in \(O(Q_0)(k)\) and its scalar quotient. It includes \(PGO(Q)(S)=GO(Q)(S)/(S^\times\cdot 1)\) as well, and the image there of the inverse image of the residual Dickson-kernel subgroup in \(GO^1\).

**Theorem C.** Neither \(k\) nor \(I\) need be finite. For \(G=O(Q)\) or \(GO(Q)\), fix a residue tuple \(a=(x_1,y_1,\ldots,x_g,y_g)\) with \(\prod_i[x_i,y_i]=1\). Let \(D_a\) be the right-logarithmic derivative of this independently variable commutator product, a \(k\)-linear map from \(\mathfrak g^{2g}\) to \(\mathfrak g\) for \(\mathfrak g=\operatorname{Lie}(G_{Q_0})\). The set of word values on its lifts is exactly \(1+(\operatorname{im}D_a)\otimes_k I\). If \(I\) is finite, the number over each target in this image is \(|I|^{2g\dim\mathfrak g-\operatorname{rk}D_a}\); outside the image it is zero. This is the equality of the conditional neutral oriented fibres with the split ring, not merely equality of aggregate counts at the identity.

For principal length two the finite theorem treats the even-dimensional quadratic orthogonal families in residual characteristic two (split and the ordinary nonsplit forms of type \(D\)). It is not a claim for all central-isogeny forms of type \(D\): spin covers, trialitarian forms and other bad-prime types are not included. No higher nilpotence, nonorientable surface, non-neutral residue, or character-table comparison is asserted.

## 2. Form lifting, kernel, and coadjoint testers

The polarization identity over \(S\) gives, for any matrix \(X\) with entries in \(I\),
\[
Q((1+X)v)=Q(v)+v^{\mathsf T}JXv.
\]
The term \(Q(Xv)\) is zero. Every quadratic polynomial with coefficients in \(I\) has the form \(v^{\mathsf T}JXv\) with \(X\) in \(M_{2n}(I)\): put the coefficients into a triangular matrix and multiply by \(J^{-1}\). In particular two regular quadratic forms with the same reduction are isometric by a matrix congruent to the identity. The same argument corrects an arbitrary invertible lift of a residual isometry, or a residual similitude relative to any chosen unit lift of its multiplier. Thus the reductions are onto the corresponding residue groups, and the residue group of \(GO^1\) is \(O(Q_0)(k)\).

The kernel is \(1+\mathfrak g\otimes_k I\) with its additive law and residue adjoint action. For \(O\) the Lie condition is \(v^{\mathsf T}J_0 Xv=0\) for all \(v\), where \(J_0=\bar J\); for \(GO\), allow this expression to be a scalar times \(Q_0(v)\). If \(k\) is finite, choose a basis \(i_j\) of \(I\). Every linear character of the kernel has the form
\[
1+\sum_j Z_j i_j\longmapsto
(-1)^{\operatorname{Tr}_{k/\mathbb F_2}\sum_j \xi_j(Z_j)}
\quad(\xi_j\in\mathfrak g^*).
\]
The trace pairing is nondegenerate, so the residue stabilizer fixes the individual functionals.

The following coordinate model for the orthogonal coadjoint module will be essential. Put \(V=k^{2n}\) and \(B(v,w)=v^{\mathsf T}J_0w\). Then \(X\mapsto XJ_0^{-1}\) maps \(\mathfrak o\) isomorphically onto alternating matrices (symmetric, diagonal zero, in characteristic two). The adjoint action becomes tensor transport \(T\mapsto gTg^{\mathsf T}\), since \(g\) preserves \(B\). The linear functional with coefficients \(b_{ij}\) for \(i<j\) is the alternating bilinear form \(b\), via
\[
\langle b,X\rangle=\sum_{i<j} b_{ij}\,(XJ_0^{-1})_{ij}.
\]
For example, the tensor \(vw^{\mathsf T}+wv^{\mathsf T}\) evaluates to \(b(v,w)\), which proves the covariance. Write \(D=J_0^{-1}b\), using the matrix of \(b\). An isometry fixes the functional exactly when it commutes with \(D\); \(D\) is \(B\)-self-adjoint and \(B(v,Dv)=0\). This is the exterior-square coadjoint identification also used by Xue. The same contraction for \(X\) with entries in \(I\) has value in \(I\). A functional on the similitude Lie algebra restricts to an orthogonal tester of this form.

## 3. Flags shared by the tester and a 2-subgroup

Let \(P\subseteq O(Q_0)(k)\) be a finite \(2\)-group preserving \(b\), for finite \(k\). It therefore commutes with \(D\). We may pass to a finite extension that splits the characteristic polynomial of \(D\). On rings this is realized by adjoining a root of a monic lift of the irreducible polynomial for a residue-field generator. The new ring is finite free and local, with square-zero ideal \(I\otimes_k k'\). In particular an \(I\)-valued pairing that vanishes after this change was already zero.

The distinct generalized eigenspaces of \(D\) are \(B\)-orthogonal. Indeed on a different primary space \(D-\lambda\) is invertible; moving a sufficiently high power across \(B\) annihilates the vector in the \(\lambda\) space. Each primary space is therefore nondegenerate for \(B\), of even dimension, and \(Q_0\) decomposes as the sum of its restrictions. The spaces are \(P\)-stable. Work on one such space, writing \(D=\lambda+N\), \(N\) nilpotent.

Every nonzero vector space over a finite field of characteristic two with a \(2\)-group action contains a nonzero fixed vector, by counting orbits modulo two. We need a singular fixed vector, also giving a \(D\)-stable line. If \(N\ne0\) has nilpotence index \(m\ge2\), the subspace
\[
M=\operatorname{im}N^{m-1}
\]
has dimension at least two. To see this, \(B(v,N^{m-1}w)\) is a nonzero alternating form. For an even exponent move half the powers of \(N\) to each side and use alternation of \(B\); for an odd exponent use \(B(z,Nz)=0\), inherited from \(D\). Nonzero alternating forms have rank at least two, and this rank equals \(\dim M\). Also \(B\) vanishes on \(M\times M\) because \(2m-2\ge m\); \(M\) is \(P\)-invariant and \(N\) kills \(M\). Hence \(Q_0|_M\) is the square of a linear functional, over the perfect finite field. Its kernel is a nonzero \(P\)-stable space. A fixed vector in that kernel gives the desired singular eigenline.

If \(N=0\) and the primary space has dimension at least four, the number of singular vectors, including zero, is even. One can see it directly by summing \(1-Q_0(v)^{|k|-1}\) in \(k\); every monomial of \(Q_0^{|k|-1}\) has degree less than the number of variables times \(|k|-1\), hence has some coordinate exponent less than \(|k|-1\), and its sum over that coordinate is zero. This includes exponent zero since \(|k|=0\) in \(k\). Thus characteristic two gives even parity of the integer count. Orbit sizes now give a nonzero singular fixed vector. All lines are \(D\)-stable in this scalar case.

Pass to the quadratic space on the perpendicular of the selected singular line modulo that line. Its polar is still nondegenerate and \(Q_0\) descends. Both \(P,D\) act there since they preserve the line and its perpendicular, with the same adjoint and alternating conditions. Recurse until the residual primary dimension is two. The resulting totally singular subspace \(L\) of the primary space is stable under both \(P,D\) and has codimension two in \(L^\perp\). In dimension two \(D\) must be scalar, since an alternating form on a two-dimensional space is proportional to \(B\). We denote this remaining plane by \(W=L^\perp/L\). The procedure does not require a \(P\)-stable maximal totally singular space: a terminal reflection can make one impossible. For instance, over \(\mathbb F_2\) take two hyperbolic planes, let \(D\) be zero on the first and the identity on the second, and let the involution swap the two singular basis lines in both planes. The only fixed lines in either primary are nonsingular. A common singular eigenline in the whole initial space cannot be required, even though the two planes together have dimension four.

Enlarge the finite residue field once more if needed, so that each terminal plane \(W\) is hyperbolic. A nonzero isotropic vector exists over a finite splitting extension of the binary form, and its partner can be chosen isotropic with polar pairing one. In the primary space, choose coordinates \(L\oplus W\oplus L^*\) with quadratic form
\[
Q_0(x,w,y)=x^{\mathsf T}y+Q_W(w).
\]
Such coordinates are obtained by choosing singular dual hyperbolic partners for a basis of \(L\): start with vectors dual under \(B\) and correct their own values and mutual polar pairings by adding vectors of \(L\). The resulting hyperbolic summand has a regular perpendicular identified with \(W\). Do this on every primary space. The resulting orthogonal direct sum over the extended field lifts to a genuine orthogonal decomposition over the enlarged ring: the displayed form with hyperbolic blocks is a regular lift, so Section 2 corrects any lifted coordinate change to an isometry. Only the chosen coordinates and form are lifted at this point, not the tester \(D\) as an orthogonal endomorphism.

## 4. Lifts and the two surviving block pairings

Work in one lifted primary block, with the residue coordinates just constructed. The stabilizer of \(L\) is upper block triangular since it also preserves \(L^\perp\). In the Levi blocks, a residue element of \(P\) has components \(A,C,A^{-\mathsf T}\), where \(C\in O(W)(k')\) and \(A\) commutes with \(F=D|_L\). We choose compatible lifts as follows.

* Choose \(F\) in Jordan form on \(L\), with the lifted eigenvalue constant on all its chains, and take a lift of \(A\) commuting with that form. There is no covector condition. An intertwiner between lengths \(s,t\) of the same eigenvalue is determined by the image of \(1\) in the target free monomial basis, and its allowed degrees are \(\max(0,t-s),\ldots,t-1\); its residue coefficients lift individually. Thus all of the required lifts exist and are invertible. The coordinate change on \(L\) is paired with the dual change on \(L^*\).
* Over a finite field of characteristic two, the group of a hyperbolic plane is the group of diagonal matrices \(\operatorname{diag}(a,a^{-1})\) and their products with the coordinate swap, since the group permutes the two singular lines. Its diagonal torus has odd order. The image of \(P\) on the terminal plane thus has order at most two. If nontrivial, choose the same exact reflection lift for its unique nontrivial element, using \(\begin{pmatrix}0&u\\u^{-1}&0\end{pmatrix}\) for any lift of the corresponding unit. Hence all of these selected lifts of \(C\) commute, and still preserve the genuine terminal quadratic form.
* The unipotent part of any such residue element lifts while preserving the chosen form. Dividing by its Levi blocks makes it a matrix mapping
\[
(x,w,y)\longmapsto(x+C_1w+Ty,\ w+Xy,\ y).
\]
The conditions are \(C_1=-X^{\mathsf T}J_W\) and \(y^{\mathsf T}Ty=-Q_W(Xy)\), with \(J_W\) the lifted polar matrix. Choose any lift of \(X\), use the first equation for \(C_1\), and lift one triangular half of the off-diagonal entries of \(T\) arbitrarily. The second equation determines its diagonal and the other off-diagonal entries exactly, with the prescribed residues. No division by two is involved.

Now evaluate any product of commutators of elements of \(P\) whose residue value is \(1\), using these special lifts on all primary blocks. The defect in this primary is \(1+Z\) of the same upper triangular block form, with first diagonal block \(1+U\), terminal block identically \(1\), and last diagonal block \(1-U^{\mathsf T}\). The first block always belongs to the lifted centralizer of \(F\), and its determinant is \(1\) because it is a product of commutators inside the first diagonal blocks. These facts imply
\[
\operatorname{tr}(FU)=0:
\]
the scalar eigenvalue part times \(\operatorname{tr}(U)\) is zero from \(\det(1+U)=1+\operatorname{tr}(U)\); the nilpotent part times \(U\) has trace zero in each ideal coordinate because it commutes there with \(U\) and is nilpotent.

To verify that this is the needed contraction and that no cross term was omitted, note that \(D\) is upper block triangular. The alternating matrix \(b=J_0D\) has zero \(L,L\) and \(L,W\) blocks and its \(L,L^*\) block is \(F^{\mathsf T}\). On the other hand the tensor \(ZJ_0^{-1}\) has zero \(W,L^*\) and \(L^*,L^*\) blocks, its \(L,L^*\) block is \(U\), and its \(W,W\) block is zero because the selected terminal commutator block was \(1\). Thus the only potentially nonzero upper-triangular pairing is \(\sum_{ij} F_{ji}U_{ij}=\operatorname{tr}(FU)\). In particular neither the lifted unipotent coordinates nor the off-diagonal portions of \(D\) appear. Summing over the orthogonal primaries gives zero.

For any \(P\)-invariant functional on the kernel, quotienting the preimage by the kernel of that functional makes the image of the reduction kernel central. Thus each commutator modulo this quotient is independent of the chosen lifts, and the contraction of a neutral product is the same for all lifts. Apply this fact to the invariant \(b\)-pairing in the enlarged ring and use \(I\hookrightarrow I\otimes_k k'\). For a similitude functional, first compare orthogonal lifts using its restriction, then compare an orthogonal lift with any similitude lift in the central quotient for the full functional. Only the invariance under the original \(P\) is required; the conjugating coordinates and auxiliary field do not change that group.

## 5. Group and representation consequences

For one of the residue kernels in Theorem A let \(\chi\) be a kernel character, \(H\) its residue stabilizer, and take a \(2\)-Sylow \(P\le H\). In the similitude cases \(P\) still lies in the orthogonal group, because its multiplier in the odd-order group \(k^\times\) is trivial. Each tester \(\xi_j\) in Section 2 is fixed by \(P\); the preceding proof applies to its restriction to \(\mathfrak o\). It may use different lifts for the different testers, since the contractions of an actual neutral product are choice-independent. Hence \(\chi\) kills the intersection of the reduction kernel with the derived group of the inverse image of \(P\). It extends to that inverse image by extending from the image of the kernel in the finite abelianization.

Inducing such an extension to the full inertia group and taking its determinant extends \(\chi\) there: every kernel element acts on the induced module as its original scalar (the character is invariant), and the determinant has scalar exponent \([H:P]\), odd. This is the standard Sylow extension reduction. The calculation in Sections 3--4 is what makes it applicable without any assumption on the stabilizer component group.

Clifford theory then gives, above each residue orbit with stabilizer \(H\), the multiset of degrees \([G_0:H]\dim\pi\) for \(\pi\in\operatorname{Irr}(H)\), where \(G_0\) is the appropriate residue group. Tensor with the chosen extension of the kernel character before inducing. This multiset depends only on the residue action on \(\mathfrak g\otimes I\), not on \(S,Q\). Restriction to an inverse image of a residue subgroup restricts the possible stabilizers and retains extensions; passage to a congruence quotient retains exactly the orbits annihilating the indicated subgroup. For the full scalar quotient of a similitude group, the lifts \([a]=(\widetilde{\sqrt a})^2\) of finite residue units form an odd-order central subgroup \(T\); the formula is independent of lifts by \(2I=I^2=0\). A unique member of \(T\) removes the residue multiplier by its square. Hence \(GO=T\times GO^1\), and \(PGO\) is \(GO^1\) modulo the congruence scalar group. This proves all statements in Corollary B.

## 6. Exact neutral fibres over general residue fields

For \(x,y\), use variations \((1+U)x,(1+V)y\); in right-logarithmic output coordinates the commutator differential is
\[
(U,V)\longmapsto
(1-\operatorname{Ad}_{xyx^{-1}})U+
(\operatorname{Ad}_{x}-\operatorname{Ad}_{[x,y]})V.
\]
For a product, conjugate the contributions by the prefixes of the commutators. If \(\xi\) kills the single differential, it is fixed by \(xyx^{-1}\) and satisfies \(\xi\operatorname{Ad}_x=\xi\operatorname{Ad}_{[x,y]}\); therefore it is fixed by \(xy\), and by \(x,y\) separately. The converse is direct. Induction on the prefixes shows that the annihilator of the full differential is exactly the common coadjoint fixed space of the operands.

The set of lift values on neutral residues is \(1+Z_0+(\operatorname{im}D_a)\otimes I\), for any chosen defect \(Z_0\). Over a finite ring, Theorem A shows \(Z_0\) annihilated by each invariant functional: compose with every additive character of \(I\) and use that the respective extensions kill neutral commutator products. Linear duality gives \(Z_0\in(\operatorname{im}D_a)\otimes I\).

Here is the passage to general \(k\); it uses only polynomial specialization and linear descent. First let \(K\) be perfect and work in \(W_2(K)\), with a regular lifted form over that ring. Addition and multiplication in Witt coordinates are
\[
(a,b)+(c,d)=(a+c,b+d+ac),\qquad
(a,b)(c,d)=(ac,a^2d+c^2b).
\]
The equations for quadratic preservation (or similitude), inverses, the neutral residue word and the \(\operatorname{Ad}\)-invariance of a tester are polynomial over \(\mathbb F_2\) in all these coordinates, permitting the form coefficients to vary. For clarity, write a functional as a matrix trace pairing by linear extension to all matrices. A basis for \(\mathfrak o\) consists of \(T J_0\) for the alternating elementary tensors \(T\); for \(\mathfrak{go}\) add \(J_0^{-1}C\), where \(v^{\mathsf T}Cv=Q_0(v)\). This is a basis since that extra vector has infinitesimal multiplier one. Include entries of \(J_0^{-1}\) among the coordinates with its inverse equations. The invariance identities on this basis are therefore polynomial, and regularity is preserved under specialization. A defect \(1+2Z\) has ideal term with second coordinates \(Z_{ij}^2\); the square of its scalar contraction is polynomial in those coordinates and in the coefficients of the functional. If this square were nonzero over \(K\), take the finite type \(\mathbb F_2\)-algebra generated by the relevant coordinates and its inverse. Reduction at any maximal ideal gives a finite field by Zariski's lemma while preserving every equation and the nonzero value. This contradicts the finite result over its Witt ring.

For arbitrary \(k,S\), adjoin roots of monic lifts of the missing irreducible square-root equations successively and take unions, reaching a local square-zero extension \(S'\) with perfect residue \(K\) and \(I'=I\otimes_k K\). Each step is free with the claimed reduction, and \(I\hookrightarrow I'\). As before \([a]=(\widetilde{\sqrt a})^2\) is well-defined and multiplicative and satisfies \([a]+[c]=[a+c]+2[\sqrt{ac}]\). Hence \((a,b)\mapsto[a]+2[\sqrt b]\) maps \(W_2(K)\) to \(S'\), inducing the identity on the residue. Lift the coefficients of the residual quadratic form to \(W_2(K)\). Its image in \(S'\) is isometric to the actual form by Section 2, through an isometry congruent to the identity. Choose word lifts in \(W_2(K)\) for this form, then map and conjugate to obtain actual lifts in \(S'\). Every contraction tested over \(k\) is zero for these lifts by specialization, and remains zero for other lifts since the tester annihilates the differential. Injection of the ideal descends this conclusion to \(S\), with no need to descend the chosen lifts themselves. Duality gives the image assertion, and each nonempty fibre is a coset of the kernel of \(D_a\otimes I\), giving the count.

## 7. Prior work and distinction from the symplectic case

Singla's classical comparison assumes odd residue characteristic. Stasinski--Vera-Gajardo's good-prime result excludes residual two in type \(D\), while their conditional result and Sylow strategy are important antecedents. In particular the final questions of their paper are broader than the even quadratic groups covered here. Xue gives the characteristic-two coadjoint identification for even orthogonal groups (and orbit analysis), not inertia extension. The proof does not need that classification.

The argument is related to the separate symplectic bad-prime theorem, but a symplectic Lagrangian need not be totally singular for a quadratic form. Nor can one assume an invariant maximal singular space: already on a hyperbolic plane a reflection swaps the two singular lines. The new orthogonal steps are the largest-nilpotent-layer construction of a common singular eigenline, singular-vector parity in the scalar residual case, and the terminal reflection lift. The alternating coadjoint tensor makes all cross-pairings with that residual plane vanish; its own terminal contribution is controlled by the order-two Levi image. These replace the fixed-covector and Siegel character used in the symplectic case.
