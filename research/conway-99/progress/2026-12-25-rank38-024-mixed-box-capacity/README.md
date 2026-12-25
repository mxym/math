# Rank 38 with no raw 016/026: a 024 price for all mixed boxes

Zhang, Yongxian

Assume rank 38 and both **raw** absences G016=G026=0. Let B be the positive 337 inventory. With the definitions of [the global mixed-box inequality](https://github.com/mxym/math/commit/8f7b2863ca716b0e7acec7b99475dd96496e2a73), put
     
    u=2239139/2160231, v=162274/2160231, w=11867800/213862869, b=843941271446/71287623.

The established full-domain requirement is B+uT0+vT1−wE8≥b. T0 and T1 count the SAME (020,024,028) physical box population sorted by original residue of its 028 axis, native or nonnative. Our new per-axis upper bound below implies

    B+30u L024−w E8≥b.

If B=0, then E8≥1772, E6≥7678, L024≥384 (unoriented actual 024 axes). If no native mixed box occurs either, L024≥520. None is an exclusion of the whole face.

**Finite matching bound.** Fix one true 024 q, write its true 018 splits q/2±t. Ordinary t²=12, and for two distinct splits their centered products are 0 or ±2 by the absences. On an aligned finite projective ray, the physical centers are mutually −2. A coherent signed clique has size at most four, as a five would give raw 026. Use the [Klein-quadric polar star theorem](https://github.com/mxym/math/commit/3775ef91f292ac4926df84ba9018e2a36d2a9925). At a base ray of multiplicity i normalize the small-angle neighbors to have physical product −2 against a chosen base center t. For a different such ray set z=t'−t in the original finite space. The nonzero z are null in (q,t)-perp, a split four-space (orthogonal two-space determinant 24·12 square and original six-space determinant square). Identify its null rays with the row×column grid of rank-one 2×2 matrices. For any other z'', z·z''=t'·t''+2 mod 7; on distinct rows and columns this belongs to {2,4}, since the determinant cross product is nonzero. In the same row or column all such lifts have mutual product −2; thus that whole row or column has at most 4−i actual occurrences, since the i central repeats belong to the same clique too.

Give these occurrences their actual row-column edges in a bipartite multigraph, including repeated entries. By the bipartite edge-coloring theorem it partitions into at most 4−i matchings. In one matching the selected actual z are distinct nonzero vectors, with every pair product 2 or 4. Model the split form by the polarized determinant (isometric by the finite form classification); enumerate all 384 nonzero rank-one matrices and join on these two products. Fixing the first vector is permitted by Witt transitivity on nonzero null vectors. Among maximal cliques containing this vertex there are exactly 1274 fours and 147 sixes. Therefore there are at most 6(4−i) different-fiber small-angle neighbors per physical occurrence in this fiber. Any two small-neighbor fibers of multiplicities i,j must satisfy i+j≤4: sign them to use the same flat and apply its coherent bound. There is no division by the number of rays here.

**Actual multiplicities.** Write h_i for the number of rays of multiplicity i, n=Σi h_i, d=Σ binom(i,2) h_i, z for the number of different-fiber small pairs. Then d=T0(q), z=T1(q). The previous star bound gives n≤38 already when combined with the physical support-frame bound: the [true 024 frame](https://github.com/mxym/math/commit/98a0c2bafa25911257c2539a15fe5985ec2df7d8) requires (63/10)n²≤144n+8(d+z), and the prior 8-grid bound gives d+z≤12n. Our stronger 6-matching bound gives z≤9n−6d by summing 6(4−i) over occurrences. For i=1..4 let D_i be the smaller of 6(4−i) and the total number of other physical occurrences in *distinct* fibers of eligible size j≤4−i. We also have
     
    2z≤Σ i h_i D_i,
    z≤h1 D1 + min(2h2(h2−1), h2 D2).

The latter counts all pairs involving a singleton, then the 2×2 contacts among double fibers (no other contact can avoid singletons). Do not count an intra-fiber pair in z.

Any two multiplicity ≥3 rays are physically and finitely perpendicular when distinct; a double ray is perpendicular to every ≥3, and every ray to any distinct full fourfold ray. After scaling by 12 the finite q-perp form is isometric to a five-dimensional sum of squares: det(q-perp)/12^5 is a square (q²·12 square and original determinant square). The normalized rays have length one and permitted mutual products 0 or ±1. After fixing j mutually orthogonal unit rays their common perpendicular has the same unit model of dimension 5−j. In dimension ≤3 a compatible ray set is orthogonal (the perpendicular to a unit vector is anisotropic in residual dimension one or two). In dimension four the exact finite maximal-clique census anchored at a ray gives 1358 fours and eight sevens, hence at most seven occupied compatible rays. Therefore h3+h4≤5; if h3+h4≥2 then h2+h3+h4≤5, and if it equals one then h2≤7. Likewise if h4≥2 then total occupied rays≤5, and if h4=1 then total≤8.

Exhaust all integer h_i with n≤38 and all the above constraints. For each take z at its rounded upper bound and discard the histogram if even that cannot meet the real frame floor. The maximum of ud+vz is exactly 30u in this relaxation, uniquely at five fourfold rays and nothing else (n=20,d=30,z=0). The next ceiling outside that pattern is 21418957/720077. With d=0 the upper bound is 306v. No local realization is asserted.

**Rounding and genuine equality geometry.** Regardless of B, the prior polar theorem gives T1+8T0≤52E8 and ≤12E6. Set H=u/8>v. For B=0, first E8≥ceil(b/(52H−w))=1772; then E6≥ceil((b+1772w)/(12H))=7678 and L024≥ceil((b+1772w)/(30u))=384. With T0=0 use 306v in place of 30u. These per-axis costs may not be added independently for the same mixed boxes.

If a q achieves the unique extremal type, each full ray gives a sum of four coherently oriented centers, a real integral field of norm 24. These five fields and q are pairwise orthogonal real 024 axes. Moreover two centers on different rays give a (024,024,024) box on q, with the other two axes t+t' and t−t'. There are exactly 160 such pairs, all yielding **320 distinct other 024 axes perpendicular to q**: with any fixed two 024 axes in the box a third axis is unique by the same fixed-two-axis proof as in the linked mixed-box paper (half-width (24+24)/4=12 exceeds 10). This is a price on an exact extremal q only, not a contradiction.

Reproduce with standard Python `python3 -I verify.py`. The helper is an upper-bound relaxation; lower cut values are the exact published dual, not fitted from these local cases.
