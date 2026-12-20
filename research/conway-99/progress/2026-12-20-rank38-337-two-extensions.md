# How many rank-38 maximal extensions see two marked fields together?

Research: Zhang, Yongxian.

For a hypothetical SRG of Seidel rank 38, write V for the nonsingular six-dimensional reduction of the integer −4 eigenspace over F₇. Its determinant is square ([the seven-common-pair note](2026-12-20-rank38-337-seven-common-pair.md)); consequently it has Witt index two since −1 is a nonsquare. Maximal extensions in the cited seven-primary construction correspond to maximal totally isotropic planes H⊂V. A field with corrected residual u is eligible when u⊥H.

For any two 337 fields (positive pairs need not agree), center them by adding 1/3 to every coordinate, denote the resulting residuals by u,v, and put r=half the squared norm of the actual difference, read modulo seven. This half is an integer because the difference has integer entries and zero sum. Then u²=v²=26=5 and their product is 5−r. For two fields sharing the same positive pair, r agrees modulo seven with their ordinary exchange number.

| Relation in V | Number of maximal H for which both are eligible |
|---|---:|
| v=u or v=−u | 400 |
| u,v independent, r=0 or 3 | 8 |
| r=1,2,5 | 16 |
| r=4,6 | 0 |

Here is a direct count. There are 17,200 maximal H in V and 400 through the eligibility condition for a fixed nonisotropic u (that is, 400 contained in u⊥). One can get these counts by counting nonzero isotropic vectors and then isotropic points of their quotient: the projectivized parabolic 5-space u⊥ has (7+1)(7²+1)=400 isotropic points, each contained in eight maximal isotropic planes, each plane containing eight projective points. In V, the minus-type six-space has (7+1)(7³+1)=2752 isotropic points; each point's four-dimensional minus-type quotient has 7²+1=50 points, giving 2752·50/8=17,200 maximal planes.

If u,v span a single line, the condition does not change. For independent u,v their two-dimensional Gram determinant is r(3−r) in F₇. When it vanishes, the second condition inside u⊥ is perpendicularity to a nonzero isotropic w. A maximal isotropic plane of u⊥ perpendicular to w must contain w, since its perpendicular modulo the plane is an anisotropic line. Exactly eight planes contain w. When the determinant is a nonzero square, the two-dimensional span of u,v is anisotropic (−1 is nonsquare), leaving a split orthogonal four-space. Its hyperbolic quadric has two rulings each of eight lines. When the determinant is nonsquare, the complementary four-space has Witt index one and contains no plane. These cases give the table.

Thus, with B_H the number of eligible 337s, sum_H binom(B_H,2) is exactly the sum of the tabulated quantities over unordered graph-wide field pairs. The identity holds without assuming uniform occupancy or independence of extension eligibility. In particular the midpoint transfer for exchange seven or eight always holds in some common maximal extension at rank 38, although neither field need be eligible in any particular extension chosen in advance. This counting result alone does not imply 026 or 018.