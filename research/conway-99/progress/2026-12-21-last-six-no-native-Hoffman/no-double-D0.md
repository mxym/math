# A paired usable D0 direction cannot carry two additional D0 paths

Zhang, Yongxian

## Definitions and scope

Work on the terminal rank-38 six-type face, with no condition on negative triangles. A true native028 direction is oriented; it has fourteen unit sites on either shore. Each shore induces only isolates, edges, and whole three-paths, with at most five edges. The path reflection gives a unique 339 source (or productive Q0 source) for each oriented positive three-path. A genuine independent-positive 339 is D0 when all three positive pairs are productive. Its unique companion jointly labels a six-cycle C; every off-cycle vertex contacts at most two marks of C. Its three path flags come in opposite pairs in the two fields, the other member of a source pair being the unique D0 companion.

The same conventions and claims about private pairs, the seven-site lists, and nonsaturated reversals are those of *Fully private D0 pairs force nonsaturated native236 reverses*. A paired line is usable if the two selected private groups on each side are linked pairs, regardless of the omitted group. Thus one usable oriented field has a matched private K2 at each of two distinct roots on either shore. At most one usable path per orientation is possible.

## Forced double-path layout

Fix a usable line and its paired primary root paths. Label its C6 cyclic bipartition p_i,z_i for i=0,1,2, with p_i adjacent to z_j exactly when i differs from j. The positive root path of f is p_1−z_0−p_2, and the negative root path is z_1−p_0−z_2. Its other marked positive edges are private pairs V_1,V_2 at z_1,z_2; private pairs U_1,U_2 at p_1,p_2 are negative. Each member of V_i or U_i contacts only its indicated primary root in C. The opposite-index blocks U_i,V_i are perfect matchings; the different-index blocks U_i,V_j are nonempty. All these are established under usability, not a condition on the omitted private groups.

Suppose that f and −f each carry an additional path from a D0 source. These two paths are companions: the D0 companion of either is a path of the other sign, and cannot be the primary path because the primary D0 companion is already the primary path of the first sign. Thus they form a distinct alternating C6. Each additional path contains precisely one of the private edges of its shore. Indeed, at most five edges are available, the other root path already uses two, and the two private edges outside that primary path are disjoint. Leaving both isolated would require six edges; including both would require a connected four-site component. The remaining private edge must be isolated, with all other shore sites isolated.

Label the additional positive path b−a−x, with ab=V_1 after possibly swapping 1 and 2, and the additional negative path d−c−y, with cd one of U_1,U_2. Between these secondary paths the companion C6 has no edges to their centers a,c and has a two-edge matching between their leaves. In particular the nonempty cross block ab,cd comprises only the edge bd. It cannot be the perfect block of the same index, so cd=U_2. The other cross edge is xy. Denote the two remaining isolated private edges simply by U_1 and V_2.

The 339 obtained by reflecting f in {a,b,x} has positive sites b,x,c, with no others (the third is the center of the paired opposing path). In particular each negative primary root must meet {a,b,x}: otherwise it would be an additional positive, since its old f value was −1. The root z_2 misses ab by privacy, so z_2 meets x. Among the seven available positive sites for x outside the primary path and V_1,V_2, the only ones seeing z_2 are the cap of p_0 z_2 and the external common neighbor of z_1,z_2. The latter already sees z_1 and misses a: the edge ab uses its unique link mate at z_1. Since x sees a, it must be the cap of p_0 z_2, contacting exactly p_0,z_2 in C. By the swapped argument y is the cap of z_0 p_1 and touches only z_0,p_1 in C. Finally x misses U_1: the nonadjacent x,p_1 already share z_2 and y, so any member of U_1 adjacent to x would be a third common neighbor. Similarly y misses V_2 (the common neighbors of y,z_2 already include p_1,x). This forces all incidences used below, without specifying the remaining U_1,V_2 cross block.

## A five-term exterior contradiction

Let the marked set contain C, a,b,c,d,x,y and the two isolated private pairs U_1,V_2. For a site outside these sixteen marks, let p,A,B,X be its 0/1 adjacency to p_2,a,b,x and let m be its indicator of negative sign in the oriented field. Then
\[
pA-AX-BX-mp+mX\ \ge\ 0 .
\]
* At an outside zero site, AX=BX=0. The second oriented 339 transfer is unit, so the site cannot touch two of {a,b,x} while having f-value zero.
* An outside positive site is isolated on its sign and has all four adjacency marks zero.
* At an outside negative site, at least one and at most two of {a,b,x} are seen: the secondary 339 is a unit field, with precisely b,x,c its positives. Also pB=0, because p_2,b are nonadjacent and already have two marked common neighbors z_1,d. If X=0, p=1 forces A=1, giving pA−p≥0. If X=1, either p=0, giving 1−A−B≥0, or p=1, giving −B=0.

By the graph's parameters, the three exterior common-neighbor counts (p_2,a), (a,x), (b,x) are all 1: p_2,a are nonadjacent with just z_1 common inside, a,x are adjacent with no common inside, and b,x are nonadjacent with just a common inside. Both p_2 and x are positive leaves of a true028 and have exactly five negative neighbors. For p_2 the three marked ones are z_1,c,d; for x they are p_0,z_2,y. Therefore summing the asserted nonnegative expression over the exterior gives 1−1−1−2+2=−1, a contradiction.

The statement excludes the situation in which the two additional paths are D0 companions; it does not exclude two additional non-D0 paths. If both sides have an additional path, neither additional path can individually be D0, since the unique opposite D0 companion would have to be the other additional path.

## Aggregate consequence

Let u=P_use count usable oriented marks, s_Q count Q0 fields with a shared zero (hence bounding productive Q0 marks), and Z count true236s whose positive shore has a whole P3. Let P,F,D,M be the four positive-pair flag totals for J0. A non-D0 J0 field contributes at most twice its D+F marks to the productive count. The M case has exactly 2D+M and contributes no productive marks. Hence the total number of productive paths without D0 source is at most B_bad=2D+2F−4M+s_Q.

Each of the u/2 sign pairs either has a single-path orientation or consumes two distinct such non-D0 marks. Since there is at most one usable mark per orientation, the bad marks cannot double pay. Consequently there are at least (u−B_bad)/2 single-path usable orientations. Each gives an injectively read 2K2+3-isolate nonsaturated native236 inverse, one charge per output; it costs two isolate deficits. The Z whole-P3 outputs are disjoint and independently cost three deficits each. Thus
\[
n-S-3Z \ \ge\ u-2D-2F+4M-s_Q .
\]
This joins the parity estimate u≥3J0−D−3F/2−M−2V_s+4Q0 and the exact 137 census V_s=W−Q0+2s_Q−n to give the linear row
\[
2W-6Q_0+5s_Q-n-S-3J_0+3D+7F/2-3M-3Z\ \ge\ 0.
\]
The earlier, parity-free u bound gives the additional valid row
\[
2W-2Q_0+5s_Q-n-S-3J_0+5D+5F-7M-3Z\ \ge\ 0.
\]
It is safe to substitute any proved lower bound for n or Z, and either Q0 or GX for s_Q. Without E=0 use Z≥0 unless more information is available. No global population claim follows from the isolated geometry alone.
