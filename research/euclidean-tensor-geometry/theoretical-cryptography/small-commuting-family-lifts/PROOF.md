# Commuting lifts from two primary chains and in dimensions at most six

All rings are commutative with identity. By a lift of a commuting family \(B_1,\ldots,B_m\in M_n(k)\) along a surjection \(R\to k\) we mean a pairwise commuting family in \(M_n(R)\) reducing to it. No specified polynomial relations other than commutation are required to lift.

The main statements are:

1. **Two-chain anchor.** Over any field \(k\), an arbitrary finite pairwise commuting family that also centralizes one common matrix \(A\in M_n(k)\) with at most two cyclic blocks for each irreducible primary lifts together with \(A\) along every \(R\to k\). In the primary basis, one can fix \(A\) to be the direct sum of companion matrices of the corresponding powers of arbitrary monic lifts of the irreducibles.
2. **Exact first-order fibres.** Over a finite chain ring \(R\) of length two with residue \(k=\mathbb F_q\), the number of commuting lifts of the whole family within that exact prescribed centralizer is explicit. For a two-block primary of degree \(f\) and lengths \(s\ge r\), make the \(m\times 3\) row matrix described in §2 and let its Smith exponents over \(k[X]/(\phi^r)\) be \(a\le b\le c\) as far as the size permits. A zero diagonal entry is recorded as \(r\). The factor in the count is \(q^{f(ms+D)}\), where
\[
D=\begin{cases}
3r,&m=1,\\
3r+2a+b,&m=2,\\
(2m-2)a+(m-1)b+2c+\eta,&m\ge3,
\end{cases}
\qquad
\eta=\begin{cases}
r,&\operatorname{char} k=2,\\
\min(r,b+c-a),&\operatorname{char} k\ne2.
\end{cases}
\]
A one-block primary of length \(s\) contributes \(q^{fms}\). Multiply the factors across the primaries. This counts actual matrices in a fixed canonical basis, not conjugacy classes; it does not count simultaneous deformations of the anchor.
3. **Small matrix size.** Over any field \(k\) and for \(n\le6\), every finite commuting family in \(M_n(k)\) lifts along every \(R\to k\), regardless of its number of matrices. It applies, in particular, to \(R=\mathbb Z/p^e\mathbb Z\) for every positive precision \(e\), and to \(R=\mathbb Z_p\). We do not assert that six is the greatest possible such dimension.

## 1. Elementary lifting conventions

Companion matrices are taken for multiplication by the variable in the monomial basis of the monic quotient. A lift of an entry or coefficient does not have to be canonical.

Existence over arbitrary \(R\) follows from existence over its localization at the kernel \(\mathfrak m\) of \(R\to k\), preserving the original residue basis. In fact, if a finite family of commuting matrices is constructed over the local ring \(R_{\mathfrak m}\), write them with a common denominator \(d\notin\mathfrak m\), as \(D_i/d\). All \([D_i,D_j]\) vanish in that localization. Choose a single \(s\notin\mathfrak m\) annihilating every entry of all those matrices over \(R\) (multiply the individual denominators), then choose \(\delta\in R\) reducing to \((\bar s\bar d)^{-1}\). The matrices \(\delta sD_i\) commute over \(R\) and have the required residues. For a formula explicitly to retain a canonical anchor over a nonlocal \(R\), use the primary basis construction in §2 directly rather than localization.

Over a local ring any lifted change-of-basis matrix whose reduction is invertible has unit determinant. Over an arbitrary \(R\) one can also transport finitely many commuting matrices by the same adjugate change: for a common lift \(P\) of the residue change of basis, use \(\delta P D_i\operatorname{adj}(P)\) with \(\bar\delta=\det(\bar P)^{-1}\), as in De Clercq's Corollary 3.3. The pairwise products have a common factor since \(\operatorname{adj}(P)P=\det(P)I\). If mixing commuting generators by an invertible change of their index coordinates over \(k\), after constructing lifts for the new generators one recovers lifts for the originals by arbitrary scalar lifts of the coefficients of the inverse change. Such mixing imposes no constraint on basis transformations in \(R^n\).

We use the classical two-matrix lift, recalled by De Clercq as Theorem 3.2 and Corollary 3.3. Briefly, choose invariant factors \(d_1\mid\cdots\mid d_u\) for one operator and monic lifts with the same divisibility (lift the successive ratios). A homomorphism between two of the shorter and longer companion modules modulo \(k\) lifts: in the shorter target with longer source it is arbitrary, and in the longer target with shorter source it is a multiple of the quotient of the two lifted monic factors. Thus every block of the second operator lifts as a module map; transport back by the basis convention. This proves the required result over every \(R\to k\) without hypotheses on small \(n\).

