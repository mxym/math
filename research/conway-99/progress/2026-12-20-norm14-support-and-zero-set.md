# Exact support intersections for odd pairings, and the invisible set of a Fano root

Zhang, Yongxian · 2026-12-20

Take two distinct norm-14 lines f,g of the integral −4 eigenspace of a hypothetical SRG(99,14,1,2). Write S_f for the 14 support points, Z_f for the 15 vertices having no neighbor in S_f, and p_f=Π 1_{S_f} for projection on the negative eigenspace. Use the already established Fano pair-closure, [same-cycle intersection](./2026-12-20-norm14-square-no-swapped-pair.md), and [signed identity](./2026-12-20-norm14-orthogonal-doubling-22/) 1_{Z_f}·g=3(1_{S_f}·g). The latter implies |1_{S_f}·g|≤1. Let k=|f·g|.

If k=1, the old intersection-cell lemma admits only one shared vertex or three (the diagonal sign cells are one each, with one extra in an opposite-sign cell, after orientations). Suppose there are three and orient them as a=(++), b=(−−), w=(+−); exchanging f and g covers the other off-diagonal. Then g contributes one positive and two negative entries on S_f. The signed identity forces at least three negative g vertices to lie in Z_f. But the positive g vertex a in S_f has four negative g neighbors; none can belong to Z_f. Since the negative shore of g has exactly seven vertices, every negative g vertex not in Z_f must be adjacent to a. This includes w, which cannot be adjacent to a because both lie on the positive shore of f. Thus k=1 forces exactly one shared vertex.

More generally Z_f itself is independent: A 1_{Z_f}=3·1_{Y_f}, where Y_f is the 70-vertex layer. If its intersection with g meets both g shores, all binary Fano label vectors on the positive side must be perpendicular to all those on the negative side. If k is odd the two side counts in Z_f differ by three. A nonempty smaller side would require at least four distinct nonzero vectors perpendicular to one nonzero vector in F₂³, impossible. Thus |Z_f∩S_g|=3, all in one g shore. For even k the counts are equal by the signed identity and parity. Two or more on each side would give two orthogonal subspaces of dimension at least two in F₂³. Thus their equal size is either zero or one.

Together with the no-swapped-cycle theorem this gives the table:
- k=0: support overlap 0 or 4; Z-overlap 0 or 2.
- k=1: support overlap 1; Z-overlap exactly 3.
- k=2: support overlap 2, one vertex of each sign when oriented with positive pairing; Z-overlap 0 or 2.
- k=4: support overlap 4, precisely the common cycle; Z-overlap 0 or 2.

Indeed the only other k=2 sign cells would give one common square and two reversed extras, which are impossible; the remaining cells are 1,1 in the aligned signs and zero in the other signs. Absolute pairing 3 had already been excluded.

The symmetric projection identity
    63(p_f·p_g)=9|S_f∩S_g|+18|S_f∩Z_g|−56
then fixes p_f·p_g=1/9 for all pairs with k=1. For k=2 its only possibilities are −38/63,−2/63. For k=4 they are −20/63,16/63. For k=0 they are −56/63,−20/63,16/63. These exact values hold without a rank condition; which possibilities are realized is not asserted. For k=1 also (f·p_g)(p_f·g)=f·g, since both linear factors are simply the two signs at the unique shared vertex; for even pairings the factors are zero.
