# Pointed orthogonal congruence characters and adjoint type B at two

## 1. Statements

Let \(S\) be local and commutative with maximal ideal \(I\), \(I^2=0\), and residue field \(k\) of characteristic two. Let \(Q\) be a regular quadratic form on \(S^{2n+2}\), with invertible polar matrix \(J\), and \(u\) a vector with \(Q(u)\in S^\times\). Write
\[
G(S)=\{g\in O(Q)(S):gu=u\},\qquad G^+(S)=G(S)\cap SO(Q)(S).
\]
In **even** rank \(SO(Q)\) means the kernel of the Dickson invariant, not just determinant one. In odd rank below it means determinant one. All equations for quadratic forms are polynomial equations.

**Theorem A.** If \(k,I\) are finite, every character of the reduction kernel of \(G(S)\) extends to its full inertia group. This also holds for \(G^+(S)\) and each inverse image of a subgroup of \(G(k)\). For fixed pointed residue form \((Q_0,u_0)\) and \(\dim_k I\) the complex irreducible-degree multiset, separately above each orbit of kernel characters, is independent of the ring and the lifted pointed form. The same statement holds on quotienting by any fixed residue-stable subgroup of the reduction kernel.

**Corollary B.** For an odd-dimensional semiregular quadratic form \(q\) of rank \(2n+1\) over \(S\), both \(SO(q)(S)\) and \(O(q)(S)\) have the same complex irreducible-degree distributions as over the split square-zero ring with the same residue form and ideal dimension. Here semiregularity means that the residue polar form has a one-dimensional radical and the residue quadratic form is nonzero on that line. In particular the result applies to the split adjoint group of type \(B_n\), with no restriction on the rank or the finite residue-field degree. It does not cover the simply connected spin cover.

**Theorem C.** For \(G\) or \(G^+\), including the odd special orthogonal realization in Corollary B, the following holds even when \(k\) is infinite or imperfect. Fix a tuple \(a=(x_1,y_1,\ldots,x_g,y_g)\) in the residue group such that \(\prod_i[x_i,y_i]=1\), with independently liftable operands. If \(D_a:\mathfrak g^{2g}\to\mathfrak g\) is the right-logarithmic derivative of this word, the possible values on lifts are exactly \(1+(\operatorname{im}D_a)\otimes_k I\). For finite \(I\), each point in this set occurs exactly \(|I|^{2g\dim_k\mathfrak g-\operatorname{rk}D_a}\) times. No assertion about higher congruence layers, arbitrary repeated-letter words, nonorientable words, or character-table equality is made.

## 2. Lifting forms, points, and their kernel

The infinitesimal quadratic correction formula is
\[
Q((1+X)v)=Q(v)+v^{\mathsf T}JXv\qquad (X\in M_{2n+2}(I)).
\]
Since \(J\) is invertible, every quadratic error with coefficients in \(I\) is obtained by choosing \(JX\) triangular with those coefficients. Thus any residual isometry lifts to an isometry, and two regular forms with the same reduction are isometric by a change congruent to the identity.

Now let \(V=k^{2n+2}\), \(B\) the reduced polar form, and \(U=u_0^\perp\) in \(V\). Here \(B|_U\) has radical \(k u_0\), since \(B\) is nondegenerate and alternating. The orthogonal reduction kernel is \(1+X\) with \(T=X\bar J^{-1}\) an alternating tensor over \(I\). If \(w\in U\otimes I\), choose \(z\in V\) with \(B(z,u_0)=1\); the alternating tensor \(wz^{\mathsf T}+zw^{\mathsf T}\) gives \(Xu_0=w\). Consequently, once an isometry has lifted, if its image of \(u\) differs from \(u\) by a vector in \(I\), it can be corrected to fix \(u\): the difference lies in \(U\otimes I\) because the two vectors have the same norm. This proves surjectivity of \(G(S)\to G(k)\). It also proves pointed-form equivalence under changes congruent to the identity whenever the reductions agree and the exact norms of the marked vectors are equal. The even Dickson invariant is valued in the constant group of order two, so \(G^+\) is the full inverse image of its residue subgroup and has the same congruence kernel.

