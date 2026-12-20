# Exact block formulation for three parallel six-grid roots

Research progress, 2026-12-20. Zhang, Yongxian. The [separated-three obstruction](../2026-12-20-three-single-mark-exclusion/README.md) leaves this specific configuration if there are three six-grid roots: the three marked lines are parallel in one induced rook grid H. We give an exact 75-permutation formulation and a necessary two-group spectrum. No exclusion or feasibility of this chart is claimed.

## Geometry and notation

Take the marked lines as the three rows of H. A point outside H has exactly one H neighbor: any pair of H vertices already has all its allowed common neighbors inside H, and there are 90 boundary edges from H. The wing of each marked root is six isolated triangular prisms, one of which is the rest of H. Hence the 90 exterior vertices split into three row groups, each of five 6-point prisms. The vertices in a prism have three colors from the columns of H and two signs (the two faces). A sign-preserving move changes the color; a vertical move changes the sign and preserves the color. Inside a row group there are no inter-prism edges. A prism in row group j together with its marked line is a full grid. A vertex in a different row group sees one point in this grid and none of the marked line, so sees exactly one point of the prism. In both directions this proves a perfect matching.

Let L be the 6×6 triangular-prism adjacency matrix, C the indicator of equal colors, and J an all-ones matrix of the appropriate shape. For prisms a,b in different row groups let E_ab be a 6×6 permutation matrix of their cross matching, with E_ba=E_ab^T. There are 3×5×5=75 independent permutations.

## Necessary and sufficient equations for this fixed chart

1. For different prisms a,b in the **same** row group, sum E_ad E_db over the ten prisms d in the other two groups. This sum equals 2J−C. The C term accounts for the common H point when the two same-row colors agree.
2. For prisms a,b in **different** row groups, sum E_ad E_db over the five prisms d in the third group. This sum equals 2J−E_ab−L E_ab−E_ab L. The last two terms are the known internal-plus-cross paths.
3. For every exterior vertex and each other row group, its five outside neighbors in that group have colors distributed as 1 in its own color and 2 in each other color.

The equations are also sufficient for the completed 99-point graph. Degrees are 14: an exterior point has three prism, ten cross-prism, and one H neighbor. For the diagonal prism block, L²+C=2I−L+2J and the ten cross matchings give 10I, which yields the required equation. For H points against exterior points, (3) gives the other-row block, while the same-row block comes from the prism's one neighbor of every color and the known H projection. On H itself the ten exclusive exterior neighbors per grid vertex add 10I to the rook-grid square, so it has the required block as well. Together these are exactly A²=12I−A+2J.

## Two-group spectral filter

One can filter the 25 cross permutations between any pair of groups without assigning the third. In the real 30-dimensional row space remove the five prism-constant directions and the two independent color-contrast directions common to all prisms of that group. The cross blocks preserve the removed directions: on the five prism constants a cross block uses J_5; on the color contrasts it is −I by (3). The two kinds of directions are orthogonal, and the row-internal and H couplings preserve the resulting decomposition. Thus the 23-dimensional remaining row spaces give an invariant 69-dimensional subspace for the exterior restriction of A. The diagonal block on each residual row has spectrum (1^5,0^8,(−2)^10), from the triangular-prism spectrum (3,1,0^2,(−2)^2) on each of five prisms and the removals. The full residual matrix has only eigenvalues 3 and −4 and trace −45. Its 3-eigenspace has dimension 33; its −4-eigenspace has dimension 36.

Let P=(A+4I)/7 on this residual subspace. For the split into two rows of dimension 46 and their complementary row of dimension 23, the rank-33 projection P has complementary compression eigenvalues (5/7)^5,(4/7)^8,(2/7)^10, all strictly between zero and one. Each such eigenvalue λ pairs with 1−λ in the 46-dimensional compression: if P has blocks D,F;F^T,G then D F=F(I−G) and F^T F=G−G², so the images of the complementary eigenvectors under F are nonzero and independent. The remaining directions in the 46-dimensional compression have idempotent eigenvalues, since its defect D−D²=F F^T is supported exactly on that image. The ranks of the full projection split into one rank per mixed pair and ten additional 1's in the larger block; thirteen 0's remain.

Consequently the adjacency on the **60 exterior vertices in any two groups** must have spectrum
    8^1, 3^18, 1^12, (−1)^10, (−2)^6, (−4)^13.
Indeed the residual 46-dimensional spectrum is 3^10,(−4)^13,(−2)^5,(−1)^8,1^10. The removed directions restore eigenvalues 8 and −2 from the pair of row constants, eight 3's from zero-sum prism constants, and 1²,(−1)² from color contrasts. This filter tests only one pair of row groups, with no assumption about a choice of third-group permutations. It is necessary, not sufficient on its own.
