# The length-two representation comparison at every prime

## 1. Results and scope

Let \(S\) be a finite commutative local ring, with residue field \(k\) of characteristic \(p\) and maximal ideal \(I\) satisfying \(I^2=0\). Let \(\mathcal G/S\) be a reductive group scheme with connected geometric fibres. Put \(G=\mathcal G_k\), \(\mathfrak g=\operatorname{Lie}(G)\), and \(K=\ker(\mathcal G(S)\to G(k))\).

**Theorem.** Every complex character of \(K\) extends to its full inertia group in \(\mathcal G(S)\). For any other such pair with isomorphic residue group scheme (over \(k\)) and the same \(\dim_k I\), the complex irreducible-degree multisets agree, orbit by orbit after identifying their residue Lie modules. In particular this compares \(\mathcal G(S)\) with \(G(k\oplus I)\) over the split square-zero ring. When the ideal has dimension one, this answers the arbitrary-prime length-two question in the opening of §5 of Stasinski--Vera-Gajardo for all connected reductive root data, including all exceptional types and bad primes.

**Conditional fibre statement.** For a fixed residue tuple of an independently variable product of \(g\) commutators with residue value \(1\), let \(D:\mathfrak g^{2g}\to\mathfrak g\) be its right-logarithmic derivative. The actual lift values are exactly \(1+(\operatorname{im}D)\otimes_k I\) in \(K\). Each such value has \(|I|^{2g\dim\mathfrak g-\operatorname{rank}D}\) lifts on that residue tuple, and other values have none.

The theorem does not say that the reduction extension splits as groups or that the ordinary character tables coincide. It does not address the separately numbered Question 5.1 of Stasinski--Vera-Gajardo on higher congruence length. No hypothesis on an invariant identification of \(\mathfrak g^*\) with \(\mathfrak g\) is made.

## 2. Tester criterion and finite field extension

Reduction is onto by smoothness. The first-order kernel is the additive group \(\mathfrak g\otimes_k I\), with its ordinary residue adjoint action. For a tuple with residue word value \(1\), changing its initial lifts by \(2g\) arbitrary kernel directions changes the word defect by \(D\otimes_k I\). There are no products of two first-order corrections. We say there is *neutral lifting* if the defect can always be made zero.

For clarity, take \([x,y]=xyx^{-1}y^{-1}=c\) and use left corrections \(x\mapsto(1+A)x,\ y\mapsto(1+B)y\). The right-logarithmic derivative at \((x,y)\) is
\[
 (1-\operatorname{Ad}(xyx^{-1}))A+
       (\operatorname{Ad}x-\operatorname{Ad}c)B .
\]
If a \(k\)-linear covector \(\xi\) annihilates this image, it is fixed by \(xyx^{-1}\). The second coefficient then gives \(\xi\circ\operatorname{Ad}x=\xi\circ\operatorname{Ad}y^{-1}\), so \(\xi\) is fixed by \(xy\) and therefore by \(x,y\). For a product, the individual terms are conjugated by the corresponding prefix. Induction on these prefixes shows that the annihilator of the full \(D\) consists exactly of the covectors fixed by all operands. In particular such a tester has the same \(I\)-valued pairing with every choice of lifts. We will calculate that pairing on convenient lifts, not require an arbitrary chosen lift to lie in a centralizer.

