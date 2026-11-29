# Boundary orbits and marked centralizers of mechanical torus subshifts

**Abstract.** A finite menu of integral linear Sturmian readouts of a totally irrational torus rotation determines a symbolic extension of that rotation. We classify every continuous shift-commuting map between two such systems, including nonsquare and finite-cover torus factors, by an arithmetic boundary-orbit inclusion. For a fixed torus factor the translations that lift are a finite union of cosets of the target's component-clock lattice. In particular the automorphism group is abelian, with free rank the number of connected components of the normal matroid. We give a finite integral presentation with the shift marked and realize every possible marked group in the given torus dimension.

## 1. Set-up and principal statements

Write \(\mathbb T=\mathbb R/\mathbb Z\) and \([t]\) for reduction modulo one when needed. Take \(\alpha\in\mathbb R^d\), \(d\ge1\), with \(1,\alpha_1,\ldots,\alpha_d\) linearly independent over \(\mathbb Q\). A menu consists of nonzero vectors \(v_i\in\mathbb Z^d\) generating \(\mathbb Z^d\), with phases \(\gamma_i\in\mathbb T\); repeat vectors and nonprimitive vectors are allowed. Put \(\theta_i=\{v_i\cdot\alpha\}\). At time \(n\) and torus point \(x\), channel \(i\) reads
\[
 {\bf1}_{[1-\theta_i,1)}\bigl(\{v_i\cdot x-\gamma_i+n\theta_i\}\bigr).
\]
The regular points have no channel boundary at any integer time. We take the shift closure of the sequences of regular points, equivalently the orbit closure of the reading of any one regular point. Denote the subshift by \(X\). The shift acts by \(x\mapsto x+\alpha\) on regular torus parameters. Throughout we classify continuous maps commuting with this shift, not reversing maps or flow equivalence. The generation hypothesis says that these are effective torus parameters; an unobserved torus quotient or covering has already been factored out.

For each rational direction select one signed primitive representative \(u\). Its real clock is \(\omega_u=u\cdot\alpha\). Use the **abstract additive quotient**
\[
             Q_u=\mathbb R/(\mathbb Z+\omega_u\mathbb Z);
\]
no topology on that quotient is used. If \(v_i=m_i u\), with \(m_i\ne0\) a signed integer, its primitive boundary phases have representatives \((\gamma_i+r)/m_i\), \(0\le r<|m_i|\), using a real lift of \(\gamma_i\). Define \(D_u\subset Q_u\) to be the union of their classes for all channels on that direction, as a **set**. A different lift of \(\gamma_i\) just permutes the full list before passing to the quotient. An absent direction has \(D_u=\varnothing\). Neither multiple occurrences nor duplicate orbit classes count twice.

Take a target \(X'\) defined in the same way from dimension \(d'\), translation \(\alpha'\), normal vectors and phases. Use primed notation for its primitive directions and orbit sets. A continuous factor from \(X\) to \(X'\), if it exists, has an induced torus map
\[
                    x\longmapsto Bx+\beta,\qquad
                    B\in\mathbb Z^{d'\times d},\quad
                    B\alpha\equiv\alpha'\pmod{\mathbb Z^{d'}}. \tag{1}
\]
There is at most one such matrix \(B\), since \(1,\alpha_1,\ldots,\alpha_d\) are rationally independent, and any such matrix has rank \(d'\) by the same independence for \(\alpha'\). We use column vectors for torus coordinates.

