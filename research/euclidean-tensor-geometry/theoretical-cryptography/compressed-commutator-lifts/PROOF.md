# Trace and determinant criteria for compressed commutator lifts

Let \(S\twoheadrightarrow k\) be a surjective map of commutative rings onto a field, with kernel \(\mathfrak i\) satisfying \(\mathfrak i^2=0\). There is no characteristic or perfection assumption. All lifting statements concern this one extension. We use \(L\) and \(R\) for matrices of a compression; the coefficient ring is always \(S\).

**Additive model.** Let \(Q\) be a finite quiver. For each original arrow \(e:u\to v\), take maps \(A_e:V_u\to V_v\), \(B_e:V_v\to V_u\) over \(k\); loops are allowed. Set
\[
 \mu_v=\sum_{h(e)=v} A_eB_e-\sum_{t(e)=v} B_eA_e.
\]
For fixed \(\lambda_v\in S\), suppose \(L_v(\mu_v-\bar\lambda_v I)R_v=0\) at every vertex. A lift must keep the \(\lambda_v\) and all matrix sizes fixed, and satisfy the same equations over \(S\).

**Multiplicative model.** At one vertex \(V\) take arbitrary \(A_j,B_j\in\mathrm{GL}(V)\), \(1\le j\le g\), including \(g=0\). Put \(P=\prod_{j=1}^g A_jB_jA_j^{-1}B_j^{-1}\) in the given order. For fixed \(\lambda\in S^\times\), suppose \(L(P-\bar\lambda I)R=0\). Seek a lift of this equation with invertible lifted generators.

An admissible decomposition of the given data over \(\bar k\) is a simultaneous invariant decomposition \(V_v=E_v\oplus F_v\) for **all** arrow maps (respectively all group generators) such that
\[
               E_v\subseteq\operatorname{im}R_v,\qquad
               \ker L_v\subseteq F_v.                              \tag{1}
\]
The complement must be invariant and must contain the kernel; simply requiring \(E_v\cap\ker L_v=0\) is not equivalent.

**Theorem A.** In the additive model the lift exists if and only if every admissible decomposition has
\[
                    \sum_v \lambda_v\dim E_v=0\quad\text{in }S.     \tag{2}
\]
In the multiplicative model the lift exists if and only if every admissible decomposition has
\[
                         \lambda^{\dim E}=1\quad\text{in }S.         \tag{3}
\]
Both statements hold in either of two settings:
* the compression matrices over \(k\) have arbitrary ranks and may be lifted along with the arrow or group matrices;
* the compression matrices are prescribed over \(S\), and each of \(L_v,R_v,L_vR_v\) has the same split rank over \(S\) as its residue (similarly at the single vertex). Split rank \(r\) means equivalence under invertible row and column operations to \(\operatorname{diag}(I_r,0)\).

Full uncompressed equations are included. In particular every point of the additive zero fiber and every point of the multiplicative identity fiber lifts in these settings, including singular points. For the product of group commutators this includes the ordinary \(\mathrm{GL}_n\) representation space of an orientable closed surface group, with no specified determinant for its individual generators. Arbitrary noncentral right hand sides, several product equations in shared generators, and higher-order extensions are not asserted.

**Theorem B.** The integer dimension profiles \((\dim E_v)_v\) in (1) form the finite set
\[
     \left\{\sum_{i\in T} s_i g_i:\ 0\le s_i\le m_i,\ s_i\in\mathbb Z\right\}.       \tag{4}
\]
Here \(T\) is the set of simple matrix blocks in a particular ideal of a finite-dimensional semisimple algebra, \(m_i\) is the size of block \(i\), and \(g_i\) is its nonnegative integral vertex multiplicity profile; all are specified in §6 from the residue data alone. Thus (2) needs only one test for each \(g_i\). In the multiplicative model (3) reduces to \(\lambda^{\gcd_{i\in T} g_i}=1\), with an empty set of tests interpreted as no constraint.

## 1. Square-zero linearization and finite field extensions

The ideal \(\mathfrak i\) is a \(k\)-vector space. All the defining equations are polynomial, or are regular on the open set where the group generators are invertible. Choose initial lifts of the variables. Their defect \(\Delta\) lies in the output space tensored with \(\mathfrak i\), since the given tuple solves the residue equations. Adding \(\mathfrak i\)-valued corrections changes the defect by the derivative at the residue tuple: every term with two corrections vanishes. Inversion also has the usual first-order formula, \((A+U)^{-1}=A^{-1}-A^{-1}UA^{-1}\).

