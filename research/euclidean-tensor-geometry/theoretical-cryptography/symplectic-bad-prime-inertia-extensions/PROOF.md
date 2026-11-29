# Symplectic congruence characters in residue characteristic two

## 1. Statements and scope

Let \(S\) be a commutative local ring with maximal ideal \(I\), \(I^2=0\), and residue field \(k=S/I\) of characteristic two. Thus \(I\) is a \(k\)-vector space and \(2I=0\). Write \(J=\begin{pmatrix}0&1_n\\-1_n&0\end{pmatrix}\). For either \(\mathcal G=\operatorname{Sp}_{2n}\) or \(\mathcal G=\operatorname{GSp}_{2n}\), let \(\rho:\mathcal G(S)\to\mathcal G(k)\) be reduction. In the similitude case the multiplier is denoted by \(\mu\); set \(\operatorname{GSp}_{2n}^{\,1}(S)=\mu^{-1}(1+I)\), which reduces onto \(\operatorname{Sp}_{2n}(k)\). We take \(n\geq1\), and allow \(I=0\).

**Theorem A (finite inertia extension).** If \(k\) and \(I\) are finite, every complex linear character of \(\ker\rho\) extends to its full inertia group in \(\operatorname{Sp}_{2n}(S)\) and in \(\operatorname{GSp}_{2n}(S)\). The same assertion holds for its reduction \(\operatorname{GSp}_{2n}^{\,1}(S)\to\operatorname{Sp}_{2n}(k)\). No restriction is imposed on the coadjoint orbit, component group, or residue-field degree.

**Corollary B (finite representation degrees).** For fixed finite \(k\) and \(h=\dim_k I\), the complete complex irreducible-degree distribution in each of these groups depends only on \(k,h,n\), and equals the distribution over the split ring \(k\oplus k^h\) with \(k^h\) square-zero. More precisely, the degree multiset separately over each orbit of congruence characters is independent of \(S\) after identifying the residue group and the kernel module. This also holds for each quotient by a fixed residue-stable subgroup of the congruence kernel. In particular it holds for the projective groups
\[
\operatorname{Sp}_{2n}(S)/\bigl((1+I)1_{2n}\bigr),\qquad
\operatorname{PGSp}_{2n}(S):=\operatorname{GSp}_{2n}(S)/\bigl(S^\times 1_{2n}\bigr).
\]
For \(h=1\) this gives the comparison with \(W_2(k)\) versus \(k[t]/(t^2)\), in the type-\(C\) bad-prime case. The rank-one degree comparison already falls under known type-\(A_1\) results. It does not assert group isomorphism or a canonical choice of extensions.

**Theorem C (neutral orientable fibres).** The residue field in this statement need not be finite or perfect; \(I\) need not be finite-dimensional. For either \(\mathcal G=\operatorname{Sp}_{2n}\) or \(\operatorname{GSp}_{2n}\), fix a residue tuple \(a=(x_1,y_1,\ldots,x_g,y_g)\) with \(\prod_i[x_i,y_i]=1\), using \([x,y]=xyx^{-1}y^{-1}\). Let \(D_a:\mathfrak g(k)^{2g}\to\mathfrak g(k)\) be the right-logarithmic derivative of this word. Across all lifts of \(a\) to \(S\), the set of actual word values is exactly
\[
1+\bigl(\operatorname{im}D_a\bigr)\otimes_k I.
\]
For finite \(I\), the number of lifts giving any particular point of this set is
\[
|I|^{\,2g\dim_k\mathfrak g(k)-\operatorname{rk}_k D_a},
\]
and is zero off the set. The normalized fibre is therefore identical to that of the split square-zero extension. The empty word has the evident singleton image.

These results concern only square-zero congruence (and independent oriented surface operands in Theorem C). They do not assert analogous statements for higher congruence levels, nonorientable words, non-neutral residues, arbitrary repeated-letter words, other bad-prime types, or equality of character tables.

## 2. The congruence module and its test functionals

Surjectivity of \(\operatorname{Sp}_{2n}(S)\to\operatorname{Sp}_{2n}(k)\) follows by lifting a symplectic basis and applying symplectic Gram--Schmidt: the first pairing is a unit, rescale one of its two vectors by its inverse, and project the remaining vectors to their common orthogonal complement; these adjustments preserve the desired residues. Iterate on that complement. For similitudes, remove a chosen lift of the residue multiplier by a diagonal similitude, lift the resulting symplectic element, and put the diagonal lift back. In the group with multiplier in \(1+I\), symplectic lifts suffice.

