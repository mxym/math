# An involution on 64 vertices forces fifteen even native directions

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2) and P=(27I−9A+J)/63 its orthogonal projection onto the real −4 eigenspace. For **any** involutory automorphism f of an induced subgraph on at least 64 vertices O (the identity is allowed),
```
dim span{P(e_i+e_f(i)): i∈O} ≥ 15.
```
The result does not presume f extends to an automorphism of the whole graph. There is no modular rank, integral lattice, symmetry or marker hypothesis on the Conway graph. It does not by itself decide existence.

In particular, on the selected no-Fano N412 frame at true E=212 with 35 or fewer exceptional stations and six defect modes, the spectrum with tr(B)=26 is impossible: all exterior native columns are paired by f and the even orbit projections lie in the +7 eigenspace of Δ. To see this let D=3I−A; for exterior i, Δe_i=De_f(i), Δ1=−11·1, ΔD=7Δ+2J; then ΔP e_i=7P e_f(i). The symmetry of Δ forces f to preserve adjacency on the exterior. In the 44-dimensional native −4 space Δ has trace −44; off the defect B its eigenvalues are ±7, so tr B=26 gives multiplicities 14 and 24. This contradicts the theorem. The theorem is not specific to radial C=198, and does not exclude all E=212.

## 1. At most 28 swapped edges at dimension 14

If 29 pairs (p_i,q_i=f(p_i)) are adjacent in the Conway graph, compress P to the 29 orthonormal pair sums v_i=(e_pi+e_qi)/√2. Two such pairs can be joined only by no edges or a perfect matching: the only other orbit-invariant possibility is a full K₂,₂, forbidden since an adjacent pair has just one common neighbor. Define a 29-vertex simple graph H by the perfect matchings. It has maximum degree 13 (a vertical partner consumes one). Write m,t for its edges and triangles and A_H for its adjacency matrix. The compressed matrix, multiplied by 63, is
```
G=18I−9 A_H+2J.
```
Thus G is PSD, its eigenvalues are ≤63, and its rank under the contrary assumption is ≤14.

Every edge of H belongs to at most one triangle. Given two matched pairs joined by a matching, either mismatched diagonal already has its two common neighbors in these two pairs (the vertical mates). A third common H vertex must therefore join via matching edges in the untwisted orientation: otherwise it gives a forbidden third common neighbor to a mismatched diagonal. In the untwisted orientation it gives a common neighbor to each of the two matched edges, which can happen at most once. Consequently the t triangles are edge-disjoint. The number of odd H-degrees is at most 2(m−3t), since deleting all triangle edges preserves every degree parity.

Set n=29 and s_j=tr(G^j). Expanding the matrix gives
```
s1=20n,
s2=4n²+396n+90m,
s3=7776n+54(90m+4n²)+486Σ d_i²−216nm+8n³−4374t.
```
Append zeros to make fourteen eigenvalues, all in [0,63]. Cauchy gives s1²≤14s2, s2≤63s1 and
```
(63s1−s2)² ≤ (14·63−s1)(63s2−s3).
```
For all m≤floor(13·29/2) and t≤floor(m/3), first use the balanced minimum Σd_i² with sum 2m. Among 4,228 candidate (m,t) rows after the second-moment tests, only (114,38) and (117,39) remain. Both have all edges in triangles, hence every degree even. The balanced sum of squared even degrees violates the same third-moment inequality in both cases. The checker implements the general odd-degree bound as an independent way to enforce this. Thus a≤28 adjacent two-cycles anywhere the even primitive projection has dimension at most fourteen.

## 2. The whole 64-site orbit ledger

It suffices to consider exactly 64 points: select an invariant set of 64 from any larger one by taking two-cycles and pairs of fixed points (discard one fixed point first if the size is odd). Let S be its 35-point complement, denote its edge count by e. The standard upper eigenvalue bound on the orthogonal complement of the all-ones vector yields 2e≤3·35+11·35²/99, hence e≤120; this bound needs no localized mode. Let c count all transpositions, a the adjacent ones, F=64−2c the number of fixed vertices. Write X for the trace of the compressed projection on the even orbit basis, multiplied by 63. The diagonal 28/63 on fixed coordinates and (28+1−9A_pq)/63 on pair sums give
```
X=28·64−27c−9a.
```
The restriction P_OO commutes with f: it is a scalar combination of I, J and the induced adjacency. Hence it preserves the even orbit subspace. If T is its restriction to this subspace, P²=P implies tr(T−T²) is exactly the squared norm sum from these orbit columns to individual coordinates in S, with no leakage into the odd space. Let L=63² tr(T−T²). When rank(T)≤14,
```
X² ≤14(63X−L).
```

For each swapped pair let d be the number of neighbors of either endpoint in S (equal since f preserves exterior degrees) and s the number they share in S. For each fixed vertex r use its own degree d_r into S. Put t_F=Σ_fixed d_r and C_S=Σ_pairs s. A fixed column contributes 35+63d_r to L; a normalized pair sum contributes 70+45d+81s by expanding (2−9(A_ip+A_iq))²/2 over i∈S. The total incidence count is t_F+2Σd=490−2e. Therefore exactly
```
2L=2·35·64+45(490−2e)+81t_F+162C_S.
```
If e_F counts edges between fixed points, the number of common fixed neighbors across all swapped pairs is (14F−t_F−2e_F)/2. A nonfixed exterior common neighbor brings both members of its orbit, giving a complete K₂,₂ between the two exchange pairs. Both pairs must be nonadjacent and are uniquely paired to each other by the two-common-neighbor rule. If b counts these full pair blocks, then 0≤b≤floor((c−a)/2) and
```
C_S = 2c−a−(14F−t_F−2e_F)/2−4b
    ≥ max(0,2c−a−7F−4 floor((c−a)/2)).
```
Use just e≤120, t_F≥0 and this lower bound in the trace inequality for c≤32 and a≤min(28,c). Its only numerical possibility is c=30,a=28,F=4,X=730. The exact trace inequality now forces e=119 or 120, t_F=C_S=0 (t_F is even). The displayed common-neighbor identity gives 4+e_F=4b, whence b=1 and e_F=0.

All four fixed points thus have no neighbor in S or among the fixed points. The two nonadjacent transposition pairs already use up their two common neighbors on the K₂,₂. Each adjacent transposition pair has just one common neighbor, necessarily a fixed point, since C_S=0. Its two vertices can be adjacent to only this fixed point among the four. Therefore any two fixed points are nonadjacent **and have no common neighbor**, contradicting μ=2. This proves the stated rank lower bound. All graph parameters in this proof refer to an actual induced subgraph, not a relaxed sign chart.

Run `python3 -I -B verify.py` for the complete integer arithmetic (standard library, under one second).

Independent cold replay reproduced the two exact trace survivors and the final parity rejection, and the unique 64-orbit case with the two exact leakage rows.
