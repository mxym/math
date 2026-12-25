# No common transverse graph triangle of two distinct triple-full grids

Zhang, Yongxian

In any SRG(99,14,1,2), two **distinct** nine-site rook grids each marked with a full parallel class cannot share a line transversal to both marked classes. A full triangle lies on six rook grids. The statement has no rank, symmetry or extremal hypothesis. It does not exclude a shared line which is full and belongs to one marked class, a shared single vertex, or two disjoint marked grids.

Take the shared triangle as the first column in each grid, labelling their full rows 0,1,2 according to which shared vertex they contain. The two grids meet only in this column: a further vertex in one of the other columns and its line-neighbours determine the full rectangle and grid (equivalently, an exterior vertex of a rook grid has a unique grid-neighbour). No other cross edges are possible, because all six unshared sites on either side already touch their corresponding shared vertex. The labelled core U has 15 sites. Every other vertex s has one anchor from each grid. Either both are the same shared site w (class size 14−deg_U(w)), or two unshared anchors x,y on different grids (size 2−[x~y]−|N_U(x)∩N_U(y)|). Thus these populations are exact, including the 15 named singletons.

Label each vertex with two F₃ row coordinates, one per marked grid: the row of its own location or its unique anchor. The signature cells (i,i) have 17 members each, the six (i,j) with i≠j eight each. Every actual triangle has signature sum zero. Indeed triangles in a grid have constant or all-different row labels; those meeting a grid once have all three the same; and a disjoint triangle has distinct anchors and cannot hit a full row exactly twice. Use [the spread and component separation proof](https://github.com/mxym/math/commit/26694188121f4e81305ae35da771e9567884c973): the three full rows and their thirty matched exterior rows partition every grid's vertex set together with its exterior into 33 triangles. Two different matching components have disjoint such spreads; here the two triples of fulls do belong to different components (distinct triple components, each determining its grid). An exterior triangle monochromatic in one coordinate is necessarily one of its spread triangles (its anchors are three distinct sites in a single row). Therefore any triangle constant in **both** coordinates meets U.

At an exterior vertex s write z for its number of jointly monochromatic incident triangles. This is **exactly** its number of named anchors of the same signature minus the number of adjacent pairs among such anchors. Each such edge has a unique cap with the same signature, and every jointly monochromatic triangle contains a named anchor. In either coordinate an exterior s has exactly two monochromatic incident triangles: its fibre consists of a full central row and its five other six-site prisms. At each prism site the same-row-label neighbours are its three prism neighbours and its central anchor. Let p=(z,b,c,d,e) count the seven incident graph triangles: first those jointly constant, then the ones varying by one of the four affine directions (0,1),(1,0),(1,1),(1,−1). Thus at exterior s
```
p=(z, 2−z, 2−z, q, 3+z−q),    0≤q≤3+z.
```
At a named vertex all neighbour counts by signature are known from the exact anchor populations. For every site with signature u and each cell v let n_v be its number of neighbours in that cell: this is 2z at v=u, and otherwise the p-entry for the direction of v−u. No orbit hypothesis is used for the exterior graph.

For cells a,b define the **per-site** expression m(a,b)=2n_a n_b+[u=a]n_b+[u=b]n_a. Its whole-graph sum, by A²+A=12I+2J, is 4|a||b|+24[a=b]|a|. Take the sum of m(b,b) over the six off-diagonal cells, minus the sum of m((i,i),(j,k)) over the six ordered off-diagonal pairs for which i,j,k are distinct. Its exact whole-graph value is −576. The least per-site values allowed in the six named classes, with their populations, are:

| Sites | Number | Minimum |
|---|---:|---:|
| Shared column | 3 | 0 |
| Unshared X core | 6 | 48 |
| Unshared Y core | 6 | 48 |
| Exterior with diagonal signature and z=1 | 24 | −24 |
| Exterior with diagonal signature and z=2 | 12 | −20 |
| Exterior with off-diagonal signature and z=0 | 48 | −6 |

These sum to a lower bound of **−528**, a strict contradiction by 48. Run `python3 -I -B verify.py` for the standalone integer check. No floating point, LP solver, rank constraint or computer-generated price vector is used.
