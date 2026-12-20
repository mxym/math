# Orthogonal norm-14 lines: no intersection of two, and a dimension-doubling bound of 22

Zhang, Yongxian · 2026-12-20

In any SRG(99,14,1,2), every mutually orthogonal family of negative integer eigenvectors of norm 14 has at most **22 lines**. At full mod-seven rank 42 the whole norm-14 shell is thus at most **44 signed vectors**. This improves the earlier projector-row bound of 28 lines; its per-coordinate bound of four remains useful. The following proof needs no equality-case analysis, enumeration, or global automorphism.

Let f be a norm-14 vector. Its two shores form a bipartite Fano support S_f of size 14. A vertex outside the support has either one neighbor in each shore or no neighbors in S_f: the two sign counts match by the eigenvector equation, and no two sites of a shore have a common neighbor outside the opposite shore. Denote the first set by Y_f and the second by Z_f. Counting the 10 outside neighbors of each of 14 supported vertices gives |Y_f|=70, |Z_f|=15. Write s_f,y_f,z_f for the indicators. Then
          
    A s_f = 4s_f+2y_f,   A y_f = 10s_f+9y_f+14z_f,   A z_f = 3y_f.

The middle identity follows by applying A to the first and using A²=12I−A+2J and J s_f=14·1. The last follows by A1=14·1 and s_f+y_f+z_f=1.

For any negative eigenvector g, take its inner product with the last identity. As ⟨1,g⟩=0 we obtain
          
    ⟨z_f,g⟩ = 3⟨s_f,g⟩.
          
If g is a norm-14 vector, let s⁺,s⁻ (z⁺,z⁻) count its positive/negative vertices in S_f (in Z_f). Then z⁺−z⁻=3(s⁺−s⁻). If s⁺−s⁻≥2, there must be at least two positive vertices in S_f and six positive vertices in the disjoint Z_f, more than the whole positive shore of seven. The negative case is identical. Thus |s⁺−s⁻|≤1 for **any** two norm-14 vectors. This includes even the lines of nonzero inner product.

When f and g are distinct and orthogonal, the [previous Fano intersection lemma](../../../../conway99/2026-12-20-norm14-fano-overlap-four.md) gives |S_f∩S_g| in {0,2,4}, with at most one point in each of the four signed intersection cells. The total intersection is even, so the signed excess on it is even and hence zero. This holds in both orientations f,g. Two points with zero signed excess in both orientations would occupy opposite cells (both diagonal or both antidiagonal); their inner-product contributions would then both have the same sign, contradicting f·g=0. Therefore |S_f∩S_g| is zero or four. Moreover ⟨s_f,g⟩=0; the preceding identity gives ⟨z_f,g⟩=0, so |Z_f∩S_g| is even. For f=g the same signed balances also hold.

**Dimension doubling.** Let Π=(27I−9A+J)/63 be the orthogonal projector onto the 44-dimensional negative eigenspace. For an orthogonal family f₁,…,f_m let p_i=Π s_i, where s_i=s_{f_i}. Then p_i is perpendicular to every f_j by the balance just proved. Substituting the first identity and J s_i=14·1,
          
    63 Πs_i = 9s_i+18z_i−4·1.

The symmetric Gram of the p_i, scaled by 63/2, has entries
          
    D_ij = (9|S_i∩S_j|+18|S_i∩Z_j|−56)/2.
          
The diagonal is (9·14−56)/2=35. On the off-diagonal the support intersection is 0 or 4 and the Z-intersection is even, so each entry is an even integer. Thus D reduces to the identity mod 2 and the p_i are linearly independent over the rationals. All m p_i and the original m orthogonal f_i give 2m independent vectors in the negative eigenspace. Consequently 2m≤44. At rank 42 the previously established anisotropic seven-adic unit plane makes all distinct norm-14 lines orthogonal, yielding the stated bound for the full shell only at that rank. The new bound applies to any orthogonal subgroup of lines in rank 40, including a given projected color together with radical roots.


For the [rank-40 color bound](../2026-12-20-rank40-norm14-finite-gram/), radical lines are orthogonal to all other lines. Their c vectors and their c independent projected indicators are then perpendicular to every within-color difference space, saving 2c dimensions instead of c in the tensor calculation. The resulting total bound is 502−15c, and each color contributes at most 22−c lines.