On that kernel the extra condition is \(Xu_0=0\). The corresponding alternating tensors are exactly \(\bigwedge^2 U\otimes I\): in a basis of \(U\) extended by \(z\) with \(B(z,u_0)=1\), contraction with \(B(-,u_0)\) kills precisely the tensors supported wholly on \(U\). Thus the additive kernel and its residue action are \(\mathfrak g\otimes I\), where \(\mathfrak g\simeq\bigwedge^2 U\) via \(X\mapsto X\bar J^{-1}\). The action on tensors is \(T\mapsto gTg^{\mathsf T}\). Its linear dual is the space of alternating bilinear forms \(b\) on \(U\); on an elementary tensor \(vw^{\mathsf T}+wv^{\mathsf T}\) the contraction is \(b(v,w)\). One can extend \(b\) arbitrarily to \(V\) for a calculation, since the kernel tensor is supported on \(U\).

For finite \(k\), after choosing a basis of \(I\), each additive character is obtained by testing each component by such a \(b\) and taking the sum in the absolute trace \(k\to\mathbb F_2\). Nondegeneracy of the trace pairing shows that the residue inertia subgroup fixes each of these testers individually.

## 3. A singular pencil produces the right common singular space

Fix one tester \(b\) and a finite \(2\)-subgroup \(P\le G(k)\) preserving it, with \(k\) finite. In this section write \(B\) on \(U\) for the restriction of the polar form. Consider the alternating pencil \(B+t b\) on the odd-dimensional \(U\). Its generic radical over \(k(t)\) has dimension one: its rank is at least \(2n\) by specialization at \(t=0\), and cannot exceed \(2n\) by alternation in odd dimension. Take a primitive polynomial radical vector \(v(t)\), clearing denominators and dividing by the greatest common divisor of its coordinates. Its value at zero is nonzero, since otherwise \(t\) would divide every coordinate. The value lies in \(\operatorname{rad}B=k u_0\), so normalize it to \(v(0)=u_0\). Any two primitive generators of the same rational line differ by a nonzero constant: in a reduced rational proportionality factor the denominator would have to divide every coordinate of one primitive vector, and the numerator every coordinate of the other. Each element of \(P\) therefore fixes \(v(t)\), by this uniqueness and its value at zero.

Write \(v(t)=\sum_{i=0}^m v_i t^i\) and \(K=\operatorname{span}(v_i)\). Then \(K\) is fixed pointwise by \(P\), contains \(u_0\), and is isotropic for both forms. For the last assertion, using two independent variables gives
\[
B(v(t),v(s))+t b(v(t),v(s))=0,\qquad
B(v(t),v(s))+s b(v(t),v(s))=0.
\]
The polynomial ring is a domain, so both paired polynomials vanish, giving all coefficient pairings. Furthermore
\[
B(-,v_0)=0,\qquad B(-,v_i)=-b(-,v_{i-1})\quad(1\le i\le m),\qquad b(-,v_m)=0.
\]
Thus \(K^{\perp_B}=K^{\perp_b}\), say \(K^\perp\). No linear independence of the coefficient vectors is needed. Because \(K\supseteq\operatorname{rad}B\), \(B\) is nondegenerate on \(K^\perp/K\), where \(b\) also descends. This is the one-singular-block portion of the classical alternating Kronecker construction, here used without imposing that the regular summand vanish.

On the quotient let \(D=B^{-1}b\). It is self-adjoint for \(B\), and \(P\) commutes with it. After splitting its characteristic polynomial by a finite field extension, choose a \(P\)-fixed nonzero vector in a nonzero \(D\)-eigenspace: that eigenspace is \(P\)-stable, and counting orbits modulo two gives such a vector. Its line and perpendicular are \(D,P\)-stable; the induced quotient is again symplectic, with the same relation to \(D\). Repeating on the perpendicular modulo the line gives a \(P,D\)-invariant Lagrangian there, and this Lagrangian is isotropic for descended \(b\). We may take the zero Lagrangian if the quotient is zero. Its inverse image \(\widehat L\subset U\) is \(P\)-stable, simultaneous \(B,b\)-isotropic, contains \(u_0\), and has dimension \(n+1\). Indeed if \(\dim K=r\), then \(K^\perp/K\) has dimension \(2(n+1-r)\).

