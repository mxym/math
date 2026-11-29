# Determinant-constrained lifts of surface words

Let \(S\twoheadrightarrow k\) be a commutative ring surjection onto a field of characteristic \(p>0\), with square-zero kernel \(\mathfrak i\). Let \(n\ge1\), \(g,m\ge0\), and \(N=2g+m\). Take an ordered product \(P\) of \(g\) commutator factors \(A_jB_jA_j^{-1}B_j^{-1}\) and \(m\) square factors \(X_i^2\), using independent matrix variables in all \(N\) positions. Positions may receive equal residue matrices. Given a residue tuple in \(\mathrm{GL}_n(k)\) with \(P=\bar\lambda I\), prescribe a unit lift \(\lambda\in S\) and a unit determinant lift \(\delta_Y\in S\) of \(\det Y\) for every listed generator \(Y\).

For \(a\in(k^\times)^p\) let \([a]=\hat b^p\), where \(b^p=a\) in \(k\) and \(\hat b\) is any lift. This is well defined and multiplicative because \(p\mathfrak i=0\), \(\mathfrak i^2=0\). Assume the prescribed residue units belong to \((k^\times)^p\), which holds over perfect \(k\) or for the identity relation with determinants one. Set \(\ell=\lambda/[\bar\lambda]-1\) and \(\eta_Y=\delta_Y/[\det Y]-1\) in \(\mathfrak i\).

Let \(\mathcal A\) be the space of matrices \(W\) with scalar shifts determined by
\[
  YWY^{-1}=W-\tau_Y I\quad(Y=A_j,B_j),\qquad
  X_i W X_i^{-1}=-W-u_i I .
\]
Write \(s(W)=(\tau,u)\) for the vector of these coefficients and \(T=s(\mathcal A)\) for its image. Define the nondegenerate bilinear pairing in the coefficient and determinant coordinates
\[
 \mathcal B(s,\eta)=
   \sum_{j=1}^g(\tau_{B_j}\eta_{A_j}-\tau_{A_j}\eta_{B_j})
      +\sum_{i=1}^m u_i\eta_{X_i}.
\]
Let \(\sigma=2_S\) if \(p=2\) and \(\nu_2(n)=1\), and \(\sigma=0\) otherwise. In the former case \(2_S\in\mathfrak i\).

**Theorem 1.** The residue tuple lifts with exactly the prescribed scalar word and determinants if and only if, for every \(W\in\mathcal A\),
\[
                  \ell\operatorname{tr}W+\mathcal B(s(W),\eta)
                         +\sigma\sum_i u_i(W)=0
                                  \quad\text{in }\mathfrak i .      \tag{1}
\]
In particular:
1. Every representation of a closed orientable surface group in \(\mathrm{SL}_n(k)\) lifts to \(\mathrm{SL}_n(S)\), at the same dimension.
2. For closed nonorientable surfaces, the same universal lift statement holds except when \(p=2\), \(2_S\ne0\), and \(n\equiv2\bmod 4\). In that exceptional setting every nonorientable genus has a nonlifting residue tuple. For an individual tuple, the exact failure condition is that \(T\) is a line with its binary direction having odd sum in the square positions. It is not a failure statement about every tuple in that dimension.

**Theorem 2.** If \(p=2\), or if \(m=0\), then the smallest \(\mathbb F_p\)-defined linear envelope of \(T\) has dimension at most \(\nu_p(n)\); in particular \(\dim_k T\le\min(N,\nu_p(n))\), and this bound is sharp. If \(p\) is odd and \(m>0\), project \(T\) to the commutator shifts and the square differences \(u_i-u_1\) for \(i>1\). Its envelope has dimension at most \(\nu_p(n)\), the kernel is the constant square direction, and \(\dim_k T\le\min(N,1+\nu_p(n))\), also sharp. The reduction of (1) to fixed-\(\ell\) affine determinant constraints is specified in §4.