## 2. The two-chain anchor and its determinantal coordinates

Fix one irreducible \(\phi\in k[X]\) and a monic lift \(P\in R[X]\). For \(t\ge1\), write \(S_t=R[X]/(P^t)\), and use the same notation with bars over \(k\). By monic division, \(S_t\) is free over \(R\) of rank \(t\deg\phi\). If \(s\ge r\), multiplication by \(P^{s-r}\) identifies \(S_r\) with the ideal \((P^{s-r})\) of \(S_s\). This uses cancellation by a monic polynomial in \(R[X]\), not any domain or field assumption.

On \(S_s\oplus S_r\), an endomorphism commuting with multiplication by \(X\) has the form
\[
B_i=\begin{pmatrix}
a_i & P^{s-r} b_i\\ c_i&d_i
\end{pmatrix},\quad
a_i\in S_s,\quad b_i,c_i,d_i\in S_r .
\tag{1}
\]
Here the map with coefficient \(c_i\) first reduces its source modulo \(P^r\). Write \(x_i=a_i\bmod P^r-d_i\). The top-left commutator block for \(i,j\) is \(P^{s-r}(b_i c_j-b_j c_i)\), equivalent to this minor vanishing in \(S_r\). The top-right and bottom-left blocks yield \(x_i b_j-x_j b_i=0\) and \(x_i c_j-x_j c_i=0\) in \(S_r\), respectively. The bottom-right block is zero if the top-left condition holds, since its only possibly nonzero term is a signed reduction of the same product difference. Thus commutation of the family is exactly the vanishing of all 2-minors of the \(m\times3\) matrix with rows \((b_i,c_i,x_i)\). This computation is valid for \(s=r\), for \(r=1\), and in characteristic two. The \(a_i\) are unconstrained once these rows are chosen. For two remaining matrices the same centralizer mechanism over an algebraically closed field is the determinantal reduction of Neubauer and Sethuraman.

Over \(\bar S_r=k[X]/\phi^r\), which is a chain ring with uniformizer \(\phi\), put the row matrix into Smith form:
\[
T=U\,\operatorname{diag}(\phi^{a_1},\ldots,\phi^{a_\ell})\,V,\qquad
\ell=\min(m,3),\quad 0\le a_1\le\cdots\le a_\ell\le r .
\]
The diagonal is rectangular, and \(\phi^r\) means zero. For completeness, the reduction to diagonal uses a minimum-valuation nonzero entry, moves it to the first position, rescales its unit, and clears its row and column because it divides every entry; repeat in the trailing matrix. The sorted parameter then follows from the principal ideals. Vanishing of all 2-minors, unchanged under invertible row and column operations by Cauchy–Binet, says \(a_i+a_j\ge r\) for every \(i<j\). Lift the diagonal to \(P^{a_i}\) in \(S_r\), and lift \(U,V\) as matrices with arbitrary coefficients. The 2-minors of the resulting product vanish by Cauchy–Binet, whether or not the two lifted multipliers are invertible. Choose each \(a_i\) entry of (1) freely lifting the residue (here the name \(a_i\) in (1) denotes a polynomial block entry, not a Smith exponent), and define \(d_i\) by the lifted difference. This constructs the whole family with its fixed anchor.

For a single primary block the endomorphism algebra is \(S_s\), so no constraint remains. Over \(k\), maps across distinct primaries vanish by the coprimality of their annihilating powers. Consequently we may construct their lifts independently and take the direct sum, even if lifts of these powers are not comaximal over an arbitrary nonlocal \(R\). This proves statement 1.

## 3. Counting the complete length-two lift fibre

Let \(R\) be a finite chain ring with \(\pi^2=0\), \(\pi\ne0\), and residue field of size \(q\). For any \(S_t\), multiplication by \(\pi\) identifies \(\bar S_t\) with \(\pi S_t\) as a module with the natural residue multiplication. This is verified coefficient by coefficient in the free basis. Lifts of distinct powers of distinct irreducibles are now comaximal in \(R[X]\): lift a residue Bézout identity, and invert \(1+\pi H\) by \(1-\pi H\). Thus actual centralizing maps across distinct lifted primaries vanish and counts multiply.

Both row and column multipliers in the previous Smith form have invertible lifts over \(S_r\), since invertibility lifts across a square-zero ideal. Transform to the residual diagonal. Its canonical lift \(\widetilde D\) has all minors zero, and any other lift is uniquely \(\widetilde D+\pi E\) for \(E\) a matrix over \(\bar S_r\). The determinant expansion modulo \(\pi^2\) shows that it suffices to impose all linearized 2-minors.

