# A uniform box-density inequality for true 020 axes, with no population cutoff

Zhang, Yongxian. At rank 38 with no genuine signed-unit 026, let L be the number of actual unoriented 020s, Q the actual blue (20,20,32) boxes (sector 0), and a8 the unordered pairs of actual 018 axes of absolute product eight. Then
```
110 Q ≤ 45 L² + a8 .
```
For L≤c one can use the linear original-221 row 45cL+a8−110Q≥0. No assumption on the 337 bank, ordinary 016 count, or presence of 018 is made. This is a second bound, not a replacement for 12Q≤5L² when a8 is large.

On the L actual 020 axes join finite-perpendicular directions in the rank-six nondegenerate residual space over F7. Directions are nonsingular; copies of the same projective direction are distinct physical vertices, not joined. Every blue pair is an edge and an actual unordered axis pair pays at most one box. Write C=5L²/12 and δ=C−Q≥0 by the ordinary six-clique Turán bound. The following [actual-frame incidence inequality](../2026-12-28-box-stability-169/README.md) holds for the union Y of any mutually perpendicular set of finite classes:
```
7 Q_Y ≤ 2 a8(Y) + 3 P_Y .
```
Indeed that paper proves (4+κ)Q_Y≤2a8(Y)+κP_Y for κ≤3, and Q_Y≤P_Y. Here P_Y counts actual cross-class axis pairs, not pairs of residues, and a8(Y) counts actual 018 pairs whose 020 move lies in Y.

For L>0, greedily choose a vertex of maximum degree in the current graph and keep its neighbors for the next step. The removed nonneighbors, including the chosen vertex v_i, form A_i of size t_i. The selected directions form a clique, hence there are at most six groups. Let I count finite edges internal to groups, e_F all edges, and M missing cross-group edges. At each step the sum of current degrees in the removed group is at most t_i times the size of the remaining graph, the latter being the chosen maximum degree. Summing gives e_F+I≤Σ_{i<j}t_it_j, hence M≤2(Σ_{i<j}t_it_j−e_F).

Suppose first that δ<L²/132. Since 2/5<5/12−1/132, at most five groups would have cross capacity ≤2L²/5<Q, impossible. There are six groups and the selected directions form a basis. Their six classes constitute Y. For s=min t_i, the sum of the squared deviations from L/6 is at least (6/5)(s−L/6)². It follows that
```
M ≤ 2δ − (6/5)(s−L/6)² .
```
A vertex in A_i is perpendicular to all earlier representatives. If its direction is on the basis it is on precisely the i-th axis; if off the basis it is nonperpendicular to at least one later representative. This uses nonsingularity of the full orthogonal basis, and also shows that A_6 contains no off-basis vertex.

Let h be the total number of physical off-basis axes. For any real 0≤k≤h, take off-basis vertices from the last group backwards to obtain total weight k, allowing a fractional last vertex. Let h_i be the weight taken from A_i. For any positive-weight payer in A_i, every later group has already had its entire off-basis population taken. The payer is nonperpendicular to some later v_j, and consequently to all t_j−h_j actual axes of that basis class. Charge that many distinct missing cross edges to it, multiplying the charge by its fractional weight. The charged pairs have one off-basis and one on-basis endpoint, so their total is at most M, regardless of how witnesses v_j are chosen.

In the *lower estimate* replace that actual h_j by the maximum h_j over later groups. Draw one arrow from each i of positive weight to a later index attaining this maximum. The directed graph is increasing with out-degree at most one; its underlying undirected graph is a forest (the least vertex of a cycle would need two outgoing arrows). Its two-coloring gives Σ_{i→j}h_i h_j≤(sum of weights in one part)(sum in the other)≤k²/4. Therefore
```
M ≥ ks − k²/4.
2δ ≥ ks−k²/4 +(6/5)(s−L/6)²
   = kL/6−11k²/24 +(6/5)(s−L/6+5k/12)².
```
If h≥2L/11, take k=2L/11 to get δ≥L²/132, contrary to this case. Taking k=h<2L/11 now gives δ≥hL/24. At most h(L−1) actual blue pairs touch axes outside Y. With P_Y≤C this proves
```
7Q ≤ 2a8 + 3C + 7h(L−1) ≤ 2a8 + 3C + 168δ .
```
If instead δ≥L²/132, then 4C≤220δ, whence 7Q≤3C+213δ. In both cases 7Q≤2a8+3C+213δ, i.e. 220Q≤216C+2a8. This is the claimed bound. L=0 is immediate.

Reproduce the coefficient identities and the finite forest estimates with `python3 -IB verify.py`. All graph and incidence arguments are above; the script is an arithmetic cross-check, not an enumeration of possible 99-vertex graphs.