A linear system with such a defect is solvable if and only if every residue dual tester in the annihilator of the derivative pairs to zero with \(\Delta\). It is enough, for each individual tester, to choose convenient initial lifts, possibly different for distinct testers. The pairing is independent of that choice, as a change of initial lifts is in the image of the same derivative. Pairings of square-zero defects use the \(k\)-action on \(\mathfrak i\); any lift of a tester may be used.

We may make a finite scalar extension \(k'/k\) when checking any such pairing or verifying a decomposition. Present \(k'/k\) by successive simple algebraic extensions. At each step a monic lift of the irreducible defining polynomial gives a free extension of the coefficient ring with residue the new field and square-zero kernel \(\mathfrak i\otimes_k k'\). The map of coefficient rings is injective. An \(\mathfrak i\)-valued linear equality holds if it holds after the extension, and an affine correction system soluble after the extension is soluble before it, for example by a \(k\)-linear projection \(k'\to k\) fixing \(1\). Arbitrary residue bases and their changes lift to bases over the coefficient ring. A square matrix with invertible residue is invertible, by the determinant or the square-zero geometric series. These facts do not require a coefficient field in \(S\).

## 2. The compression and the centralizer lift

For free compression variables, independent changes of bases of the outer spaces reduce \(L,R\) to their full-row-rank and full-column-rank parts, with remaining rows or columns zero. For sufficiency we can lift only those parts and restore the zeros. For necessity the original equations imply the relevant compressed sub-equations whether or not the unused rows or columns stay zero in a proposed lift. In the prescribed setting, split rank allows analogous exact outer changes over \(S\). We may therefore treat \(L\) as surjective and \(R\) as injective, using the same symbols for the possibly reduced parts.

The following elementary construction is used separately for each tester. Let \(W_v\) be endomorphisms of the residue vertex spaces intertwining every prescribed arrow, and satisfying
\[
         \ker L_v\subseteq\ker W_v,\qquad \operatorname{im}W_v
                        \subseteq\operatorname{im}R_v.              \tag{5}
\]
The argument also applies to a single \(W\) commuting with group generators.