For finite residue field and ideal dimension, the same mechanism also proves a representation-count equality for \(\mathrm{SL}_n(S)\) independent of the ring at fixed residue field and ideal dimension, a correction to Stasinski's cyclicity premise, and an exact distinction of Frobenius–Schur type profiles (§§6–8).

## 1. First-order equations and affine testers

For any initial general-linear lifts the normalized defects are \(D=\lambda^{-1}\widehat P-I\) and \(d_Y=\delta_Y^{-1}\det\widehat Y-1\), with entries in the ideal. Corrections change the defects by the derivative over \(k\). The linear system is solvable exactly when its defect pairs to zero with the annihilator of that derivative. For each tester we may choose convenient initial lifts independently; changing them adds a derivative image.

Write \(x=\delta A A^{-1},y=\delta B B^{-1}\) for one commutator factor \(C=ABA^{-1}B^{-1}\). Its right-trivialized derivative is
\[
       (\delta C) C^{-1}=(1-\operatorname{Ad}_{ABA^{-1}})x
                                  +(\operatorname{Ad}_A-\operatorname{Ad}_C)y.
                                                                    \tag{2}
\]
This follows by differentiating the four factors, including \(\delta(A^{-1})=-A^{-1}\delta A A^{-1}\). For a square factor the derivative is \((1+\operatorname{Ad}_X)x\). Determinant derivatives are \(\operatorname{tr}x\) or \(\operatorname{tr}y\). The word derivative sums these derivatives conjugated by the earlier products; at the scalar residue word this is also the derivative of \(D\).

Let \(W_j\) be the trace tester transported back by the earlier products to the factor under consideration. With coefficient \(a,b\) on the two determinants of a commutator, \(K=ABA^{-1}\), and \(W^G=GWG^{-1}\), (2) imposes
\[
         W_j-W_j^{K^{-1}}+aI=0,\qquad
         W_j^{A^{-1}}-W_j^{C^{-1}}+bI=0 .
\]
It follows that \(K\) and \(CA^{-1}=K(AB)^{-1}\) conjugate \(W_j\) up to additive scalars. Such conjugators form a subgroup and their translations add. Therefore \(AB,A,B\) also belong to this subgroup, \(C\) acts with zero shift, and the next transported tester remains \(W_j\). The coefficients are \(a=\tau_B\), \(b=-\tau_A\) with \(YW_jY^{-1}=W_j-\tau_Y I\). With coefficient \(u\) at a square, the equation is \(W_j+W_j^{X^{-1}}+uI=0\). Equivalently \(XW_jX^{-1}=-W_j-uI\), and \(X^2\) fixes \(W_j\). Thus the transported tester is unchanged also after a square. Starting with \(W\), these are exactly the claimed tester space and its coefficient vector. No restriction on the order of the different factors, except independence of their variables, has been used.

## 2. Convenient block lifts for one tester

Fix \(W\). Pass to a finite extension of the residue field splitting its eigenvalues, and use Jordan primary bases. Successive monic polynomial extensions give an injective finite free extension of coefficient rings, with ideal tensored by the residue field extension. This is valid for inseparable extensions, since the defining residue polynomials are monic irreducibles. An ideal-valued equality descends by injectivity, and a solution of the affine correction system descends by applying a \(k\)-linear map on the residue extension fixing \(1\). These operations assert no nonlinear descent.

If \(V_a\) is a primary space for \(W\), each commutator generator sends \(V_a\) to \(V_{a+\tau_Y}\) and intertwines the nilpotent parts. A square generator sends \(V_a\) to \(V_{-a-u_i}\) and anti-intertwines the nilpotent parts when \(p\) is odd: its map \(F\) satisfies \(FJ_a=-J_{-a-u_i}F\). In characteristic two this is again ordinary intertwining. Along any such primary permutations the chain types agree. Lift the nilpotent parts by standard Jordan shifts, with arbitrary lifts of the eigenvalues. For odd \(p\), a diagonal map with alternate signs on each target chain conjugates its standard shift to the negative shift, and has determinant \(\pm1\). Factoring it out reduces the anti-intertwiner to an ordinary intertwiner. Choose lifted block permutation matrices with these exact nilpotent intertwining or anti-intertwining properties.