Here is the precise finite-group reduction that will be used. For every geometric type and \(S\), it suffices to show: for every \(\xi\in\mathfrak g^*\), every finite \(p\)-subgroup \(Q\le G(k)\) fixing \(\xi\), and every neutral residue product on operands in \(Q\), the pairing of its lift defect with \(\xi\) in \(I\) is zero. Indeed, choose a \(k\)-basis of \(I\); a kernel character is expressed by linear covectors on the resulting copies of \(\mathfrak g\) and the nondegenerate finite-field trace pairing. A residue subgroup fixes the character if and only if it fixes every one of those covectors. Let \(Q\) be a Sylow \(p\)-subgroup of the residue inertia. By the test the character kills the intersection of \(K\) with the derived subgroup of the inverse image of \(Q\), since every element of that intersection is some neutral product of commutators. The character thus extends to that inverse image by extension from a subgroup of a finite abelianization. Induce its one-dimensional extension to the full inertia and take the determinant. Each element of \(K\) has its original scalar on every summand of the induced module, so the determinant restricts to the \([H:Q]\)-th power of the character, where \(H\) is the residue inertia. Raising to the inverse of that index modulo \(p\) gives the desired extension. This is the standard Sylow step, but the covector test does not assume that geometric component groups have order prime to \(p\).

Conversely, if all inertia characters extend, any tester fixed by the operands has zero \(I\)-valued pairing on every neutral defect: compose it with each additive character of \(I\) and apply the extension to the commutator product in its inertia. Since the tester annihilator is that of \(D\), this exactly says the defect is in \((\operatorname{im}D)\otimes I\). Thus neutral lifting and the extension property are equivalent for this smooth group. The conditional fibre statement now follows from the dimension of \(\ker(D\otimes_k I)\).

