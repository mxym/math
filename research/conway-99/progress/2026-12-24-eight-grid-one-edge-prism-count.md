# Exact count of one-edge-tip prisms

Zhang, Yongxian

Use the [punctured-grid identities](https://github.com/mxym/math/commit/19b3f12cbbf5984da6cb1efad83bf363ba70c6c6), with U the number of uncompleted induced eight-vertex grids, H the number of mixed corners, and G the number of actual nine-vertex grids.

Write P₁ for triangular prisms whose three matching-edge tips induce just one edge. If C is such a prism and a,b are its adjacent tips, C∪{a,b} is precisely an induced punctured grid; the common neighbor completing the third matching edge is the remaining tip and is not adjacent to a,b. Thus this punctured grid cannot complete.

Conversely, a punctured grid without a completion has exactly four triangles: its two intact rows and two intact columns. Its only prisms are the pair of intact rows and the pair of intact columns. For each prism, two tips are the adjacent vertices on the truncated row (respectively column). The third is the unique exterior pair witness for the other two boundary vertices and has no further contacts on the eight sites. Thus its tips induce exactly the one edge. The two constructions are inverse as incidences:
```
P₁=2U=H/2,     P=6G+2U+P_ind .
```
In particular when S≤1 every triangular prism either lies in a full grid or has three independent tips. More generally P≤6G+2U+2I+min(I,6G), using the [three-prism bound](https://github.com/mxym/math/commit/660be3ebbad5c99b10f7db926b4c7c847503edd3). The field g attached to C has associated 123 w=g−d_a−d_b=−1−D_{C∪{a,b}}. This is the ordinary unit w determined by its two disjoint negative edges. For fixed g the positive edge a,b and w are known, w recovers the punctured grid, and deleting a,b recovers C. Thus a one-edge 339 carries at most one such prism, and none of the shifted-Fano-associated one-edge 339s can carry one.