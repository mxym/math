# Any 63-point induced involution already spans fifteen even native directions

Zhang, Yongxian

This sharpens the preceding 64-point threshold by one, with no spectral-rank, arithmetic or global symmetry hypothesis on the SRG(99,14,1,2). Write P=(27I−9A+J)/63. For every involution f of any induced subgraph on at least 63 vertices, the projections P(e_i+e_f(i)) span at least 15 real dimensions. In particular the selected N412 defect with at most 36 exceptional sites, six modes and tr B=26 cannot occur, irrespective of its radial price. This theorem neither constructs nor excludes a whole Conway graph.

## Exact integer ledger

Use the preceding 64-site proof for larger sets. For 63 sites let n=36, e be the number of edges in the complement S, c the number of swapped pairs, a the adjacent ones, F=63−2c the number of fixed points. Assume the projection of the even orbits spans ≤14 dimensions. The 29-adjacent-pair obstruction in the previous proof applies without regard to the size of the rest, so a≤28. Let X=28·63−27c−9a, and G=63 times the compression of P to the even orbit basis on the 63 sites. G is the Gram of vectors v_i with ||v_i||²=28 on a fixed site, 29−9A_pq on a transposition. Use e≤126 (ordinary expander-mixing bound). With t_F,e_F,b,C_S as before,
```
D=2·36·63+45(14·36−2e)+81t_F+162C_S,
s2=tr G²=63X−D/2,    X²≤14s2,
C_S=2c−a−(14F−t_F−2e_F)/2−4b .
```
Here t_F is even since the cross-degree sum is t_F plus twice the swapped contribution. A fixed point adjacent to both vertices of a pair is one common neighbor, so the total fixed-pair incidences do not exceed a+2(c−a−2b) after removing the nonadjacent pairs used by complete K₂,₂. Also count common neighbors of pairs of fixed sites:
```
F(F−1)−e_F ≤ 2(c−a−2b) + (F−2)_+ e_F + (F−1)_+ t_F/2.
```
Swapped pairs adjacent to two fixed sites must be nonadjacent pairs not in K₂,₂ blocks; each supplies just two common sites for that fixed-point pair. The other two terms bound the number of wedges centered respectively on the fixed set and in S, by their maximum degree into the fixed set. The elementary count and trace conditions leave 34 tuples before examining individual fixed columns.

At a fixed vertex r having d neighbors in S, the squared length lost outside the even compression is L_r=36+63d in the scaling of G. Thus the Rayleigh quotient of the full even frame operator U=Σ_i v_i v_iᵀ at v_r equals R_r=(G²)_rr/G_rr=63−L_r/28. On k=14 dimensions (pad zeros) the single-Rayleigh inequality
```
(k R_r−tr U)² ≤ (k−1)[k tr U²−(tr U)²]
```
follows from Cauchy on the other k−1 diagonal entries in an orthonormal basis starting in the direction of v_r. Require all fixed degrees to be among the feasible integers 0…14 with total t_F; even using only their min and max leaves six rows. All have c=30,a=28,F=3,b=1,C_S=10. For (e,t_F,e_F) the table is (124,0,3),(125,0,3),(125,2,2),(126,0,3),(126,2,2),(126,4,1).

## Why no terminal can occur

Both nonadjacent transposition pairs are used by the one complete K₂,₂. Thus no swapped pair can supply common neighbors to different fixed vertices: the nonadjacent pairs exhaust their two common neighbors within their own block; an adjacent pair has at most one fixed neighbor.

Let B now denote the 63-scaled leakage map from the even orbit space to coordinates in S (not the earlier defect operator B). The projector identity gives G²=63G−BᵀB. The column of a fixed vertex r is (1−9A_ir)_{i∈S}. If two such columns agree, G applied to the difference of their orbit basis vectors is a nonzero eigenvector of eigenvalue 63. Images of independent differences on three fixed sites are independent: the fixed-site Gram principal submatrix has diagonal 28 and off-diagonal 1 or −8, so is positive definite. Equivalently the corresponding difference v_r−v_s is a 63-eigenvector of U.
- If e_F=3, t_F=0, all three columns are identical. There are at least two eigenvalues 63. Cauchy on the other 12 dimensions already fails: (X−126)²>12(s2−2·63²).
- If e_F=2, the fixed graph is a path. Since 14−d_r−d_F(r) is even, its two ends each have one S neighbor and its middle has none. The nonadjacent ends share the middle and must share a second neighbor in S; they share no swapped witnesses as above. Their two leakage columns are identical. Remove the forced 63 direction. The middle site is orthogonal to this direction because it is adjacent to both ends. Its Rayleigh quotient in the remaining 13 dimensions is 63−36/28. With X′=X−63 and s2′=s2−63² this violates (13R−X′)²≤12(13s2′−X′²), or Cauchy already fails.
- If e_F=1 and t_F=4, the fixed isolated vertex is nonadjacent to both ends of the fixed edge. It shares no fixed or swapped neighbor with either, so each end needs two S neighbors. Its fixed degree 1 forces each end's S degree odd, hence at least three. This exceeds t_F=4.

Run `python3 -I -B verify.py` (standard library, no optimization solver).


Independent cold replay confirmed all 34 preliminary tuples and the six final Rayleigh rows, each excluded by the stated geometric or exact moment argument.
