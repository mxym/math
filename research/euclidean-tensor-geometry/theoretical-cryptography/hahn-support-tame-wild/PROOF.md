# Hahn support as an observation of algebraic degree and tame ramification

Let \(B\le A\) be ordered abelian groups (with the induced order), \(K\) a field, and \(F=K((B))\subset K((A))\) the Hahn fields with well-ordered supports. For \(x=\sum_a x_a t^a\), define
\[
      H(x)=\langle a+B:x_a\ne0\rangle\ \le A/B.
\]
This observation forgets all coefficients as well as the positions within a \(B\)-coset. For a torsion group in characteristic \(p>0\), subscripts \(p'\) and \(p\) denote its prime-to-\(p\) and its \(p\)-primary parts. If \(C\le A/B\), let \(B_C\) denote its inverse image in \(A\). The notation \(v\) is the least-exponent valuation, with \(v(0)=+\infty\).

## 1. Statements and scope

**Support and degree.** In characteristic zero, \(x\) is algebraic over \(F\) if and only if \(H(x)\) is finite. In that case \(F(x)=K((B_{H(x)}))\) and the degree is \(|H(x)|\).

In characteristic \(p>0\), every algebraic \(x\) has torsion support group \(H=H_{p'}\oplus H_p\), with \(H_{p'}\) finite and \(|H_{p'}|\le [F(x):F]_{\rm sep}\). If the inseparable degree is \(p^k\), then \(p^k H_p\) is divisible and is the largest divisible subgroup of \(H_p\). Conversely, a torsion support group with \(H_{p'}\) finite and \(H_p\) of bounded exponent \(p^e\) always gives an algebraic \(x\), with exact degree
\[
                         |H_{p'}|p^e .                        \tag{1}
\]
Here \(e\) is least possible (zero for a trivial \(H_p\)); finite exponent does not require finite cardinality. In particular **(1) and its stated support condition classify the entire relative algebraic closure** if the ambient group \((A/B)_p\) is reduced, meaning that its \(p\)-primary torsion contains no nontrivial divisible subgroup. The purely inseparable elements in any ambient quotient are exactly those with \(p\)-primary support of bounded exponent.

**Tame support of conjugates.** Suppose \(p>0\) and \(x\) is algebraic. Fix an algebraic closure \(\overline K\) of the constants and use the rational divisible hull \(B_{\mathbf Q}\), in which all algebraic exponents lie. Put \(F_*=\overline K((B))\), and let \(s=[F(x):F]_{\rm sep}\). The minimal polynomial of \(x\) stays irreducible over \(F_*\). All its distinct roots lie in \(\overline K((B_{\mathbf Q}))\). Let \(M\) be the splitting field over \(F_*\) of the separable minimal polynomial of \(y=x^{p^k}\), where \(p^k\) is the inseparable degree. Define
\[
                   D=(vM/B)_{p'}\ \le B_{\mathbf Q}/B .
\]
Then the \(p'\)-support groups of the roots of the original polynomial generate exactly \(D\). Let \(D_0\) be the tame subgroup of the value quotient of any one of the separable root fields \(F_*(y_i)\); it is the same for all \(i\). Then every individual root of the original polynomial has \(p'\)-support containing \(D_0\), and at least one has exactly \(D_0\). Consequently the exact least \(p'\)-support cardinality of a root is
\[
                            |D_0|=s_{p'},                     \tag{2}
\]
and each individual size is a multiple of \(s_{p'}\) and divides \(|D|\). These conclusions are for the conjugates in the enlarged Hahn field; they do not promise a root of minimal support with the original coefficient field \(K\).

The finite-exponent criterion decides relative algebraicity and computes its degree in deterministic polynomial bit time for a sparse finite support in \(A=\mathbb Z^d\) and an explicitly generated subgroup \(B\), with characteristic supplied. The finite support is given explicitly as a list of nonzero exponents, or the coefficients have efficient exact zero testing to produce that list. It does not purport to compute a root expansion for a general polynomial or test an arbitrary transfinite support given by an oracle.

## 2. The multiplicative-character test

Work provisionally over \(\overline K\). Each ordinary group character \(\chi:A/B\to\overline K^\times\) acts by
\[
               \sigma_\chi\!\left(\sum_a f_a t^a\right)
                   =\sum_a \chi(a+B)f_a t^a .                 \tag{3}
\]
It is a Hahn-field automorphism that fixes \(F\) and all constants. The support is unchanged, and multiplication follows termwise from \(\chi(a+b)=\chi(a)\chi(b)\); the inverse uses \(\chi^{-1}\). Its action on \(x\) is determined exactly by its restriction to \(H(x)\): equality of two twisted series forces equality at each support class and then on their generated subgroup.

Here is the elementary character fact we use. The group \(\overline K^\times\) is divisible, so every character from a subgroup of an abelian group extends to the whole group. To see this by maximal extension, when adjoining a new element \(a\) either no positive multiple belongs to the current domain (choose its image arbitrarily), or let \(n\) be the least such positive multiple and choose an \(n\)-th root of the prescribed image of \(na\). This is consistent with all relations on the enlarged domain. A resulting total character can detect any element of infinite order, or of finite order with a nontrivial prime-to-characteristic part, by first working on its cyclic subgroup. In positive characteristic it cannot detect elements of \(p\)-power order.

Thus, if a group \(H\) here has only finitely many characters, they separate \(H/H_p\) (or \(H\) in characteristic zero). This quotient embeds by evaluation in the dual of the finite character group. That dual is finite, as its values have bounded finite order. In positive characteristic \(H\) is then torsion, since a multiple of each element belongs to the torsion subgroup \(H_p\). The primary decomposition gives \(H=H_{p'}\oplus H_p\). On a finite group of order prime to the characteristic, the number of characters is the order, by decomposing into cyclic groups and counting the available roots of unity. Thus the number of characters of \(H\) is precisely \(|H_{p'}|\), or \(|H|\) in characteristic zero. When \(x\) is algebraic every element of the orbit (3) is one of the finitely many distinct roots of its polynomial, giving the asserted finiteness and lower bound. This character step extends a classical rank-one argument; see [P, Lemma 5 and Corollary 7].

For any finite \(C\le A/B\), choosing one exponent in each coset expresses every series on \(B_C\) uniquely as a sum of those monomials times elements of \(F\). This gives degree \(|C|\). If \(|C|\) is prime to the characteristic, the extension is separable, since the representatives are separable radicals with powers in \(F\). This, together with the character lower bound, proves the characteristic-zero result. In characteristic \(p\) the Frobenius rule is
\[
                 \left(\sum_a f_a t^a\right)^p
                        =\sum_a f_a^p t^{pa}.                \tag{4}
\]
For each coefficient, Hahn convolution admits finitely many contributing tuples; cyclically rotating \(p\) factors gives orbits of size \(p\) except for constant tuples. This proves (4). Since \(A\) is torsion-free, no support terms become identified in \(A\) after multiplication by \(p\).

Now assume \(H_{p'}\) is finite and \(H_p\) has exact exponent \(p^e\). Formula (4) puts \(x^{p^e}\) in \(K((B_{H_{p'}}))\), with support still generating all of \(H_{p'}\), since \(p^e\) is invertible on that finite group. By the size lower bound it generates that entire finite tame field over \(F\). If \(j<e\) some support class persists with nonzero \(p\)-part at level \(j\), so \(x^{p^j}\) is not in the tame field. Over that field \(x\) is purely inseparable of exact degree \(p^e\), proving (1). If an element is purely inseparable over \(F\), then some \(x^{p^j}\in F\), equivalently \(p^j H(x)=0\) by (4), which proves the claimed converse for that class.

## 3. The missing information in wild support

Suppose \(x\) is separable over \(F\). Take the span over \(\mathbf F_p\) of all its conjugates inside its splitting field. This is a finite vector space, stable under the Galois group. Its monic vanishing polynomial has distinct roots and coefficients fixed by that group, so it is in \(F[Z]\). It is a linearized polynomial: inductively, if \(P_U(Z)\) is the vanishing polynomial of \(U\) and \(a\notin U\), then the vanishing polynomial of \(U+\mathbf F_p a\) is
\[
                         P_U(Z)^p-P_U(a)^{p-1}P_U(Z),
\]
starting with \(P_{\{0\}}(Z)=Z\). In particular the coefficient of \(Z\) is nonzero. This is the separable form of an additive multiple, an established device [L, Lemma 2.3].

Write the resulting relation as \(\sum_{i=0}^r a_i x^{p^i}=0\) with \(a_0\ne0\) and \(a_i\in F\). Project this equation to the subseries on any occupied \(B\)-coset \(c\) of \(x\). Multiplication by coefficients in \(F\) preserves that coset. The term at \(i=0\) is nonzero there, since translating the subseries to \(B\) makes it multiplication of two nonzero series in the field \(F\). Some term with \(i\ge1\) must have nonzero contribution to that coset. By (4), its contribution comes from an original support class \(b\) with \(p^i b=c\). Therefore every generator of \(H(x)\) lies in \(pH(x)\) and \(H(x)=pH(x)\). The \(p\)-primary part is then divisible: multiplication by \(p\) is surjective, and multiplication by every prime different from \(p\) is an automorphism on a \(p\)-primary torsion group.

For an arbitrary algebraic \(x\) of inseparable degree \(p^k\), \(y=x^{p^k}\) is separable with support group \(p^k H(x)\). Consequently \(p^k H_p\) is divisible. Any divisible subgroup of \(H_p\) lies in \(p^k H_p\), so this is exactly its largest divisible subgroup. In particular if the ambient \(p\)-primary torsion is reduced, then \(p^k H_p=0\) and the preceding section applies. Note that reducedness concerns only the \(p\)-primary torsion, not the existence of an ordered quotient or a finite rank for \(A/B\).

## 4. Value quotients and tame monomial fields

We need two facts for this particular Hahn setting. First, for any finite-dimensional subfield \(L\) of \(K((A))\) containing \(F\),
\[
                          [L:F]=|vL/B| .                    \tag{5}
\]
Here is a direct proof that also accommodates order cuts outside \(B\). A collection of closed ball conditions for an unknown \(a\in F\) with centers in \(F\) and radii in \(A\) is compatible if every pair of centers agrees at all \(B\)-exponents smaller than both radii. Such conditions can be pasted coefficientwise. The prescribed nonzero support is well ordered: given any point in a nonempty subset of that support, choose a condition prescribing its nonzero coefficient. All coefficients at lower exponents then match the same center, so the part of the subset at or below that point has a least element. Fill unspecified exponents with zero.

Choose a maximal set of nonzero \(z_1,\ldots,z_m\in L\) with distinct leading value cosets modulo \(B\). It is finite since those vectors are \(F\)-linearly independent. Their span \(U\) is orthogonal in this basis: the valuation of a linear combination is the minimum of its nonzero summand valuations (no two can be equal). Suppose \(y\in L\setminus U\). For \(u\in U\), require \(v(u_*-u)\ge v(y-u)\), considering \(u_*\) unknown in \(U\). In the orthogonal coordinates these are ball conditions with radii \(v(y-u)-v(z_j)\) for each coordinate. They are pairwise compatible, since
\[
                     v(u-u')\ge\min(v(y-u),v(y-u')).
\]
Pasting gives \(u_*\) and \(v(y-u_*)\ge v(y-u)\) for all \(u\). If the nonzero \(y-u_*\) has the same value coset as some \(z_j\), a scalar and monomial from \(F\) times \(z_j\) cancels its leading term, giving a better approximant and a contradiction. Thus the basis can be extended, contrary to maximality. It spans \(L\), and the minimum-valuation formula shows that its \(m\) cosets exhaust \(vL/B\). This proves (5).

In particular coefficient enlargement to \(F_*=\overline K((B))\) leaves the degree of an element \(x\in K((A))\) unchanged whenever it is algebraic over \(F\). The old valued field \(F(x)\) embeds and its value quotient already has size \([F(x):F]\); distinct value cosets give that many linearly independent elements over \(F_*\). The original polynomial gives the upper bound. In particular the minimal polynomial remains irreducible and the separable and inseparable degrees do not change.

Second, let \(L/F_*\) be a finite field extension in the full divisible-hull Hahn field. If \(a\in vL\) has class of order \(m\) prime to \(p\), then \(t^a\in L\). Indeed choose \(z\in L\) with value \(a\) and normalize the leading coefficient to one. The element \(z^m/t^{ma}\in L\) is a unit of residue one. Hahn \(F_*\) is henselian by maximality [P, Theorem 1] and algebraic extensions of a henselian field are henselian. By the simple-root form of Hensel's lemma there is a unique root \(u\in L\) of residue one with \(u^m=z^m/t^{ma}\). Its ratio to the same root in the ambient field is an \(m\)-th root of unity of residue one, hence one (the root one is simple). Thus \(z/u=t^a\). The finite span of these monomials over \(F_*\) gives the entire Hahn field on the preimage of the tame value subgroup of \(L\).

## 5. Tame support across roots is exact

For algebraic \(x\), each support class is torsion, so its exponents embed in \(B_{\mathbf Q}\) inside the divisible hull of \(A\); the embedding preserves order. The field \(\overline K((B_{\mathbf Q}))\) is algebraically closed [P, Corollary 4]. Thus the normal separable splitting field \(M\) in the statement exists there; all valuation quotients are concrete subgroups of \(B_{\mathbf Q}/B\). Write \(F_D=\overline K((B_D))\). Section 4 gives \(F_D\subseteq M\). Its finitely many cosets, and the full set of independent characters on \(D\), give a Galois extension \(F_D/F_*\) with Galois group \(D^*=\operatorname{Hom}(D,\overline K^\times)\). The subgroup \(P=\operatorname{Gal}(M/F_D)\) is normal and is a \(p\)-group, by (5) and the definition of \(D\).

Apply all characters of \(B_{\mathbf Q}/B\) as in (3) and restrict them to \(M\). The restriction is allowed because \(M\) is a splitting field over the fixed \(F_*\), so each ambient twist permutes the generating roots. Let \(\Delta\) be the image of the twists. If \(H_{\rm all}\) is generated by the support groups of all roots of the separable polynomial of \(y\), the kernel of the restriction is exactly the annihilator of \(H_{\rm all}\). All root support groups have finite prime-to-\(p\) part, so \(|\Delta|=|(H_{\rm all})_{p'}|\) is prime to \(p\). Moreover \(\Delta\) maps onto \(D^*\) under restriction to \(F_D\), since any character of \(D\) extends to \(B_{\mathbf Q}/B\). Its kernel lies in the \(p\)-group \(P\), so this map is an isomorphism. The subfield \(M\) is contained in the Hahn field on the preimage of \(H_{\rm all}\), since that Hahn field contains all generators. Hence \(D\subseteq (H_{\rm all})_{p'}\). The orders just computed then give
\[
                            D=(H_{\rm all})_{p'},\qquad
                            \operatorname{Gal}(M/F_*)=P\rtimes\Delta .
                                                               \tag{6}
\]
The complement is specified by this Hahn embedding; no assertion is made about the value of a different embedding's twists.

To get the exact minimum for one root, let \(G=P\rtimes\Delta\) act on the \(s\) distinct roots of \(y\)'s polynomial. The action is transitive, and all \(P\)-orbits have the same size, a \(p\)-power. The number of those orbits is prime to \(p\), since \(\Delta\) acts transitively on them. Hence it is \(s_{p'}\). The stabilizer \(\Delta_0\le\Delta\) of a \(P\)-orbit is the same for every such orbit because \(\Delta\) is abelian. For an individual root \(\alpha\), its stabilizer in \(\Delta\) lies in \(\Delta_0\). Annihilators in the finite duality \(D\leftrightarrow\Delta\) reverse containment. Thus
\[
        H_{p'}(\alpha)=\operatorname{Ann}_D(\operatorname{Stab}_\Delta(\alpha))
                     \supseteq \operatorname{Ann}_D(\Delta_0).
\]
Every \(P\)-orbit has a point fixed by \(\Delta_0\). For completeness, if a finite group \(Q\) of order prime to \(p\) normalizes a transitive action of a \(p\)-group \(P\), first replace \(P\) by its faithful image. If it is nontrivial, its center \(Z\) acts freely: a central element fixing one point then fixes all points. The action on \(Z\)-orbits has a smaller \(p\)-group \(P/Z\), so induction gives a \(Q\)-invariant \(Z\)-orbit. On that orbit, using an origin, the action of \(Q\) on the regular abelian \(p\)-group \(Z\) is affine. The average in \(Z\) of the \(Q\)-translates of the origin is fixed, since \(|Q|\) is invertible on \(Z\) and affine maps preserve this average. If the faithful group is trivial there is only one point. Apply this to \(Q=\Delta_0\) on each selected \(P\)-orbit.

It remains to identify \(\operatorname{Ann}_D(\Delta_0)\) with the claimed value subgroup \(D_0\). The projection of the full stabilizer \(G_\alpha\) to \(\Delta\) is exactly \(\Delta_0\): the projection of a stabilizer must preserve the \(P\)-orbit, and a member of \(\Delta_0\) can be corrected by some member of \(P\) to fix \(\alpha\). Galois correspondence therefore gives
\[
        F_*(\alpha)\cap F_D = F_D^{\Delta_0}
                         =\overline K(( B_{\operatorname{Ann}_D(\Delta_0)})).
\]
Every tame value of \(F_*(\alpha)\) has its monomial in this intersection by Section 4; conversely its monomials give exactly the displayed tame value subgroup. Thus \(D_0=\operatorname{Ann}_D(\Delta_0)\), and at a \(\Delta_0\)-fixed root equality of individual support follows. Indices in the finite group \(\Delta\) also prove the divisibilities and (2).

Finally, the roots of the original polynomial correspond bijectively under \(p^k\)-th powers to the distinct roots of that of \(y\). The latter polynomial has degree \(s\), and the former is obtained by substituting \(Z^{p^k}\); in the full Hahn field each \(p^k\)-th root is unique. Multiplication by \(p^k\) induces an automorphism of every finite prime-to-\(p\) subgroup, so the actual tame support subgroups of the corresponding roots are identical. This transfers all the assertions to \(x\). It also explains why (6) refers to the splitting field of the separable polynomial, not a Galois group for an inseparable extension.

## 6. Sharp obstructions in the divisible case

**A root's tame support need not be the tame value subgroup of its own field.** Let \(q=p^\ell\), let \(K\) contain \(\mathbf F_q\), and use ordinary \(F=K((t))\). The Hahn series \(Y=\sum_{j\ge0}t^{e_j}\) with \(e_0=-1/q\), \(e_{j+1}=(1+e_j)/q\) has increasing exponents in \(\mathbb Z[1/p]\) and satisfies \(Y^q-tY=t^{-1}\). In fact the \(j\ge1\) terms of \(Y^q\) are exactly those of \(tY\), leaving only the initial term. Its leading value \(-1/q\) gives \(q\) distinct cosets from powers \(1,Y,\ldots,Y^{q-1}\), hence the polynomial of degree \(q\) is irreducible. The full list of distinct roots is
\[
                     Y+c\,t^{1/(q-1)},\qquad c\in\mathbf F_q .
\]
Therefore tame support sizes are \(1\) and \(q-1\), whereas each root field has degree \(q\), all wild. This gives the exact difference and shows that an individual tame size can be as large as \(s-1\) when \(s\) is divisible by \(p\). The phenomenon of different tame denominators for rank-one roots of a wild polynomial is already present in [L, Example 3.8]; this family gives the sharp general size comparison at \(s=q\).

**Wild support rank is not controlled by degree.** For any nonzero cardinal \(\kappa\), take \(B=\bigoplus_{i<\kappa}\mathbb Z e_i\), ordered lexicographically by the first nonzero coordinate, and \(A=B[1/p]\). The set of exponents in
\[
                  Y=\sum_{i<\kappa}\sum_{j\ge1}t^{-e_i/p^j}
\]
is well ordered, by increasing \(i\) and then increasing \(j\). Equation (4) gives \(Y^p-Y=\sum_{i<\kappa}t^{-e_i}\in F\), so it is separable. Its leading value \(-e_0/p\) forces degree \(p\), but \(H_p(Y)\) is a sum of \(\kappa\) Prüfer groups. In particular it can have arbitrarily large rank or cardinality at the same algebraic degree.

**The same support group can have different inseparability.** In rank one put \(Y=\sum_{j\ge1}t^{-1/p^j}\) and \(x_k=Y+t^{1/p^k}\) for \(k\ge1\). The support group is the same Prüfer group for \(Y\) and all \(x_k\). Yet \(x_k^{p^k}=Y^{p^k}+t\) lies in the separable degree-\(p\) field \(F(Y)\), and is not in \(F\) since \(Y^{p^k}-Y\in F\). For \(j<k\), if \(x_k^{p^j}\) were separable over \(F\), subtracting the separable \(Y^{p^j}\) would make a nontrivial purely inseparable monomial \(t^{1/p^{k-j}}\) separable, a contradiction. Thus the inseparable degrees are exactly \(p^k\) and are not determined by this fixed support group. This is why the bounded-exponent or reducedness condition in the exact support-degree criterion cannot simply be dropped.

## 7. Effective finite support and attribution

In \(A=\mathbb Z^d\), from the nonzero support vectors and generators of \(B\), form \(C=B+\langle\operatorname{supp} x\rangle\). Compute an integer basis for \(C\), express the generators of \(B\) in that basis, and take Smith form. These are polynomial-bit integer matrix operations [KB]. The resulting presentation gives \(H=C/B\). If it has free rank, algebraicity is impossible by Section 2. Otherwise it is finite. In characteristic zero multiply its invariant factors for the degree. In positive characteristic, remove powers of the supplied characteristic prime \(p\) from those invariant factors, multiply the remaining factors, and multiply by the largest \(p\)-power removed. This is (1), with no integer factorization. The output is the degree as a binary integer, not the list of coefficients of a possibly much larger minimal polynomial. Repeated support entries are combined before computing \(C\).

The character method and bounded prime-to-\(p\) denominators in rank one are prior [P, R, L]; additive multiples and the existence of ordinary Hahn wild examples are also prior. The conclusions here use the ambient support subgroup to recover an exact degree on a specified structural class and to identify, across conjugates, the actual embedded tame valuation subgroup and a root attaining its minimum. They do not give a support-only criterion for all wild algebraic series, and do not replace the stronger rank-one series descriptions [K]. This is an assertion for ordered abelian exponent groups and ordinary equal-characteristic Hahn fields only.