The restriction of \(Q_0\) to \(\widehat L\) is a square of a linear functional over the perfect finite field; its value on \(u_0\) is nonzero. The kernel of this functional is an \(n\)-dimensional \(P\)-stable **totally singular** space \(L\), with \(\widehat L=L+k u_0\). In particular
\[
L\subset U,\qquad b(L,L)=b(L,u_0)=0.                                      \tag{1}
\]
This is why a singular pencil on the odd hyperplane, rather than a purported nondegenerate self-adjoint endomorphism on all of \(U\), is needed.

## 4. Pointed parabolic lifts annihilate every neutral defect

Choose quadratic coordinates \(L\oplus W\oplus L^*\) in the ambient even space, with \(W\) a regular two-dimensional plane containing \(u_0\), and quadratic form \(x^{\mathsf T}y+Q_W(w)\). To ensure \(u_0\in W\), take the singular dual hyperbolic partners of \(L\) inside \(U\): their polar pairings with \(L\) can first be prescribed in \(U/k u_0\), then their own norms and mutual polar pairings can be corrected by vectors of \(L\). All these partners remain perpendicular to \(u_0\). After another finite field extension the binary \(Q_W\) is split, and one may take \(Q_W(w_1,w_2)=w_1w_2\), \(u_0=(1,Q_0(u_0))\) in the plane. The finite field extensions are realized by finite free local ring extensions \(S'\) adjoining roots of monic lifts of residue generators. Their ideals are \(I'=I\otimes_k k'\), into which \(I\) injects. Over the enlarged ring use the same hyperbolic model with marked vector \((1,Q(u))\) in that plane. It lifts the desired pointed coordinates by the equal-norm correction of Section 2: lift the residue coordinate change, correct its form error, and correct the remaining error in its image of the marked vector.

Every residue element of \(P\) preserves \(L\) and \(L^\perp=L\oplus W\); its diagonal blocks are \(A,C,A^{-\mathsf T}\), with \(C\) fixing \(u_0\). In the block \(b(x,y)=x^{\mathsf T}C_b y\) for \(x\in L,y\in L^*\), use \(F=C_b^{\mathsf T}\). The invariance of \(b\) implies \(AF=FA\): \(g x=Ax\), and \(g y\in U\) has last block \(A^{-\mathsf T}y\), while its first and middle blocks lie in \(L\) and \(k u_0\), which pair to zero with \(Ax\) by (1). There is no restriction on \(b(u_0,L^*)\).

Choose a lift of \(A\) commuting with one common lift of \(F\). This can be done after splitting the characteristic polynomial of \(F\) by a further finite extension: lift its Jordan matrix with a single chosen representative for each eigenvalue and with its actual Jordan shifts. The intertwining blocks between distinct eigenvalues are zero (a unit scalar plus commuting nilpotent shifts is invertible); those between lengths \(s,t\) for the same eigenvalue are given by multiplication by images of \(1\) with allowed powers \(\max(0,t-s),\ldots,t-1\), exactly as over the residue field. Lift these coefficients individually. Then \(A^{-\mathsf T}\) is the last diagonal lift.

The terminal \(C\) also lifts as a pointed isometry. Over the hyperbolic plane the residue image fixing a nonsingular vector has order two, because the diagonal torus acts freely on its nonzero-component vectors and the other component swaps the two singular lines. For the nontrivial element choose \(z\equiv u_0\) in the terminal plane with \(B_Q(z,u)=0\) exactly. Such \(z\) is obtained by adding an ideal vector to \(u\), solving the primitive linear equation that corrects \(B_Q(u,u)=2Q(u)\). Its norm is a unit. Then
\[
r_z(w)=w-\frac{B_Q(z,w)}{Q(z)}z
\]
is a genuine involutive isometry fixing \(u\) and reducing to the nontrivial reflection. For the trivial element choose \(1\). These choices give pointed Levi lifts.

After dividing out the residue Levi component, the unipotent part maps \((x,w,y)\) to \((x+C_1w+Ty,w+Xy,y)\). For our coordinates its exact form conditions over \(S'\) are
\[
 C_1=-X^{\mathsf T}J_W,\qquad y^{\mathsf T}Ty=-Q_W(Xy),
\]
as follows by comparing the \(wy\) and \(y^2\) terms. Fixing \(u\) means \(X^{\mathsf T}J_Wu=0\). Lift each column of \(X\) in the kernel of this primitive row, which is possible by one-coordinate ideal correction. Set \(C_1\) as prescribed and use the diagonal and one half of the off-diagonal entries of \(T\) to meet the quadratic identity, lifting the other half freely. This produces genuine pointed lifts of every desired residue operand.

Now let an actual product of commutators of \(P\)-elements reduce to \(1\), and evaluate it on these special lifts. Its value \(1+Z\) is upper block triangular and fixes \(u\). Its first diagonal block \(1+U_1\) commutes with the lifted \(F\), and its determinant is one on each primary of \(F\), since it is a product of commutators there. Hence \(\operatorname{tr}(FU_1)=0\), using \(\det(1+U_1)=1+\operatorname{tr}(U_1)\) on each primary for the scalar part, and that the product of a commuting nilpotent with each \(k'\)-coordinate of \(U_1\) is nilpotent for the remaining trace.

Extend \(b\) by zero in a complementary direction to \(U\) within \(W\). Then \(b_{L,L}=b_{L,W}=b_{W,W}=0\) by (1), since \(W\cap U=k u_0\), and \(b_{L,L^*}=F^{\mathsf T}\). The lower triangular zeros of \(Z\) imply that \(Z\bar J^{-1}\) has zero \(W,L^*\) and \(L^*,L^*\) blocks and \(L,L^*\) block \(U_1\). Its contraction with \(b\) therefore reduces exactly to \(\operatorname{tr}(FU_1)\). Thus the pointed defect pairs to zero. The contraction is lift-independent: mod the kernel of the \(P\)-invariant additive pairing on the congruence kernel, the image of that kernel is central, so commutators in the quotient are unaffected by changing the lifts. This lets us replace the chosen auxiliary lifts by the original ones, and the ideal injection descends the zero pairing. The choices of flagged lifts may differ among testers.

## 5. The finite degree theorem

For a congruence character \(\chi\) with residue stabilizer \(H\), take a \(2\)-Sylow \(P\le H\). By Section 4 the character is trivial on the intersection of the derived subgroup of the inverse image of \(P\) with the congruence kernel: each element in this intersection is a product of lifted commutators with neutral residue, so every tester contraction is zero. Thus \(\chi\) extends to the inverse image of \(P\), by extension of its character on a subgroup of the finite abelianization. The determinant of the induced representation to the full inertia group restricts to \(\chi^{[H:P]}=\chi\), as the index is odd. This is the known Sylow reduction, and the pointed flag calculation supplies its new input.

For every residue orbit this gives the Clifford degree multiset
\[
\{[G(k):H]\dim\pi:\ \pi\in\operatorname{Irr}(H)\},
\]
with the residue group replaced by the chosen subgroup if appropriate. The equality follows by tensoring with one kernel-character extension and then inducing. Thus only the residue action on \(\bigwedge^2 U\otimes I\) matters. Passing to congruence quotients keeps exactly the orbits whose characters kill the indicated subgroup. This proves Theorem A and its degree consequences.

## 6. Actual restriction gives the odd special orthogonal group

Let \(U_S=u^\perp\) in the free ambient module \(S^{2n+2}\). This is free of rank \(2n+1\) as the kernel of a primitive row. Write \(q=Q|_{U_S}\). Restriction gives a map
\[
G^+(S)\longrightarrow SO(q)(S).                                         \tag{2}
\]
Indeed the ambient quotient by \(U_S\) is fixed, because \(B_Q(-,u)\) is fixed, and the even Dickson-kernel elements have determinant one. Thus their restricted determinant is one. The determinant statement is the even Dickson-sign relation (Conrad, Corollary C.3.2).

The residue restriction from the full pointed group onto \(O(q_0)(k)=SO(q_0)(k)\) is surjective by Witt extension for the regular even ambient space, also for isometries of the possibly degenerate-polar subspace \(U\). Here the equality on residue points follows because an odd-dimensional isometry fixes its norm-nonzero radical vector and induces a symplectic map on the quotient, hence has determinant one. The kernel of restriction in the residue full pointed group is the identity and the reflection in \(u_0\): on an extra vector \(z\) with \(B(z,u_0)=1\), an orthogonal map acting trivially on \(U\) sends \(z\) to \(z+c u_0\); norm preservation gives \(c(1+cQ_0(u_0))=0\). The nontrivial reflection has Dickson invariant one. Therefore the residual restriction from \(G^+(k)\) is bijective. One may use here the usual rank-mod-two formula for the Dickson invariant on a field; alternatively the reflection lifts over a length-two Witt ring to one of determinant \(-1\ne1\), and Conrad's sign relation and base change give the same conclusion.

On the congruence kernels, restriction is the linear map coming from \(\bigwedge^2 U\) acting on \(U\) via its restricted polar. To check that it is an isomorphism to the odd determinant-one Lie kernel, split \(U=k u_0\oplus U_1\) with \(B|_{U_1}\) nondegenerate. An odd first-order isometry preserving determinant has the following sole freedoms: the \(U_1\to U_1\) block \(A\) is alternating after multiplying by \(B|_{U_1}\), and the \(U_1\to k u_0\) row is arbitrary. In fact the quadratic infinitesimal equation forces \(k u_0\to U_1\) to be zero and \(B(v,A v)=0\); the trace of \(A\) is zero (contraction of two alternating tensors in characteristic two), so determinant one forces the \(u_0\)-diagonal variation to be zero. The tensor \(\bigwedge^2 U_1\) yields exactly the alternating block, and \(u_0\wedge U_1\) yields exactly the arbitrary row by nondegeneracy of the polar on \(U_1\). Thus the map on kernels is bijective after tensoring with \(I\). Reduction of the domain is onto, by Section 2, so (2) is an isomorphism: lift each target residue and correct the corresponding kernel discrepancy. No isogeny on residue points is being used to guess the group over \(S\).

Every semiregular \(q\) over \(S\) can be presented as this perpendicular. Split off a regular even-polar direct summand \(Q_1\) from its residue, lift a basis, and make the last vector perpendicular to that summand by solving against its invertible polar matrix. Its norm \(c\) is a unit, so \(q=Q_1+c z^2\). In the even form \(Q=Q_1+xy\) take \(u=(1,-c)\) on the new plane; \(u^\perp\) has plane coordinate \((z,cz)\) with norm \(cz^2\). This gives (2) for every semiregular odd form and respects reduction. When comparing lifts of a fixed residue form, use the same residue complement and radical generator in this construction, so the resulting pointed residue form is the same. As usual \(SO(q)\) is the odd adjoint type-\(B_n\) group and \(O(q)=\mu_2\times SO(q)\); see Conrad's definitions and Remark C.2.12. In this setting \(\mu_2(S)=1+I\) because the residue field has characteristic two and \((1+i)^2=1\). It is central abelian of size depending only on the ideal. Corollary B follows. Over a finite field the standard split odd form in particular gives the split adjoint group; the comparison does not assert an analogous result for its spin cover.

## 7. Neutral orientable fibres without finiteness assumptions

For a single commutator with left operand perturbations \(1+U_2,1+V_2\), the right-logarithmic derivative is
\[
(1-\operatorname{Ad}_{xyx^{-1}})U_2+
(\operatorname{Ad}_x-\operatorname{Ad}_{[x,y]})V_2.
\]
Its annihilating functionals are precisely the coadjoint functionals fixed by \(x,y\): from the first term obtain invariance under \(xyx^{-1}\), then the second gives invariance under \(xy\), and hence invariance under both. For a product of commutators each contribution is conjugated by its preceding prefix, so induction gives the common fixed space of all operands as the annihilator. The neutral fibre values are the affine coset \(1+Z_0+(\operatorname{im}D_a)\otimes I\). For finite \(k,I\), Theorem A shows each annihilating functional kills \(Z_0\) by composing the ideal contraction with all of its additive characters. Thus \(Z_0\) lies in that image by linear duality.

Here are explicit descent steps for the more general setting. Scale the ambient form by a unit so that the marked vector has norm \(1\); this does not change the group. First work over \(W_2(K)\) for a perfect characteristic-two field \(K\). The Witt coordinate addition and multiplication formulas are
\[
(a,b)+(c,d)=(a+c,b+d+ac),\qquad
(a,b)(c,d)=(ac,a^2d+c^2b).
\]
The equations for norm-one pointed data, invertible polar, group membership, inverses, neutral residue relation and coadjoint invariance of a tester are polynomial in the Witt and residue coordinates. For the invariance tests, take a basis of \(U\), a complement with \(B(z,u_0)=1\), their matrix inverse, and the elementary wedge tensors times \(\bar J\) as a basis of \(\mathfrak g\); the functional may be represented by a full matrix trace after linear extension. The square of its contraction with a kernel defect \((0,Z_{ij}^2)\) is thus polynomial: it uses the Witt second coordinates and the squares of linear coefficients. A nonzero contraction would stay nonzero after specializing the finitely generated \(\mathbb F_2\)-algebra of these data with its square inverted at any maximal ideal. That residue is finite, and all equations survive, contradicting the finite theorem over the corresponding Witt ring. For \(G^+\), one may perform this step in \(G\), since special subgroup lifts are the full inverse image of their residue tuples and have the same kernel.

For general \(S\), pass to a perfect residue closure \(K\) by successively adjoining roots of monic lifts of the irreducible square-root equations that are missing, and taking unions. These extensions are free at each step; the resulting square-zero ideal is \(I\otimes_k K\), containing \(I\) injectively. In the resulting ring \(S'\), the expression \([a]=(\widetilde{\sqrt a})^2\) is well-defined and multiplicative and satisfies \([a]+[c]=[a+c]+2[\sqrt{ac}]\). This follows by squaring lifts and using \(2I'=I'^2=0\). Hence \((a,b)\mapsto[a]+2[\sqrt b]\) defines \(W_2(K)\to S'\) reducing to the identity, whether or not \(2=0\). Choose any regular lifted form and vector in \(W_2(K)\) with the desired residues, rescaling the form to make the lifted vector's norm \(1\). In \(S'\) the resulting pointed form is equivalent to the actual one by the equal-norm correction in Section 2. Lifts of the word operands over the Witt ring therefore give genuine lifts over \(S'\) carrying zero contraction for each tester inherited from \(k\). Since the tester annihilates the differential, the contraction does not depend on a choice of lifts, and the ideal injection descends its vanishing to the original \(S\). These vanishings imply \(Z_0\in(\operatorname{im}D_a)\otimes I\) by linear duality. Every nonempty fibre is a coset of the differential kernel; its cardinality is the stated one. This establishes Theorem C.

## 8. Prior and scope

The comparison answers the type-\(B\) adjoint odd orthogonal case in residue characteristic two of the question about arbitrary primes in Stasinski--Vera-Gajardo. Their Sylow strategy is standard; Singla's classical result explicitly assumed odd residue characteristic. Conrad's even-point-stabilizer description and odd orthogonal group theory are antecedents for identifying the groups, but the required statement over each square-zero ring is checked in Section 6. The one-singular-block construction in Section 3 is classical alternating Kronecker theory, with the coefficients selected directly. The application to the pointed congruence obstruction requires the further regular-quotient Lagrangian, a genuine exact pointed reflection lift, and the alternating-tensor suppression of the mixed blocks. Neither the even orthogonal theorem without a point nor equality of the residue odd orthogonal and symplectic point groups implies Theorem A for this congruence kernel.