Extend the residue field finitely to split the characteristic polynomials of the \(W_v\), and use Jordan bases. Lift a given eigenvalue by the same scalar \(\hat a\) at every vertex, and lift zero by zero. Keep the nilpotent Jordan matrices unchanged. The lifted matrices \(\widehat W_v\) have split image and kernel with the required reductions, and their image and kernel are simultaneously spanned by subsets of one basis. On nonzero primary blocks this follows from invertibility; on zero blocks it follows from the standard Jordan shifts, including chains of length one. Any arrow intertwiner has zero blocks between different eigenvalues. Between equal eigenvalues, intertwiners of two Jordan shifts are just module maps between \(k[t]/t^a\) and \(k[t]/t^b\). The image of \(1\) is arbitrary in the ideal generated by \(t^{\max(b-a,0)}\) of the target; the same coefficient description works over \(S'\). Thus the arrow maps can all be lifted to intertwiners of these particular \(\widehat W_v\). Group generators lifted this way remain invertible.

When compressions may vary, choose a split lift of \(\ker L_v\) inside \(\ker\widehat W_v\) and a split lift of \(\operatorname{im}R_v\) containing \(\operatorname{im}\widehat W_v\). This gives lifts of \(L_v,R_v\) satisfying (5) exactly. When compressions are prescribed, we need to match both flags at once. At one vertex write \(A=\operatorname{im}W\), \(B=\ker W\), \(K=\ker L\), \(J=\operatorname{im}R\). The lifted \(A,B\) are simultaneous coordinate spans as above. In the lifted \(B\), lift \(K\) using a basis adapted to \(K\) and \(A\cap B\), so that its intersection and sum with the lifted \(A\) are split of the original ranks. In the quotient by that lifted \(A\), lift \(J/A\) using a basis adapted to \((A+K)/A\). Its preimage \(\widehat J\), together with the lifted \(\widehat K\), is then a split pair of the original relative position with \(\widehat K\subseteq\ker\widehat W\) and \(\widehat J\supseteq\operatorname{im}\widehat W\). The prescribed pair \((\ker\widetilde L,\operatorname{im}\widetilde R)\) also has this split relative position: the split rank of \(\widetilde L\widetilde R\) gives a split intersection in both flags and a split sum in the ambient space. To see the intersection in the kernel flag, its free basis reduces to independent vectors there, hence extends by a unit minor. The sum is the inverse image of the split image of \(\widetilde L\widetilde R\) under the split surjection \(\widetilde L\). Using lifts of one residue basis adapted to the intersection and to both flags, there is an ambient change of basis reducing to the identity which carries \((\widehat K,\widehat J)\) to the prescribed pair. Apply it to the lifted endomorphisms and all incident lifted arrows. This gives (5) exactly for the prescribed matrices as well.

In either setting, any lifted endomorphism satisfying (5) factors uniquely as \(\widetilde R\,\widetilde Z\,\widetilde L\), since the two outer maps are injective and surjective as appropriate. Its reduction is the corresponding unique factorization over \(k'\).

## 3. Necessity of the arithmetic tests

For any admissible decomposition, make a finite residue extension over which it is defined, as in §1. Use lifts of bases adapted to \(E_v,F_v\) in any proposed solution. Every generator is block diagonal modulo \(\mathfrak i'\). The diagonal blocks of a product, and of an inverse of an invertible generator, equal the products or inverses of the corresponding diagonal blocks: all extra contributions contain at least two off-diagonal blocks and vanish. Inverses follow either by multiplication or from the square-zero formula. The moment or product minus the target scalar is thus block diagonal modulo \(\mathfrak i'\).

Since \(E_v\subseteq\operatorname{im}R_v\), choose residue column combinations for \(R_v\) that are the inclusion of \(E_v\). Since \(\ker L_v\subseteq F_v\), the projection onto \(E_v\) along \(F_v\) factors through \(L_v\); choose those residue row combinations. Lift the row and column combinations arbitrarily. In their compressed equation the block from \(E_v\) on both sides has invertible outer factors, and all other terms contain at least two factors in \(\mathfrak i'\). The diagonal moment or product therefore equals the target scalar exactly on the lifted \(E_v\)-blocks. In the additive case their traces sum to zero because \(\operatorname{tr}(AB)=\operatorname{tr}(BA)\) even for rectangular factors. This proves (2). In the multiplicative case the determinant of a product of commutators on one block is one, so (3) follows. Descent of these scalar equalities uses injectivity of the ring extension. The proof applies to either choice of compression variables.

## 4. Sufficiency for the additive relation

The dual of the output at vertex \(v\) is represented by a rectangular matrix \(Z_v\) via the ordinary trace pairing. Let \((Z_v)_v\) annihilate the derivative, and put \(W_v=R_v Z_v L_v\). Varying the arrow \(A_e\) independently gives
\[
                 B_e W_{h(e)}=W_{t(e)} B_e .
\]
Varying \(B_e\) gives \(W_{h(e)} A_e=A_e W_{t(e)}\). This follows by cyclically moving the rectangular factors in the trace; the statements also hold for loops. Thus \(W\) is an endomorphism of the doubled representation. It satisfies (5).

Use §2 to lift \(W\) in its common Jordan form, and choose initial arrow and compression lifts with the indicated intertwining and factorization. In the sum \(\sum_v\operatorname{tr}(\widehat W_v\widehat\mu_v)\), every arrow contributes zero: the two traces cancel by intertwining. This leaves only
\[
                  -\sum_v \lambda_v\operatorname{tr}(\widehat W_v).
\]
The nonzero primary spaces of \(W\), one common eigenvalue at a time, are admissible summands, with the other primary spaces as complements. Indeed \(W\) is invertible there, so they lie in its image, while the kernel of \(L_v\) lies in the zero primary part. The zero primary lift is strictly nilpotent, and on the other primary spaces the nilpotent Jordan parts have trace zero. The last display is consequently the sum, over nonzero eigenvalues \(a\), of \(-\hat a\sum_v \lambda_v\dim(E_{a,v})\), which is zero by (2). Each dual tester has zero defect pairing, so the system admits corrections by §1.

## 5. Sufficiency for the multiplicative relation

Write \(C=ABA^{-1}B^{-1}\) for one factor, \(X=\delta A\,A^{-1}\), \(Y=\delta B\,B^{-1}\) for arbitrary residue tangent inputs, and \(\operatorname{Ad}_G(X)=GXG^{-1}\). Direct differentiation gives
\[
 (\delta C)C^{-1}=(1-\operatorname{Ad}_{ABA^{-1}})X+
                                  (\operatorname{Ad}_A-\operatorname{Ad}_C)Y.      \tag{6}
\]
A tester \(W\) annihilates (6) for every \(X,Y\) exactly when it commutes with \(ABA^{-1}\) and \(CA^{-1}=(ABA^{-1})(AB)^{-1}\). This is equivalent to commuting with \(A,B\): first recover commutation with \(AB\), then with \(A^{-1}\) from \((AB)^{-1}(ABA^{-1})=A^{-1}\), and then with \(B\). For the ordered product, the right-trivialized derivative of factor \(j\) is conjugated by the earlier product. A tester is thus transported by the inverse of that prefix to one commuting with \(A_j,B_j\). It also commutes with \(C_j\), so the transported tester stays unchanged at the next step. The annihilator for all factors is precisely the common centralizer, at every residue tuple, not just at a central value.

For an output tester \(Z\) of the compressed equation put \(W=PRZL\), so its generator derivative pairs as \(\operatorname{tr}(W\,\delta P\,P^{-1})\). It follows that \(W\) commutes with all generators and with \(P\). Since \(W=(RZL)P\) as well as \(W=P(RZL)\), it satisfies (5). Use the construction of §2 and write \(\widehat P\) for the lifted product. The endomorphism \(\widehat P^{-1}\widehat W\) has the same kernel and image as \(\widehat W\), since it commutes with the invertible lifted product. Factor it as \(\widetilde R\,\widehat Z\,\widetilde L\). This factorization uses the original tester modulo the ideal. Its exact trace with the defect before applying any corrections is
\[
         \operatorname{tr}\bigl(\widehat W(1-\lambda\widehat P^{-1})\bigr).           \tag{7}
\]
The lifted group matrices respect the common primary splitting and commute with the nilpotent Jordan shifts in each block. If \(N\) is such a shift and \(D\) commutes with it, \(\operatorname{tr}(ND)=0\) over \(S'\): \(D\) preserves each free kernel \(\ker N^j\), and \(ND\) sends it into \(\ker N^{j-1}\), so all diagonal blocks are zero in a basis adapted to this split filtration. All nilpotent contributions to (7) vanish, including the whole zero-primary contribution.

Every nonzero primary residue block is admissible by (5). On it the residue product is \(\bar\lambda I\); this follows from the compressed residue equation because the block lies in \(\operatorname{im}R\), intersects \(\ker L\) trivially, and is stable under \(P\). Hence on its lift \(D=1-\lambda\widehat P^{-1}\) has all entries in the square-zero ideal. The determinant identity \(\det(I-D)=1-\operatorname{tr}D\) holds because all terms of degree at least two in ideal entries vanish. On a block of size \(d\), the left hand side is \(\lambda^d\), since \(\widehat P\) is a product of commutators on that block. Condition (3) gives \(\operatorname{tr}D=0\). This also kills the scalar part of \(\widehat W\) in (7). Again apply §1. The proof does not divide by \(d\), \(2\), or a characteristic-dependent scalar.

## 6. The exact catalogue and the finite first-order count

Work over \(\bar k\). The vector space \(\mathcal E\) of all simultaneous intertwiners of the given residue data satisfying (5) is a possibly nonunital algebra: the product still has image in the right flags and still kills the left kernels. Let \(H=\bar k I+\mathcal E\) inside the product of vertex endomorphism rings and let \(J_H\) be its Jacobson radical. If all vertex spaces are zero, the only profile is zero and there is nothing to prove. Otherwise \(H\) is unital and \(\mathcal E\) is a two-sided ideal in \(H\). Over the algebraically closed field
\[
                       H/J_H\simeq\prod_i M_{m_i}(\bar k).
\]
The image of \(\mathcal E\) is supported on a subset of the full simple blocks, indexed by \(T\). This is the specified ideal. On every vertex representation \(V_v\), use the finite radical filtration \(J_H^\ell V_v\). Each successive quotient is a direct sum of simple modules for the displayed product. Define \(g_{i,v}\) to be the total multiplicity of the natural \(m_i\)-dimensional simple module across this filtration.

Admissible decompositions correspond exactly to idempotents in \(\mathcal E\): projection onto \(E\) along \(F\) intertwines all maps and satisfies (5), and the image and kernel of any such idempotent give (1). On every successive quotient an idempotent of matrix rank \(s_i\) at block \(i\) contributes \(s_i\) to the rank for each copy of that simple module. Rank is additive across the invariant filtration, because applying an idempotent is an exact projection onto its image along its kernel. The resulting rank vector is therefore \(\sum_i s_i g_i\). Conversely any idempotent in the quotient image lifts to one in \(\mathcal E\): choose \(w\in\mathcal E\) representing it; \(w(w-1)\) is nilpotent. For large \(b\), choose a polynomial equal to \(0\) modulo \(T^b\) and to \(1\) modulo \((T-1)^b\). It has zero constant term, so its value at \(w\) still belongs to \(\mathcal E\); it is idempotent, and reduces to the chosen idempotent. Choosing the ranks independently at the simple blocks proves (4). A chosen algebraic finite tuple of projectors has entries in a finite extension of \(k\), as required in §1.

If \(k=\mathbb F_q\) and \(\dim_k\mathfrak i=h<\infty\), a nonempty fiber of the reduction map has exactly \(q^{h(N-r)}\) tuples, where \(N\) is the number of variable scalar coordinates and \(r\) the rank of the residue derivative with respect to those variables. This is the affine solution space in §1, before quotienting by any basis change. With \(\lambda_v=0\) in the additive case or \(\lambda=1\) in the product case, every residue fiber is nonempty; for free compression variables the count is therefore identical point by point across all such extensions with the same \(q,h\), including the dual numbers and length-two Witt ring. The same comparison applies in the prescribed stable-rank setting with matching residue flags. This is not a statement about point counts at larger depths.

## 7. Examples that distinguish the hypotheses

* In the uncompressed additive one-loop case over \(\mathbb Z/4\to\mathbb F_2\), take \(A=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)\), \(B=0\), \(\lambda=2\). The only nonzero direct summand over \(\mathbb F_2\) has dimension two, and its trace test passes. Over \(\mathbb F_4\) the irreducible quadratic for \(A\) splits into two eigenlines. Each gives the violated trace test \(2=0\). Thus tests only over the residue field can be insufficient.
* The weaker flag condition with disjointness instead of the containment in (1) is not necessary. Over the same extension take \(A=\operatorname{diag}(0,1)\), \(B=0\), \(L=(1,1)\), \(R=(1,0)^{\mathsf T}\), and \(\lambda=2\). The first coordinate line lies in \(\operatorname{im}R\) and is disjoint from \(\ker L\), but it has no compatible invariant complement containing \(\ker L\). A lift is obtained by taking \(B=2E_{21}\) with the other matrices unchanged, so imposing a rank-one trace test here would be false.
* For prescribed flags the stability hypothesis cannot just be removed. In the additive case with no arrows, over \(\mathbb Z/4\), take \(\lambda=1\), \(L=(1,0)\), \(R=(2,1)^{\mathsf T}\). There is no nonzero admissible summand since the residue right image equals the left kernel. Nonetheless the prescribed product \(LR=2\) cannot change, so there is no lift with these fixed matrices. With free compression variables the lift exists. A corresponding multiplicative example uses the empty product over \(\mathbb Z/9\), \(\lambda=-1\), \(L=(1,0)\), \(R=(3,1)^{\mathsf T}\).
* In the product model over \(\mathbb Z/9\to\mathbb F_3\), let \(A=\operatorname{diag}(1,-1)\) and \(B\) exchange the two basis vectors. The residue commutator is \(-I\), and the pair is absolutely irreducible. At full compression the lifted parameter \(\lambda=2\) fails \(\lambda^2=1\bmod 9\), while \(\lambda=-1\) works. With one-coordinate compression no nonzero compatible summand is available, so both parameter lifts are allowed.

As one special application, take commuting endomorphisms which raise a given three-level grading by one. Suppose a linear combination \(X_1\) has injective first block and surjective second block; complete it to three generator directions if the original coefficient triple is nonzero. Identify the first block with \(R:V_0\hookrightarrow V_1\) and the second with \(L:V_1\twoheadrightarrow V_2\). For \(j=2,3\), the equation involving \(X_1,X_j\) says that the two blocks of \(X_j\) agree on the overlap: they are \(P_jR\) and \(LP_j\) for some endomorphism \(P_j\) of \(V_1\). Such an extension exists by lifting arbitrary remaining columns through the surjection \(L\). The last equation is \(L[P_2,P_3]R=0\). Lift it by Theorem A, and recover commuting lifted \(X_j\) on the original three levels. Any extra level-zero-to-level-two blocks can be lifted independently, since they do not enter products. This application is limited to the stated anchor condition and does not solve the general ungraded triple problem.