**Theorem A (factors).** For a matrix \(B\) as in (1), write \(B^{\mathsf T}u'=\kappa u\) for every primitive target direction, with \(u\) a signed primitive source-direction representative and \(\kappa\in\mathbb Z\setminus\{0\}\). The multiplication map
\[
                p_\kappa:Q_u\longrightarrow Q'_{u'},
                        \qquad [a]\longmapsto[\kappa a]
\]
is well-defined and every fibre has exactly \(|\kappa|\) elements. There is a continuous shift-factor map inducing \(Bx+\beta\) if and only if
\[
       p_\kappa^{-1}\bigl(D'_{u'}-[u'\cdot\beta]\bigr)
                     \subseteq D_u\quad\text{for every }u'.       \tag{2}
\]
It is unique for this affine map. The possible translations \(\beta\) form a finite union of cosets of the target's component-clock lattice, defined in §3. If all parameters and phases are given as exact real algebraic numbers in a common number field, this finite list, including emptiness, is effectively computable. No polynomial claim is made in the total compressed clock and direction data.

**Theorem B (centralizers).** All continuous shift-commuting endomorphisms of \(X\) are automorphisms. The group is identified by the torus translation action with the translations \(\beta\) for which each \([u\cdot\beta]\in Q_u\) stabilizes \(D_u\). It is a finitely generated abelian group with free rank equal to the number \(c\) of matroid components of the distinct primitive normal directions; it splits across those components and is unchanged on passing to any positive power of the shift. Its torsion is a finite subgroup of \(\mathbb T^d\). For exact algebraic parameters, §4 computes an integral presentation with the shift explicitly marked, in polynomial bit time on the **expanded** lists of primitive phase representatives in a fixed explicit number field.

**Theorem C (pointed realization).** For every \(d\ge1\) and every fixed totally irrational translation as above, the pairs
\[
                           (\operatorname{Aut}(X),\sigma)
\]
that occur as marked groups are exactly \((\mathbb Z^c\oplus F,s)\) where \(1\le c\le d\), \(F\) is finite abelian generated by at most \(d\) elements, and \(s\) is any infinite-order element. Marked isomorphisms send \(\sigma\) to \(s\). A connected component of dimension \(e\) can in fact realize any rank-one group \(\mathbb Z\oplus F_0\) with \(F_0\) generated by at most \(e\) elements, and shift \(q\) times its free generator plus any specified torsion component, for any \(q\ge1\). All realizations can use primitive readouts.

## 2. From regular sequences to affine factors

For one channel, prefix sums of a finite consecutive word are the successive \(\lfloor y+j\theta_i\rfloor\), with \(y\in[0,1)\) the projected initial coordinate relative to its phase. Hence the open arcs of the refined partition, whose endpoints are the translates of the two boundaries, have distinct words, as each prefix sum increases at its own cut. The two initial endpoints differ by one clock step, so over the \(2R+1\) symbol times \([-R,R]\) the cut times are \([-R,R+1]\). The largest projected arc width tends to zero with \(R\), by irrationality. The closure of the graph of the regular code therefore gives a well-defined continuous surjection \(\pi:X\to\mathbb T^d\): any two torus coordinates in the same fibre of projection to symbolic sequences have all their projections in the closures of the same shrinking arcs, hence agree because the \(v_i\) generate the lattice. Existence on every torus point follows from density of regular points; continuity follows from compactness of the graph. Every nonempty regular word has an open realization set, and by minimality of the torus translation its occurrences along a regular orbit are syndetic (finitely many backward translates of the open set cover the torus). Thus \(X\) is minimal and the regular graph is dense in the coding graph. These facts also agree with the classical separating-cover construction.

Any two codes over the same \(x\) can differ only at boundary times. In each channel at most one time reaches the phase \(\gamma_i\), since the angle is irrational; the other endpoint is its neighbor in time and adds at most one more coordinate. The two codes differ at only finitely many places and are proximal. Consequently every continuous commuting map to the target's torus is constant on the fibres of \(\pi\). Indeed the target torus metric is translation-invariant and the images of a proximal pair have distance zero by uniform continuity. This descends the composite \(\pi'\circ\psi\) of any continuous shift-commuting \(\psi:X\to X'\) to a continuous map \(F:\mathbb T^d\to\mathbb T^{d'}\). It takes \(x+n\alpha\) to \(F(x)+n\alpha'\). The cyclic subgroup generated by \(\alpha\) is dense; fixing \(x\) and passing to a limit along \(n\alpha\to h\) gives \(F(x+h)=F(x)+F(h)-F(0)\). Thus \(F\) is affine, and continuous torus homomorphisms are the integer matrices in (1). The map is onto since \(\psi(X)\) is nonempty closed invariant in the minimal \(X'\). This also proves that the torus parameter is the maximal equicontinuous rotation factor. The same conclusion used here follows just from the finite-disagreement property, without any general theorem on all proximal extensions.

A shift-commuting continuous map has a finite symmetric coding window \([-R,R]\): its zero-time coordinate into a discrete alphabet is continuous on compact \(X\), so it depends on finitely many coordinates; covariance moves the rule to every other time. A necessary consequence is that every connected component of the pullback of a target zero-time wall lies in the union of the source cut levels for that window. If a point of such a target wall is outside this source union, the source window is locally constant there. The affected target bit takes both values in the two neighboring open half neighborhoods. Points regular for the source **and** mapping to regular points of the target are dense in both: the excluded sets are countable unions of proper toric hypersurfaces (pullbacks are proper by surjectivity). On these points the lifted map must send the regular code of \(x\) to the regular code of \(F(x)\), so the local rule would give two answers for the same word. This proves necessity.