Write \(\ell=\min(m,3)\) and abbreviate \(\phi\) in \(\bar S_r\) by \(t\). For an off-diagonal position \((i,j)\), \(i\ne j\), the only equations in which its entry can occur are \(t^{a_v}E_{ij}=0\) for \(1\le v\le\ell,\ v\notin\{i,j\}\). Indeed any nonzero first-order cofactor of \(E_{ij}\) comes from another diagonal position with both indices disjoint, and in that minor the other first-order entries vanish. Thus this variable has \(q^{f\beta_{ij}}\) choices for
\[
\beta_{ij}=\min(\{a_v:1\le v\le\ell,\ v\notin\{i,j\}\}\cup\{r\}),
\]
with \(f=\deg\phi\). The diagonal perturbations \(z_i=E_{ii}\) satisfy
\[
t^{a_i}z_j+t^{a_j}z_i=0\quad (1\le i<j\le\ell).
\tag{2}
\]
There are \(q^{fr}\) choices for \(\ell=1\), and \(q^{f(r+a)}\) for \(\ell=2\) with exponents \(a\le b\). In the latter case choose \(z_1\) arbitrarily and \(z_2=-t^{b-a}z_1+u\) with \(u\in\operatorname{ann}(t^a)\).

When \(\ell=3\), use the first two equations to write \(z_2=-t^{b-a}z_1+u,\ z_3=-t^{c-a}z_1+v\) for \(u,v\in\operatorname{ann}(t^a)\). In the third equation, \(t^c u=t^b v=0\) because \(b,c\ge a\). Its remaining term is \(-2t^{b+c-a}z_1\). If the residue characteristic is two this is no constraint, otherwise it allows \(q^{f\min(r,b+c-a)}\) choices of \(z_1\). The diagonal count in either case is \(q^{f(2a+\eta)}\). For \(m=2\) the off-diagonal length sum is \(2r+a+b\); for \(m\ge3\) it is \(2(a+b+c)+(m-3)(2a+b)\); for \(m=1\) it is \(2r\). This gives the displayed value of \(D\) including zero pivots and all short sizes.

The free \(m\) long-block entries in (1) have \(q^{fms}\) choices, with \(d_i\) then determined by the chosen rows. This proves statement 2. For example at \(m=3,r=3,(a,b,c)=(2,2,2)\), the row-matrix exponent is 19 in characteristic two and 18 otherwise; the additional \(ms\) is the same. The equality of available lifts in the two characteristics is not being assumed.

## 4. Reduction of a small family to local nilpotent families

The commutative finite-dimensional algebra generated by the tuple and \(I\) decomposes into its Artinian local factors. The idempotent projectors split the module accordingly. Prove the assertion by induction on dimensions up to six, retaining each factor separately. No perfection assumption on \(k\) is needed.

Fix one factor \(C\) acting on a nonzero component \(V\), with residue field \(K=C/\mathfrak n\). If \(K=k\), subtract from each generator its scalar residue and reduce to the jointly nilpotent problem below. These scalars can be lifted individually and added back.

Otherwise take \(x\in C\) whose residue is not in \(k\), and let \(\phi\in k[X]\) be the monic irreducible equation of that residue, of degree \(f\ge2\). The action of \(x\) has only the primary \(\phi\) because \(\phi(x)\in\mathfrak n\) is nilpotent. Each cyclic block has dimension a positive multiple of \(f\). If there are at most two such blocks, statement 1 applied to the commuting anchor \(x\) proves the lift of the whole family. The only remaining possibility in dimension at most six is \(f=2,\dim V=6\) with three blocks all of length one. Then \(\phi(x)=0\), so \(k[x]\) is a field \(L\) of degree two, already embedded in \(C\), even if it is inseparable. Regard \(V\) and the whole original tuple as \(L\)-linear of dimension three. For a monic lift \(P\) of \(\phi\), the ring \(R_L=R[T]/P\) is free over \(R\) of rank two and surjects onto \(L\). Apply the induction hypothesis in dimension three over \(R_L\to L\). Restrict scalars in the free basis \(1,T\) and combine the components; the reductions are the original \(k\)-linear operators in the corresponding bases. Transport back as in §1. This construction does not infer descent of lifts through a nonlinear thickening, and does not require an inseparable coefficient-field section in a general local Artin algebra.

