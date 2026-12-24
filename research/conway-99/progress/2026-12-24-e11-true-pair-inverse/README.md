# Both crossing-eleven repetition types have a single physical inverse

Zhang, Yongxian

For actual integral neutral fields in an SRG(99,14,1,2), write A_{t,d} for the number of unordered pairs of distinct *unoriented* norm-t lines with absolute ordinary inner product d. Let D be the number of true unoriented norm-16 lines. Then the total number E10 of unoriented norm-18 pairs of absolute ordinary product ten obeys
```
E10 ≤ min(16D, 8D+A_{40,30}+A_{54,44}) + min(3D, D+3A_{26,16}).
```
In particular E10≤9D+A_{40,30}+A_{54,44}+3A_{26,16}. No rank, missing-shell or rooted-slot hypothesis is imposed. These prices apply to actual high-shell pairs of the indicated angles, not to scalar shell populations independent of their pair incidences.

**Two private blocks.** At any one of the eight crossing-eleven half-colours of an oriented q016, consider two different decompositions q=x_i+y_i=x_j+y_j, choosing the same native half for each x. Each x_k is g+t_k, where g is a signed native four-plus, four-minus eight-set with eleven internal edges, and t_k=1_{C_k}−1_{D_k} on two private five-sets. The private blocks of the two sources are disjoint by the [support-disjoint 016-box exclusion and the private-intersection lemma](https://github.com/mxym/math/commit/dc6151bf3d4852608109caa57af7e68f3b63229a). The q-height sum of each private five-set is 16−11=5. Each of its sites sees 4−h neighbours in the opposite private five-set, hence each block has fifteen C–D edges. Write
```
C = 1_{C_i}−1_{C_j},   T = 1_{D_i}−1_{D_j},    r=C−T,   M=adjacency.
```
The true signed unit 020 r has positive shore C_i∪D_j and negative shore D_i∪C_j. Its two shores have the same internal edge count e, either zero or one by the [020 height moment](https://github.com/mxym/math/commit/1a7c69dcfecb08aa4517a148947d6c4199d439fb). These are exactly e edges C_i–D_j and e edges D_i–C_j. The zero equation of x_j at every C_i site reads deg(C_j)−deg(D_j)=h_q there, so each C_i–C_j matching *count* is 5+e (the graph need not be a matching); likewise D_i–D_j.
 
**The two actual targets.** As in the [crossing-twelve inverse](https://github.com/mxym/math/commit/f70f880a22f45a7e1e0092536b3f45bb6a384ea1) form a=3T−MC and b=3C−MT. Both are integral neutral −4 fields and a−b=r. Now CᵀMC=−2(5+e), TᵀMC=30−2e and CᵀC=TᵀT=10. Thus a²=b²=40+14e and a·b=30+14e. The target is an unordered pair of unoriented lines. We prove this map has at most **one** source (over all q and all crossing-eleven half-colours) for either e.
 
Choose a compatible order and signs of a,b so their product is positive. Given r=a−b one knows its support and signs. All admissible C have values 0 or 1 on the positive shore of r (exactly five ones); on the negative shore they have values 0 or −1 (exactly five minus ones); outside r they vanish. They satisfy (3I−M)C=a+3r. For e=0 the principal support has no eigenvalue three by the incidence bound in the crossing-twelve inverse. Here is the separate e=1 proof, which does not require that full spectral assertion.

Suppose two admissible solutions exist. Their difference U is a nonzero +3 field, supported in the r support. It has entries in {0,±1}, because at any fixed coordinate the sign of a nonzero candidate C was prescribed by r. Its restrictions u,v to the two r shores separately sum to zero. On these shores the principal adjacency of r has off-diagonal block B and diagonal blocks E,F, each consisting of one internal edge. Index the endpoints 1,2 on their respective shores. Let e_i be 1 on the positive edge endpoints, 0 elsewhere; let k_i denote how many negative-edge endpoints are adjacent by B to positive site i. Then B has row sums 4+e_i and column sums 4 plus the analogous negative endpoint flag. The matrix
```
H=2I+2J+diag(e_i)−BBᵀ
```
is symmetric, zero on the diagonal and nonnegative elsewhere by the common-neighbour quota. Its row sums are 6−3e_i−k_i. Since u has zero sum, −uᵀHu≤Σ_i(row sum)_i u_i² gives
```
||Bᵀu||² ≤ Σ_i(8−2e_i−k_i)u_i².
```
Use Bᵀu=3v−Fv and the corresponding swapped equation Bv=3u−Eu. Writing D_end=u₁²+u₂²+v₁²+v₂² and k'_i for the swapped k_i gives
```
||U||²+3 D_end+Σ_i k_i u_i²+Σ_i k'_i v_i² ≤12(u₁u₂+v₁v₂).
```
Also the sum of the first shore eigen-equations gives u₁+u₂=−v₁−v₂. A positive right hand side therefore requires that both endpoint pairs consist of two equal nonzero entries, with opposite signs on the two shores. Thus D_end=4 and ||U||²≤12.
 
The positive and negative supports of U are now two equally large sets of at most six, each inducing minimum degree at least three (each net same-sign neighbour number is three). Any such nonempty induced graph must be a six-vertex triangular prism. In fact if a vertex has degree four and the set has at most six sites, each of its four neighbours can meet at most one other neighbour (the vertex neighbourhood is a matching) and must meet the only possible remaining site, violating the common-neighbour cap two. Degree five is impossible by the same matching. Therefore the graph is cubic. Four vertices would give K4, impossible; cubicity forces six. If triangle-free, the three neighbours of a vertex would each have to meet both remaining sites, exceeding their common-neighbour quota. If it contains a triangle, there are three edges from it to the other three sites, and these sites must themselves span another triangle by degree counting. The two signs of U thus yield four **distinct** triangles within the twenty sites. But every such triangle uses an internal r-shore edge; there are only two of these edges and each is in just one triangle in the ambient graph. This contradiction proves uniqueness of the admissible C at e=1 also. In both cases T=C−r and the signed ten-site vectors t_i,t_j are now recovered.

**Single native inverse.** Fix h=−(M+4I)t_i=−(M+4I)t_j, which equals (M+4I)g. All possible native halves oriented to h are signed bipartite eight-sets g with eleven opposite-sign edges, four on each shore. Their own degrees are at most three: a row of degree four restricts each of the three remaining same-shore rows to degree at most two by their common-neighbour cap, allowing at most ten edges. Hence on both sides the degrees are 3,3,3,2. On every site of g, the sign of h is the sign of g and |h| is 4 minus that degree. Two such g sharing a site therefore agree there. If they share at least two sites their nonzero difference is an integral neutral field of squared norm at most 12, below the minimum 14. If they share exactly one, their difference is a true norm-14 field and this common zero site sees at least two of the same sign (its neighbours within the first eight-set, outside the second). This is impossible: the two seven-site shores of a 014 are independent, each has opposite degree four, and their pair common-neighbour budget is already exhausted by the opposite shore. In detail, 7 C(4,2)=2 C(7,2). Therefore all different candidate g with shadow h are disjoint.
 
Three such candidates g₁,g₂,g₃ would give norm-16 fields g₁−g₂ and g₁−g₃ with product eight. The [unconditional dot-eight theorem](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-20-dot-eight-cube) then makes the common eight-set an induced cube, with twelve edges. It in fact has eleven. Thus there are at most two admissible halves. Both are needed to form q=g₁−g₂. Their unordered pair therefore determines the original unoriented q, the native half-colour and both decompositions. As in the crossing-twelve inverse, switching the target order just negates t_i,t_j and h, simultaneous reversal exchanges i,j, and interchanging the two native halves only reverses q and swaps the two 018 lines in each decomposition. The inverse cap is one, with no further factors.
 
Finally sum n≤1+C(n,2) for the number n of sources in each of the eight crossing-eleven half-colours. Charge each of its actual pairs once as above. Their previous total cap per q is sixteen. For the ninth, crossing-twelve half-colour use the published min(3D,D+3 A_{26,16}) aggregate cap. This gives the displayed bound. It neither rules out all repetitions nor excludes a single isolated angle-ten pair.
