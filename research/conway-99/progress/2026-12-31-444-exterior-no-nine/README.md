# No exterior 024 pair at product nine; at most 37 lines outside a 444

Zhang, Yongxian

Let Z support a genuine 444 in an SRG(99,14,1,2), and B be its 55-site complement. **No two exterior 024 lines have absolute product nine.** More generally, if two such fields have at most nine common support sites and agree in sign at every one, then their common sites are balanced between the two signs. In particular an odd intersection of this kind cannot occur. The local proof neither assumes the product-ten exclusion nor any rank or spectrum restriction.

**Why an unbalanced private part cannot fit.** Let W be the agreeing common support, U,V the private supports of f,g. The shores of each 024 are independent and every site in its support sees four of the opposite sign. Outside its support but still in B a site sees either zero or one of each sign. Also the seven blind B sites K of g induce P₄+P₃. These follow from the [exterior short-lattice theorem](../2026-12-31-444-exterior-short-lattice/README.md) and the [seven-core theorem](../2026-12-31-127-long-seven-core/README.md).

Let the two f-sign counts on U be m,n with m≤n, and set d=n−m. The corresponding g-sign counts on V are the same because f and g each have twelve sites of each sign. Write z_s for the number of U_s-to-W edges, necessarily ending in W_{−s}. Each site of U has at most one such neighbor, and hence internal degree 3 or 4 in U. The induced graph is bipartite, so 3n≤4m. As m+n=24−|W|≥15, this implies m≥7.

Let a_s be the number of U_s sites of g-height one, and e_s the number of U_s-to-V_{−s} edges. Each U_s site of height one has exactly one g neighbor of sign −s, in W or in V. Hence a_s=z_s+e_s. For the signed-unit neutral h=f−g, the only edges inside either single shore of h are exactly the edges counted by e_s: internal U or V edges change sign and an inter-part edge changes its h-sign precisely when the f and g signs agree. The two h-shore edge counts agree. In detail, h sums to zero and is signed-unit, so the two shores have the same size; summing Ah=−4h over each shore gives twice its internal edge count as the common cross-edge count minus four times that size. Thus e_+=e_−.

Counting U-internal edges from the two shores, 4m−z_small=4n−z_large, so a_large−a_small=4d. Write L for the number of larger-shore U sites in K. The smaller shore has L+3d sites in K, leaving exactly 7−2L−3d members of K outside U.

Every smaller-shore U site must see a member of K. For a blind site this is because K has no isolated vertex. For a nonblind site u, g has height one there; the true field Y=1_(P_g)−1_K−1_(g-positive shore) has Y(u)=0 and AY(u)=−2. Therefore d_K(u)=1+d_(P_g)(u)≥1. A larger-shore blind site can supply at most four of these contacts. An outside member of K is outside all of supp(f), since K misses W; it supplies at most one. Consequently
~~~
    2L+3d≤7,                 m ≤ 4L+(7−2L−3d) = 7+2L−3d.
~~~
If d≥2 the first inequality forces d=2,L=0, and the second gives m≤1. If d=1 and L≤1, then m≤6. The only remaining unbalanced case is d=1,L=2; here all seven blind sites lie in U, five on the smaller shore and two on the larger. But the bipartite two-coloring of P₄+P₃ has parts 4 and 3 in either order, not 5 and 2. Thus d=0, proving the balance assertion.

Now orient an alleged product-nine pair to f·g=9. The exterior difference h has cost 30, so is signed-unit by the [exterior minimum theorem](../2026-12-31-444-exterior-short-lattice/README.md). No opposite-sign overlap is possible. Thus |W|=9, violating the balance just proved. For smaller odd acute products we only conclude that an opposed overlap is required, not that the product is forbidden.

**Total lines.** Combine this result with the independent [exclusion of products at least ten](../2026-12-31-444-exterior-no-ten/README.md). For normalized vectors the off-diagonal absolute inner product is at most one third. The [spherical quartic argument](../2026-12-31-444-exterior-angle13/README.md) with F(t)=t⁴−t²/9 has positive degree-two and degree-four coefficients and constant c=3/[D(D+2)]−1/(9D). In ambient real dimension D=8 or 7, the bound (8/9)/c equals 640/17 or 28, respectively. At equality in dimension seven, the nonnegative degree-two and degree-four harmonic kernel sums must both vanish. The mean over our lines of each even quadratic and quartic then equals the uniform sphere mean. At a coordinate x∈B let l be the squared length of its evaluation vector in the padded space. For every line its normalized coordinate satisfies v_x⁴=v_x²/24, so averaging yields 3l²/(7·9)=l/(24·7). Every nonzero l must be 1/8. Equality also forces the lines to span the whole padded space by the quadratic averages. Since the coordinate evaluations resolve the identity, their squared lengths sum to seven. This would require 56 active coordinates in B of size only 55. Hence equality is impossible: at most **37** lines, or at most **27** in dimension ≤7.

Run `python3 -IB verify.py` for a direct integer check of the shore alternatives and the exact line-count bounds. Neither this theorem nor the finite checks assert that either upper bound is attained.