For the nilpotent problem over a field \(K\), let \(J\) denote the ideal of the generated algebra generated by the operators. Let \(V_i=J^iV/J^{i+1}V\) for \(0\le i<L\), where \(J^LV=0\) and all these layers are nonzero. The entire dimension is their sum. Each action raises the filtration by at least one, and in a vector-space splitting we may consider the corresponding strictly filtration-raising matrices. All constructions below take such an arbitrary local ring with residue field \(K\).

## 5. Loewy length at most three

For \(L\le2\), lift using the same filtration-raising zero blocks; all products of two nilpotent parts are zero. For \(L=3\), let \(U_i:V_0\to V_1\) and \(W_i:V_1\to V_2\) be the two immediately adjacent blocks. The top-to-bottom blocks \(V_0\to V_2\) are completely free because they do not enter any product. The only equations are \(W_i U_j=W_j U_i\).

If \(\dim V_0=1\), choose a change among the generators and a basis of \(V_1\) so that \(U_1,\ldots,U_b\) are the first \(b\) coordinate vectors, and the remaining \(U_i\) vanish. Here \(b\) is the dimension of their span, which need not be the whole middle grade for the algebra calculation. The columns \(W_i e_j\) for \(i,j\le b\) are symmetric in the two indices, and \(W_i e_j=0\) for \(i>b,j\le b\); other columns are free. Lift exactly with the same identities. If \(\dim V_2=1\), transpose all the maps and use the same proof with the grade order reversed. Transposing reverses products and therefore preserves pairwise commutation.

If \(\dim V_1=1\), the \(U_i\) are covectors and the \(W_i\) are vectors. If either entire family vanishes, take that whole family zero. Otherwise choose an \(i_0\) where both are nonzero: any \(U_i\ne0,W_j\ne0\) forces \(W_i\ne0,U_j\ne0\) by the nonzero outer product equation. Comparing every \(i\) with \(i_0\) shows \(U_i=\lambda_i U_{i_0}\) and \(W_i=\lambda_i W_{i_0}\) for a common coefficient \(\lambda_i\) (including zero for the zero pair). This is preserved by arbitrary lifts of the vectors and coefficients.

For \(n\le6\), the only remaining size triple is \((2,2,2)\). If a linear combination of the \(U_i\) is invertible, put this combination first by a generator change and choose \(U_1=I\). Then \(W_i=W_1U_i\) and the remaining equations are \(W_1[U_i,U_j]=0\). When \(W_1\) is invertible these are exact commutation of \(2\times2\) matrices. They have commuting lifts by statement 1 (their anchor can be scalar \(0\), with two blocks). When \(W_1=0\) everything lifts freely. In the rank-one case use changes of basis in \(V_2\) and in the common \(V_0=V_1\) to put \(W_1=\operatorname{diag}(1,0)\), preserving \(U_1=I\). For \(U_i=\left(\begin{smallmatrix}a_i&b_i\\c_i&d_i\end{smallmatrix}\right)\) the only equations are
\[
b_i c_j=b_j c_i,\qquad (a_i-d_i)b_j=(a_j-d_j)b_i .
\tag{3}
\]
If every \(b_i=0\) take them all zero; otherwise \(c_i\) and \(a_i-d_i\) are both proportional to \(b_i\) across the list. Lift these proportions exactly and take \(W_i=W_1U_i\).

If no combination of \(U_i\) is invertible, their linear span has rank at most one everywhere. A linear space of rank-one matrices has either a common image line or a common kernel hyperplane: write nonzero rank-one maps as \(u\otimes v\); two independent images and independent covectors would have rank-two sum. Fix a nonzero map; if both image-varied and covector-varied maps occur relative to it, their sum already has rank two. If all maps vanish the conclusion is trivial. A common image line in the nonzero case is impossible here because the \(U_i(V_0)\) together generate \(V_1=JV/J^2V\). A common kernel allows us to replace \(V_0\) in the two-step condition by its one-dimensional quotient, lift by the previous case, and keep the omitted column zero. Thus the \(L=3\) case is complete.

## 6. Loewy length at least four, and a long block with two singletons

Suppose \(L\ge4\). If both \(V_1\) and \(V_2\) have dimension at least two, the entire dimension bound forces \(L=4\) with layer dimensions \((1,2,2,1)\). Since \(V_0\) is one-dimensional, any vector lifting its basis is cyclic by nilpotence. The commutative generated algebra identifies with the module by action on this vector: the map is onto; an operator annihilating the cyclic vector annihilates the whole space because it commutes with the other operators. Its maximal ideal therefore has embedding dimension \(\dim V_1=2\). Two combinations of the original operators which give a basis modulo \(J^2\) generate this algebra: express the powers of \(J\) successively modulo the next power using products of those combinations, and terminate at the nilpotence bound. Lift the two commuting generators by §1 and recover the original family by evaluating its residue polynomials with arbitrary coefficient lifts.

