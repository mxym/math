# Rooted Laplacian, six-full grid rigidity, and at most 137 grids in the entire graph

Zhang, Yongxian

In any SRG(99,14,1,2), there are at most **137** induced nine-point rook grids. Independently, a grid whose six graph triangles are all full forces **45 distinct triangles lying on exactly two grids**. These are universal necessary conditions; they do not exclude the whole graph.

Write g(F) for the number of grids containing a graph triangle F, full if g=6 and ordinary otherwise. For ordinary triangles g is 0,1,2,3,4. Write n for the number full, N_j for the number on j grids, D=4N_0+3N_1+2N_2+N_3, and G for the total grids. Counting six triangles per grid gives 6G=924+2n−D. At a point v let f_v be its number of full triangles (at most two), D_v the sum of the ordinary deficits 4−g there, and z_j(v) the number of g=j triangles there. The [minimum-deficit pencil classification](https://github.com/mxym/math/commit/7a9dc59ec237cf6134cdeff11cf51e45901d09ff) gives even D_v, at least four except at f_v=2 where it is at least two.

## Deficit at a zero- or one-grid line

Use the [seven-direction tile fields](https://github.com/mxym/math/commit/0608f1f82c71f79a09fbc94185e4e52c56e083f8). At a fixed direction i the nonzero fields on its missing pairs sum to zero. Their Gram divided by 7 has nonpositive offdiagonals: for distinct pairs e,f incident at i,
```
(q_e,q_f)/7 = (q_e,1_Xf) = −|E(B_e,B_f)|.
```
Here X_f consists of the four corners B_f plus five near/root sites where the fields vanish; on B_f the field q_e is the negative cross-neighbour count. Its diagonal is positive. This is therefore a weighted graph Laplacian on d=6−g(i) vertices, with no isolated vertex. Its real rank is d minus the number of connected components (by its sum of nonnegative squares), at least ceil(d/2). In particular no two incident nonzero fields can coincide.

If v contains a zero-grid direction, it cannot contain a full direction: a full triangle makes a grid with every other direction. Were D_v=4, all other directions would have deficit zero and missing degree two. The missing graph would be one degree-six hub with its six leaves joined in three disjoint pairs. Around each such leaf pair the two fields from the hub are identical by the two degree-two station equations, a contradiction. Hence D_v≥6.

If v contains a one-grid direction, there is at most one full direction. Were D_v=4, on the six or seven nonisolates its missing degrees would be 5,3,2,…,2. The missing graph is connected: no component on fewer than four nonisolates can have nonzero fields summing to zero at every endpoint (the only degree-at-least-two alternative is a triangle). With h nonisolates it has h+2 edges. If nonbipartite its unsigned incidence matrix has rank h, by alternating signs on a hypothetical left nullvector; hence the field dimension is at most two. But the degree-five local Laplacian has rank at least three. If bipartite, one side has at least five sites and the hub side at least two. Thus the sides must contain two and five; every site on the five-side has degree two, forcing both other degrees five, again impossible. Thus D_v≥6 also here.

We have
```
D_v ≥ 4+2z_0(v)+z_1(v)−2[ f_v=2 ].
```
For zero or one such incident triangle this follows above; for at least two use 4z_0+3z_1≥4+2z_0+z_1. There are at most 3n/2 double-full vertices. Summing gives D≥132−n+2N_0+N_1. Independently the [true far-triangle reuse theorem](https://github.com/mxym/math/commit/5985f17979face7eb56ab9fb8a7446bc79118b0e) gives D≥10n−4N_0+N_1+N_2. Twice the first bound plus the second yields 3D≥264+8n+3N_1+N_2. Hence 6G≤min(792+3n,836−2n/3). The two bounds coincide at n=12, giving G≤138. Equality is possible only at n=12, D=120, N_0=N_1=N_2=0, N_3=120, N_4=99. Equality in the rooted deficit count forces 18 double-full sites, no single-full sites, and D_v=2 at those 18 and D_v=4 everywhere else. Equality in the far count gives exactly two far full triangles for each g=3 triangle and zero for every other triangle.

## Exact six-full grid rigidity

In a true grid X, every outside site has a **unique** neighbour in X (equivalently 1+3·1_X−A1_X=0). Assume all six rows/columns of X are full. Label X by the affine plane F_3² in rook coordinates; give each outside vertex the label of its unique X-neighbour. The labels of every graph triangle sum to zero. For a triangle meeting X this is immediate: two X-sites force their X row/column as cap, while one X-site forces all three labels equal. For a triangle outside X, no two anchors can coincide or the corresponding edge has two caps. Its three distinct labels hit no X row/column exactly twice: the cross edges to a full row/column may number zero, one or three, never two. Thus the three form a row, a column or the graph of a permutation of the three coordinates, and their sum is zero in each coordinate.

At a point x in X, suppose two directions other than its X row and column made a second grid. Both root lines have constant label a, the label of x. Row and column sums zero in the second grid force its four opposite corners to have labels a+d,a−d,a−d,a+d in checkerboard order. Each corner is outside X: it neighbours a non-X endpoint of a root line, whose only X-neighbour is x, and the corner is not x. If d=0, each corner would be adjacent to x, impossible for a rook-opposite corner. If d≠0, two opposite corners with label a+d have the X-site with that label as an additional common neighbour besides the other two corners of this four-corner square. Three common neighbours of a nonedge are impossible. Thus no such two external directions form a grid. Each of the five triangles outside the two X lines at x is on precisely two grids, by pairing it with each of the two full directions and with no others. These are 45 different triangles over the nine x: any non-X triangle meets X in at most one point.

## Excluding the entire equality case

Let U be the 18 double-full sites at equality. Each full triangle lies inside U. Each x in U has exactly two incident g=3 triangles, since D_v=2. A full triangle C whose vertices are all remote from x has exactly one far triangle through x, by its partition of its 60 far sites into twenty triangles. A full C containing or adjacent to x has none there. Consequently exactly 2·2=4 full triangles are far from x, two contain x, and six are adjacent to x, each at a single point since two different neighbours on C would give two caps to their common edge. Counting neighbours with multiplicity gives 2d_U(x)=2·2+6=10 for all x in U, hence e(U)=45.

Among the 66 unordered pairs of full triangles, 18 intersect (one pair at each double-full site). Such a pair has four edges counted from the first triangle to the second: two going to the common site and two leaving it; there is no other edge because its cap would also be the common site of the two triangles in addition to one edge's existing cap. Among the 48 disjoint pairs none are far, none have two cross edges. Let m be the number with three (matched pairs). With A the graph adjacency matrix,
```
8e(U)=Σ_(C,D full, ordered) 1_C^T A 1_D
     =72+2(18·4 + (48−m) +3m).
```
So m=12. Full matching components are isolated vertices, edges, or triangles, the theorem cited in the far-triangle paper. Every one of the twelve full lines must have matching degree two. The four resulting triples of parallel lines each span a nine-point grid in U.

A site x in U belongs to two such triples: its two full lines intersect and cannot be parallel members of the same triple. Each of their two grid supports supplies four neighbours of x in U, but d_U(x)=5. The supports share at least three of the four neighbours at x. The neighbours in either grid form two entire root direction pairs; three common neighbours force both root directions to agree, determining the entire grid by its four opposite common neighbours. Thus the two supports coincide; their two distinct parallel classes must be the rows and columns of this one grid. Its six lines are full, forcing 45 ordinary g=2 lines by the preceding lemma, in contradiction to N_2=0. Equality is excluded and G≤137.

Reproduce the small finite and integer checks using `python3 -I -B verify.py`. No computer search over candidate graphs is assumed. In particular the general two-full minimum-deficit pencil K₂,₃ is not excluded here.
