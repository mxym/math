# The common two-star is impossible; on the no-228 support at most 233 ordinary 016s remain

Zhang, Yongxian. Work in the rank-38 fourth entry with real 125 and without 230, hence without true 018 and 026. Let D count ordinary physical unoriented 016 lines in one graph. The two-star exclusion holds on **both** such supports. The D≤233 conclusion in this note is for the support **without 228**. The smaller support is not proved impossible.

## The two extra neighbors forbidden by the actual core

Let p,q be a same-shore nonedge, oriented positive, and A,B its graph common neighbors. If an 016 f is A-only, its unique internal common negative neighbor is A, and its unique negative site adjacent to neither p nor q is z. Inside the standard ordinary 8+8 C8 core, **A and z have exactly two common positive neighbors**, neither of which is p or q. The rows (53,77,83,106,154,166,169,212) and their transpose verify this for every one of the 16 one-cap diagonals. Each pair in the same shore of any ordinary 016 has at least one internal common neighbor.

Suppose another a same-cap 016 g makes a pure four-product with f, agreeing on p,q and A. As in the [single-cap result](https://github.com/mxym/math/commit/2a70c124595dfea2a5cb085c2fa5141ee0f67101), the second common negative site must be z: the shared four-site graph is one edge, two-star, or square, and f has only one common negative cap (so it cannot be a square). For the two-star, the fourth site must be isolated. Within g the negative sites A,z have a common positive neighbor, necessarily not p,q. This gives a third graph common neighbor: the two already supplied in f cannot be positive in g, since exactly p,q agree positively. A,z are distinct, nonadjacent, with only two common neighbors in the whole graph. Contradiction.

Every angular-four two-star would exhibit this configuration: take its two leaves as p,q, and its center as A. If both sources contained the actual other common cap, it would also be shared and give a square. Thus at least one source is single-cap. This excludes **all** real angle-four two-stars here, not just a 2+2-slot extreme. On the no-228 support all pairs sharing p,q,A give a four-product, by the previous single-cap classification (any exception would supply a genuine 228). Therefore
```
a>0 implies a+s=1,           b>0 implies b+s=1.
```
In particular each individual singleton at a cap occurs by itself, and cannot coexist with a full square field at that cap. Without assuming no-228, the previous per-slot K2 lower charge can be sharpened directly to the total binom(a,2)+as+binom(b,2)+bs: no ordinary four-product among those pairs remains. The same actual K2 pair is charged for at most one same-shore diagonal and one cap.

## A physical edge as a family of two- and three-element sets

Fix an edge pq of the graph, and let r be the ordinary 016s using the edge. The neighborhood of p is a seven-edge matching. Besides q and the triangle cap of pq, it has 12 other neighbors x. These are all nonadjacent to q. Conversely the vertex x and q have exactly one other common neighbor y besides p; it cannot be the triangle cap. The four vertices p,q,y,x give a physical square with edge pq. Distinct x give distinct squares, so these are its twelve possible square labels. In particular each other neighbor y of q on the other side belongs to only one square as well. This argument is purely about the SRG(99,14,1,2).

Orient an 016 through the edge with p positive, q negative. Its three other negative neighbors of p are among the twelve sites x. Each labels either a square contained in the field or a single-cap incidence of q,x with cap p. In the standard ordinary core each of its 32 edges belongs to either two internal squares (16 edges) or three (16 edges). Let x now denote the number of the r lines of the two-square kind; each of these lines uses one singleton label. On the no-228 support its singleton label is distinct from every other singleton and every full label at this edge by the first part. Thus if m labels are used by full lines, then m+x≤12.

Each of the r lines defines its set of size 2 or 3 of full labels. Any two of these sets meet in at most one label: two physical lines sharing a whole square already share four same-sign sites, hence have pure four-product and cannot share another square. Each label lies in s lines with 1≤s≤5 since each such line uses two private exclusive wings at each square root and only ten exist (equivalently use the previous square pencil cap). Count by N_s labels of size s. Then
```
sum N_s=m≤12−x,        sum s N_s=3r−x,
3r−2x≤binom(m,2).
```
The last bound counts all unordered label pairs used by the r sets. A label with s lines needs at least one distinct other label for each line, so s≤m−1. Each three-label line at it uses a second such other label; this gives
```
3(r−x) ≤ sum_s N_s min(s,m−1−s).
```
Finally, from the viewpoint of any one line with k labels (k=2,3), the sum of their s−1 is at most r−1, since only distinct other lines have been counted. Relative to k labels of full size 5 this forces a missing count of at least (4k+1−r)_+. Summing over all lines gives
```
sum_s N_s s(5−s) ≥ (9−r)_+ x + (13−r)_+ (r−x).
```
No independence of different roots, edges, or square counts is assumed. These integral conditions are necessary and may admit nonphysical set systems.

Enumerate all five nonnegative N_s with m≤12, then all x≤12−m. The preceding integral constraints leave 3,430 profiles. The maximum x for r=0,…,20 is respectively
```
0,1,2,3,4,5,6,7,7,6,5,4,4,3,3,2,1,1,1,0,0 .
```
In particular every actual edge satisfies **7r+12x≤140**. Across all 693 edges, sum r=32D and sum x=16D by the actual C8 edge census. Hence **416D≤97,020, i.e. D≤233**. This removes D=234,…,259 on the no-228 support independently of the 221-coordinate cone. It does not exclude its lower inventories or as stated apply D≤233 to the +228 support.

As a second, weaker direct use, on no-228 each fixed p has at least d_p slots with s=0 since each stores at most two singleton lines and there are 2d_p such lines. Thus L_p≥d_p in the [root-credit balance](https://github.com/mxym/math/commit/c6abfd4a3a75cc3a9f434e784cbc9b12d8301505), invalidating a saturated Z-free root without assuming the absence of O2 or K1n. In particular Z≥max(0,26D−6237), although after the present D≤233 cut this numerical lower bound is vacuous and is not claimed as extra progress.

Replay `python3 -IB verify.py`, standard library.