If either \(V_1\) or \(V_2\) is one-dimensional, there is an operator in the linear span of the generators with nonzero cube. To see this, the graded products of three generators from \(V_0\) to \(V_3\) span the nonzero \(V_3\). Fix a vector of \(V_0\) and a functional on \(V_3\) for which the scalar trilinear product is nonzero. It is symmetric because the operators commute. It factors as \(\ell(x)B(y,z)\) after permuting arguments, by the one-dimensional intermediate grade. Any nonzero symmetric trilinear form with such a factorization is a nonzero scalar multiple of \(\ell(x)\ell(y)\ell(z)\): fix an \(x_0\) with \(\ell(x_0)=1\) and interchange arguments twice. Thus there is an \(x\) on which the scalar cubic is nonzero, over the given field including characteristic two. This proof does not polarize cubic powers by dividing by 6.

Choose this operator as an anchor. A Jordan block of size at least four leaves at most two remaining dimensions. There are at most two blocks in total unless the profile is \((4,1,1)\). Statement 1 handles the former case. We show next that a jointly nilpotent family commuting with a Jordan block \(J_s\) and at most two singletons also lifts for \(s\ge2\); only \(s=4\) is needed.

Use \(K[t]/t^s\oplus K^u\) for the anchor, with \(u\le2\). In this basis each operator has the form
\[
B_i=\begin{pmatrix} a_i(t)&t^{s-1}b_i\\c_i&D_i\end{pmatrix},\qquad
a_i(0)=0,\quad D_i\in M_u(K)\ \text{nilpotent}.
\tag{4}
\]
To justify the last conditions, the quotient of the endomorphism algebra by reduction to \(a(0)\) and \(D\) is the product \(K\times M_u(K)\): the cross coefficients in those two entries disappear modulo \(t\), since \(s\ge2\). Therefore nilpotence implies the two conditions shown. A direct product computation leaves these four systems:
\[
[D_i,D_j]=0,\qquad b_iD_j=b_jD_i,\qquad
D_i c_j=D_jc_i,\qquad b_i c_j=b_j c_i.
\tag{5}
\]
They are valid over the lifted ring if we keep \(a_i(0)=0\); all other coefficients of \(a_i(t)\) are free.

If the \(D_i\) all vanish, the remaining row/column pairs are mutually isotropic for the alternating pairing \(b_i c_j-b_j c_i\) on \(K^{2u}\). Any isotropic span has a basis extendible to a symplectic basis over the field. Such a basis lifts symplectically over the local ring: take arbitrary lifts, normalize the first pair by its unit pairing, then project the remaining vectors to their exact orthogonal complement using the two pairings, and iterate. The modifications preserve residues of the originally orthogonal vectors. The first members of the lifted pairs span an isotropic free space, and lifting the coefficients of each \(b_i,c_i\) in the original isotropic basis gives the required lift. The process works without dividing by 2.

Otherwise \(u=2\). Choose a nonzero \(D_i\); every commuting nilpotent \(2\times2\) matrix is a scalar multiple of this one, since its centralizer is the polynomial algebra of its size-two Jordan block. After a common basis change and generator change, \(D_1=J_2\) (upper off-diagonal 1) and \(D_i=0\) for \(i>1\). The second and third systems in (5) give \(b_i=(0,\beta_i)\), \(c_i=(\gamma_i,0)^t\) for \(i>1\). The last condition among these indices holds identically. For pairs with index 1 its only equation is \(b_{1,1}\gamma_i=c_{1,2}\beta_i\). If both coefficients vanish take them exactly zero; otherwise one is a unit when lifted, and the other coordinate is solved by the same proportionality. Lift \(D_1=J_2\) exactly. This proves the long-block claim and finishes statement 3 for \(n\le6\).

## 7. Scope

The result is a positive lifting guarantee, not a classification of all higher-dimensional commuting families. In particular it does not decide whether every triple of commuting matrices over \(\mathbb F_2\) lifts to \(\mathbb Z/4\mathbb Z\). The dimension-six bound is stated without an optimality claim. The proof uses no fixed matrix representation of a real-world system. Computations in the two accompanying scripts are exact finite checks of the formula and of the distinct low-grade mechanisms. They are not substitutes for the general proofs or claims of exhaustively enumerating dimension-six tuples.
