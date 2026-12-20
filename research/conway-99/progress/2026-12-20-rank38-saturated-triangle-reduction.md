# The 12-site Laplacian test for a saturated triangle at global Seidel 7-rank 38

Zhang, Yongxian · 2026-12-20

Let a triangle in a putative strongly regular graph (99,14,1,2) have twelve transversal triangles in its 36-site wing. This section does not assume that any saturated triangle exists. Contract the twelve transversal triangles to a loopless cubic multigraph K with three named edge colours: in each root wing its twelve sites are paired and furnish one coloured perfect matching of K. The cubic wing on 36 sites W is the graph of half-edges of K: connect ends at the same tail as a triangle, and join the two ends of each edge as a mate pair. The rank-38 condition will enter the census only through the already established assertion that every component of W is 3-edge-connected. No graph automorphism is assumed.

**Twelve-site identity.** Let L_K be the usual cubic Laplacian with edge multiplicities. In GF(7), let M=3I−A+4J on the 39 triangle-and-wing sites. Then
$$
  \operatorname{rank} M=25+\operatorname{rank} L_K,\qquad
  \operatorname{disc} M=\operatorname{disc} L_K\text{ modulo squares}.
$$
Here a singular symmetric form's discriminant means that of its nondegenerate quotient, not its zero determinant. The signs above correspond to M rather than an arbitrary rescaling of a Seidel matrix.

The three old root marks can be removed without changing the nondegenerate form. In fact the full Gram multiplied by (A+4I) is zero modulo 7, by A²=12I−A+2J; the three root relations are supported on these 39 sites, with 3I+J on the three root marks, of nonzero determinant. Thus it suffices to use the wing Gram L_W+4J. Since 36 is nonzero modulo 7, the constant direction splits from its orthogonal complement; L_W kills it and 4J adds the nonzero square 4·36² on it.

Write P for the permutation interchanging the two half-edges of each of the 18 edges, and C for the 12×36 tail incidence, C_(v,h)=[half-edge h is at v]. Then L_W=(4I−P)−CᵀC, CCᵀ=3I, CPCᵀ=A_K. The symmetric block matrix with diagonal blocks 4I−P and I_12 and off-diagonal Cᵀ,C is congruent both to I_12 ⊕ L_W and to
$$
 (4I−P)\oplus(I−C(4I−P)^{-1}C^t)=(4I−P)\oplus L_K/15.
$$
Indeed (4I−P)⁻¹=(4I+P)/15. Its eighteen two-site blocks have determinant 15, which equals 1 in GF(7); likewise L_K/15=L_K there. This proves the identity, including the square class. If K is connected and its spanning-tree count τ(K) is nonzero modulo 7, the matrix-tree theorem gives local rank 36 and discriminant class τ(K). Under **global** rank 38 and its square determinant class, the remaining two-space is anisotropic if τ(K) is square, split otherwise. Local ranks 31–35 are not excluded merely because a *global* lower rank has been excluded.

**Complete census of the saturated shapes passing component 3-connectivity.** In the matching charts of the [triangle-rank reduction](https://github.com/mxym/math/tree/main/research/conway-99/triangle-rank), saturation says that the final transverse permutation is specifically the identity, not that arbitrary permutations may be discarded. Fix the first coloured matching. Its union with the second is a disjoint collection of alternating even cycles (a doubled edge is a cycle of length two). The half-lengths partition six. For each partition, classify the 10,395 possible third matchings by all symmetries preserving the two colours of each cycle and permutations of equal cycles. This gives 3,580 labelled-colour matching charts. Now allow the six permutations of the three physical root colours, giving 790 orbits. Neither relabelling requires extending to an automorphism of the full graph.

A cut below three in a component of K lifts to an equal-size cut in the corresponding component of W by taking whole tail triangles. Thus every rank-38 case must pass the following necessary test on K; no converse or extension is needed. Each component is tested separately, including parallel edges with their multiplicities. Of 790 candidates, 155 pass (115 connected, 40 disconnected). Direct 39-site elimination and independent twelve-site Laplacian elimination agree in rank and discriminant square class in all 155.

| Component sizes of K | Local rank 31 | 32 | 33 | 34 | 35 | 36 |
|---|---:|---:|---:|---:|---:|---:|
| 12 |0|0|0|8|28|79|
| 2+10 |0|0|0|1|16|0|
| 4+8 |0|0|2|1|3|0|
| 6+6 |0|0|0|0|3|0|
| 2+2+8 |0|2|1|3|0|0|
| 2+4+6 |0|0|0|2|0|0|
| 4+4+4 |0|0|0|1|0|0|
| 2+2+4+4 |0|0|1|0|0|0|
| 2+2+2+6 |0|0|2|0|0|0|
| 2+2+2+2+4 |0|1|0|0|0|0|
| 2+2+2+2+2+2 |1|0|0|0|0|0|
| **Total** |**1**|**3**|**6**|**16**|**50**|**79**|

Of the 79 local-rank-36 inputs, 44 have square and 35 nonsquare determinant class. The full labelled inputs, including canonical index, component sizes, local finite rank, a nondegenerate pivot determinant, colour-orbit length, the two real projector ranks and three physical matchings, are in `2026-12-20-rank38-saturated-triangle-data.json`. The indices are specific to this replay, not isomorphism labels in other catalogues. `python3 2026-12-20-rank38-saturated-triangle-census.py` reproduces the table and all 155 cross-checks (Python 3.10+, NumPy). This is a complete input catalogue for this root type, not a list of remaining global graphs, and does not by itself exclude any of the 155.