For the three groups the kernel consists of \(1+Z\), with \(Z\in\mathfrak g(k)\otimes_k I\). Here \(\mathfrak g=\mathfrak{sp}\) for the symplectic group and \(\mathfrak{gsp}\) for either similitude group: the latter permits \(Z^{\mathsf T}J+JZ\) to be a scalar in \(I\) times \(J\). The product of kernel matrices is addition in \(Z\), and conjugation is the adjoint action of the residue matrix. If \(k\) is finite, pick a basis of \(I\) and write \(Z=\sum_j Z_j\otimes i_j\). A kernel character has the form
\[
\chi(1+Z)=(-1)^{\operatorname{Tr}_{k/\mathbb F_2}\sum_j \xi_j(Z_j)},
\qquad \xi_j\in\mathfrak g(k)^* .
\]
The trace pairing on a finite field is nondegenerate, so the residue stabilizer of \(\chi\) is the simultaneous coadjoint stabilizer of all \(\xi_j\). In particular this identification uses the additive kernel with its actual \(k\)-action, not a convention on Witt coordinates.

In characteristic two, \(X\mapsto XJ^{-1}\) maps \(\mathfrak{sp}(k)\) equivariantly to the space of symmetric matrices, with conjugation transported to \(M\mapsto gMg^{\mathsf T}\). The rank-one symmetric tensors \(vv^{\mathsf T}\) span that space: diagonal basis tensors and \((e_i+e_j)(e_i+e_j)^{\mathsf T}\) suffice. A quadratic form \(q(v)=\sum_{i\le j}q_{ij}v_i v_j\) determines the linear functional
\[
\langle q,X\rangle=\sum_{i\le j}q_{ij}(XJ^{-1})_{ij}.
\]
Conversely every linear functional is of this form. Indeed it is determined by its coefficients on the diagonal and the symmetric off-diagonal basis (or by its values on the rank-one tensors); its evaluation on a rank-one tensor is the quadratic form. Thus the symplectic coadjoint stabilizer of the functional is precisely the symplectic isometry group of \(q\), without imposing any relation between its polar form and \(J\). This is the tensor version of Xue's identification. For \(Z\in\mathfrak{sp}\otimes I\) the notation \(\langle q,Z\rangle\) means the same contraction with value in \(I\). A functional on \(\mathfrak{gsp}\) can always be restricted to \(\mathfrak{sp}\); it need not correspond to a \(q\) on all of \(\mathfrak{gsp}\).

## 3. A simultaneous centralizer and covector lift

The following elementary fact handles arbitrary Jordan blocks, including small fields and mixed chain lengths.

**Lemma.** Let \(T\in M_m(k)\) have split characteristic polynomial and let \(\ell\) be a row over \(k\). After choosing a basis over \(k\), there are lifts \(\widetilde T,\widetilde\ell\) over \(S\) such that every \(A\in\operatorname{GL}_m(k)\) with \(AT=TA\) and \(\ell A=\ell\) has an invertible lift \(\widetilde A\) satisfying both same equations exactly over \(S\).

**Proof.** Put \(T\) in Jordan form, writing each chain with eigenvalue \(\lambda\) and length \(s\) as \(k[t]/t^s\), with \(T\) acting by \(\lambda+t\). On the direct sum of chains of any one eigenvalue and length, every covector has the form
\[
(x_i)_i\longmapsto [t^{s-1}]\sum_i u_i(t)x_i(t).
\]
The coefficient pairing is nondegenerate since its matrix in the monomial basis is antidiagonal. If not all \(u_i\) vanish, factor their common least \(t\)-valuation \(r\); at least one of the remaining entries is a unit modulo \(t^s\). An invertible change in this free chain multiplicity module sends the resulting row to \((1,0,\ldots,0)\). Hence \(u_i\) may be taken to be \(t^r\) on one chosen chain and zero on the others. This change commutes with \(T\). Perform it separately for each eigenvalue/length pair. Thus on every chosen chain \(\ell\) reads just one coefficient of \(x_i(t)\), and on other chains it vanishes.