A finite residue field extension \(k'/k\) is realized by a finite free local étale extension \(S'/S\), with the ideal \(I'=I\otimes_k k'\). For example lift the monic irreducible polynomial of a residue generator; the root is simple. Defects, contraction, and derivative image membership base-change. If a pairing of a base-changed defect vanishes over \(k'\), it vanishes over \(k\); similarly, membership in the derivative image descends by faithful field extension. These observations justify geometric conjugations and suitable choices of lifts after finite residue extensions. All choices over \(\bar k\) below involve finite data and hence are defined over some finite extension. It suffices to prove the theorem for split groups: a reductive group over a henselian local ring with finite residue field splits over a finite local étale extension (Conrad, Corollary 5.2.14), and \(S\) is Artinian henselian. After proving neutral lifting over the larger ring, descend **linear image membership**, not an arbitrarily chosen tuple of lifts. In the split proof any residue conjugating element can itself be lifted by smoothness.

## 3. The nonclosed case: induction through an optimal parabolic

We prove neutral lifting and extension simultaneously by induction on the semisimple rank of a split reductive group. The rank-zero (torus) case is immediate. Let \(\xi\) be a tester and consider its geometric orbit in \(\mathfrak g^*\).

Suppose the orbit is not closed, and let \(Y\) be the unique closed orbit in its closure. The affine Hilbert--Mumford theorem gives a cocharacter taking \(\xi\) to \(Y\) under a limit at zero. Apply relative Kempf--Hesselink optimality for the singleton \(\{\xi\}\) and the closed invariant target \(Y\) (Bate--Martin--Röhrle--Tange, Theorem 4.5). There is an optimal cocharacter \(\lambda\) with that limit; its parabolic \(P_\lambda\) contains the **entire geometric stabilizer on points** of \(\xi\) by their part (iv). This use of the closed target does not assume a unique coadjoint Jordan decomposition. The parabolic is proper, since a central cocharacter acts trivially on \(\mathfrak g^*\) and cannot produce a strict orbit degeneration.

A limit at zero for the coadjoint action means that \(\xi\) has only **nonnegative** \(\lambda\)-weights in the dual. Hence \(\xi\) kills the strictly positive \(\lambda\)-weight subspace of \(\mathfrak g\), which is \(\operatorname{Lie}R_u(P_\lambda)\): dual weights pair only with their negatives. After a finite residue extension, conjugate \(\lambda\) into a split torus and use the corresponding cocharacter of the split group over \(S'\). This realizes \(P_\lambda=L_\lambda\ltimes U_\lambda\) with its split Levi and unipotent radical over the actual ring. Every operand lies in its residue parabolic, and the projected residue tuple in \(L_\lambda\) is neutral. The Levi has smaller semisimple rank, so choose lifts of the Levi projections whose word value is exactly one. Multiply each by any lift of its unipotent factor. The resulting whole word lies in the congruence kernel of \(U_\lambda\), so is killed by \(\xi\). By invariance under lift choice and field extension, the pairing of the original defect is zero. This proves the tester claim in the nonclosed case, even for operands in disconnected stabilizers.

## 4. The closed case in the residue group

A closed coadjoint orbit has a representative in the torus-fixed subspace \(\mathfrak t^*\subset\mathfrak g^*\) for a maximal torus \(T\). This is Spice--Tsai, Theorem 1.1(i) and Remark 2.1. Alternatively it follows here from Stasinski--Vera-Gajardo's Lemma 3.1: conjugate the covector to one killing the positive Lie radical, and take the limit by an interior dominant cocharacter, leaving only the toral covector. Closedness puts that limit in the same orbit. After finite extension and conjugation, use the fixed split torus \(T\) and write \(\Phi\) for the ambient roots. Henceforth \(\xi\) kills **every** root space.

Let \(H=C_G(\xi)\) over the residue field. Its connected part \(H^\circ\) is reductive with maximal torus \(T\) and roots
\[
                \Psi=\{\alpha\in\Phi:\xi(h_\alpha)=0\},
         \qquad h_\alpha=d\alpha^\vee(1).
\]
This is the toral stabilizer calculation of Kac--Weisfeiler, Lemma 3.1. We recall a direct verification, which also applies where one does not import the older paper's general characteristic assumptions. For \(\xi\) of weight zero, coadjoint action by \(x_\alpha(t)\) adds only the weight \(\alpha\) term, with coefficient a nonzero sign times \(t\,\xi(h_\alpha)\). Indeed the only positive multiple of \(\alpha\) that is a dual weight is \(\alpha\) itself, and the linear coefficient is the rank-one bracket with \(E_{-\alpha}\). Thus the actual root subgroup fixes \(\xi\) if and only if the stated pairing vanishes. The tangent stabilizer is \(\mathfrak t\) plus exactly those root spaces, by weight decomposition and the same rank-one calculation. The big-cell product of the indicated negative root groups, \(T\), and positive root groups is a smooth subvariety of that tangent dimension contained in \(H\). It forces equality of the dimension with the tangent dimension at the identity, so \(H\) is smooth over the perfect residue field.

For any ambient Borel with prescribed positive roots, its intersection with \(H\) on geometric points consists of \(T\) and the product of exactly those positive root groups in \(\Psi\). To see this, use ordered positive root-group coordinates. If some nonzero parameter belongs to a root outside \(\Psi\), take such a root of minimum height: the resulting change in that weight has the nonzero linear coefficient above, since all changes from other nonfixing factors have at least that height and any further positive-root action on them raises height. Factors of lower height fixing \(\xi\) themselves do not create a change from the toral component. Applying this argument to the two opposite ambient Borels gives connected solvable products (with connectedness evident from ordered coordinates). Each is a Borel of \(H^\circ\): a larger connected solvable subgroup containing it would lie in an ambient Borel containing \(T\), which must give the same positives on \(\Psi\) since the signs for every pair in \(\Psi\) are already specified. Its intersection with \(H\) is therefore the same product. These opposite products intersect in \(T\); a unipotent radical of \(H^\circ\) would lie in both and hence be trivial. This proves the claimed reductivity and root description without assuming that \(\Psi\) is an additively closed subset of the ambient roots.

The fixed finite \(p\)-group \(Q\) normalizes \(H^\circ\). Over a sufficiently large finite residue extension, this group is split and \(Q\) acts on its rational Borels. Their number is
\[
        \sum_{w\in W(H^\circ,T)} |k'|^{\ell_{H^\circ}(w)}
                   \equiv1\pmod p
\]
by the Bruhat cells, so \(Q\) fixes one. This is a finite \(p\)-group acting on a finite set, not an application of a fixed-point theorem for connected solvable groups to a disconnected stabilizer. Conjugate the fixed Borel by \(H^\circ\) so it contains the chosen \(T\), allowing another finite extension. This conjugation fixes \(\xi\). Write \(B_H\) for that Borel and \(U_H\) for its radical, and put \(\Psi^+=\Phi(B_H,T)\). Each \(g\in Q\) has a factorization
\[
                            g=u\,t\,\bar n_w                  \tag{1}
\]
with \(u\in U_H,\ t\in T\), and \(w\) an element of the **ambient** Weyl group \(W\) preserving \(\xi\) and the set \(\Psi^+\). Indeed \(gTg^{-1}\) and \(T\) are maximal tori of \(B_H\), conjugate by \(U_H\), so first multiply by an element of \(U_H\) to normalize \(T\). The normalizing element still lies in \(H\) and preserves \(B_H\), giving the two requirements on \(w\). Once one chooses an integral Tits representative \(n_w\), its residue also fixes \(\xi\) and preserves \(B_H\). The remaining factor is in \(T\). All factorizations required for finitely many operands can be taken over a common finite residue extension.

## 5. Lifting the unipotent and normalizer factors

Choose an ambient positive system \(\Phi^+\) containing \(\Psi^+\): a real functional positive on \(\Psi^+\) exists from the Borel of the root system \(\Psi\), and can be extended and made generic on the ambient roots. Set
\[
        \Omega=\Phi\ \cap\
        \left\{\sum_{\alpha\in\Psi^+} m_\alpha\alpha:
             m_\alpha\in\mathbb Z_{\ge0},\quad \sum m_\alpha>0\right\}.
\]
All roots in \(\Omega\) are positive in the ambient system. This set is closed for all root-group commutator combinations \(i\alpha+j\beta\) that are roots, and it is invariant under every \(w\) preserving \(\Psi^+\). The product of its root groups makes a true smooth unipotent subgroup \(\mathcal U_\Omega\) over the split thick ring, directly spanned in any order by those groups. This follows from the positive root coordinates and the integral Chevalley commutator formulas (also Conrad, Proposition 5.1.16(1)). In particular it contains lifts of \(U_H(k')\).

This enlargement matters: a connected stabilizer root set in bad characteristic need not be additively closed in \(\Phi\), and no mixed-characteristic lift of \(H^\circ\) or of its stated unipotent radical has been assumed. The added root spaces of \(\mathcal U_\Omega\) are still killed by the toral tester, regardless of their coroot pairings. All integral representatives \(n_w\) used in (1), and the torus, normalize \(\mathcal U_\Omega\), since their conjugation permutes exactly the required root groups.

For the rest of the proof work over the common finite extension, writing \(S',k',I'\). A split torus has a multiplicative section \(T(k')\to T(S')\): for each coordinate, lift to the unique \((|k'|-1)\)-st root of unity with that residue. Simple-root Tits representatives in the split group satisfy the braid relations and the square relation \(n_{s_\alpha}^2=\alpha^\vee(-1)\); conjugation on \(T\) is the Weyl action. Thus the Tits representative of \(w\), chosen by any reduced word in the **ambient** simple reflections, is well-defined. In particular
\[
 n_x n_{s_\alpha} =
 \begin{cases}
    n_{x s_\alpha}, & x\alpha\in\Phi^+,\\
    (x\alpha)^\vee(-1)n_{x s_\alpha}, & x\alpha\in-\Phi^+ .
 \end{cases}                                                    \tag{2}
\]
In the second line move the square of \(n_{s_\alpha}\) to the left from \(n_x=n_{xs_\alpha}n_{s_\alpha}\); the sign does not change on replacing a root by its negative. These relations hold integrally for the pinned group, and hence in \(S'\). One may check the standard braid and square identities over \(\mathbb C\) on the pinned integral rank-one representatives, since equality of these \(\mathbb Z\)-points already follows by affine separatedness and \(\mathbb Z\hookrightarrow\mathbb C\). We use actual torus elements generated by the coroot signs, not a claim that the entire scheme-theoretic 2-torsion of a torus on \(S'\)-points is given by these signs.

Lift (1) using \(\mathcal U_\Omega(S')\), the multiplicative torus section, and \(n_w\). In any word, move all unipotent factors to the left using the exact normalization. For a neutral residue tuple, the residual normalizer factor in that product is \(1\), since the positive ambient unipotent group has trivial intersection with \(N_G(T)\). The other factor is consequently a congruence element of \(\mathcal U_\Omega\), and its contraction with \(\xi\) is zero. The only remaining possible obstruction is the torus congruence factor of the word in the lifted normalizers.

If \(p\) is odd, all coroot signs in (2) lie in the multiplicative torus section, since \(-1\) is its own multiplicative lift. This section is preserved by the Weyl action. The subgroup of these normalizer lifts therefore maps injectively to the residue normalizer: its normal forms are \(t_0n_w\), \(t_0\) in the multiplicative section, and if the residue is \(1\), first \(w=1\), then \(t_0=1\). No toral congruence factor remains. If \(p=2\) and \(2_{S'}=0\), the sign factors are all one and the same proof works. The mixed characteristic two case is treated next.

## 6. Weighted inversion length cancels the Tits sign at two

Let \(W_\xi=\{w\in W:w\xi=\xi\}\), using the actual action on the torus Lie dual, and let \(W_0\le W_\xi\) be the subgroup preserving \(\Psi^+\). Let \(T_\pm\) denote the subgroup of \(T(S')\) generated by all \(\alpha^\vee(-1)\). Here \(p=2\), so all these signs reduce to \(1\). Let \(\vartheta\) be the character on the congruence torus kernel obtained from \(\xi\) by composition with **any** additive character of \(I'\). It takes values in \(\{1,-1\}\). On a sign \(\alpha^\vee(-1)\) its Lie input is \(-2_{S'} h_\alpha\), because \(-1=1-2_{S'}\); in the characteristic-two ideal the sign of this Lie input is immaterial. Write
\[
       \vartheta(\alpha^\vee(-1))=(-1)^{m(\alpha)},\qquad
                                    m(\alpha)\in\{0,1\}.
\]
The function \(m\) is invariant under \(\alpha\mapsto-\alpha\) and under \(W_\xi\); the latter follows from \(w h_\alpha=h_{w\alpha}\) and invariance of the actual tester. Consequently \(\vartheta\) restricted to \(T_\pm\) is also \(W_\xi\)-invariant. These are weights on **all ambient roots**, not just on the roots of the stabilizer or of the enlarged positive subgroup.

Define an integer weighted length
\[
        L_m(w)=\sum_{\substack{\gamma\in\Phi^+\\
                               w^{-1}\gamma\in-\Phi^+}}m(\gamma).
\]
For \(w,v\in W_\xi\) write \(n_wn_v=a(w,v)n_{wv}\) with \(a(w,v)\in T_\pm\). We claim
\[
        \vartheta(a(w,v))=
           i^{\,L_m(w)+L_m(v)-L_m(wv)}.                          \tag{3}
\]
To prove it, take a reduced word \(v=s_{\alpha_1}\cdots s_{\alpha_j}\) and its prefixes \(v_r\). The roots \(\gamma_r=v_{r-1}\alpha_r\) are positive and are exactly the left inversion roots of \(v\). Starting from \(w\), append the simple reflections in order. If \(w\gamma_r\) is positive, the left inversion set of the current Weyl element gains \(w\gamma_r\); if it is negative, the set loses \(-w\gamma_r\). This is immediate because a simple reflection changes the sign of just its own positive simple root. Thus each signed increment of \(L_m\) is respectively \(+m(\gamma_r)\) or \(-m(\gamma_r)\). The equality of weights uses invariance under **the single element \(w\)** and sign, not under the prefixes, which need not fix \(\xi\). On each negative step (2) introduces the coroot sign of \(w\gamma_r\), of character value \((-1)^{m(\gamma_r)}\). There are no sign factors on positive steps. The sum of the negative-step weights is
\[
            \frac{L_m(w)+L_m(v)-L_m(wv)}{2}.
\]
The expression is an integer, and applying \((-1)\) to that exponent is exactly (3). This proof is unaffected by nontrivial products of coroots in \(T_\pm\) or by the form of the ambient root datum.

The subgroup generated by the multiplicative torus section and these \(n_w\) sits in the subgroup with normal forms
\[
                   t_0\,z\,n_w,\qquad
           t_0\text{ multiplicative},\ z\in T_\pm,\ w\in W_0 .
\]
This is a group by (2) and Weyl normalizing of the torus subgroups. The normal forms are unique as actual elements: the Weyl class gives \(w\), residue gives \(t_0\), and the two torus factors have trivial intersection. Formula (3) shows that
\[
             t_0 z n_w\longmapsto \vartheta(z)i^{\,L_m(w)}
                                                                    \tag{4}
\]
is an ordinary one-dimensional complex character of this group. Multiplying two such forms moves \(z\) by a Weyl element fixing \(\vartheta\), and the extra \(a(w,v)\) is compensated by the length phase in (4). The restriction to \(T_\pm\) is exactly \(\vartheta\). This does not claim an ordinary splitting of the Tits extension: a reflection lift whose square is a detected sign can have character value \(i\).

The normalizer part of our neutral commutator product is itself a product of commutators in this group of lifted normalizers, because the positive subgroup is normalized and intersects the lifted normalizers trivially. For the last assertion, the residue of any intersection element lies in the residue intersection, hence is one. Its Weyl class is therefore one (the split Weyl scheme is constant and \(S'\) is local), so the element is in the torus. The ambient split Borel has the true product decomposition \(T\ltimes U^+\) over \(S'\), giving trivial intersection. It has residue \(1\), so is in \(T_\pm\), and (4) implies that \(\vartheta\) kills it. This holds for every additive character of \(I'\). Therefore its \(I'\)-valued toral pairing with \(\xi\) is zero. The unipotent part was annihilated already, so the total tester vanishes. This completes the closed case in all characteristics and the induction for split reductive groups.

## 7. Conclusion and provenance

The finite-group reductions in §2 now prove the inertia extension and conditional fibre statement for split groups. Local étale splitting and faithful descent of derivative image membership give the same assertions for every group scheme in the statement. Clifford theory gives the asserted degree comparison: after choosing an extension of a kernel character, the irreducibles over its orbit are indexed by the ordinary irreducibles of its residue stabilizer, with each degree multiplied by its orbit size. Both residue objects depend only on the residue group scheme and the ideal dimension; choosing an identification of the ideals as \(k\)-spaces identifies the relevant residue Lie modules. No simultaneous choice of extensions or identification of character tables is used.

The relative optimal-parabolic theorem, toral-stabilizer structure, root subgroup coordinates, Tits representatives and Sylow/Clifford correspondence are all prior mathematics. The proof here combines the complete-stabilizer containment with induction, uses an enlarged genuine positive subgroup to handle root sets which only close at the residue prime, and gives the explicit weighted-inversion phase cancelling all remaining Tits signs. None of the arguments use a classification of exceptional centralizers or a very-good-prime bilinear identification. Earlier very-good cases and the all-characteristic special-linear comparison appearing in the literature are not claimed as new cases. Separate explicit spin and characteristic-three \(G_2\) calculations are compatible checks, not dependencies of this proof.
