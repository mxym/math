# Four prism components cannot all face the same exterior triangle

Research progress, 2026-12-20. Zhang, Yongxian.

Fix any triangle in a putative SRG(99,14,1,2). If its wing diagram has at least four full triangular-prism components, an exterior triangle cannot be monochromatic in the face signs of four of them. In particular an exterior triangle is monochromatic in at most three of the root's full prisms. This does not require six prism components or a partition of the exterior into triangles.

As in the [two-prism sign note](2026-12-20-two-prism-sign-cells.md), each far vertex meets exactly one site of each full prism. The corresponding face signs s_i on the 60 far vertices are centered, have squared norm 60, are mutually orthogonal, and satisfy Hs_i=−2s_i for the exterior adjacency H. Centering and orthogonality follow by summing the single- and pair-contact counts over face colors (the two signs are equally likely singly and in pairs).

If a triangle T is monochromatic in four of these signs, orient each sign positively on T and put h=s₁+s₂+s₃+s₄. Then h is integer and even at each vertex, its sum is zero, and its squared norm is 240. On T its value is 4, giving sum 12 and squared sum 48. Each T vertex has six other far neighbors, and those three sets of neighbors are disjoint because each adjacent pair of T has its third vertex as its unique common neighbor. Their union has 18 vertices. By Hh=−2h, the sum of h over these 18 is −2×12−2×12=−48 (the second term subtracts the two internal neighbors per vertex of T). The remaining 39 vertices have sum 36. For even x both inequalities x²≥−6x−8 and x²≥2x hold, since (x+2)(x+4) and x(x−2) are nonnegative. The squared sums over the two groups are therefore at least 144 and 72 respectively. With T this is at least 48+144+72=264, contrary to 240.

This proves the face bound for any qualifying root shell. It gives a shorter proof of the monochromatic-count restriction in the [six-prism projection note](2026-12-20-six-prism-far-triangle-projection.md), whose separate repeated-color constraints are not replaced.
