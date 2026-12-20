# An upper bound of 502 norm-14 lines in global seven-rank 40

Zhang, Yongxian · 2026-12-20

In a hypothetical SRG(99,14,1,2) with r=rank_7(27I−9A+J)=40, take the integral negative eigenspace L. Its norm-14 vectors form at most 502 pairs of opposites. More precisely, if c of the pairs reduce into the radical of L modulo seven, their total number is at most 502−7c. Unlike the at-most-28 pairs at r=42, this does not claim orthogonality of the whole rank-40 shell. No graph automorphism or Baker subclass is assumed.

**Colors of norm-14 lines.** The four-dimensional nonsingular unit summand of L mod 7 has nonsquare determinant, by the previously calculated seven-adic Hasse invariant. Write U for this four-space. It has Witt index one. A nonradical norm-14 vector has a nonzero isotropic image x∈U. Up to signs there are 150 such x (50 projective points each with three scalar colors): split U as a hyperbolic plane and an anisotropic two-plane, and count isotropic lines. With one hyperbolic coordinate normalized to 1 there is a unique other coordinate for each of the 49 anisotropic-plane vectors. For first coordinate zero the anisotropic-plane component must vanish, giving one further line. Distinct isotropic lines are not perpendicular. Orient the graph roots within each nonempty color so the actual vectors have exactly the same representative x (not merely the same line).

By the [intersection result](../../../../conway99/2026-12-20-norm14-fano-overlap-four.md) |f·g|≤4 for any f ≠ ±g. Thus all radical lines are mutually orthogonal and orthogonal to every other root. Distinct roots within one color are also orthogonal. Between colors x,y for which the mod-seven inner product is not ±3, the true inner product is uniquely determined by its residue in the interval [−4,4] (namely 0,±1,±2). So, if a color has m_x roots up to sign, the real differences of its oriented vectors span a space V_x of dimension m_x−1; take V_x=0 for empty colors. Whenever x,y are different colors and their pairing is not ±3, V_x and V_y are thus orthogonal. All V_x lie in a real space of dimension at most 44−c.

**Auxiliary finite Gram.** Index the 150 colors by x. Let S_xy=1 for the same projective line, zero otherwise (50 all-ones 3×3 blocks). Let A_xy=1 if their pairing mod 7 is ±3; this is independent of sign representative. Each color has one such neighbor in each of the other 49 projective lines, so A1=49·1, AS=SA=J−S. If x,y are different colors of the same projective line, they have no common color neighbor. If their projective lines differ, put b=(x,y)≠0. A common neighbor w may be uniquely oriented by (w,x)=3, with (w,y)=±3. For either sign, in w=a x+d y+h these equations fix nonzero a,d and an anisotropic-plane vector h in the complement of span{x,y}. Isotropy of w is (h,h)=−2adb≠0. In an anisotropic binary space over F₇ every nonzero prescribed norm has eight solutions: up to a nonzero factor the norm is the extension-field norm F₄₉→F₇ with kernel of order eight. Thus we get 16 common neighbor colors and

    A²=49 I + 16(J−S).

On the orthogonal complement of the block constants S/3 one therefore has A²=49I. The negative-seven orthogonal projector on that complement is

    E = (I−A/7)(I−S/3)/2.

It annihilates the constant vector; its diagonal is 1/3, and its entries on edges of A are −1/21 (expand AS=J−S). Real unit vectors h_x can now be chosen with Gram (E+J/21)/(8/21) and a common unit direction e with ⟨e,h_x⟩=1/√8. Indeed take the direct orthogonal sum of a Gram representation for E and a constant coordinate 1/√21, then normalize. If A_xy=1 these h_x,h_y are perpendicular by construction.

**Dimension count.** The subspaces V_x⊗span(h_x) are pairwise orthogonal: for distinct indices either their first or their second factors are orthogonal. Their orthogonal projectors thus sum to at most the identity. Take the trace after compression onto the (44−c)-dimensional slice of first-factor vectors tensored with e. The x summand contributes ⟨e,h_x⟩² dim(V_x)=dim(V_x)/8. Consequently Σ dim(V_x)≤8(44−c). Each nonempty color contributes at most one additional representative to its root count, while there are at most 150 nonempty colors. Adding the c radical lines proves

    # norm-14 lines ≤ c + 150 + 8(44−c) = 502−7c.

This bound concerns pairs of signs; twice it bounds the number of actual signed lattice vectors. The finite-geometry construction imposes necessary restrictions on shells but does not establish that any of the projected colors is attained.

