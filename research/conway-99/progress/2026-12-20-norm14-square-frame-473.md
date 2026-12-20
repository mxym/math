# A four-cycle frame bound of 473 norm-14 lines

Zhang, Yongxian · 2026-12-20

In any SRG(99,14,1,2), there are at most 473 pairs of opposite integral norm-14 negative eigenvectors (at most 946 signed vectors), with no rank or automorphism assumption. This improves the [495-line incidence bound](./2026-12-20-norm14-five-per-square.md). The [separate rank-42 bound](./2026-12-20-norm14-orthogonal-doubling-22/) remains stronger in that rank.

For each of the 2,079 induced four-cycles C, choose c_C with +1 on one diagonal, −1 on the other, and zero elsewhere. Let F_C consist of the norm-14 lines containing C, each oriented to agree with c_C there. Put m_C=|F_C|≤5, d_C=5−m_C, and
```
u_C=(3I−A)c_C−Σ_{f∈F_C} f .
```
Signs of u_C and c_C flip together when the orientation changes. By the equality description in the preceding note, u_C=0 if d_C=0.

**Frame identity.** Each vertex is in 84 squares: choose a nonadjacent pair of its 14 neighbors (its neighborhood is seven disjoint edges). Each edge is in 12 squares: choose one of the 12 neighbors of one endpoint not adjacent to the other, then complete by the nonedge codegree condition. Each nonedge is the diagonal of its unique square. Consequently Σ_C c_C c_Cᵀ=83I−13A+J. Multiplication by 3I−A, using A²=12I−A+2J and AJ=14J, gives 15H for H=27I−9A+J. Every supported site of a root occurs in six of its 21 squares, so the sum of the 21 square vectors aligned with a fixed f is 6f. It follows that
```
Σ_C u_C c_Cᵀ = 15H − 6 Σ_{lines f} f fᵀ = D .
```
The last sum uses any one orientation per line. In column j, each of the 84 nonedge entries D_ij is 3 modulo 6, hence has absolute value at least 3. Their absolute values sum to at least 252.

**Charge the column to missing square incidences.** Fix j in an unsaturated square C, and abbreviate d=5−m_C≥1. Among the other vertices of C, only the opposite vertex is nonadjacent to j; its u_C coordinate has absolute value d. The one-neighbor pack at j is adjacent to j and not counted. The other three packs each contribute exactly 2d unfilled sites: each oriented root uses two and the root pairs are disjoint inside each pack. The caps contribute nothing, and the sites adjacent to no vertex of C contribute absolute value at most 2m_C, one leftover positive and one leftover negative per root. Thus the nonedge portion of u_C in this column has norm at most
```
d+3(2d)+2m_C = 5d+10 ≤ 15d .
```
Writing d_j=Σ_{C∋j}d_C, the frame and triangle inequality imply 252≤15d_j, hence d_j≥17. If r_j is the number of root lines containing j, each contributes six square incidences there, giving d_j=5·84−6r_j. This is a multiple of six, so d_j≥18 and r_j≤67. Finally each line contributes at 14 sites, giving 14M=Σ_j r_j≤99·67 and M≤473.

This is only an upper bound on a possible eigenvector shell, not a proof that such a shell or graph exists.