Each wall component is the level of a primitive integer character. A finite union of distinct levels of other primitive characters cannot cover it unless one level agrees with it: parallel levels are equal or disjoint, and a nonparallel level has proper lower-dimensional intersection, of zero relative Haar measure. The assertion includes points when \(d=1\), for which the nonparallel case is absent. Therefore the infinite-orbit form of the necessary condition is that every primitive pulled-back wall belongs to one of the source wall orbits in its direction.

For sufficiency, this orbit condition supplies a finite family of source cut times containing the target zero-time pullbacks, since the latter have only finitely many components. Enlarge to a common symmetric window so each **source word**, not just each chamber, has a connected open realization set. Here is the elementary reason that enlargement works. Let \(V\) be the matrix of source rows and let \(H\) be an integral basis of their annihilator in the channel lattice, in row notation. The embedding \(V:\mathbb T^d\to\mathbb T^k\) has image \(\{z\bmod1:Hz\in\mathbb Z^{k-d}\}\), by saturating the columns of \(V\) or completing them to an integral basis. Lift the distinct per-channel arc of a word to an open box in \(\mathbb R^k\). On this box the torus projection is injective, and the possible realization components are its convex intersections with the slices \(Hz=a\), \(a\in\mathbb Z^{k-d}\). The widths of the \(H\)-coordinates tend uniformly to zero, so eventually each box meets at most one such slice. In that larger window the target bits are constant throughout each open realization set, since all pulled-back target cuts lie on its boundary or outside it. This defines the local output for every allowed source word. The sliding rule agrees with the regular target code on the dense doubly regular set; hence it extends to a continuous shift-commuting map into \(X'\), and it induces \(F\). Uniqueness follows by agreement on the same dense set.

It remains to write the orbit condition arithmetically. Since \(\omega'_{u'}\equiv\kappa\omega_u\bmod1\), multiplication by \(\kappa\) maps \(\mathbb Z+\omega_u\mathbb Z\) into \(\mathbb Z+\omega'_{u'}\mathbb Z\). It is onto on the real quotient. Its kernel consists of the classes of \((1/\kappa)\mathbb Z+\omega_u\mathbb Z\), so has cardinal \(|\kappa|\) by irrationality. The target primitive phase \(a\) pulls back under \(F\) to the \(|\kappa|\) levels of \(\kappa u\cdot x=a-u'\cdot\beta\). These are exactly the distinct \(Q_u\)-classes in the corresponding fibre; collapsing equal target phase orbits is harmless because their lifts differ by source time shifts. Thus the boundary condition is precisely (2). Surjectivity of \(B\) on torus tangent spaces also makes \(B^{\mathsf T}\) injective on the target normal span, so different target primitive directions cannot spuriously merge. A conjugacy is characterized by unimodular \(B\) and equality of the full pulled-back boundary orbit union with the source union: apply the criterion to the inverse affine map and use uniqueness.

Coverage alone at the initially given radius does **not** suffice. Take the circle, zero-phase source rows \(2,3\), and \(0<\alpha<1/6\) irrational. The target is the primitive row \(1\) with phase \(1/3\), and \(B=1,\beta=0\). Its two zero-time walls are already source walls at radius zero. But the source word \((0,1)\) occurs both on \((1/3-\alpha,1/3)\) and \((2/3-\alpha,2/3)\); only the former has target bit 1. The fineness step, or direct word-fibre verification, is essential for a finite-window rule.

## 3. Exact arithmetic cosets of all translations

Fix \(B\) in (1). For each target direction let
\[
 A_{u'}=\{y\in Q'_{u'}:p_\kappa^{-1}(y)\subset D_u\},\qquad
 E_{u'}=\{e\in Q'_{u'}:D'_{u'}-e\subseteq A_{u'}\}.
\]
These sets are finite. The first is obtained by grouping the **distinct** members of \(D_u\) by their image under \(p_\kappa\) and retaining groups of size \(|\kappa|\). In particular a partial fibre is not enough. The second can be found by picking any \(a_0\in D'_{u'}\), trying \(a_0-y\) for \(y\in A_{u'}\), and testing the other points. This procedure does not enumerate \(|\kappa|\) hypothetical source preimages when they are missing. Condition (2) is exactly that each \([u'\cdot\beta]\) belongs to \(E_{u'}\).

We record the component-clock observation for general primitive rows \(U\) generating \(\mathbb Z^e\) and a totally irrational \(\zeta\in\mathbb R^e\). This applies to either menu's primitive directions, as they generate the same ambient lattice as a group or a larger one containing the original rows, hence the full lattice. Use distinct signed representatives, and connect indices lying in the same minimal rational dependence (a vector-matroid circuit). The spans of the resulting components form a direct sum: every relation is a linear combination of circuit relations by eliminating one index at a time, and thus its restriction to each component is a relation. The integer lattices generated on the components likewise sum directly to \(\mathbb Z^e\). For a component \(D\) let \(\zeta^{(D)}\in\mathbb R^e\) be the unique real vector giving the value \(u\cdot\zeta\) on the normal rows in \(D\), and zero on all other rows. This exists by the direct span decomposition and \(\sum_D\zeta^{(D)}=\zeta\).

If \(u\cdot x=t_u\,u\cdot\zeta\bmod1\) for integer \(t_u\), every relation \(c\) on the rows gives
\(\zeta\cdot\sum_uc_u t_u u\in\mathbb Z\).
Rational independence makes \(\sum_uc_ut_u u=0\). On any circuit the coefficients \(c_ut_u\) are proportional to the original unique relation with all coefficients nonzero, so \(t_u\) is constant on that circuit, thus on its component. Conversely component-constant \(t\) satisfies every relation and is realized by \(\sum_D t_D\zeta^{(D)}\bmod1\). The resulting subgroup is the **component-clock lattice** \(\Gamma_0\cong\mathbb Z^c\), since each nonzero normal reads an irrational clock and the rows generate. This is a clock-on-relations argument, not an assumption that all relative phases of the menu coincide.

For every selection of one \(e_{u'}\in E_{u'}\), the solutions for \(\beta\), if any, are one coset of this lattice for the target: subtracting two solutions gives precisely the displayed homogeneous equations. Different selections give disjoint cosets. To compute the list for exact algebraic data, first solve (1) for \(B\) by representing each \(\alpha'_j\) in the rational span of \(1,\alpha_1,\ldots,\alpha_d\) and checking integrality of all coordinates. The primitive phase sets and their finite residue operations are exact: equality in any \(Q_u\) is tested by solving over \(\mathbb Q\) for the coefficients of \(1,\omega_u\), and requiring those coefficients integral. Work over a common real algebraic number field by any exact presentation.

For a selected tuple \(e_{u'}\), let \(\widetilde e_{u'}\) be real algebraic representatives. We seek times \(t_{u'}\in\mathbb Z\) with
\[
 u'\cdot\beta=\widetilde e_{u'}+t_{u'}\,u'\cdot\alpha'\pmod1 .
\]
For each basis vector \(c\) of the integer relation lattice, first test whether \(\sum c_{u'}\widetilde e_{u'}\) is \(h_c\cdot\alpha'\bmod1\) for some integer \(h_c\), again by rational coordinates. If not, the selection is impossible. Otherwise impose \(\sum c_{u'}t_{u'}u'=-h_c\). This uses the integer relation basis because the row image in the torus is the annihilator of that lattice. Solve the latter rational linear system after setting one time per component to zero. There is a unique solution if it is consistent; the homogeneous kernel consists exactly of the component constants already proved by circuits. The normalized solution is integral exactly when the original system has an integral solution, since any such solution subtracts integer constants on its components. An integral left inverse of the primitive row embedding recovers \(\beta\) from the solved right sides. This yields all translations, not just a necessary condition on their residue classes. The enumeration can be exponential in the number of target directions, and primitive phase expansion itself is not claimed polynomial in binary \(|m_i|\).

## 4. Exact automorphism presentation

For an endomorphism \(B=I\) by uniqueness in (1). The finite orbit inclusion (2) becomes \(D_u-[u\cdot\beta]\subseteq D_u\). The two sets have equal cardinality, so the inclusion is equality and the inverse translation also lifts. Thus every endomorphism is invertible. Composition is addition of the translations by uniqueness, and the automorphism group \(A\) is identified with
\[
 A=\{\beta\in\mathbb T^d: [u\cdot\beta]\in G_u\ \forall u\},
 \qquad G_u=\{a\in Q_u:D_u+a=D_u\}.
\]
For the present directions \(D_u\ne\varnothing\), and each \(G_u\) is finite: its translations act freely on \(D_u\), so its order divides \(|D_u|\). The image of the homomorphism \(A\to\prod G_u\) has kernel the component-clock lattice \(\Gamma_0\), proving the free-rank and finite-generation assertion. The character lattices generated by the components form an actual integral direct sum, so their dual torus splits into a product and these constraints are separate across components. This proves the claimed component decomposition. Torsion of \(A\) lies in the torus; since it is finite it embeds in \((\mathbb Z/m_0)^d\) for some \(m_0\), hence is generated by at most \(d\) elements (for each prime its elements killed by that prime lie in the corresponding \(d\)-dimensional torus torsion).

The group is already stabilized. If a continuous self-map commutes only with \(\sigma^h\) for an integer \(h\ge1\), its composite with the torus projection still descends by finite disagreement along multiples of \(h\). The vector \(h\alpha\) is still totally irrational, so the induced affine map is again a translation. The zero-time output of this map depends on some finite window by continuity alone. The necessity argument of §2 for just that output then gives \(D_u-[u\cdot\beta]\subseteq D_u\) for every \(u\). Thus the same translation has a shift-commuting lift by (2), and the two maps agree on the doubly regular set. In particular all centralizers of the positive powers are the very same subgroup of homeomorphisms. The single ordinary Sturmian case of this assertion is known, as in Hartman–Kra–Schmieding, Example 3.3.

Here is a finite presentation retaining the marked shift. Let \(m=\operatorname{lcm}_u |G_u|\) (including 1 where the stabilizer is trivial). On the \(m\)-torsion of \(Q_u\), identify the class of \((p\omega_u+q)/m\) with \((p,q)\bmod m\); this is an isomorphism from \((\mathbb Z/m)^2\) by irrationality. Denote the image of \(G_u\) by \(G_u[m]\). Every \(\beta\in A\) satisfies \(m\beta\in\Gamma_0\), and the corresponding larger set of torus points is parametrized without repetitions by
\[
           (k,a)\in\mathbb Z^c\times(\mathbb Z/m)^d,\qquad
           \beta=\frac{\sum_D k_D\alpha^{(D)}+a}{m}\bmod1 .          \tag{3}
\]
For the inclusion \(\{m\beta\in\Gamma_0\}\) in this parametrization, write the equality on the torus and choose any integral correction after lifting. For injectivity, apply a row \(u\) in each component: an equality of torus points gives \((k_D-k_D')\omega_u\) integral after adding the integer \(u\cdot(a-a')\). Irrationality forces \(k_D=k_D'\), and then \(a=a'\bmod m\). Under (3), membership in \(A\) becomes the finite set of linear congruence constraints
\[
         (\,k_{D(u)},\,u\cdot a\,)\bmod m\ \in G_u[m]\quad\text{for all }u.
                                                                    \tag{4}
\]
Let \(\mathcal L\subset\mathbb Z^{c+d}\) be the full preimage of (4). It contains \(m\mathbb Z^{c+d}\). The marked presentation is
\[
        A\cong \mathcal L/(0,m\mathbb Z^d),
             \qquad \sigma\ \leftrightarrow\ (m,\ldots,m;0).         \tag{5}
\]
Here the shift corresponds to translation by \(\alpha=\sum_D\alpha^{(D)}\). Formula (5) computes actual torsion and actual roots of the shift, not just roots after dropping torsion. For example a \(q\)-th root requires \(q\mid m\) and a point in (4) with \(k_D=m/q\) for every component and \(q a=0\bmod m\).

For algebraic expanded data, compute \(G_u\) by testing the at most \(|D_u|\) shifts that send a fixed point to another point. In field coordinates, solve \(m a=p\omega_u+q\) for the integer pair of each representative to obtain \(G_u[m]\). The denominator choices only affect \((p,q)\) by multiples of \(m\). The binary length of \(m\) is at most \(\sum_u \log_2(\max(2,|D_u|))\). From subgroup generators modulo \(m\) one computes their integral preimages by appending \(m\mathbb Z^2\), then the simultaneous preimage \(\mathcal L\) by integer linear constraints and Smith or Hermite reduction. These operations are polynomial in the written sizes, including the expanded exact coordinate lists in a fixed field. The pointed group presentation requires no search over the potentially much larger full group \((\mathbb Z/m)^{c+d}\), and makes no polynomial claim for constructing a finite-window local rule on a huge language.

## 5. Realizing the whole pointed range

The necessary restrictions in Theorem C follow from §4, including infinite order of the shift. To prove sufficiency first consider a block of \(e\) coordinates intended to be a single matroid component. Take the coordinate axes as primitive normals, and when \(e>1\) also their sum \(u_*=(1,\ldots,1)\). This is one matroid component, since the axes together with \(u_*\) form a circuit. Let \(K\subset\mathbb T^e\) be any finite product of coordinate cyclic grids; every finite abelian group generated by at most \(e\) elements has such a representative. Fix \(\eta\in K\), take a rational lift of it, and fix \(q\ge1\). In the real lift of this block define
\[
                       \beta_*=(\alpha+\eta)/q .
\]
For each primitive normal \(u\) above, take \(D_u\) to be the finite subgroup of \(Q_u\) generated by \([u\cdot\beta_*]\) and the image of \(u(K)\). It is finite because \(q[u\cdot\beta_*]=[u\cdot\eta]\), and each of its elements is realized by choosing a primitive channel with that phase. The resulting normal rows still generate the ambient lattice. Since \(D_u\) is itself a subgroup, its translation stabilizer is exactly \(D_u\).

We claim \(A=\mathbb Z\beta_*+K\). The inclusion from right to left follows from the definition. For the reverse, for any allowed translation \(x\) write
\[
             u\cdot x =
         a_u \omega_u+j_u\,u\cdot\beta_*+r_u\bmod1,
       \quad a_u,j_u\in\mathbb Z,\quad r_u\in u(K),
\]
using rational lifts for \(r_u\). This gives normal clock coefficient \((q a_u+j_u)/q\) plus a rational remainder. In each integer row relation the resulting combination is an integer; rational independence of \(1,\alpha_1,\ldots,\alpha_e\) kills the clock combination even with those rational remainders. By the circuit argument, the integers \(q a_u+j_u\) have one common value \(s\) on the entire connected block. After subtracting \(s\beta_*\) the phase at each normal becomes
\[
               r_u+\frac{j_u-s}{q}u\cdot\eta
                 =r_u-a_u\,u\cdot\eta\bmod1 .
\]
In particular each coordinate of the remaining point lies in the prescribed cyclic grid, so the remaining point belongs to \(K\). This proves the claim. Any nonzero multiple of \(\beta_*\) has non-torsion coordinate(s), so \(A\cong\mathbb Z\oplus K\) and the shift is \(q\beta_*-\eta\). Thus the torsion term can be chosen freely (use its negative in the construction).

For general \(c\le d\), split the \(d\) coordinate positions into \(c\) nonempty blocks and place a cyclic decomposition of \(F\) on the coordinate grids (pad with trivial groups). There are no cross-block normals. The resulting group is the product of the blocks; the torus translation on each block is totally irrational in its coordinates. An infinite-order target marked element has a nonzero vector in the free quotient. A unimodular change of free basis takes it to \(q(1,\ldots,1)\) with \(q\) its positive gcd, since the all-ones vector is primitive. Decompose its torsion coordinate across the chosen grids and use this same \(q\) with the corresponding twist on each block. The constructed \((A,\sigma)\) is therefore the prescribed marked pair, for this fixed \(\alpha\).

For instance on the circle take \(K=\{0,1/2\}\), \(q=2\), \(\eta=1/2\). The free generator \(\beta_*=(\alpha+1/2)/2\) has square equal to the shift times a nontrivial order-two translation. No element squares to the actual shift, despite its class being twice a generator in the free quotient. With \(\eta=0\) the same abstract group does admit a square root. In higher dimension independent axes with one phase each give one clock per component, whereas including the sum direction with one phase locks those clocks within a connected block.

## 6. Boundaries of the claims

The stable connectedness of a fine source cylinder is the elementary quotient-box fact for mechanical menus, used here for a map sufficiency theorem rather than for word enumeration. The theorem is for pairs of such mechanical systems and does not assert that every symbolic factor outside this prescribed target class is again mechanical. Nor does it treat a general cut into arbitrary subsets of a torus, for which covers of boundaries need not imply constancy on observed words. The model is a \(\mathbb Z\)-subshift with a torus parameter of any finite dimension, not a higher-rank shift action. Results on almost automorphic extensions, circle codings, and centralizer realizations in other symbolic classes are attributed in UPSTREAM.md.