Lift \(\lambda\) to one element \(\widetilde\lambda\) per eigenvalue, keep the Jordan shifts, and use the same coefficient selectors. An intertwiner between different eigenvalues is zero: the Sylvester operator is a unit scalar plus the difference of two commuting nilpotent shifts. Between chains of a common eigenvalue and respective source/target lengths \(s_b,s_a\), an intertwiner is determined by the image of \(1\) in \(S[t]/t^{s_a}\); its allowed degrees are \(\max(0,s_a-s_b),\ldots,s_a-1\). This follows exactly from the requirement \(t^{s_b}A_{ab}(1)=0\) in the free monomial basis, with no division. In the equations \(\widetilde\ell\widetilde A=\widetilde\ell\), each free coefficient of an intertwiner appears in at most one equation: its source chain is fixed, and multiplication by \(t^u\) makes it reach the selected target degree for at most one exponent \(u\). Every appearance has coefficient \(1\). Thus the nonempty equations have pairwise disjoint supports; arbitrary coefficient lifts can be corrected by one ideal element in one entry per equation. An empty equation has right side zero, since the given residue solution exists and the prescribed right side is exactly zero or one. The resulting lift is invertible because its residue is. \(\square\)

For use when \(T\) is nonsplit, take a finite splitting field \(k'/k\) (when \(k\) is finite), lift the monic irreducible polynomial of a generator, and put \(S'=S[t]/(\widetilde f)\). It is finite free over \(S\), local with residue \(k'\), and \(I'=IS'\) is square-zero. The maps \(S\to S'\) and \(I\to I'\) are injective; \(I'=I\otimes_k k'\). Thus vanishing of a pairing in \(I'\) descends. No splitting of \(T\) over \(k\) is assumed in the final theorem.

## 4. The Sylow--Lagrangian argument

Assume for now that \(k\) is finite. Let \(P\) be a finite \(2\)-subgroup of \(\operatorname{Sp}_{2n}(k)\) preserving a quadratic form \(q\). Any finite \(2\)-group acting on the nonzero finite vector space \(k^{2n}\) in characteristic two fixes a nonzero vector: the number of fixed vectors, including zero, is even by orbit sizes. We need a \(P\)-invariant Lagrangian \(L\) which is simultaneously isotropic for the polar form of \(q\): \(J\)-isotropy alone is not enough.

Let \(b_q\) be the polar form and \(D=J^{-1}b_q\). Then \(D\) commutes with \(P\), is self-adjoint relative to \(J\), and \(J(v,Dv)=0\) for every \(v\). After a finite residue extension that splits \(D\), choose a nonzero \(P\)-fixed vector in an eigenspace of \(D\): the eigenspace is \(P\)-stable and nonzero, so the preceding fixed-vector argument applies. Its line is \(D\)-stable. By self-adjointness its perpendicular is \(D\)-stable, and the induced operator again satisfies the same identities on the symplectic quotient. Iterate, further splitting if necessary (the induced characteristic polynomial divides the original one). The resulting \(L\) is \(P\)- and \(D\)-invariant. Hence \(b_q|_{L\times L}=0\), as required. These finite extensions are realized by finite free local base changes as in Section 3. Choose symplectic coordinates \(V=L\oplus L^*\); the change of basis lifts by the basis argument above. The vanishing of the polar form on \(L\) and perfection of the finite field give
\[
q(x,y)=(\ell x)^2+x^{\mathsf T}Cy+q_*(y),\qquad F=C^{\mathsf T}.
\]
Split \(F\) by another such extension if needed. An original kernel pairing vanishing after these changes vanishes over the original ideal.

Every \(g\in P\) has form
\[
g=\begin{pmatrix}A&AB\\0&A^{-\mathsf T}\end{pmatrix},\qquad B=B^{\mathsf T}.
\]
Comparing the \(x\)-square and \(xy\) coefficients in \(q(g(x,y))=q(x,y)\) gives
\[
\ell A=\ell,\qquad A^{\mathsf T}CA^{-\mathsf T}=C,\quad\text{equivalently } AF=FA.
\]
The \(q_*\)-part involves only \(y\) and is not used. Additional \(y\)-square constraints on the residue \(B\) are already satisfied by the given element; no preservation of \(q\) over \(S\) will be demanded. Apply the lemma simultaneously to \(F,\ell\) by a basis change on \(L\) and the dual change on \(L^*\); choose a symmetric lift of each \(B\). We have thus found lifts of all desired operands in the actual group \(\mathcal P\) of symplectic matrices of this block form with \(\widetilde\ell A=\widetilde\ell\) and \(A\widetilde F=\widetilde F A\).

