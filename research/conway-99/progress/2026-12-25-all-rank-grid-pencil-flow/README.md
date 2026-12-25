# A zero-sum field at every pencil: at most 147 grids, at most 143 without a full line

Zhang, Yongxian

In any SRG(99,14,1,2), every vertex has at least one incident triangle not lying on four grids. In fact if all its non-full incident triangles lie on four grids, **there must be three or seven full triangles there**. Consequently the whole graph has at most **147** nine-point rook grids, or **143** if there are no full triangles. These are graph-wide necessary conditions, with no rank or marked-family assumptions. The remaining configurations are not claimed realizable.

## The seven-direction identity

Fix a vertex v. The fourteen neighbours are paired into the seven triangles C_i on v; write R_i for the two endpoints besides v. A remote nonneighbour has precisely two neighbours in N(v), in different pairs. Conversely any choice of endpoints in distinct directions i,j has exactly one other common neighbour besides v, which must be remote. Thus the 84 remote vertices partition into the 21 four-point cells B_ij, indexed internally by their two chosen endpoints.

Let X_ij={v}∪R_i∪R_j∪B_ij, and let e_ij be the number of edges within B_ij. Put q_ij=7P1_Xij with P=(3I−A+J/9)/7. It is a true integral zero-sum −4 field: pointwise q=1+3·1_X−A1_X. Its square is
```
||q_ij||² = 7(3·9−2(14+e_ij)+9)=14(4−e_ij).
```
Indeed there are 4 root edges, 2 partner edges and 8 near-to-remote edges before counting those internal to B. A triangle cannot lie within B: any three positions in its 2×2 array include two sharing a near anchor, which would give two caps if these two belonged to an internal triangle. A triangle-free graph on four vertices has at most four edges, with equality only a square. Its two opposite pairs already have two common witnesses inside B and so cannot share a near anchor. They must be the two diagonally opposite pairs in the labelled array. Thus four edges give the standard row/column edges, and X is a real 3×3 grid. Conversely such a grid has exactly that X and these four edges, since the two root directions force all four opposite corners. Hence q_ij≠0 exactly for a *missing* direction pair (no grid).

At fixed i there is a pointwise identity, not just a norm count:
```
Σ_{j≠i} 1_Xij = (4I+A)1_Ci,          Σ_{j≠i} q_ij=0.
```
Both sides of the first equality are 6 at v and the two sites of R_i, 1 at all other neighbours of v, 1 at remotes anchored in direction i, and zero elsewhere. Applying P proves the second. In the graph on seven direction labels joining missing pairs, every incident edge has a nonzero vector and the sum at every label is zero. A missing cycle component of odd length is consequently impossible: at every degree-two node its two vectors must be opposite. A line C_i has g(C_i) grids precisely when it has 6−g(C_i) missing partners.

## Why a lone full line cannot be surrounded by six four-grid lines

In that case the missing graph, after its isolated full direction is removed, is a simple two-regular graph on six points. There are no odd cycle components, so it is C₆. Its edge-fields alternate q and −q for one fixed nonzero q. Thus all six cells have the same internal edge count e≤3. Every q vanishes at v and its fourteen neighbours: the five near sites in X have four neighbours there, and every other near site sees only v in X.

First q vanishes also on **all** covered cells. Such a pair (a,b) must use a direction a lying on the six-cycle (there is just one outside). Choose a missing edge (a,j). At r∈B_ab the field q_aj has value −|N(r)∩B_aj|: among X_aj's five near/root sites the only neighbour of r is its a endpoint. This count is zero. Indeed the actual grid X_ab on C_a uses a whole six-component R_b∪B_ab in the near neighbourhood L_Ca, while B_aj lies in L_Ca outside it. There are no edges between them. Since q_aj=±q this proves the claim.

For r in a missing cell B_ij let d be its degree inside the four-point cell. Then q_ij(r)=2−d. The field at the next edge of the cycle has the opposite value, and at r is minus its number of neighbours in that next cell (one shared near anchor); therefore d≤2. The edge two steps along the six-cycle has a disjoint pair of labels and the same field; there the value at r is one minus its number of neighbours in that cell, hence at most one. Thus d≥1. Over this cell the sum of the squared field values is Σ(2−d)²=Σ(2−d)=8−2e. The modulus of q is the same on all six missing cells; no other sites contribute. Its square would therefore be 6(8−2e), strictly smaller than its already computed 14(4−e). This contradiction is independent of the rank.

## Entire graph count

Call a six-grid triangle full, and put δ(F)=4−g(F) for each ordinary triangle (which has g≤4). Let n be the number of full triangles, D the total of the ordinary deficits, and n_v,D_v the corresponding incident counts/deficits. D_v is even: the sum of all seven incident g is twice the number of grids through v and equals 28+2n_v−D_v. If D_v=0, the non-full directions have degree two in the missing graph, all other directions isolated. Its cycle components must all be even and have at least four labels. Among at most seven labels the possibilities for the total number of nonisolates are 0,4,6; the case 6 has just been excluded. Thus D_v=0 requires n_v=7 or 3. There are at most n such vertices, since Σ n_v=3n. At all others D_v≥2, giving
```
        3D ≥ 2(99−n).
```
The [previous actual near-triangle packing](https://github.com/mxym/math/commit/2ed26f06aa13e0aee412297ae442d2d998ee7f66) independently gives D≥6u+13z+30w≥6n, where u,z,w are the isolated, edge and triangle components among full triangles (n=u+2z+3w). Since 6G=924+2n−D, we have
```
        6G ≤ min(858+8n/3, 924−4n).
```
For n≤10 the first bound is less than 886, and for n≥10 the second bound is at most 884. Thus G≤147; at n=0 the bound is 143. The included checker `python3 -I -B verify.py` verifies the exhaustive four-point sign/adjacency alternatives and the integer bounds with no external dependency. The graph need not have a full or a four-grid triangle.
