# Physical Schur products: at most 31 ordinary +2 norm-16 fields

Zhang, Yongxian

In any hypothetical Conway 99 graph, a coherently oriented family of distinct genuine 016 fields with **ordinary real inner product exactly 2** between different members has size at most **31**. This result alone requires neither a modular rank condition nor a choice of marking palette. Once the [all-rank exclusion of genuine angle 5](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513) is applied to each norm-two residue direction, the four directions in the entire rank-42 case jointly hold at most **69** unoriented genuine 016 axes. These bounds do not exclude the existence of a graph.

**Exact parent constraints.** The base system and joint trace inequality are as in the four-bucket frame calculation (reconstructed below). For convenience we restate the construction. Choose m=32 fields and use them as columns of the 99-by-m signed matrix V. Put s=V1, H=VVᵀ and h_i=H_ii. The Gram is 14I+2J, AH=−4H, As=−4s, H²=14H+2ssᵀ and Hs=(14+2m)s. P=(3I−A+J/9)/7 is the orthogonal projector onto the −4 eigenspace, and X=C(P−V(I−J/(m+7))Vᵀ/14), C=882(m+7), is C times the orthogonal projector onto the remaining space. In particular X²=CX, AX=−4X, X1=Xs=XH=0. At a vertex i the possible type is (s_i,h_i,X_ii), where 0≤X_ii≤C and X_ii=392(m+7)−63(m+7)h_i+63s_i². For different vertices, given types, their ordinary row product y=H_ij is bounded by sorting the two signed rows in the same or opposite order. On edges all shared nonzeros have opposite signs (each 016 shore is independent). Also X_ij=14(m+7)(1−9A_ij)+63s_i s_j−63(m+7)y and X_ij²≤X_ii X_jj. The calculator allows every integer satisfying these necessary bounds.

For every pair of types it introduces nonnegative counts of vertex pairs by edge status and y. With unequal types, use one common count in both directions; for an equal type count ordered pairs. Summing the displayed matrix identities over each type gives the slot coefficients in base.py; global totals are (99, m(14+2m),16m,0) for 1,s²,h,s. In particular the row at j=i is removed in the local sum and handled in the nonnegative type count instead. An impossible 32-set suffices even when the whole population would be larger.

**Additional positive semidefinite identities.** Use the five physical kernels
```
K0=J,  K1=11(A+4I)−2J,  K2=ssᵀ,
K3=mH−ssᵀ,  K4=X/7.
```
K1 is 77 times the projector to the +3 subspace of the graph; its principal and −4 eigenvalues are zero. K3=V(mI−J)Vᵀ. All five are positive semidefinite. Thus any nonempty entrywise product of any of them is positive semidefinite (use the tensor product of the corresponding Gram vectors). If an integer weight phi(i) depends on the vertex type, summing phi(i)phi(j) times this kernel over all **ordered** vertex pairs including i=j is nonnegative. For each supplied row, the checker computes this sum by types: diagonal vertex terms are paid once, unequal types twice, and equal-type distinct-vertex terms once per ordered pair. The raw contributions for K4 are X_ij/7, namely 2(m+7)(27[i=j]+1−9A_ij)+9s_i s_j−9(m+7)y. The verifier subtracts positive integer multiples of these nonnegative expressions from the row combination; positive denominators are checked exactly. Every column of the resulting linear combination is nonnegative, while its right side is strictly negative. The discovery process may use numerical multipliers; the delivered certificate and replay contain no floating-point operations or optimizer.


For m=32 the replay reconstructs 32 vertex types, 2290 columns and 190 nonnegative Schur rows; its least column residual is zero and the exact contradiction is −1981338974437656054. A supposed larger ordinary +2 family contains such a 32-subfamily. This part does not require the angle-five exclusion or a rank assumption.

**The four actual projective buckets.** At rank 42 the nondegenerate residue plane is anisotropic. Relative to a perpendicular norm-two basis, the four directions with norm-two representatives are (1,0),(0,1),(2,2),(2,−2). Write (a,b,c,d) for their unoriented norm-16 inventories, aligned within each bucket to its chosen residue vector. Within a bucket the only possible ordinary inner products are +2 and −5; the latter is excluded by the cited angle-five result. For two perpendicular buckets the ordinary inner product is zero (absolute seven was excluded earlier). Each perpendicular pair hence provides a linearly independent real family, with positive Gram blocks 14I+2J, so that a+b≤44 and c+d≤44. For each of the four cross cells, choose a sign ε so that the ordinary inner products x in that cell satisfy εx∈{−3,4}, equivalently x²=12+εx. These assertions use the actual all-rank angular exclusions and the residue inner products, not inferred mean values.

**Joint spectral upper bound.** Pick nonnegative integer weights w=(p,q,r,t). Let A be the sum of ffᵀ over the first two buckets with weights p and q, and B the sum for the second two buckets with weights r and t. On the 44-dimensional real eigenspace the eigenvalues of A are the combined two lists
```
p(14+2a) and a−1 copies of 14p;  q(14+2b) and b−1 copies of 14q,
```
padded by 44−a−b zeroes, omitting the whole associated list for an empty bucket. Likewise for B. Arrange both lists decreasingly and let E be the sum of the products in matching positions. Then tr(AB)≤E: in orthonormal eigenbases the coefficients linking the two eigenvalue lists are the squares of entries of an orthogonal matrix, a doubly stochastic matrix; rearrangement bounds its pairing by the product of the ordered lists.

On the other hand tr(AB) is the sum of the weighted **squared ordinary** cross products. Put L=pa+qb and R=rc+td. The constant part is 12LR. The linear remainder has absolute value at most
```
2 sqrt[(g1+g2)(g3+g4)+4 sqrt(g1g2g3g4)],  g_i=w_i²m_i(m_i+7).
```
Indeed, each bucket sum has squared norm 2m_i(m_i+7), and the two sums in each perpendicular pair are orthogonal. The 2-by-2 matrix of scalar products between the two pairs of normalized sums is a contraction. The operator-norm/nuclear-norm inequality bounds its pairing with entries ε_ij sqrt(g_i g_j) by the nuclear norm of this coefficient matrix. For a real 2-by-2 matrix H the square of its nuclear norm is the sum of its squared entries plus 2|det H|. Here |det H|≤2 sqrt(g1g2g3g4). Zero buckets simply give zero terms.

Consequently 12LR−E cannot exceed the displayed square-root quantity. The checker tests a strict violation by two integer squarings with explicit positive sign guards. Any population of size at least 70 has a subfamily of exactly 70. Up to reversal within either orthogonal pair and interchange of both pairs, all 1803 possible distributions with each m_i≤31 and each pair total ≤44 are covered. For every distribution one of just six integer weight choices violates the spectral inequality. The **entire rank-42 inventory of genuine 016** is therefore at most 69, with no marking-palette restriction. This is not a complete rank-42 exclusion.

Replay: `python3 -IBu verify.py` (standard library only). No external model, SDP solver or rank-computation library is needed.
