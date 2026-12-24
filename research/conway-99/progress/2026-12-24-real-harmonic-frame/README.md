# Anchoring the real fourth and sixth spherical moments to the 99 actual stations, their pairs and triangles

Zhang, Yongxian. In any hypothetical SRG(99,14,1,2), let D be the number of unoriented genuine integral norm-16 neutral field lines. Then **D≤5595**. This bound is independent of mod-seven rank and assumes no shell absent. Its main additional output is a positive-semidefinite two-species inequality for all true signed-unit norm-16 and norm-18 lines. The standalone population estimate is weaker than the earlier [rank-free packing bound](../2026-12-20-no-four-matched-cubes/README.md), which gives D≤1732 (N16 counts oriented fields). The useful new content is the mixed angular PSD restriction, not a new best population cap; neither is an exclusion of the graph.

### Fixed tensors from the underlying graph

The real −4 eigenspace has dimension 44. Project the coordinate vectors onto it, obtaining e_u. Their ordinary inner products are 28/63 on the diagonal, −8/63 on graph edges, and 1/63 on other pairs: the projector is (3I−A+J/9)/7. A neutral eigenfield f therefore satisfies f·e_u=f_u. Use the harmonic kernel h_k(t;a,b) where t=x·y, a=||x||², b=||y||². The monic normalization is h_0=1,h_1=t and
```
h_k=t h_(k−1)−(k−1)(44+k−4)/[(44+2k−4)(44+2k−6)] ab h_(k−2).
```
It is the ordinary reproducing scalar product of traceless symmetric k-tensors, up to a positive factor. For example h_2=t²−ab/44. The kernel on a linear combination of fields or anchor vectors is bilinear in their **harmonic tensors**, not the linear combination of the vectors inside h.

Use six anchor sums (one harmonic tensor per item): individual stations; ordered edge sums/differences; ordered nonedge sums/differences; and the sums of three station vectors of each of the 231 unordered triangles. Their member squared norms are 4/9, 40/63, 72/63, 58/63, 54/63 and 4/7. Given a true unit 016 or 018, let s=16 or 18. Its support shores are independent and their cross-degree is four, so exactly 2s graph edges have both endpoints occupied (opposite sign) and 10s edges have exactly one occupied endpoint. Each vertex lies on seven graph triangles; exactly 2s triangles have two occupied endpoints and 3s have one. These counts determine the exact scalar product of the field tensor with each anchor, independently of the particular field. In the verifier, yval and the last column of matrix use precisely those counts. For example the station fourth tensor paired with 016/018 equals 592/69 or 198/23 respectively; using the station alone gives the fourth self-correlation improvement 20.1294…D² for 016.

The Gram matrix of the first five anchors is computed exactly by induced ordered counts on at most four vertices. The code uses inclusion-exclusion for missing edges and the partition-lattice Möbius formula to remove coincident vertices. To count unrestricted graph homomorphisms, strip leaves and isolated vertices (factors 14 and 99); the only remaining connected small graphs are the triangle, 4-cycle, diamond and K4. Their homomorphism counts are 99·14, 99(14²+14+84·4), 99·14 and 0, by the specified codegrees. This also covers disconnected graphs after stripping, since two nontrivial components of minimum degree two would require at least six vertices.

For a fixed triangle, its three stations, 36 exterior neighbors and 60 exterior nonneighbors form an equitable partition with rows (2,12,0),(1,3,10),(0,6,8). An exterior neighbor of triangle vertex a has its one triangle partner in the a-cell; each other triangle vertex sees exactly one more common neighbor with it besides a. The projected triangle sum against a single station equals 4/21, −2/21, 1/21 on the three cells, determining the cross-Gram with all five previous anchors. Two triangles sharing a vertex give scalar product zero. Disjoint triangles have a matching of l crossing edges (l=0,1,2,3) and scalar product (1−l)/7. There are 212 disjoint triangles relative to a fixed one. Their crossing-edge total is 216, since each of its 36 exterior neighbors occurs on six disjoint triangles. Their total binom(l,2) is 36: for each of the three pairs of base vertices, each of the twelve exterior neighbors of the first has a unique matched neighbor of the second, by μ=2 after accounting for the first base vertex. Hence the four counts are 32−p,144+3p,36−3p,p, with 0≤p≤12. The triangle anchor self-correlation is affine in the graph-wide average p, so replace **only this diagonal** by its larger endpoint value. This is a positive-semidefinite upper perturbation of the actual anchor Gram, not an assumption about the number of triangular prisms.

### The two shelves and an exact bound

Let M_k be the 2×2 matrix obtained by summing h_k over all ordered pairs of field lines, with rows and columns indexed by s=16,18. Even degrees make sign choices irrelevant. If n=(D,N) is the unoriented shelf population vector and H is the known anchor Gram (with the conservative triangle diagonal), the nonnegative Gram of fields and those same anchors gives
```
M_k − diag(n) B_k diag(n)  is positive semidefinite,
B_k=(exact anchor-to-one-field pairings)^T H^(-1) (same pairings).
```
Take independent principal anchor lists (station,edge-sum,triangle) at k=4 and (station,edge-sum,edge-difference,nonedge-sum,triangle) at k=6. All positive elimination pivots are checked. In order (016,018) the exact matrices are
```
B4 = [[1295168/32085, 1434328/39215],
      [1434328/39215,603729/17825]]
B6 = [[423542755071451456/631780263058373,485335746301698152/631780263058373],
      [485335746301698152/631780263058373,1137630545346910167/1263560526116746]].
```
In particular the genuine fourth-harmonic energy of all 016 fields is at least 40.36…D² (use the exact fraction), rather than merely nonnegative. Quantities D², DN, N² can be replaced *exactly* by the total ordered angular pair counts, including diagonals, so every fixed-weight two-shelf estimate is linear in the true angular inventories.

For a short numerical consequence let a_t count unordered pairs of different 016 lines at absolute real product t∈{0,1,2,3,4,5,6,8} (the [norm-16 angle packing](../../unpublished-neighbor-sieve/norm16-packing.md)). The all-rank [six-angle cost](https://github.com/mxym/math/commit/85edc96311fc9ba9c6c6a4c285e3c4ab76823bf8) and eight-angle cube bound give a_6≤14D and a_8≤D. The latter also follows from binary Sidon: for any q, a neighbor r at product eight has q−r of norm 16 and its unordered pair of lines {r,q−r} has XOR support q, unique by [physical Sidon](https://github.com/mxym/math/commit/73b58e5ef7e10895b0492b20d59533f30718226e). Thus the degree is at most two. For D>0 set z_t=a_t/D and use D=1+2Σz_t. The three harmonic rows at k=2,4,6 say
```
 Σ_t 2(B_k[16,16]−h_k(t;16,16)) z_t ≤ h_k(16;16,16)−B_k[16,16],
```
with B2[16,16]=0. Three strictly positive rational coefficients (in verify.py) give every z_t a price at least one except t=6,8; use z_6≤14 and z_8≤1 on those two. Exact resulting upper:
```
 D ≤ 45488146719409440022977 / 8129051271924617483 < 5596.
```
The empty shelf is included. The comparison to the unconstrained harmonic rows is a comparison of relaxations, not a claim that no previous result for a specified rank or special branch gives a tighter bound. Run `python3 -I verify.py`; Python standard library only.
