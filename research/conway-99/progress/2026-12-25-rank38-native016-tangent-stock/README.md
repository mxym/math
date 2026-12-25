# Paying native 016 tangencies with actual 028, 020 and 018 fields

Zhang, Yongxian

At rank 38, if there is **no genuine 018**, the sum M of true 337s and unoriented true 026s is at least **59,985**. This removes all 311 integer mass levels from 59,674 to 59,984 above the [previous endpoint](https://github.com/mxym/math/commit/be8e7fdc7753dbda2f6cd89cf48f105f8e172d36). No condition on existence of 337, on genuine 026, on Fanos, on 020, or on the number of 016s is needed. At least **609,956 different true represented long axes of centered squares 70–90** are then required by the [published high-shelf quadratic](https://github.com/mxym/math/commit/a2ddc704313398b1b5db66648265bab4df85c310). Neither quantity is a matching upper bound, and this is not an exclusion of the full no-018 branch.

With n the number of genuine **unoriented 018** lines, the same tangent method, allowing all colors simultaneously, gives

    M + 32 n ≥ 55069,   M + 100 n ≥ 56372,
    M + 400 n ≥ 57709,  M + 1400 n ≥ 57976.

These are separate necessary inequalities on the same M,n; they are not four additive supplies. The no-018 certificate uses the entire 514-histogram domain, not the 467-histogram endpoint specialization. The four general certificates use the 526-histogram unrestricted domain. For n=0 take the stronger 59985, not merely an extrapolation of the general inequalities.

## A scarcity bound on real pairs, rather than independent raw-shell estimates

Write D for the number of actual unoriented 016 lines and b_j for the number of their unordered pairs at absolute dot j. Let U=C028/2 be the number of all native unoriented neutral lines of norm 28; nonunit ones need not be dropped. The [rank-38 native quotient](../2026-12-20-rank38-337-seven-common-pair.md) has dimension six and square discriminant, hence is isometric to the ordinary dot product over F7. A 016 line reduces to one of the 8428 projective points of norm 2, with exactly two norm-two orientations. Orient all sources in each occupied point with the same residue v. Two different sources in this one class have actual dot 2 or −5, because |dot|≤8, dot ≡2 mod 7. Let z+ and z− count these two sorts, summed over the whole graph, and z=z++z−. No repeated input orientations are counted.

* Each positive pair has a native 028 difference. Each negative pair has a native 042 difference. In both cases the [true 016 Sidon theorem](../2026-12-24-all-016-sidon/README.md) gives at most one source pair per unoriented physical difference over the entire graph. In particular z+≤U. Independently, summing the squared sums of all aligned fields in each class gives 10z−≤16D+4z+.
* Put an edge on each minus pair within a class. A triangle has true sum x of square 48−30=18 (hence signed unit) and residue 3v. Four pairwise adjacent fields would have sum of square 64−60=4, contradicting the neutral minimum 14. Each class containing a triangle can be paid by a **different** true 018: the projective residue of x determines the projective v. This last claim chooses one x per class; it does not equate the number of all triangles with n.
* In a triangle-free class of m sources, Mantel gives e−≤e++m/2 since e−+e+=binom(m,2). In a class with a triangle, Turán gives e−≤floor(m²/3) and thus e−≤(5/2)e++m/2+3/2. Indeed the latter is 14e−≤5m²−3m+6: for m≥6 this follows directly from (m−3)(m−6)≥0, and m=3,4,5 are checked with the floor. Thus z≤(7/2)U+D/2+(3/2)n on the full rank, or **z≤2U+D/2** when n=0.

There is a second, complementary real cap. By the [two-partner 016 theorem](../2026-12-21-norm16-long-sum-and-unit028-marks.md), the actual angle-eight graph consists of triangles and isolated lines. The three sources in a triangle have orientations g+u+v=0 and internal dot −8, so all three have norm-two residues on **different** projective points (−8 is not ±2 mod 7). Let s=D−b8 be the number of isolated physical 016s. A minus pair (f,g) whose g lies in such a packet satisfies

    f·u + f·v = 5,    f·u ≡ f·v ≡ −1 mod 7.

The signs can be chosen coherently by fixing g and orienting its other packet members to sum zero. Neither u nor v is the same projective physical line as f. The angle bound and the sum force the products to be 6 and −1 in some order. Thus each incidence of a minus pair with a packet endpoint yields an actual angle-six pair, hence an actual 020 difference. To recover the input incidence from that angle-six pair it suffices to designate its packet endpoint: only one of its two packet partners can have the same projective native point as the other end. A minus pair with **two** packet endpoints produces two incidences, and a packet–packet angle-six pair can receive at most two; a packet–isolate pair produces and can receive only one. The two classes of charged pairs are disjoint. Therefore the number of minus pairs with at least one packet endpoint is **at most b6**, not 2b6. The pure-016 Sidon property gives b6≤G020/2, but using the actual pairs is at least as strong.

Apply the preceding Mantel/Turán proof solely to the s isolated lines. Combining with z+≤U gives the second cap

    z ≤ (7/2)U + s/2 + b6 + (3/2)n,
    z ≤ 2U + s/2 + b6                         if n=0.

Use whichever cap is stronger; do not sum the two. In particular when n=U=b6=s=0 no native point can represent two actual 016s.

## Physical projective-angle upper bound

On the norm-two projective sphere use the five relations: equality, then absolute residue product 0,1,2,3 between different points. Their valencies are 1,1225,2352,2400,2450. Dot here is modulo seven and 'absolute' identifies j and −j, not a physical ordinary absolute product. In particular, while the ordinary b2+b5 counts all pairs at finite absolute residue 2, it includes the z pairs at equal projective points. Distinguish these two relations.

The checker lists the 8428 points, generates the full 5×5 intersection matrix at a representative of every relation, and verifies four rational positive kernels by their square identities. These matrices suffice because Witt extension sends any ordered pair in a given relation to any other: choose orientations with equal products, use the isometry on their spans (including degenerate spans of distinct tangent points) and extend. The four kernels have unit diagonal and off-diagonal values, in the relation order above, given by

    1/25,    0,     1/50,    −1/25
       0,  1/48,   −1/48,     0
   −1/25,    0,     1/50,     0
   3/175, −1/42, −1/300,    3/175.

For each full symmetric kernel P, the verified P²=cP with c>0 certifies positive semidefiniteness. The constant kernel and four pairwise-distinct primitive lines span the full five-relation algebra (the five value vectors are linearly independent). The degree-2400 graph on distinct points of absolute product 2 has the other eigenvalues −50,−8,48,48 on those four nonconstant spaces in some order, as verified by multiplication. With multiplicities m_v of actual 016 source lines, sum m_v²=D+2z and mᵀAm=2(b2+b5−z). Consequently

    b2+b5 ≤ (1176/8428) D² + 24D + 49z.

More precisely, for any of the four kernels P, half its nonnegative quadratic form is

    D/2 + Σ_j b_j P(rel of j if distinct) + (1−P(tangent)) z ≥ 0.

All four multipliers of z are positive. Hence substituting any one of the genuine upper bounds on z gives a valid original-coordinate inequality. These are upper constraints on the same population of possible tangencies, not independent supplies on each pair or a shortcut treating 8428 residues as actual marks.

## Exact certificates and replay

The no-018 certificate has no auxiliary conditioning on D, b8, or their moments. Its 104 nonzero rational multipliers give exactly M≥62658320152/1044581. It directly uses the two kernel upper resources and the physical b6 packet charge. The other four exact values are stored in prices.b64; their ceilings above use integrality. In the no-018 identity the two discovery rows retain a formal +42n inside the bound on z; this is zero by that domain’s exact n=0 equality and is not used on the unrestricted domain. The checked domain only removes the genuine fields stated in each hypothesis, not their raw nonunit relatives.

    python -I -u verify.py ATLAS_DIRECTORY BASE_PY SOURCE_TAR_GZ ATLAS_PYTHON

Same hash-pinned atlas, baseline and scalar-fan archive as the [three-pencil replay](https://github.com/mxym/math/commit/03e194c7faf28cea094f547ba1bdd9821ea5c340). The finite sphere, all rational projection checks and the 221-coordinate identities are rebuilt without a numerical optimizer. The rank-38 overall problem remains open.
