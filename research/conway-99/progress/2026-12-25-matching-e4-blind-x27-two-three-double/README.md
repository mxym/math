# At most one double endpoint for any minimum-root blind e=4, X=27 true 026

Author: Zhang, Yongxian.

Let an actual signed-unit 026 in a Conway (99,14,1,2) graph have four disjoint edges in each 13-point shore, each edge capped in the opposite shore. Suppose it has only two eligible roots (singletons whose four opposite neighbors are independent), a blind exceptional zero H, and X=27 opposite-endpoint edges. For E the 16 matched endpoints and g=(3I-A)1_E+2, **at most one endpoint has g=+2**. Thus the 2- and 3-double-endpoint layers of this branch are excluded; four already violate the blind budget. No rank hypothesis is used. The 0/1-double endpoint layers, the other exceptional height H=3, and the whole rank-38 question are not excluded here.

## Low-budget normalization and domain

As in the [X28 support enumeration](https://github.com/mxym/math/commit/397ef0e0e5fce9941dbfda0d4a220ed6e2514c43), the minimum-root case consists of eight disjoint signed triangles (each matched pair plus a distinct opposite singleton) and one free singleton of each sign. Each of the sixteen cells between two opposite matched pairs is a partial two-by-two matching. X=27 means five missing positions out of 32. If t is the number of opposite endpoints at a signed site, g=4-t at endpoints and 2-t at singletons. The pair cap prevents any endpoint seeing more than four opposite endpoints. The [blind budget](https://github.com/mxym/math/commit/ee376854790f9ab16aa8a5f5bc5027df8d0d01f6) reads
```
 C + sum_E negative(g) + sum_{N(H)} positive(g) + sum_{zeros outside N(H)} negative(g) = 4,
 C = sum |g|(|g|-1)/2.
```
H carries +2. When two or more positive double endpoints exist, no further triple can fit, and every singleton sees two to four opposite endpoints (the lower bound is from the [height equations](https://github.com/mxym/math/commit/8237b3a738ab4ffaad865b50aaa2fd0c44b5f790)). If p is the number of positive double endpoints and s the number of negative double singletons, there is only k=3-p-s additional cost. For each positive double endpoint i, (Ag)_i=-4. It is nonadjacent to the blind H, so sees exactly two of H's neighbors. These two can contribute at most two negative units plus additional cost for any double; any negative mass from another zero also spends additional cost. Thus the signed-neighbor contribution to (Ag)_i must be at most -2+k.

Enumerate five missing cell positions with multiplicity at most two. Mod out by independent permutations of the four pairs of either shore. Relabeling the two endpoints in each pair flips a row/column bit of the permutations completing the nonempty cells. Since at most two whole cells are missing, their nonempty-cell incidence graph is connected; normalize a spanning tree and exhaust off-tree bits and deletion feet, identifying global complement and residual row/column symmetries. Discard already excessive common-neighbor counts and endpoint-degree failures. This gives 160 frames with p=3 and 545 with p=2, in the two retained shore orientations. Rebuild them from scratch with `frames.py`.

For each endpoint enumerate its mandatory opposite cap and its 4-t further opposite singleton neighbors. Each signed site must satisfy the local pair capacities and the bound -2+k at positive double endpoints. At p=3, s=k=0; no one of the 160 frames admits a feasible choice on both sides. At p=2 there are only (s,k)=(0,1),(1,0). Pair the two shores' footprints and exhaust the remaining singleton-to-singleton edges with their exact four-neighbor degree constraints. This yields 9,989 labeled physical support candidates. The checker quotients by exhibited endpoint-pair permutations and flips preserving the complete board; transpose only when the corresponding frame really is the earlier orientation, the cap labels being transported by the OPPOSITE permutation. There are 5,059 isomorphism classes. Since the graph has nonprincipal spectrum 3,-4, the principal matrix 27I-9A+J must be positive semidefinite. Fraction-free symmetric elimination rejects the failing classes, with exact divisibility tested, leaving 4,869 physical signed boards. The finite signed-board generator is in `rebuild.py` and `geom.py`.

## The 434-row integer cone, using the blind station neighborhood

Pin H and all 26 signed sites. The other 72 zeros have heights h=1 or 2 and footprints K on the signed sites, choosing h sites of each shore. Their indicator of adjacency to H is n. Let w=|K intersect E| and z=2-w be their endpoint-field value. Only footprints respecting the physical pair bound are kept: a chosen pair must have some remaining common-neighbor capacity; for every signed i, |K intersect N(i)| + 1_{i in K} <=2. The actual physical cost of a column is
```
  1_{|z|=2} + (positive(z) if n=1, negative(z) if n=0).
```
The budget remaining after H and the 26 sites is k=3-p-s=0 or 1. A physical integer column of larger cost cannot occur. The nonnegative multiplicities of the other columns must satisfy, in row order:

* 0: 72 sites; 1--26: residual degrees on the signed sites; 27--351: residual pair codegrees 2-Aij-(A²)ij, using the signed principal adjacency matrix here.
* 352--355: exactly 30 height-one sites, two height-one neighbors of H, 14 total neighbors of H, exactly k additional cost.
* 356--381: each signed site has exactly two common neighbors with H. 382--407: exactly 4-g_i height-one neighbors of each endpoint and -g_i of each singleton.
* 408--433: applied at each signed site, the field equation Ag=4-4g gives the exact residual sum of neighbor field values.

The bare integer cone already has a strict Farkas separation on 4,865 boards. This is a column relaxation of physical existence; excluding it excludes the physical support, while mere fractional feasibility would not prove existence.

## Four residual boards: actual pinned exterior vertices

On the remaining four boards, remove in rounds 90, 36, 36 and 54 specific exterior footprints (216 total). A footprint is removed ONLY after proving an actual vertex of that type impossible. To pin such a vertex v, subtract its incidence column from the old target and impose thirty further equalities on other exterior sites. They give: its residual degree 14-2h-n; number of adjacent height-one sites 2+h+w-2n; their *all-neighbor* residual field sum 4-4z minus the known signed-neighbor contribution and 2n; and its remaining common-neighbor counts with each of the 26 signed sites and H. In particular the last residual with H is 2-n, and with signed i it is 2-1_{i in K}-|N(i) intersect K|. Each remaining exterior point is independently allowed either adjacency bit to v only when the known common-neighbor counts with v and the pinned signed sites allow it. A nonnegative row spent down to zero cannot support another positive incidence. The checker keeps duplicates of a footprint if not forbidden by these real capacities: it does not assume arbitrary outer columns are unique.

Every exclusion has its own strict integer separation: the integer price has negative scalar product on the target and nonnegative price on **every** retained physical column (including the possible adjacency to the pin). A group is removed only after every member has passed with the previously certified pool; then the final residual pool on each board has an ordinary strict integer price. Nothing depends on a floating-point sign, a MILP infeasibility message or an assumed completion of the 99 vertices.

## Reproduce

Run `python3 -B verify.py` in this directory with standard Python 3.10+ and C++17 available. The generator reconstructs the entire signed domain and compiles `columns.cpp` in a temporary directory. The base64 chunks contain only compressed JSON integer prices; neither a numerical solver nor a data download is needed.
