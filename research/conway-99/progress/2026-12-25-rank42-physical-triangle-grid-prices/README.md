# Graph triangles, actual nine-point grids, and a uniform price twelve for intersection-three decompositions

Zhang, Yongxian

Work on the selected rank-42 determinant-49 no-Fano, N412, (M,S)=(0,1) face of the [signed-sector theorem](https://github.com/mxym/math/commit/e7decc2f3b99480a1afae017de665fb3720a699b). The geometry of the triangles and their projected station ranks below only uses SRG(99,14,1,2). The numerical mark bound uses the actual 333 spectrum and its signed residues. None of this asserts a full endpoint exclusion.

Let C be a real graph triangle. Its native field is D_C=Σ_{x∈C}(3e_x−1_N(x)); the centered field is v_C=D_C+1/3. Its positive sites are C, negative sites L are the 36 adjacent exterior vertices, zero sites R the remaining 60. Write p_C for the number of unordered complementary pairs of actual 333s whose intersection equals C, or equivalently half the number of marks containing C. Write g_C for the number of actual induced 3×3 rook grids containing C as a line, and k_C for the number of components of the graph on L. Then
```
p_C ≤ min(12, 7+k_C) ≤ min(12, 10+floor(g_C/2)).
```
In particular, zero or one grid through C limits the price to ten, not thirteen. Eleven or twelve require at least two or four grids there, respectively. Summing over all 231 triangles, with G the number of distinct grids and n6 the number of triangles with g_C=6, gives
```
Σ_C p_C ≤ min(2772, 2310 + 3G − n6).
```
Since a triangular 339 has no mixed 022 parent, even the unconditioned bound improves the [previous combined price](https://github.com/mxym/math/commit/85840752be65cf4ca0b5b79464e69ef840c971af) from 35,598 to 35,367 for C8+J3. The other 795 objects retain their previous individual cap 41. Separately, the inverse pair of **triangle fields** discussed below should not be confused with an intersection-three pair of **marks**.

## The precise residual rank

Partition L into the 12 neighbours of each of the three labels on C. A vertex x in L sees exactly one vertex of its own class (the tip of its edge to C). It also sees one vertex in each other class: its two common neighbours with the other vertex on C are its label and exactly one further vertex. The three cross-class graphs are perfect matchings, as are the three internal matchings. Consequently L is cubic; each component contains the same number of vertices of each class, an even number, so has size a multiple of six.

If a component has size six, it is two vertices from each class. Up to names, its matchings yield either a triangular prism or K₃,₃. The latter has vertices with three common neighbours. Each prism, together with C, is precisely an induced nine-vertex rook grid. Conversely any real grid containing C uses six vertices in L with all three of their L-neighbours already inside, so is exactly such a component. Thus k_C ≤ g_C + floor((6−g_C)/2). Each grid contains exactly six lines, explaining the factor three in the summed bound.

Let Y=C∪L. The projection onto the −4 eigenspace is P=(3I−A+J/9)/7 of rank 44. We claim rank P_YY=37−k_C, so the dimension of its −4 fields vanishing on Y is exactly 7+k_C. For a vector w in the kernel of P_YY put h=(Σ_Y w)/9 and write u_i=w_i on the three centre vertices. The L rows give (3I−A_L)w_L=u_label−h. In each cubic component this has zero RHS sum, hence Σu_i=3h. On the zero-sum label functions A_L acts as zero, since each vertex sees all three classes once. Thus on a component B the general solution is w_x=b_B+(u_label−h)/3, since the kernel on a connected cubic component consists of constants. The three C rows all give the same condition Σ_B |B|b_B/3=2h (each label has twelve L-neighbours). This equation also gives the correct defining sum for h. The nullity on the 39 sites is exactly k_C+2.

For the truthful complementary pairs the real signs on R are 1_T−1_U, zero on Y. The exchange identity 1_T+1_U=1+D_C is the [actual triangle reflection](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-24-rank42-333-triangle-reflection). Write the signs as columns of H. After independently orienting to the four signed residue lines, the Gram matrix is
```
HᵀH=4(14I+ZKZᵀ),
K = [[1,2,0,−2],[2,1,2,0],[0,2,1,2],[−2,0,2,1]],
```
where Z chooses the oriented line with a single 1 per row. Indeed the half-differences have square 15. For two different pairs their four mixed centered products are 7± the product of the half-differences and are at most nine, leaving the unique lift of the signed residual product in [−2,2]. No two splittings share a constituent. This is the [actual signed splitting Gram](https://github.com/mxym/math/commit/f3d2e6620de62cde6ff6ed63f27bf8b3c60008ea). Every selection of at most fourteen is independent: for fourteen, the minimum four-sector determinant is 42140 across all 680 compositions; for fewer, extend a formal sector list to fourteen and use the same bound (or use the strictly positive principal minors by the determinant argument for each smaller composition). More explicitly, any zero vector of the smaller positive semidefinite Gram, extended by zeros, remains a zero vector of a positive definite fourteen-sector Gram: each fourteen-sector Gram is positive definite by the simultaneous determinant tests at every smaller order in the checker. As 7+k_C ≤13, already p_C≤7+k_C.

## Why thirteen cannot occur even at six grids

Thirteen requires k_C=6: six prisms. Each remote vertex has exactly two neighbours in each label of L by μ=2. It has at most one neighbour in each prism. Indeed one cannot see two in either triangle; if it sees one in each, two nonmatched endpoints already have their two common neighbours in the prism, and the edge between two matched endpoints already has its unique cap on C. Thus a remote vertex sees exactly one point per prism. Its six choices have two per label. The Y graph admits arbitrary permutations of the six prisms and an independent exchange of the two triangle rows in any prism, preserving all labels. These operations are transitive on the possible single-vertex six-choice patterns. We do **not** assume an automorphism of the 99-graph.

Let Π project onto the −4 fields vanishing on Y. Its diagonal at r∈R is P_rr−P_rY(P_YY)^+P_Yr. The diagonal P_rr is fixed and P_Yr depends only on those six neighbours. The just noted equivalences preserve P_YY, so the 60 diagonals are equal; the other 39 vanish. Since tr Π=13, each equals 13/60.

If p_C=13, the sign columns span the whole residual space. At any r, write σ for its row of thirteen signs, n for the four sector sizes, D=diag(n), y=Zᵀσ. Then y_i=−n_i,−n_i+2,…,n_i. Using the rank-four inverse to evaluate H(HᵀH)⁻¹Hᵀ, the necessary identity becomes
```
13/60 = [13 − yᵀ(14I+KD)⁻¹ K y]/56,
or 15 yᵀ adj(14I+KD) K y = 13 det(14I+KD).
```
None of the 77,520 choices across all 560 labelled compositions satisfies it. This fails at a **single actual vertex** for every formal sector population, hence thirteen is entirely excluded.

## True prism inverses for the full 339 family

Two distinct graph triangles C,E have v_C·v_E=7(3|C∩E|−1_CᵀA1_E+1), since v_C=7P1_C. If they meet, they share just one point and the product is zero. If disjoint, their cross edges form a matching. Product −14 occurs exactly for three cross edges. Then v=−v_C−v_E is a genuine centered 339 (raw g=−1−D_C−D_E). Its three positives are exactly the caps of the cross edges: nonmatched opposite endpoints have both common neighbours inside the prism, and each matched pair has its unique cap outside. All six prism vertices are negative, each seeing its unique positive cap. The field equation Ag=−4g−6·1 then gives each exactly three negative neighbours, all inside the prism. Thus it is an entire component of the induced 36 negatives, and different decompositions of the same g give different components (a prism has exactly two triangles). Each neutral vertex meets a prism at most once by the same matching/cap argument, hence exactly once by counting the 6·10 neutral-neighbour incidences from that prism.

For a unit 339 with positive triple having e edges, its negative subgraph has 51+e edges: the positive-to-negative incidence count is 30+2e, and negative vertices have 2+positive-degree negative neighbours. Six inverse prisms use 54 of these edges; for e=0 or 1 there are at most five, and for a triangular positive triple at most six. In the latter case the number is precisely g_C for that positive C. At equality five in the independent-positive case the six remaining negatives form a single C₆: they have internal degree two and no positive neighbours (all ten negative neighbours at each positive are used in the prisms). If a triangle F remained there, the true raw 339 field −1−g−D_F would have three negative doubles on the untouched positives, contrary to the [339 classification](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc).

Run `python3 -I -B verify.py` in this directory (standard library only).
