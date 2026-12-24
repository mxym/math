# A three-line physical parity cap at cost 34 without missing markers

Zhang, Yongxian

This removes the no-018 hypothesis from the ordinary cost-34 parity cap and consequently from the same-bin native 070 bound of [the neutral parity ledger](https://github.com/mxym/math/commit/a4608c5d8dc2fd8e4d8e76914bfc75825bcff5aa). It does not assert a bound on *different*-bin radius-17 pairs or exclude a graph.

**All ranks.** Fix a physical parity word p. Distinct unoriented integral neutral fields c_i with square 34 and this coordinate parity have absolute pair product t_ij in {2,6}: their two nonzero integral halves have squared norms 16+18 or 14+20. All four smaller fields are signed-unit by the charged station shift bound given in the parity ledger. Write s_ij=sign(c_i·c_j) and d_ij=(c_i−s_ij c_j)/2. This genuine short half at vertex i of edge ij has square 16 for t=2 and is Fano at t=6. Any four c_i are linearly independent by strict diagonal dominance, so none of the short axes compared below accidentally coincide except for the explicitly indicated opposite endpoint of the same edge.

At a corner of triangle ijk, with sign product P=s_ij s_ik s_jk, the two short axes have actual product
```
d_ij·d_ik = (34−t_ij−t_ik+P t_jk)/4.
```
Two distinct true Fanos have only absolute angles 1, 2, 4 by [the Fano theorem](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394); true Fano/016 have no angle six by [the mixed physical exclusion](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7). Distinct true 016 have angle at most eight, never seven; a fixed 016 has at most two angle-eight partners (indeed its two partners, if present, form its unique signed A2). These properties are recalled in [the all-rank 016 decomposition theorem](https://github.com/mxym/math/commit/73b58e5ef7e10895b0492b20d59533f30718226e).
* For weights (2,6,6) the two Fano halves at their common vertex have product 5 or 6: impossible.
* For (2,2,6), P=−1 gives a Fano/016 angle 6; P=+1 gives 016/016 angle 9 at the vertex of both t=2 edges: both impossible.
* The t=6 triple requires P=−1 (P=+1 gives Fano/Fano 7). The t=2 triple requires P=+1 (P=−1 gives 016/016 7).

Consequently any signature supplying three or more axes is completely single-color: start with any edge, and every triangle on it forces both incident colors, then compare each remaining edge with a fixed vertex. The pure t=6 case has size at most three: on four axes the disjoint Fano halves d_12,d_34 have absolute product 0,3 or 6, none allowed, since the numerator is six times a sum of four signs. In the pure t=2 case all triangle sign cycles are positive, so orient against the first axis to make *all products +2*. If four existed then h=(c_1−c_2)/2, j=(c_1−c_3)/2, l=(c_1−c_4)/2 are genuine 016 with pairwise product eight. The three 016 lines j,l,h−j are distinct by independence and are all angle-eight partners of h, impossible. Thus **G34(p)≤3 in every physical signature at every rank**, counting arbitrary integral 34 fields, not just unit ones.

**Exact depth and pair counts.** A pure-six triple has precisely the positively oriented Fano angle-four triangle of the ledger as its inverse. A pure-two triple oriented to products +2 produces three long halves (c_i+c_j)/2 of norm 18 with every product +10. Conversely three true 018 f,g,j with all products +10 give precisely the three norm-34 fields f+g−j,f−g+j,−f+g+j of same parity and mutual products +2. They recover each other up to signs and permutation; no fourth 34 is possible. Let T_F and T_18 be the numbers of these two kinds of unoriented triangles (with the stipulated sign cycle); let P_i count nonempty parity signatures of depth i. Let O denote the sum of the actual ordinary unoriented orthogonal pair inventories (014,020) and (016,018). Then
```
P3 = T_F + T_18,       P2+3P3 = O.
```
The second identity is the exact inverse between each 34 pair and its shorter/longer orthogonal half pair. Conversely sums and differences of such an orthogonal pair give exactly that 34 pair and its physical signature. The ordinary 018 price is already a physical stock: 3 T_18 ≤ min(2D_3,D_3+W) for the true three-cube shadows and actual boxes in [the existing sharp triangle theorem](https://github.com/mxym/math/commit/6c4efdd5ad9f3a9db7cd50e3cb6dcb9f20b893fb). This is not extra independent supply on top of P3.

**Rank 38 application, no absences.** In the notation of the ledger set N=D70−A_7(28,28) and K=A_0(28,42), the *actual* native inventory of orthogonal axes of those two different norms. The eligible raw and unit same-bin signed-35 counts satisfy
```
E_true,35 ≤ E_raw,35 ≤ min(3N, N+O−P3+2K).
```
For the first use the uniform cap and the 42-incompatible 70 axes eliminated in the ledger. For the second let m=D70(p), g=G34(p) on each actual signature contributing a pair (m,g≥1). The first unit per 70 is covered by N. The excess m(g−1)=(g−1)+(m−1)(g−1) costs globally at most P2+2P3 plus 2 sum_p binom(m,2), since g≤3 and m−1≤binom(m,2). The latter sum over all p equals K by the native parity collision bijection. The two displayed ceilings apply to the same count; they are not added. A smaller rank-38 upper would require effective physical stock information or further joint compatibility, not the raw ordinary 070 theta shell.

Independent exact integer check: both triangle/sign classes, two Gram inverses, and supply inequality PASS.
