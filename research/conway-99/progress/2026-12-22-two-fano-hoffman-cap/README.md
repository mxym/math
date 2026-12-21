# At most 25 eligible 22-cocliques in an extension with two Fano lines

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), fix any maximal determinant-49 extension H and count its eligible physical Hoffman 22-cocliques. If it contains two distinct eligible neutral014 lines, then their number M is at most **25**. This theorem has no rank, triangle or selected-support assumption. At rank 42, the one H is the original setting; the two-line case is exactly F=G014=4 when neutral fields count both signs. Thus the proven rank-42 {026,125,230} lower bound M≥48 implies F≤2 there.

Let r_1,r_2 be the two signed Fano vectors. Each is isotropic at seven, hence zero in the anisotropic extension residual plane. Their real product is a multiple of seven, and distinct Fano lines have absolute products in {0,1,2,4}; consequently r_1,r_2 are orthogonal. The established [no-three-orthogonal theorem](../../unpublished-neighbor-sieve/README.md#three-orthogonal-fano-configurations-cannot-coexist) implies all eligible 014 lines are precisely these two. Thus there will be no further overlap-15 pair beyond their two endpoint pairs.

Write P_i,N_i for the two seven-shores of r_i and W_i for its independent fifteen-set missing the entire support. The two endpoints are W_i union P_i and W_i union N_i. Use the [original marked-coset Fano endpoint theorem](../../marked-coset-shells/README.md) and [the orthogonal-pair identities](../../four-root-exclusion/README.md): W_1,W_2 are disjoint and W_i misses the sign supports of both lines in the sense of set intersection, while W_i is anticomplete to its own sign shores. Every vertex outside W_i and the support of r_i has exactly one graph neighbor in each Fano shore and three in W_i. It follows in particular that the graph induced on W=W_1 union W_2 is bipartite cubic. If it has c components, every component has equal sides each of size at least 4: smaller cubic sides would be a K3,3, impossible because two vertices on that side would share three neighbors. Thus c≤3.

For any eligible coclique C distinct from all four endpoints, its intersections with the two endpoints of each line have size one. If it met W_i it would miss both signed shores of r_i. This cannot happen: each of the seven vertices in P_i outside C would have four neighbors in C, while every exterior vertex off the Fano support has at most one neighbor in P_i. This would demand 28 contacts into 22 positions. Therefore C avoids W_i and contains exactly one vertex from each of P_i,N_i. These facts hold for i=1,2.

Let Pi be the orthogonal projector onto the real minus-four eigenspace E, of dimension 44. On the 99 physical sites,
    Pi=(3I-A+J/9)/7.
The station vectors Pi e_x for x in W have Gram B=(3I-A_W+J/9)/7. In the cubic bipartite induced graph, 3I-A_W is positive semidefinite and its kernel is exactly the c component indicators (for example, use the graph Laplacian quadratic form). Adding J/9 removes only their global constant direction; thus rank B=31-c. Its global constant eigenvalue is (30/9)/7=10/21. The two Fano directions are orthogonal to every one of these station vectors because their entries on W are zero and they lie in E. They are mutually orthogonal and independent.

For each nonendpoint C put v_C=−1_C+(2/9)1 in E. Its coordinates on W are all 2/9. Its orthogonal projection onto the W-station span is the same for every C and has squared norm
    30·(2/9)^2/(10/21)=28/9.
This follows by solving the projection pairing equation with B on its constant direction; equivalently the common projection is a multiple of the sum of the station vectors. Also v_C.r_i=0 since it meets the two signed shores once each. Remove the common station projection and discard the two Fano directions, obtaining vectors in dimension at most 44−(31−c)−2=11+c≤14.

Before projection, v_C.v_D=|C intersect D|−44/9. Hence after projection a vector has squared norm 14 and the off-diagonal products are 0 or −7, according as C,D meet in eight or one. Overlap 15 cannot occur in this family as it would give a third eligible Fano line. Dividing the Gram by seven gives 2I−B_1, where B_1 is the adjacency of the overlap-one graph. It is positive semidefinite. In each connected component its nullity is at most one, because eigenvalue 2, if present, is the spectral radius and simple by Perron–Frobenius; a one- or two-vertex component has no nullity. Thus on m nonendpoint cocliques the rank is at least 2m/3. Since it is at most fourteen, m≤21, and adding back four endpoints gives M≤25.

The eigenprojection and constants above require no computational atlas. The numerical lower bound of 48 used in the rank-42 corollary is from [the physical middle-incidence certificate](../2026-12-22-rank42-28-middle-cocliques/README.md).

