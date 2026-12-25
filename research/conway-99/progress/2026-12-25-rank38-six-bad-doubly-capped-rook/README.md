# The doubly capped six-bad root must pay either a triple of actual 341s or an edge-positive native 123 with a second marked charge

Zhang, Yongxian

Take a genuine rank-38 six-set of pairwise long bad 337s with common positive nonedge P in any of the four entries. Its two hats H are the two nonadjacent common neighbors, Q=P∪H. Let M be the four edge caps of this square. This note treats exactly the surviving layout in which **both opposite pairs of caps are adjacent**. It does not exclude the other four cap layouts or even the entire doubly capped layout.

Use the [actual six-source 125](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f) and its [square complement](https://github.com/mxym/math/commit/8b855f6c42b9f157d72b35ec686b991c11c75456): X=Σb−3D_P−D_H+1 is genuinely signed-unit charge one, cost 25; Y=D_Q−X. The doubly capped case permits no omitted cap, so X=-1 on M, +1 on H, zero on P. Write A,C for the 20 private neighbors of P,H respectively excluding M and D for the 51 sites missing Q. There are k=0 or 1 positive sites of X in A, none in C. Indeed a positive in private Q-neighborhood creates a negative double in Y, at most one and it must see P. On D, X=1−f where f is the number of source negative sites there, and total f=48: since A,C,M,H have total negative multiplicities 84,48,24,6, the balance is 210−84−48−24−6=48. Therefore exactly 5−k dark sites have X positive, and 2−k are dark negative. Source negative sets on D of the same missing hat are disjoint by the pair receipts, but this last fact is not needed here.

Every cap sees its two original square endpoints (one X-positive and one zero), the opposite cap (negative) and eleven dark sites. This and the following old dichotomy are the [rank-independent eight-site inverse](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-22-physical-nongrid-square-and-339-residual-stock.md). Put j(s)=number of caps seen by dark site s. Either a single dark site y sees all four, giving the 3×3 rook, or the six cap pairs have six different dark witnesses, each of cap-degree two, with all others of degree at most one. The prior prism proof excludes the apparent third option with a triple witness. Since AX=−4X−2, each cap requires (number of its positive dark neighbors) minus (number of its negative dark neighbors) equal to two. Thus
~~~
 Σ_{D,X=+1} j(s) − Σ_{D,X=−1} j(s) = 8.
~~~

## Completed grid: two edge-positive 341s identify the original six-root position without a root multiplier

In the grid j(y)=4, forty dark neighbors have j=1 and ten j=0. To reach 8 with ≤5 dark positives, necessarily k=0, y positive, the four other positives J dark of degree one, and both negatives K dark of degree zero. Each cap sees y and exactly one point J. Every vertex outside the nine-grid sees exactly one grid vertex: two distinct vertices on the grid already use their full common-neighbor capacity within it, and there are 9·10=90 outside contacts. In particular K consists of two neighbors of y; a point J sees its own cap and no other grid vertex.

Y is now a true signed-unit 341: its only possible negative double would be a positive A-site or an omitted cap. Its four positive sites are P and K. On the grid it is additionally zero on H, negative on M∪{y}. Let T,U be the two grid triangles through y, whose other two sites in each case are one adjacent pair of opposite caps. Reflect in either triangle:
~~~
 Z_T=−1−Y−D_T,    Z_U=−1−Y−D_U.
~~~
All three sites of T are negative in Y and every one of the four positives of Y sees T once (the two P corners see their incident member of T, and K sees y). Outside T, a site can see T at most once. Thus Z_T is signed-unit; its charge is 3 and its square is 41. Likewise for U. The positive sites of Z_T are exactly the caps in U minus y, together with the two J belonging to the caps in T minus y: outside T precisely those old negative sites meeting T turn positive, and these four already exhaust the field's four positives. Interchange T,U for Z_U. In particular:
* These are three different genuinely non-native 341s, with pairwise disjoint four-point positive shores (12 distinct real stations). The initial Y has zero or one positive edge (only the K pair could be adjacent). The positive shore of each reflected field consists of a mandatory edge and either two isolated sites or a second disjoint edge. The two J have no neighbor among the positive caps, since each sees only its own grid cap.
* Y·Z_T=Y·Z_U=−5 and Z_T·Z_U=13; the last uses ||D_T−D_U||²=56, since intersecting grid triangles have D_T·D_U=11. The unordered pair {Z_T,Z_U} alone recovers everything needed for a selected exception: Z_U−Z_T=D_T−D_U equals +2 on T minus y, −2 on U minus y, zero at y and has absolute value ≤1 elsewhere (the other four corners see one vertex on each line). The positive and negative edges thus reveal y, their common unique triangle cap, and all four caps. Across these two cap edges each of the four nonadjacent cap pairs has just one common neighbor other than y: these are the four Q corners. The orientation of the difference gives T in Z_U−Z_T, so Y=−1−Z_T−D_T recovers P as its two positive Q corners and X=D_Q−Y. Swapping the input order yields the same Y.
* A single reflected field Z has a useful inverse even without its partner. Choose its mandatory positive edge: either one or two choices according to the actual positive graph. Its triangle tip is necessarily y. At y, exactly two Z-positive neighbors occur (the mandatory caps); hence exactly four Z-negative neighbors, by AZ(y)=−2. The sought complementary cap pair must be one of the at most two matching edges among those four. Each choice reconstructs the two lines, Q,Y,P,X as above. Thus Z pays at most twice its number of positive edges; both reflected fields pay each selected configuration. This counts actual centers across the graph, not all raw vectors of norm 41.

Write G1,G2 for the numbers of actual non-native 341s of the two indicated positive shapes K2+2K1 and 2K2, and J13 for the number of unordered *compatible actual 341 pairs* in the inverse above (or their larger scalar-product-13 inventory). Counting only original selected exceptions K6,K7 from the six-source theorem and restricting to the completed grid:
~~~
 K6_grid+2K7_grid ≤ min(G1+2G2, J13).
~~~
Indeed the two six-corners of a K7 have different X. The layout and whether the nine-grid closes depend on P, not on the particular corner. The inverse recovers (P,X), not an arbitrary six-subset from an unrestricted higher-population fiber.

## Non-grid: an edge-positive native 123 plus the actual angle-nine 125

Here use the old V=−1−D_(Q∪M): it is genuinely signed-unit native 123 with positives W=the six pair witnesses, negatives M plus thirteen dark sites with j=0, zero elsewhere. Its four negative caps span its two whole negative edges, the six positive sites span exactly one edge, and V uniquely recovers Q. This inverse is not new. Its extra restriction for six bads is as follows. Put s,t for the number of X-positive, negative sites on W respectively, and z,t0 for the corresponding counts on the thirteen dark j=0 sites. The cap sum gives
~~~
 s=5+t+z−t0,     #(j=1 dark positives)=t0−t−2z−k.
~~~
Hence s≥3+k, t+2z+k≤t0≤2−k−t, and X·V=4+s−t−z+t0=9. When k=1 the tuple (s,t,z,t0) is exactly (4,0,0,1): the real 448 private-site receipt is required. In all cases X−V is neutral of norm30 with at most one doubled site, since its only possible doubles are at the t and z sites and t+z≤1. If none it is a genuine non-native 030. Do not assert that this difference is always a unit or that any listed population is attained.

Let J9 be the number of compatible ordered physical pairs (V,X), of the 123 and 125 orientations just given. Then K6_nongrid+2K7_nongrid≤J9: V recovers Q, X its positive hat diagonal and hence P. This is a sufficient accounting key; no multiplier for unknown roots is required. Forgetting X gives at most two distinct root positions per actual V, which bounds K6_nongrid+K7_nongrid but not twice the K7 term. These are conditional necessary inventories, not existence results.

Run python3 -I -B verify.py. No external package, unpublished price or numerical solver is used.