For such matrices
\[
(A,B)(A',B')=(AA',\,B'+A'^{-1}BA'^{-\mathsf T}).
\]
Consequently \( (A,B)\mapsto \widetilde\ell B\widetilde\ell^{\mathsf T}\) is an additive character into \(S\), since the lifted row is fixed exactly. Also, for each primary eigenspace of \(\widetilde F\), the determinant of the restriction of \(A\) is a multiplicative character into \(S^\times\). These assertions over the auxiliary extension are all that is used.

Consider a product of commutators of residue elements of \(P\) which is \(1\) upon reduction, and evaluate it on these particular lifts. Its value has form \(1+Z\), \(Z=\begin{pmatrix}U&B\\0&-U^{\mathsf T}\end{pmatrix}\) over the square-zero ideal. On the kernel the use of \(B\) as upper-right block or as the symmetric parameter is identical because \(UB=0\). Directly from Section 2,
\[
\langle q,Z\rangle=\ell B\ell^{\mathsf T}+\operatorname{tr}(FU).
\]
Here both products are in the ideal and \(\ell B\ell^{\mathsf T}\) contracts only the diagonal of \(B\) since \(2I=0\). For the first term, the additive character on \(\mathcal P\) kills every commutator. For the second term each primary trace \(\operatorname{tr}(U_\lambda)\) is zero by its determinant character, since \(\det(1+U_\lambda)=1+\operatorname{tr}(U_\lambda)\). The nilpotent part \(N_\lambda\) of \(F\) commutes with \(U_\lambda\). In each \(k'\)-coordinate \(U_{\lambda,j}\) of the ideal-valued block, \(N_\lambda U_{\lambda,j}\) is nilpotent, since the factors commute and \(N_\lambda\) is nilpotent. Its trace is zero. Hence \(\operatorname{tr}(FU)=0\) as well.

This zero pairing holds for **arbitrary** lifts of the residue commutator operands in the inverse image of \(P\), and in particular for the original, unextended ring. Indeed, when comparing two choices, both may be considered in the enlarged ring. The map \(1+Z\mapsto\langle q,Z\rangle\) is an additive homomorphism on the symplectic kernel and is invariant under all residue matrices in \(P\). Quotienting the inverse image of \(P\) by the kernel of this pairing makes the image of the congruence subgroup central, so each commutator is independent of the chosen lift of either operand in that quotient. This gives exactly equality of the two pairings of the neutral relation, and injection of the ideals gives descent. The same reasoning for an individual functional on a similitude kernel works with its invariant functional on that entire kernel: choose the special lifts in the symplectic subgroup, where the defect contracts with its restricted \(q\); then compare in the central quotient for the full functional. If desired, this last comparison can first be made among symplectic lifts, then between a symplectic lift and any similitude lift over the original ring. It requires only invariance under \(P\), not under the added residue points of the auxiliary field.

## 5. From Sylow extension to Clifford distributions

Let \(\chi\) be a finite-ring congruence character, let \(H\) be its residue stabilizer, and \(E=\rho^{-1}(H)\). Let \(P\) be a \(2\)-Sylow subgroup of \(H\). In the similitude cases \(\mu(P)=1\) since \(k^\times\) has odd order; hence \(P\) lies in the symplectic group. Each \(\xi_j\) in Section 2 is invariant under \(P\), and its restriction to the symplectic Lie algebra is a quadratic tester. Apply the preceding argument separately to each tester, allowing different choices of auxiliary lifts: independence in the central quotient proves the same vanishing for the actual commutator relation. Thus \(\chi\) kills \(\ker\rho\cap[\rho^{-1}(P),\rho^{-1}(P)]\). Every member of that intersection is a finite product of actual commutators (an inverse commutator is a commutator with reversed entries), so this is precisely the needed assertion. A character trivial on that intersection extends to \(\rho^{-1}(P)\): descend to the image of \(\ker\rho\) in the finite abelianization and extend a complex character from a subgroup of a finite abelian group. The latter statement follows also by adjoining generators one at a time and choosing the necessary complex roots.

If \(\chi_P\) is such an extension, take the determinant of \(\operatorname{Ind}_{\rho^{-1}(P)}^{E}\chi_P\). Every kernel element acts on this induced module as its original scalar \(\chi\) since \(\chi\) is \(H\)-invariant. Its determinant on the kernel is \(\chi^{[H:P]}=\chi\), because the index is odd and kernel characters have order at most two. This proves Theorem A. The Sylow reduction itself is standard, including in Stasinski--Vera-Gajardo; the new point is the simultaneous-polar Lagrangian and the two tractable characters on its lifted block stabilizer, for an unrestricted quadratic coadjoint tester.

For completeness, Clifford theory now gives for each residue orbit of \(\chi\) exactly the degrees
\[
\bigl\{[\mathcal G(k):H]\dim \pi:\ \pi\in\operatorname{Irr}(H)\bigr\}
\]
with multiplicity. For \(\operatorname{GSp}^{\,1}\) use residue \(\operatorname{Sp}(k)\) instead. Indeed tensoring with a chosen extension identifies the inertia representations above \(\chi\) with the inflations of representations of \(H\); induction to the full group gives the corresponding irreducibles. This list depends only on the residue action and the elementary abelian kernel module. For any fixed residue-stable kernel subgroup, keep precisely the orbits whose characters kill that subgroup. This proves the first part of Corollary B and the symplectic scalar quotient. For the other projective quotient, the scalar lift \([a]=(\widetilde{\sqrt a})^2\) is well-defined and multiplicative, since \(2I=I^2=0\). Its values on \(k^\times\) form an odd-order central factor \(T\). Every multiplier can be adjusted into \(1+I\) by a unique scalar from \(T\), since squaring is an automorphism on \(T\). Thus
\[
\operatorname{GSp}_{2n}(S)=T\times\operatorname{GSp}_{2n}^{\,1}(S),
\qquad
\operatorname{PGSp}_{2n}(S)\simeq
\operatorname{GSp}_{2n}^{\,1}(S)/\bigl((1+I)1_{2n}\bigr).
\]
This is again a residue-stable kernel quotient. No choice of a simultaneous splitting of the original group extension is implied.

## 6. Exact orientable fibres and arbitrary residue fields

Let \(c_i=[x_i,y_i]\) and \(p_i=c_1\cdots c_{i-1}\). For a left variation \(g\mapsto(1+Z)g\), use right logarithms for the corresponding output variation. For a single commutator the differential is
\[
(U,V)\longmapsto (1-\operatorname{Ad}_{xyx^{-1}})U+
                    (\operatorname{Ad}_x-\operatorname{Ad}_{[x,y]})V.
\]
The product word's \(i\)-th contribution is then conjugated by \(p_i\). These formulas are direct expansions with all products of two ideal terms zero; they hold as linear maps over the residue field. A functional annihilating the single-commutator differential is fixed by \(\operatorname{Ad}_{xyx^{-1}}\) and satisfies \(\xi\operatorname{Ad}_x=\xi\operatorname{Ad}_{[x,y]}\). Since \([x,y]=(xyx^{-1})y^{-1}\), the second equation implies that \(\xi\) is fixed by \(\operatorname{Ad}_{xy}\). Invariance under \(xy\) and \(xyx^{-1}\) implies invariance under both \(x,y\), and hence under the commutator. Conversely invariance under both annihilates the differential. For the product differential, start at \(p_1=1\) and iterate this argument: its annihilator is precisely the common coadjoint fixed space of all \(x_i,y_i\).

Let \(1+Z_0\) be the value on any chosen lifts of the neutral residue tuple. Its set of possible values is the affine coset \(1+Z_0+\operatorname{im}(D_a\otimes I)\). When \(k,I\) are finite, each annihilating functional has stabilizer containing the tuple. Section 5 proves that \(Z_0\) pairs to zero with each such functional: apply extensions of the characters obtained by composing with **all** additive characters of \(I\), whose kernels intersect in zero. Thus \(Z_0\in(\operatorname{im} D_a)\otimes I\). This follows from ordinary finite-dimensional linear duality in \(\mathfrak g(k)\), tensored with \(I\). The same implication holds with infinite-dimensional \(I\), since the matrix \(Z_0\) has only finitely many coefficients and a complement of \(\operatorname{im}D_a\) exists in \(\mathfrak g(k)\).

Here are the two descent steps that remove finiteness and perfection. First work over \(W_2(K)\) for a perfect field \(K\) of characteristic two. In Witt coordinates \(W_2(K)=K^2\), the addition and multiplication formulas are
\[
(a,b)+(c,d)=(a+c,b+d+ac),\qquad
(a,b)(c,d)=(ac,a^2d+c^2b).
\]
The additive kernel is \(2W_2(K)\), with \(2( a,0)=(0,a^2)\). Fix a residue tuple and a coadjoint functional annihilating \(D_a\). Choose any lifts of the operands; regard their inverses and any unit multipliers and inverses as additional coordinates. The matrix equations for the group, the requirement that the residue word is \(1\), and the invariance of the functional are polynomial equations over \(\mathbb F_2\). For the last assertion write the functional in a fixed \(\mathbb F_2\)-basis of \(\mathfrak g\), or extend it to a matrix trace functional and test invariance on that basis. A residue-neutral defect in the ideal has coordinates \((0,Z_{rs}^2)\) when the defect is written \(1+2Z\) with residue entries \(Z_{rs}\). Thus **the square** of its scalar contraction with the functional is polynomial in the Witt coordinates and the coefficients of the functional: square its linear coefficients and use the second coordinates of the ideal matrix. There is no need to specialize a choice of square-root function.

If this squared contraction were nonzero, take the finite type \(\mathbb F_2\)-subalgebra of \(K\) generated by all these coordinates and the inverse of that contraction. At any maximal ideal its residue is finite by Zariski's lemma. All of the displayed equations survive and so does the purported nonzero contraction, contradicting the finite case over its length-two Witt ring. Therefore the contraction, not just its square, is zero over \(K\).

Second, for a general field \(k\) and square-zero extension \(S\), extend the residue field to a perfect closure \(K\). This is done inside a faithfully embedded square-zero extension \(S'\) by successively adjoining roots of monic lifts of the missing irreducible square-root equations. Each step is free, local with square-zero ideal, and extends the ideal by the indicated field extension. Take unions as needed; the ideal embeds as \(I\hookrightarrow I'=I\otimes_k K\), and the quotient is \(K\). For perfect \(K\) set \([a]=(\widetilde{\sqrt a})^2\) in \(S'\). This is well-defined and multiplicative; squaring a lift of \(\sqrt a+\sqrt c\) shows that \([a]+[c]=[a+c]+2[\sqrt{ac}]\). Therefore
\[
W_2(K)\longrightarrow S',\qquad (a,b)\longmapsto [a]+2[\sqrt b]
\]
is a ring homomorphism by the preceding explicit formulas, also when \(2=0\) in \(S'\). It reduces to the identity. Evaluate the word on lifts from \(W_2(K)\); by the first descent step every tester obtained from \(k\) pairs to zero. Their images in \(S'\) are genuine lifts. The contraction with any fixed coadjoint tester is unchanged by altering lifts, because the differential is annihilated. Hence the contraction of the original defect over \(S\) maps to zero in \(I'\), and is itself zero. This proves the membership assertion for every \(S\). Finally the fibre of any target in the image is a coset of the kernel of \(D_a\otimes I\); if \(I\) is finite it has the size stated in Theorem C.

## 7. Literature and precise increment

Singla's degree comparison includes symplectic groups over principal length-two rings with **odd** residual characteristic. Stasinski--Vera-Gajardo prove a general comparison at very good primes, and in a larger orbit-by-orbit range satisfying their component-group condition. Their Section 5 explicitly asks about the arbitrary-prime extension. Type \(C\) at two falls outside the uniform good-prime result; their Sylow extension reduction is an antecedent, not a new claim here. The unrestricted quadratic tester is essential: even below the full stabilizer there can be disconnected coadjoint centralizers with \(2\)-parts, and a \(J\)-isotropic Lagrangian by itself need not kill the polar of \(q\). Xue supplies the quadratic coadjoint identification and classifications, not congruence character extension. Candelori already gives such an extension in the narrower \(\mathbb Z/4\)-symplectic theta-characteristic case where the polar form of \(q\) is the whole reduced symplectic form. The argument here applies equally to nilpotent, degenerate, nonsplit and mixed-polar quadratic forms, using no orbit classification; it also makes the precise neutral oriented fibre assertion above. The type-\(C\) case is not a solution of the arbitrary-group question.