For a chosen block map we can moreover prescribe its determinant to be the multiplicative lift of its residue determinant. Here are the details, including nonunit chain lengths. Between ordinary chains of lengths \(a,b\), a map in the polynomial model is determined by the image of \(1\) in \(t^{\max(b-a,0)}S'[t]/(t^b)\). It therefore lifts. For an invertible map between spaces of the same canonical nilpotent shape, let \(H_s\) be the matrix of constant coefficients between chains of length \(s\). Its determinant is \(\prod_s(\det H_s)^s\). Indeed, on the free quotient \(\ker J^j/\ker J^{j-1}\) the chains of length at least \(j\) give a basis. Ordering them by length, maps to shorter chains vanish on this quotient, so its diagonal blocks are the \(H_s\) for \(s\ge j\). Multiply the determinants over \(j\). Each \(H_s\) has a unit determinant and can be lifted with a prescribed determinant by modifying one column by a unit congruent to one, using only the free same-length coefficients. Adjoin \(p\)-th roots of the finitely many residue \(\det H_s\) if needed, using a further finite residue extension. Use their multiplicative lifts and the displayed determinant formula. In odd characteristic the alternating-sign factor has determinant equal to its own multiplicative lift, so the prescription works also for anti-intertwiners. The original parameter residue \(p\)-th roots were already in \(k\), so their multiplicative lifts remain unchanged by the extension.

## 3. The paired defect and the characteristic-two sign

Every factor of the word acts trivially on the set of primary spaces: translations commute, and a reflection or a characteristic-two translation squares to the identity. The full word also commutes with the lifted nilpotent shifts, since the sign is multiplied twice in a square. On each primary block of size \(d_a\), the determinant of the word is the product of the lifted block-map determinants and inverses encountered along the word. Multiplicativity and the scalar residue word give
\[
                       \det\widehat P_a=[\bar\lambda]^{d_a}.
\]
For \(D_a=\lambda^{-1}\widehat P_a-I\), with entries in the ideal, we have \(1+\operatorname{tr}D_a=\det(I+D_a)=(1+\ell)^{-d_a}=1-d_a\ell\). A nilpotent Jordan shift times a commuting map has trace zero, since the map preserves the split kernel filtration and the shift lowers it strictly. Thus \(\operatorname{tr}(\widehat W D)=-\ell\operatorname{tr}W\), with the trace on the right computed in \(k\).

The determinant of each full generator has also the sign \(\epsilon_Y\) of its permutation of the concatenated primary bases. For odd \(p\), the actual sign is the multiplicative lift of its residue, so \(d_Y=-\eta_Y\). For \(p=2\) all affine maps of the eigenvalues are translations. Their \(\mathbb F_2\)-span \(U\) has orbits of size \(|U|\) with constant primary dimension within each orbit. If \(|U|\ge4\), each nonzero translation acts by an even number of transpositions on every orbit, and the block permutation has sign \(+1\). If \(U=0\) the signs are also trivial. The only remaining case is \(|U|=2\): every nonzero shift has one common value, and its block permutation has sign \((-1)^{n/2}\); a zero shift has sign \(1\). Thus in characteristic two \(d_Y=(\epsilon_Y-1)-\eta_Y\). For each commutator pair the sign correction cancels:
\[
                  \tau_B(\epsilon_A-1)-\tau_A(\epsilon_B-1)=0.
\]
This is automatic if one shift is zero, and otherwise the shifts and signs agree. For a square the correction \(u_i(\epsilon_{X_i}-1)\) is \(-2_S u_i\) exactly in the possible odd-\(n/2\) branch, and zero otherwise. If \(|U|\ge4\) then \(4\mid n\), so in all characteristic-two branches the same expression is \(-\sigma u_i\). Therefore the exact paired defect for these convenient lifts, and hence for any initial lifts, is the negative of (1). This proves the criterion.

## 4. Dimension bounds and complete parameter forms

For \(p=2\) all the \(N\) coefficient coordinates are translations. For odd \(p\) and no square factors they are also translations. When odd \(p\) and \(m>0\), use the vector of commutator shifts and \(u_i-u_1\) for \(i>1\); products of two square generators induce these translations up to sign. The kernel of this projection on \(T\) is the constant square line, which is achieved by taking \(W\) scalar (as \(2\) is invertible).

For any of these translation-coordinate spaces, its minimal \(\mathbb F_p\)-defined envelope is obtained by imposing all \(\mathbb F_p\)-coordinate relations that hold identically. Over \(\bar k\) a generic point avoids all other such relations, a finite union of proper subspaces. If the envelope has dimension \(d\), the coordinate values at that point span a group of translations of order \(p^d\), acting on the eigenvalues of a corresponding \(W\). Such a \(W\) exists because the tester space and its projections are linear and commute with scalar extension. Translation orbits have equal primary dimensions within the orbit, so \(p^d\mid n\). This proves the asserted bounds.

For sharpness, use copies of the regular permutation space on \(\mathbb F_p^r\) where \(r\) is the smaller of \(\nu_p(n)\) and the number of available translation coordinates. For \(p=2\), assign basis translations to any \(r\) generator slots and identity elsewhere; translation squares and all commutators are the identity. For odd \(p\) and \(m=0\), use the same translations in commutator slots. If \(p\) is odd and \(m>0\), assign a translation to a selected commutator slot or put a basis offset into one of the reflections \(x\mapsto -x+a_i\) for \(i>1\), with \(a_1=0\). This realizes up to \(N-1\) independent translation coordinates. A diagonal tester whose values are a linear functional on \(\mathbb F_p^r\), plus a constant, gives all these shifts and, when \(m>0\) and \(p\) is odd, also the constant square line. All reflections square to the identity. Take \(n/p^r\) copies. Thus equality is achieved at the stated rank bounds.

There are the following exact parameter forms.

* **Translations only** (\(p=2\), or \(m=0\)). If \(T=0\), the criterion is just \(\ell\operatorname{tr}W=0\) on the ordinary centralizer; the determinant levels are unrestricted whenever that scalar level is allowed. If \(T\ne0\), the trace of a tester with a nonzero shift is the sum of the eigenvalues over full translation orbits with their primary multiplicities. A nontrivial finite \(\mathbb F_p\)-space has sum of elements zero, except a two-element space in characteristic two; then the sum is its nonzero element. As a result the trace vanishes unless \(p=2\) and \(n/2\) is odd. Adding an ordinary centralizer element to a tester with nonzero shift shows that the centralizer always has trace zero in this \(T\ne0\) case. Outside the exception every \(\ell\) is allowed and the determinant conditions are \(\mathcal B(T,\eta)=0\). In the exception the rational envelope has dimension at most one, hence \(T=kv\) for a unique nonzero binary direction \(v\). A tester with shift \(t v\) has trace \(t\) because \(n/2\) is odd. The only equation is
\[
                  \ell+\mathcal B(v,\eta)+2_S\sum_{i=1}^m v_{X_i}=0.                \tag{3}
\]
* **Odd \(p\) with at least one square.** Taking the trace of the reflection equation gives \(2\operatorname{tr}W=-n u_i\) for every square. If \(p\nmid n\), all commutator shifts and all square differences are zero by the envelope bound, while the constant square line is nonzero. The exact equation is \(n\ell=2\sum_i\eta_{X_i}\), the linearized determinant of the entire word. If \(p\mid n\), the tester trace is zero, so every \(\ell\) is allowed and the determinant conditions are \(\mathcal B(T,\eta)=0\).

In particular at every scalar level with a nonempty unrestricted general-linear lift fiber, the determinant image is an affine space of codimension \(\dim_k T\) per dimension of the ideal, because \(\mathcal B\) is nondegenerate on the coefficient versus determinant coordinates. For \(k=\mathbb F_q\) and \(h=\dim_k\mathfrak i<\infty\), every nonempty prescribed-determinant fiber contains
\[
                       q^{h((N-1)n^2-N+\dim_k\mathcal A)}
\]
tuples: the derivative has \(Nn^2\) inputs, \(n^2+N\) outputs, and annihilator of dimension \(\dim_k\mathcal A\). Counts are not taken modulo conjugacy. The empty word case has \(N=0,\bar\lambda=1\), tester space \(M_n(k)\), and the formula gives the single empty tuple precisely at \(\lambda=1\), as required.

## 5. Neutral surface consequences and low-dimensional controls

For the neutral first-order target \(\lambda=\delta_Y=1\), equation (1) is automatic except for the square term in (3); no perfection assumption is needed. If \(m=0\) that term is empty, proving the orientable assertion, including the empty word. For any \(m>0\) it fails precisely when \(p=2\), \(2_S\ne0\), \(n\equiv2\bmod4\), and the nonzero binary direction \(v\) has odd square parity. A counterexample in each exceptional dimension and for each \(m>0\) has the first square generator the permutation swapping two coordinate blocks of size \(n/2\) and all other generators the identity. Its residue determinant is one and its square is the identity. The diagonal tester zero on the first block and one on the second has shift \(1\) at that square and no other shift, so (3) requires \(2_S=0\). This is a residue \(\mathrm{SL}_n\) counterexample to simultaneous determinant-and-word lifting; the displayed permutation itself is an allowed general-linear lift, not a special-linear one.

Over \(\mathbb Z/4\to\mathbb F_2\), take a single commutator with residue \(A=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), \(B=I\). The tester \(W=\operatorname{diag}(0,1)\) has \(\tau_A=1,\tau_B=0,\operatorname{tr}W=1\). Thus the scalar target \(\lambda=-1\) cannot be reached with both determinants one, although as a general-linear lift it is obtained by taking the same \(A\) and \(B=\operatorname{diag}(1,-1)\). Likewise for word target one the determinant of \(B\) cannot be prescribed to be \(-1\). Over \(\mathbb Z/9\) the residue \(3\)-cycle permutation \(A\) and \(B=I\) have a shift-one tester with trace zero. The scalar commutator target \(\lambda=1+3c\) is attained with determinants one by taking \(B\) diagonal with entries \(\lambda^{-i}\) for \(i=0,1,2\) in cyclic order: \(\lambda^3=1\bmod9\).

The result covers one word of independent commutator and square factors. The surface-group statements use the usual products of only commutators or only squares. No higher-order lift, arbitrary other relations, other reductive groups, or imposition of element orders in a finite quotient of a surface group is claimed.

## 6. The exact translation quotient over finite fields

For a matrix \(W\in M_n(k)\), \(k=\mathbb F_q\), define
\[
          U(W)=\{a\in k: W+aI\text{ is similar over }k\text{ to }W\}.
\]
This is the additive subgroup of shifts preserving the elementary divisor multiplicities of \(W\), with all chain lengths included. For the \(\mathrm{SL}_n(k)\) centralizer of the class of \(W\) modulo scalar matrices, the shift map gives the split exact sequence
\[
  1\longrightarrow C_{\mathrm{SL}_n(k)}(W)
   \longrightarrow C_{\mathrm{SL}_n(k)}(W+kI)
   \longrightarrow U(W)\longrightarrow 0.                          \tag{8}
\]
In a rational canonical decomposition, represent each elementary divisor by \(k[t]/f(t)^s\), with the action of \(W\) given by \(t\). Label copies of each such block in order. For each \(a\in U(W)\), take the map from that block to the block with \(f(t-a)^s\) and the same copy label using \(h(t)\mapsto h(t-a)\). The target exists with the same multiplicity by the similarity assumption. These maps assemble into \(g_a\) satisfying \(g_a g_b=g_{a+b}\) and \(g_a W g_a^{-1}=W-aI\). Since \(g_a^p=I\), its determinant is a \(p\)-th root of one in the characteristic-\(p\) field and therefore one. Thus \(g_a\in\mathrm{SL}_n(k)\) and splits (8). This argument does not require \(W\) to have its eigenvalues in \(k\).

The quotient is elementary abelian with rank at most \(\min([k:\mathbb F_p],\nu_p(n))\): the first bound is containment in \(k^+\), and the second is the equal-size primary orbit argument from §4. Every rank in this range is attained by taking a diagonal \(W\) whose eigenvalues are the elements of a chosen additive subgroup, with equal multiplicity to make the total size \(n\). This also gives an exact correction to the claimed cyclic quotient in Stasinski's Lemma 4.1. For example, in \(k=\mathbb F_4\), take \(W=\operatorname{diag}(0,1,\omega,\omega+1)\). The translations by \(1\) and \(\omega\) of its labelled coordinates are distinct products of two transpositions and give two independent shifts inside \(\mathrm{SL}_4(k)\). The quotient is \(C_2^2\), not cyclic. The original proof inferred that all shifts belonged to the orbit of one chosen nonzero shift; such an inference need not hold when there are other orbits of that shift.

## 7. Character extensions and a proof of the representation-count equality

Let \(S\twoheadrightarrow k=\mathbb F_q\) be as in Theorem 1 and suppose \(h=\dim_k\mathfrak i<\infty\). Write \(G=\mathrm{SL}_n(S)\), \(G_0=\mathrm{SL}_n(k)\), and \(K=\ker(G\to G_0)\). The group reduction is surjective, since any general-linear lift of a special-linear matrix can have its first row multiplied by the inverse of its determinant, which is congruent to one. The kernel is the additive group of \(\mathfrak i\)-valued trace-zero matrices under \(I+Z\leftrightarrow Z\), by the square-zero determinant formula. Choose a basis of \(\mathfrak i\) over \(k\) and one nontrivial additive character \(\psi\) of \(k\). Every character of \(K\) has the form
\[
           \chi(I+Z)=\psi\left(\sum_{i=1}^h\operatorname{tr}(W_i Z_i)\right),
               \qquad Z=(Z_1,\ldots,Z_h),
\]
where the \(W_i\) are defined modulo scalar matrices. Indeed the trace pairing identifies the dual of the trace-zero matrix space with \(M_n(k)/kI\); applying the fixed \(\psi\) gives all additive characters because a nonzero \(k\)-linear functional is surjective onto \(k\). Put \(H=G_\chi\), the stabilizer of \(\chi\). Its residue is exactly the simultaneous affine centralizer of the classes \(W_1,\ldots,W_h\) in \(G_0\), by the same trace pairing and scalar linearity.

Take \(x\in K\cap[H,H]\). By the definition of a commutator subgroup, write it as the product of commutators of some pairs \(A_j',B_j'\in H\); inverses of commutators can be written by exchanging the pair. Their residues form a surface tuple, since \(x\) reduces to \(I\). For each \(W_i\), the residues have the affine translation shifts of a commutator generator, and all actual determinants are one. The paired-defect result of §3 applies to **these actual initial lifts**, since its value is independent of choices. With \(\lambda=\delta_Y=1\), the paired-defect result is zero. Therefore
\[
                            \operatorname{tr}(W_i(x-I))=0
                                \quad\text{in }\mathfrak i
\]
for each \(i\). In particular \(\chi(x)=1\). It follows that \(\chi\) factors through the image of \(K\) in the finite abelian group \(H/[H,H]\), and hence extends to a one-dimensional character of \(H\): every character of a subgroup of a finite abelian group extends to the full group, for instance by extending over cyclic generators using complex roots.

The orbits of \(\widehat K\) and their residue stabilizers are determined by \(k,n,h\) alone, as \(G_0\) acts diagonally on \(h\) copies of \(M_n(k)/kI\). For each orbit choose a representative \(\chi\). After twisting by an extension, the irreducible representations of \(H\) lying over \(\chi\) are exactly the inflations of irreducible representations of \(H/K\). Clifford induction gives the irreducible representations of \(G\) lying over that orbit, with dimensions multiplied by \([G:H]=[G_0:H/K]\). Consequently the number of irreducible complex representations of each dimension of \(\mathrm{SL}_n(S)\) is the same for **any two** square-zero residue extensions with the same \(k\) and the same finite \(h\). For \(h=1\) this gives the known conclusion of Stasinski's Theorem 5.3, with a proof of the needed stabilizer character extension that does not use the false cyclicity assumption. The argument proves that conclusion rather than contradicting it. For general \(h\), it applies also to a simultaneous stabilizer of several affine classes. No isomorphism of the finite groups or splitting of their reduction maps is claimed.

## 8. Frobenius–Schur types and the exceptional characteristic distinction

Suppose \(S,S'\) are two finite square-zero residue extensions with the same residue field \(k=\mathbb F_q\) and the same ideal dimension \(h\). For every complex irreducible representation of a finite group, write its Frobenius–Schur indicator as \(\nu\in\{1,0,-1\}\) and its degree as \(d\). The multiplicities by \((d,\nu)\) for \(\mathrm{SL}_n(S)\) and \(\mathrm{SL}_n(S')\) are identical except when \(p=2\), \(n\equiv2\bmod4\), and exactly one of \(2_S,2_{S'}\) is zero. In that case the multiplicity profiles are different.

Indeed, for every \(m\ge1\), count the tuples satisfying \(\prod_{i=1}^m X_i^2=I\) in these finite special-linear groups. At each residue tuple the zero/nonzero lift criterion of §5, and the size of a nonempty fiber in §4, are identical for the two rings except in the indicated characteristic distinction. In the distinction case the ring with \(2\ne0\) loses precisely the odd-square-parity residues; there is at least one such residue for every \(m\) by the displayed swap example. It therefore has a strictly smaller count for every \(m\ge1\). The group sizes are the same by the explicit reduction and kernel in §7.

For clarity the classical count for a finite group \(G\) is
\[
           \#\{(x_1,\ldots,x_m):x_1^2\cdots x_m^2=1\}
                        = |G|^{m-1}\sum_{\chi\in\operatorname{Irr}(G)}
                                                 \nu(\chi)^m \chi(1)^{2-m}.         \tag{9}
\]
One can see this by expanding the central function \(f(x)=\#\{y:y^2=x\}\) in irreducible characters. Its coefficient at \(\chi\) is the conjugate of the Frobenius–Schur indicator, which is real. Character orthogonality under convolution gives \(\chi*\chi=|G|\chi/\chi(1)\) and zero for distinct irreducibles; evaluate the \(m\)-fold convolution at the identity. The values \(1,0,-1\) follow also by taking the trace of the flip on the invariants in a tensor square: by irreducibility this invariant space has dimension zero or one, with the flip determining the sign.

By §7 the degree multiplicities already agree. For even \(m=2r\) with \(r\ge1\), (9) gives the moments of the per-degree totals of the \(+1\) and \(-1\) indicators, with distinct bases \(d^{-2}\) and weights \(d^2\). For odd \(m=2r+1\) it gives the moments of their differences, with the same bases and weights \(d\). A finite Vandermonde system in each parity recovers those totals and differences, and the known degree counts then recover indicator-zero multiplicities. This proves equality of the type profiles when the counts are equal. A single strict count difference when the group sizes agree rules out type-profile equality in the exceptional case. This distinction is not a statement about isomorphism of the groups.
