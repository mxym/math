# Component deformations and the length-two representation comparison

## 1. Statement

Let \(S\) be a finite commutative local ring with maximal ideal \(I\), \(I^2=0\), and finite residue field \(k\) of characteristic \(p\). Let \(\mathcal H/S\) be a smooth affine group scheme of finite type, with a normal open-and-closed reductive identity component \(\mathcal G\) (connected geometric fibres) and finite étale component quotient. Put \(R=\mathcal H_k(k)\), \(\mathfrak g=\operatorname{Lie}(\mathcal G_k)\), and \(K=\mathfrak g\otimes_k I\) additively. Smoothness gives
\[
                      1\longrightarrow K\longrightarrow\mathcal H(S)
                                \longrightarrow R\longrightarrow1.                 \tag{1}
\]
The comparison group is \(\mathcal H_k(k\oplus I)\), where the ring on the right is the split square-zero ring. It gives the split extension of \(R\) by the same module \(K\). For a kernel character \(\chi\) write \(R_\chi\) for its stabilizer in \(R\).

**Theorem.** After finite local étale base extension to \(S'\) with residue field \(k'\), one may choose a split pinning of \(\mathcal G_{S'}\), identify the component quotient with a constant finite group \(\Delta\), and write the multiplication of \(\mathcal H_{S'}\) in component coordinates as
\[
  (g,\delta)(h,\epsilon)
     =\big(g\rho_\delta(h)t_{\delta,\epsilon},\delta\epsilon\big),
  \qquad
  \rho_\delta=\operatorname{Int}(a_\delta)\circ\delta^{\rm pin},                     \tag{2}
\]
where \(a_\delta\in T_{\mathrm{ad}}(S')\) and \(t_{\delta,\epsilon}\in T(S')\). Here \(T\) is the pinned maximal split torus, \(T_{\mathrm{ad}}\) its image in the adjoint quotient, and the pinned actions are induced by a homomorphism from \(\Delta\) to the based root-datum automorphisms. Write
\[
    a_\delta=a^0_\delta(1+A_\delta),\qquad
    t_{\delta,\epsilon}=t^0_{\delta,\epsilon}(1+D_{\delta,\epsilon}),               \tag{3}
\]
using the multiplicative residue sections of the split tori. The superscript \(0\) denotes the multiplicative lift of the torus residue, not a chosen additive section of \(S'\).

1. The data \((a^0,t^0)\) define a group scheme \(\mathcal H^0\) with the same residue group and residue kernel module. **Every** character of \(K'=\mathfrak g_{k'}\otimes_{k'} I'\) extends to its inertia in \(\mathcal H^0(S')\), where \(I'=I\otimes_k k'\). This includes arbitrary pinned semidirect products and does not require that \(\Delta\), or the extension by \(\Delta\) in the residue group, be prime to \(p\) or split.
2. In the coordinates of (2), put \(x=(g,\delta)\), \(y=(h,\epsilon)\) for residue points and \(u=\overline{\rho_\delta}(h)\). The additive function
\[
   b(x,y)=\operatorname{Ad}(g)
        \big(\partial_u(A_\delta)+\operatorname{Ad}(u)D_{\delta,\epsilon}\big)       \tag{4}
\]
is a two-cocycle for the actual residue action. Here \(\partial_u(A)\) is the first-order group element contributed by applying the adjoint-torus automorphism \(1+A\) to a lift of \(u\), then multiplying by the inverse of that lift on the right. It is well-defined even when the adjoint torus directions do not lift through \(\operatorname{Lie}(T)\).
3. Extend \(\chi\) by any \(k\)-linear trace contraction of \(K'\) to \(K\) which is the identity on \(K\), obtaining \(\chi'\). Then the original extension obstruction of \(\chi\) is exactly
\[
     [\chi'\circ b|_{R_\chi\times R_\chi}]
                      \quad\text{in }H^2(R_\chi,\mathbb C^\times).                 \tag{5}
\]
In particular the complex irreducible-degree multisets are the same as for the split square-zero ring **if and only if** (5) vanishes for every \(\chi\). Surjectivity of the differential from \(T\) to \(T_{\mathrm{ad}}\) permits removing all \(A_\delta\) by congruence changes of component representatives. Only a central component two-cocycle then remains; it vanishes automatically if the connected group's centre is étale.

The last criterion uses cohomology of the finite inertia groups, not merely cohomology of the abstract component quotient. It is choice-independent in (5), even though the coordinate cocycle (4) and its reference model use choices. This is a length-two representation theorem, not an identification of ordinary character tables.

## 2. Component coordinates and first-order deformations

By finite local étale extension the connected reductive group becomes split and the finite étale quotient becomes constant. Every component over an algebraic closure of the finite field has a point, so after further finite extension we can lift one point per component by smoothness. Its conjugation on \(\mathcal G\) takes the chosen pair \((T,B)\) to another torus--Borel pair. The scheme of transporters of such pairs is a torsor under the split maximal torus on the source side: geometrically the pairs are conjugate and an element of the connected group normalizing the pair belongs to the torus. Equivalently the functor of pairs is the smooth quotient \(\mathcal G/T\) in this split case. Thus, after allowing a finite residue extension making all residue transporters rational, we can lift the requisite transporters and make the component representatives \(s_\delta\) normalize \((T,B)\). Fix \(s_1=1\).

The pinned decomposition of \(\operatorname{Aut}(\mathcal G)\) is \(\mathcal G_{\rm ad}\rtimes\operatorname{Aut}(\text{based root datum})\) as group functors (Conrad, Theorem 7.1.9(3)). Since conjugation by \(s_\delta\) preserves the pair, its inner factor is in \(T_{\rm ad}\). Since \(s_\delta s_\epsilon s_{\delta\epsilon}^{-1}\) normalizes the pair and belongs to \(\mathcal G\), it is in \(T\). Write it \(t_{\delta,\epsilon}\). The outer factors are a homomorphism, since products differ only by inner automorphisms. Writing \(q:T\to T_{\rm ad}\) for the quotient map, the two compatibility identities are
\[
 \begin{split}
    a_\delta\,\delta(a_\epsilon)&=q(t_{\delta,\epsilon})a_{\delta\epsilon},\\
    t_{\delta,\epsilon}t_{\delta\epsilon,\gamma}
       &=\delta(t_{\epsilon,\gamma})t_{\delta,\epsilon\gamma}.                   \tag{6}
 \end{split}
\]
In the second line \(\rho_\delta\) acts on \(T\) as \(\delta^{\rm pin}\); the inner torus has trivial conjugation on the torus. These identities are obtained by comparing conjugations and the two bracketings of \(s_\delta s_\epsilon s_\gamma\), respectively. Conversely they give an associative law (2) on the disjoint union of copies of \(\mathcal G\); identity and inverses follow from the normalized identities. This argument uses the adjoint group scheme to act on \(\mathcal G\); it does not require \(T(S')\to T_{\rm ad}(S')\) to be onto.

For a split torus over \(S'\) there is a unique multiplicative section of reduction whose image has exponent dividing \(|k'|-1\). It is obtained on each coordinate by the unique lift of each \((|k'|-1)\)-st root of unity with specified residue. This description makes it natural for torus morphisms and compatible with further finite local étale extension. Consequently the Teichmüller factors in (3) satisfy (6) separately. They define \(\mathcal H^0\), over \(S'\) only if that is where these coordinates were chosen. Its reduction is identical, not merely abstractly isomorphic in cardinality, to the reduction of (2); the matching \(\mathcal G\)-coordinates also identify the kernels and their action.

There is a useful exact description of the remaining component data in this *fixed marked chart*. Write \(d=dq\otimes I'\) for the map between the two torus kernel modules, write \(\mathrm d_\Delta\) for the ordinary additive group-cochain differential, and use the \(\Delta\)-actions from the pinned action on each torus. The normalized pairs in (3) are exactly the solutions to
\[
                        \mathrm d_\Delta A=d D,\qquad
                        \mathrm d_\Delta D=0.                                   \tag{7}
\]
Indeed (6) splits into the multiplicative part and (7) and is sufficient. Replacing the component lifts by \((1+C_\delta)s_\delta\), \(C_\delta\in\mathfrak t\otimes I'\), changes the pair by
\[
                   (A,D)\longmapsto(A+d C,\ D+\mathrm d_\Delta C).               \tag{8}
\]
These are exactly the changes of pair-normalizing representatives with the same residues in the marked chart. Neither (7) nor (8) classifies changes of pinning, residue marking, or descent data. When \(d\) is onto, choose \(C\) to make \(A=0\). Then \(D\) is a cocycle in \(\ker d=\operatorname{Lie}(Z(\mathcal G_{k'}))\otimes I'\). Further changes keeping \(A=0\) give exactly its central cochain coboundaries. A smooth centre makes the torus quotient smooth, hence \(d\) onto. An étale centre also makes the kernel zero.

## 3. The finite-group test

For a tuple of independently varied operands in a product of commutators with neutral residue, the first-order differential \(D_{\rm word}\) is a \(k\)-linear map from copies of \(\mathfrak g\) to \(\mathfrak g\). The possible changes of the lift defect in \(K\) are exactly \(\operatorname{im}D_{\rm word}\otimes I\). A \(k\)-linear covector \(\xi\) annihilates \(D_{\rm word}\) if and only if all residue operands fix \(\xi\), so its \(I\)-valued pairing with the defect is independent of the chosen lifts. For one commutator \(c=xyx^{-1}y^{-1}\) the coefficients on the left corrections are
\[
                 1-\operatorname{Ad}(xyx^{-1}),\qquad
                               \operatorname{Ad}x-\operatorname{Ad}c .
\]
If \(\xi\) annihilates the first, it is fixed by \(xyx^{-1}\), and the second then gives \(\xi\circ\operatorname{Ad}x=\xi\circ\operatorname{Ad}(y^{-1})\). Thus it is fixed by \(xy\), and then by both \(x,y\). In a product each coefficient pair is conjugated by the preceding residue product. The same conclusion follows by induction because a covector fixed by earlier operands is fixed by the preceding product. Nothing in this reasoning requires connectedness.

It suffices for inertia extension to show the tester pairing vanishes whenever all operands lie in a finite \(p\)-subgroup fixing the tester. Indeed, write any character of \(K\) using a basis of \(I\) and nondegeneracy of the finite-field trace, hence as a tuple of \(k\)-linear covectors. Any finite subgroup fixing the character fixes every one of the covectors. In the inverse image of a Sylow \(p\)-subgroup \(Q\) of the inertia quotient, the character kills the intersection of \(K\) with the derived subgroup by the tester result. It extends to this inverse image by extension from a subgroup of a finite abelianization. Inducing this one-dimensional representation to the full inertia and taking determinant restricts to the \([R_\chi:Q]\)-th power of \(\chi\) on \(K\). The index is prime to \(p\), and \(K\) has exponent dividing \(p\); take an inverse power of this index modulo \(p\). Conversely if every character extends, apply their one-dimensional extensions to the commutator word for all additive characters composed with all invariant testers. All such pairings are zero. The annihilator description then gives neutral lifting on every residue tuple, not just on Sylow tuples.

For such tester calculations geometric conjugations can be made after finite field extensions, and the conjugating elements lift by smoothness. The new ideal is \(I\otimes_k k'\), so pairing zero descends. One may equally descend the statement that the defect lies in the image of a linear map. One need not descend a specific solution or a specific torus factor.

## 4. Reference groups in the nonclosed case

We prove the tester claim for all groups of form (2) with Teichmüller data, by induction on the semisimple rank of \(\mathcal G\). In rank zero the whole connected subgroup is \(T\); the Teichmüller torus points and the chosen component points give a section of the full finite residue group by (2). The section works even when the extension of \(T(k')\) by \(\Delta\) does not split. Allow further finite extension as in §3.

If the \(\mathcal G_{\bar k'}\)-orbit of \(\xi\) is not closed, take the finite union \(Y\) of all component translates of the unique connected closed orbit in its closure. This union is closed and invariant under the whole disconnected residue group. Every connected orbit in the union has strictly smaller dimension than the original, so \(\xi\notin Y\). Affine Hilbert--Mumford for the connected group gives a cocharacter taking \(\xi\) to \(Y\) in the limit. Apply Bate--Martin--Röhrle--Tange, Theorem 4.5(i),(iv), to the singleton \(\{\xi\}\) with this closed target, for the entire disconnected group. The theorem gives such a cocharacter \(\lambda\) whose Richardson parabolic contains the **whole** geometric stabilizer on points. All choices can be made after finite extension. Conjugate \(\lambda\) into the chosen \(T\) and make it dominant for the fixed ambient Borel. This can be done by the connected group, conjugating \(\xi\) and the operands as well. The dual values of \(\xi\) have only nonnegative \(\lambda\)-weight, so it kills all strictly positive \(\lambda\)-weight spaces of \(\mathfrak g\), which form \(\operatorname{Lie}(U_\lambda)\) for the connected unipotent radical. The connected Levi is proper: a cocharacter central in \(\mathcal G\) acts trivially on \(\mathfrak g^*\) and cannot give this degeneration.

We check the disconnected parabolic exactly. Its limit projection has kernel \(U_\lambda\) and image the centralizer of \(\lambda\) (Bate--Martin--Röhrle--Tange, Definition 2.1 and the following paragraph). If the parabolic meets component \(\delta\), its projection gives an element \(l s_\delta\) centralizing \(\lambda\), with \(l\in\mathcal G\). Thus \(\delta(\lambda)\) and \(\lambda\) are conjugate by the connected group, as cocharacters of \(T\). They are Weyl conjugate and both dominant, because the pinned action preserves the ambient simple roots. The unique dominant representative of a Weyl orbit gives \(\delta(\lambda)=\lambda\), also in its central coordinates. Conversely for such a \(\delta\) the chosen \(s_\delta\) centralizes \(\lambda\) by (2). Hence the parabolic is the union of \(P_\lambda(\mathcal G)s_\delta\) for \(\delta\) in the subgroup \(\Delta_\lambda\) fixing \(\lambda\); its Levi uses \(L_\lambda(\mathcal G)s_\delta\).

Over the thick ring the corresponding connected parabolic and Levi exist using the same split \(T\)-cocharacter. They are stable under these component automorphisms, and multiplication uses the unchanged torus factors. Because \(\lambda\) is dominant, the simple roots of the connected Levi are the ambient simple roots of weight zero. This induces its pinning, and each retained component acts on it by a pinned automorphism and the image of \(a^0_\delta\) in the adjoint torus of the Levi. More precisely, restriction of the ambient inner-torus automorphisms induces \(T_{\rm ad}\to T_{L,\rm ad}\) by restricting the root-character lattice to the subgroup generated by the Levi roots; it sends Teichmüller points to Teichmüller points. The factor set \(t^0\) remains in the same \(T\). Thus the actual thick-ring disconnected Levi is a group of the reference form, with strictly smaller connected semisimple rank.

All operands lie in the residual parabolic and their projections give a neutral word in the Levi. By induction and the equivalence of §3 choose lifts with the Levi word exactly one. Multiply them by arbitrary lifts of their unipotent factors into the actual unipotent radical. The full word now lies in its congruence kernel, which \(\xi\) kills. This proves the tester claim in the nonclosed case.

## 5. Reference groups in the closed case

For a closed connected coadjoint orbit use a toral representative for the fixed split \(T\) after conjugating by the connected group (Spice--Tsai, Theorem 1.1(i); also the earlier Borel lemma followed by a toral limit). A toral covector kills every ambient root space. Its stabilizer inside the connected group is smooth, with reductive identity component \(J\) containing \(T\) and having roots
\[
                   \Psi=\{\alpha\in\Phi:\xi(h_\alpha)=0\},
                             \quad h_\alpha=d\alpha^\vee(1).
\]
Recall the structural reason. The only positive multiple of a root which is a dual weight is that root, so the action of its root group on a toral covector adds only the linear coefficient \(\pm t\,\xi(h_\alpha)\) in that root weight. The same equations determine the tangent stabilizer. The product of the indicated negative groups, \(T\), and positive groups in the ambient big cell lies in the stabilizer with that full tangent dimension, proving smoothness. In either of the opposite ambient Borels, taking a lowest-height nonfixing factor in ordered positive coordinates shows the intersection consists precisely of \(T\) and the corresponding fixing root groups. These connected solvable groups are opposite Borels of the identity stabilizer: a larger connected solvable group containing one would lie in an ambient Borel with the same positivity on \(\Psi\), so has no additional root coordinates. Their intersection is \(T\), excluding a nontrivial unipotent radical. Here \(\Psi\) need not be additively closed within \(\Phi\).

The finite \(p\)-group fixing the tester normalizes \(J\), even when its elements are in external components. Over a sufficiently large finite residue extension it acts on the Borels of the split group \(J\). The number of rational Borels is the sum of the finite-field sizes of its Bruhat cells, hence is \(1\) modulo \(p\), so some Borel is fixed. By an element of \(J\) conjugate it to the specific Borel whose roots \(\Psi^+\) are positive in the **already fixed ambient pinning**. This changes neither the toral tester nor the component coordinate system of the reference model. Each operand is then
\[
                                u\,t\,\bar n_w\bar s_\delta                      \tag{9}
\]
with \(u\) in the unipotent radical of this Borel of \(J\), \(t\in T\), and \(w\delta\) in the ambient extended Weyl group \(W\rtimes\Delta\) fixing \(\xi\) and permuting \(\Psi^+\). Indeed its conjugate torus inside the selected Borel is conjugate back by the unipotent radical. The operand after this adjustment normalizes \(T\), so its connected coordinate is in the connected normalizer. On the torus it acts as \(w\delta\). Any of the usual pinned Tits representatives \(n_w\) can be used.

Let \(\Omega\) be the ambient roots which are positive nonzero integral combinations of roots in \(\Psi^+\). This set is in the positive ambient system, is stable under each \(w\delta\) above, and is closed under all positive root combinations occurring in integral Chevalley commutators. Its ordered root-group product is a true smooth unipotent subgroup \(\mathcal U_\Omega\) in the actual thick ring; it contains suitable lifts of the \(u\) in (9), without any assertion that the reductive stabilizer itself lifts. The tester kills \(\operatorname{Lie}(\mathcal U_\Omega)\) since it is toral. Every \(n_ws_\delta\) in (9) and every torus element normalize \(\mathcal U_\Omega\): their action permutes its roots and rescales the root parameters by units.

We now compute the normalizer multiplication, allowing \(a^0_\delta\ne1\) and \(t^0_{\delta,\epsilon}\ne1\). The pinned action sends \(n_v\) exactly to \(n_{\delta v\delta^{-1}}\): apply it to the simple rank-one representatives in a reduced word. Conjugating a simple such representative by \(a^0_\delta\) changes it by a factor in the Teichmüller torus. In rank one the formula is
\[
        x_\alpha(c)x_{-\alpha}(-c^{-1})x_\alpha(c)
                         =\alpha^\vee(c)n_{s_\alpha},
               \qquad c=\alpha(a^0_\delta);
\]
\(c\) and thus its coroot value are multiplicative lifts. Multiplying a reduced word gives the same conclusion for any \(n_v\), since the Weyl action preserves the multiplicative section. The component factor \(t^0_{\delta,\epsilon}\), when moved to the torus side, is likewise in that section. Modulo the Teichmüller torus the remaining additional factor in \((n_ws_\delta)(n_vs_\epsilon)\) is **only** the ordinary Tits sign in \(n_w n_{\delta v\delta^{-1}}\). This torus calculation uses characters of \(T_{\rm ad}\), not a lift of \(a^0_\delta\) to \(T\).

At odd \(p\) signs are multiplicative lifts, so the resulting normalizer subgroup with these extended Weyl elements has normal forms \(t_0n_ws_\delta\) and maps injectively to its residue. At \(p=2\) let \(T_\pm\) be the subgroup generated by the coroots of \(-1\) (possibly trivial). It is a congruence subgroup. For any additive character of \(I'\) compose with the toral covector to get a character \(\vartheta\) of the torus kernel; define \(m(\alpha)\in\{0,1\}\) by \(\vartheta(\alpha^\vee(-1))=(-1)^{m(\alpha)}\). Since the Lie input of that sign is \(-2_{S'}h_\alpha\), the weights are invariant under sign and under any extended Weyl element fixing \(\xi\).

For \(x=w\delta\) put \(L_m(x)=L_m(w)\), where
\[
          L_m(w)=\sum_{\gamma\in\Phi^+,\ w^{-1}\gamma<0}m(\gamma).
\]
If \(x=w\delta\), \(y=v\epsilon\) fix \(\xi\) and preserve \(\Psi^+\), the Tits sign factor \(c(x,y)\) above satisfies
\[
                       \vartheta(c(x,y))=i^{\,L_m(x)+L_m(y)-L_m(xy)}.             \tag{10}
\]
For clarity, take the left inversion roots \(\gamma_i\) of a reduced word for \(v\). After applying \(\delta\), they are the corresponding positive roots \(\delta\gamma_i\). Appending that word after \(w\) increases or decreases the current left weighted inversion length by \(m(w\delta\gamma_i)=m(\gamma_i)\) according as \(w\delta\gamma_i\) is positive or negative. The equality uses invariance under the *one full element* \(w\delta\); it does not require either factor, or the intermediate prefixes, to fix the tester. Each negative step inserts one sign of that root by the integral decreasing-length Tits rule. The total weight of negative steps is exactly half of the exponent in (10), as required. These are ambient inversion roots; no assumption on the ambient length of a reduced word for the root system of \(J\) is needed.

The lifted normalizer subgroup has unique normal forms \(t_0z n_w s_\delta\) with \(z\in T_\pm\) and \(x=w\delta\) in the extended Weyl subgroup preserving the specified data. Closure follows from the calculated product, actions on both torus subgroups, and inverses (use the \(x^{-1}\) form and correct its torus factors). Uniqueness follows first from the component and Weyl classes, then from the residue torus and the disjoint congruence factors. Equation (10) now gives an ordinary one-dimensional character \(t_0z n_ws_\delta\mapsto\vartheta(z)i^{L_m(x)}\): the moving \(z\) is acted on by \(x\), which preserves \(\vartheta\), and the character of the resulting sign supplies exactly the difference of the lengths. The character is not generally a splitting of the signed normalizer extension.

Lift the operands using (9) with \(\mathcal U_\Omega\) and these normalizer factors. Move the unipotent factors to the left; the intersection with the lifted normalizer is trivial, since an intersection element belongs to the identity component and to the intersection of the positive unipotent with \(N_{\mathcal G}(T)\). The latter is trivial by the actual split Borel decomposition. The same holds in the residue. Thus the normalizer part of a neutral commutator product is a commutator product in the lifted normalizer with residue one. In odd characteristic it is one. At two it is in \(T_\pm\) and every character just constructed kills it, so its \(I'\)-valued tester pairing is zero. The unipotent part is a congruence element of \(\mathcal U_\Omega\) and has zero pairing as well. This proves the reference theorem for all ranks and completes the proof of part 1.

## 6. Computing the obstruction from component data

For any lift \(\tilde u\) of \(u\), the product \(\operatorname{Int}(1+A)(\tilde u)\tilde u^{-1}\) has residue one. It is independent of changing \(\tilde u\) inside its kernel coset: the automorphism \(1+A\) induces the identity on the first-order kernel, and that kernel is abelian. It is additive in \(A\) since the adjoint torus congruence group is additive and its conjugation action on the kernel is trivial. This defines \(\partial_u\) in (4). If \(A=d C\), the actual lift \(1+C\) exists in \(T\) and
\[
                         \partial_u(d C)=C-\operatorname{Ad}(u)C.                \tag{11}
\]

The underlying sets of \(\mathcal H(S')\) and \(\mathcal H^0(S')\) are identified by their \(\mathcal G(S')\)-coordinates and component labels. Choose identical set sections of the common residue group into these two sets. They have the same residue action on \(K'\). Multiplying the lifts of \(x,y\) in the deformed law rather than the reference law replaces the connected product \(g\,\rho_\delta^0(h)t^0_{\delta,\epsilon}\) by \(g\,\operatorname{Int}(1+A_\delta)(\rho_\delta^0(h))t^0_{\delta,\epsilon}(1+D_{\delta,\epsilon})\), with arbitrary lifts for \(g,h\). Taking the quotient of these products on the left of the reference product gives exactly \(1+b(x,y)\): toral \(t^0_{\delta,\epsilon}\) fixes \(D_{\delta,\epsilon}\), and moving \(D\) past \(\rho^0_\delta(h)\) and \(g\) supplies the two adjoint factors in (4). Therefore \(b\) is the difference of the two left-kernel extension cocycles. It is itself a twisted additive two-cocycle, independent of the chosen common section. As a check on (8), it changes by \(\mathrm d c\) for the one-cochain \(c(g,\delta)=\operatorname{Ad}(g)C_\delta\). This follows directly from (11); the toral factor \(\bar t_{\delta,\epsilon}\) fixes \(C_{\delta\epsilon}\). In particular different congruence choices of marked representatives give the same class.

For a kernel character \(\chi\) of the original group choose \(\omega\in k'\) with \(\operatorname{Tr}_{k'/k}\omega=1\). Contraction with \(x\mapsto\operatorname{Tr}_{k'/k}(\omega x)\) on the scalar extension \(K'\) is the identity on \(K\) and is equivariant for the original residue group \(R\) acting on the base-changed module. Define \(\chi'\) by this contraction. Its inertia in \(R'=\mathcal H_{k'}(k')\) contains the original \(R_\chi\); there is no assumption that all of \(R'\) fixes \(\chi'\). Part 1 kills the reference cocycle after applying \(\chi'\), on the full inertia and hence on \(R_\chi\). The deformed cocycle restricted to \(R_\chi\) can be calculated using original lifts inserted into \(\mathcal H(S')\); its values are in the original kernel, where \(\chi'\) agrees with \(\chi\). Comparing those lifts with the common set section changes the pushed cocycle only by a coboundary. This proves (5) for the original group, even if the original component quotient was not constant.

For completeness, with left-kernel cocycles and an invariant character, the extension of that character is equivalent to the pushed cocycle being a coboundary: assign its chosen scalar on each section lift, and multiplicativity is exactly the coboundary equation. With a nontrivial class, the relevant twisted group algebra of \(R_\chi\) has no one-dimensional modules. The Clifford correspondence over a kernel orbit gives projective modules of \(R_\chi\) with this multiplier or its inverse according to convention, and multiplies their dimensions by \([R:R_\chi]\). If all classes vanish, ordinary irreducibles of the inertia quotient give the same degrees as the split ring, orbit by orbit. Conversely take the smallest orbit size \(m\) among nontrivial classes. All smaller-orbit contributions already agree; each nontrivial class at size \(m\) contributes no degree \(m\), instead of at least one for the split ring. Larger orbits cannot contribute degree \(m\). Therefore the total degree multisets differ. This proves the necessity for total degree counts, not merely a failure of an orbit-by-orbit bijection.

There are two additional useful automatic cases. If the actual residue quotient \(R/(R\cap\mathcal G_k(k))\) has order prime to \(p\), the Sylow testers in §3 are all in the connected part; the connected theorem, or the \(\Delta=1\) case proved here, settles the original model without normalizing representatives. Also, if a presentation (2) with split tori and constant components already exists over \(\mathbb Z\), all its indicated torus coordinates are signs. At any odd residue characteristic they are multiplicative lifts, so its reductions over all square-zero local rings satisfy the comparison. This latter conclusion is for a pair-normalized integral presentation, not an assertion that every integral disconnected model has one.

## 7. Sharp examples and the distinction between the two classes

**Infinitesimal adjoint action without a central component cocycle.** Over \(\mathbb Z\) take
\[
         \mathcal H=\mathrm{SL}_2\rtimes C_2,\qquad
          sgs^{-1}=\operatorname{diag}(-1,1)g\operatorname{diag}(-1,1)^{-1}.
\]
The representative has square one and all \(D\) vanish. Over \(\mathbb Z/4\) the action reduces to the identity on \(\mathrm{SL}_2(\mathbb F_2)\). In \(\mathfrak{sl}_2(\mathbb F_2)\) let \(h=\operatorname{diag}(1,-1)\) (the identity matrix in this characteristic) and \(e=E_{12}, f=E_{21}\), and let \(\xi(h)=\xi(e)=\xi(f)=1\). The upper root generator sends \(f\) to \(f+h+e\) and the lower sends \(e\) to \(e+h+f\); they fix \(\xi\), and invariance gives exactly the two covectors \(0,\xi\). The component acts trivially on the residue, so this is the full invariant character list. For
\[
                    n=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
            \qquad [s,n]=-1 \quad\text{in }\mathrm{SL}_2(\mathbb Z/4).
\]
The central matrix \(-1\) corresponds to \(h\) in the first-order kernel and is detected by \(\xi\). Thus the nonzero invariant character does not extend. The residue group is \(S_3\times C_2\) with four linear characters, so exactly four linear characters occur over \(\mathbb Z/4\); over \(\mathbb F_2[\varepsilon]/\varepsilon^2\) the action of the component is actually trivial and the split law yields eight. The same single integral group scheme therefore violates the comparison. The adjoint torus defect need not be removable: for \(\mathrm{SL}_2\) the torus quotient map is the squaring map on the standard torus coordinate, whose differential is zero at two.

**Central component cocycle without any adjoint action.** Let the identity component be \(\mathbb G_m\), and \(\Delta=C_p^2\) with trivial action. Over \(\mathbb Z/p^2\) use the normalized cocycle \(t_{\delta,\epsilon}=(1+p)^{\delta_1\epsilon_2}\). It is bilinear in the component coordinates modulo \(p\), since \(1+p\) has order \(p\). The residue law is split, the entire adjoint action vanishes, and the commutator of the two component generators is \(1+p\). Hence the derived subgroup is exactly the size-\(p\) kernel. The two groups of points have respectively \(p^2(p-1)\) and \(p^3(p-1)\) linear characters, the latter being the abelian split group. At \(p=2\) this example also comes from a single integral group scheme by using \((-1)^{\delta_1\epsilon_2}\) over \(\mathbb Z\). Thus a smooth centre permits removal of the adjoint data but does not make the central obstruction harmless.

**The additive deformation need not vanish.** In the normalizer of the split torus in \(\mathrm{SL}_2\), the outside component acts on the torus by inversion and its representative squares to \(-1\). At \(S=\mathbb Z/4\), \(R=C_2\), \(K=C_2\), and the original group of points is \(C_4\), while the split group is \(C_2^2\). The additive class \(b\) is nonzero: no outside element has order two. But each pushed complex-valued class is zero, by taking a fourth root phase for the detected sign. Both groups have four linear characters. At odd primes the data are Teichmüller; even the residual extension by the component group need not split (for example over \(\mathbb F_3\) it is \(C_4\)). This explains why the criterion is (5), not vanishing of \(b\) or existence of a component section.

The examples, comparison statements and checkers concern only abstract finite groups and group schemes, with no assertion about congruence rings of higher nilpotence order.
