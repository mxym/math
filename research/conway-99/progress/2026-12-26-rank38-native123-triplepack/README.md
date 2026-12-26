# A triple-used 042 axis owns its three Hoffman labels globally

Zhang, Yongxian

Use the actual rank-38 inventories of [the extreme-component theorem](https://github.com/mxym/math/commit/36f81bbfa68ab6267cbb4797c01ba774e8c05a48) and [the whole-rank 339-wedge theorem](https://github.com/mxym/math/commit/d3dd7e2d3bab46246e74832afa06b0fb729594d4). S counts genuine native 123s with sum +11, J actual native Hoffman blocks, T the undirected product −12 pairs and Q3 the unoriented 042 differences of genuine 123s used three times (each use is an unordered dot-two pair). Every 042 direction is used at most three times. For an eligible native 339 W of sum +33 write m(W) for its number of top Hoffman labels H with W·H=19 and W−H genuine, already known to be ≤4. Let M3 be the number of triangles in the graph on the J blocks whose edges have intersection 8; triangles need not all give realizable fields.

Without any block-count bound or absence assumption,
~~~
2 Q3 = sum_W binom(m(W),3),
Q3 ≤ min( M3, floor(sum_Y binom(d_Y,2)/3), floor(X_low/2)) ≤ 2S.
~~~
In particular the earlier bound max(ceil(P2/3),ceil((P2−3S)/2)) on distinct directions can replace 3S by min(2S,M3,floor(X_low/2)). Here X_low=sum m(W) and d_Y are the extreme degrees. Individual inequalities are not additive.

### Exact reversible physical construction

A triple-used signed difference h has starts Y_i and ends Z_i=Y_i−h, i=1,2,3. The 339-wedge/042 theorem shows Y_i·Y_j=9 and Y_i·Z_j=−12 when i≠j. Its actual three distinct block labels are
~~~
H_ij = Y_i+Z_j = Y_j+Z_i,     i<j.
~~~
They meet pairwise in eight (they occur in pairs at extreme vertices). Define W=Y_1+Y_2+Y_3−h and W'=W−h. Then W−H_ij=Y_k, W'−H_ij=Z_k for the complementary k. Equivalently W=H_ij+Y_k has square 39: H_ij·Y_k=9−12=−3. Both W,W' are eligible native 339s, are distinct, add to L=H_12+H_13+H_23, and both have all three top labels.

Conversely, select any three distinct top labels H_i of one physical W. Their intersections are eight. All X_i=W−H_i and Z_ij=H_i+H_j−W are actual signed-unit 123s by the wedge theorem. Set W'=L−W; W'−H_i=Z_jk and the three differences (W−H_i)−(W'−H_i)=W−W' are equal. Their squared norm is 42, since L²=114, W·L=57, W²=W'²=39. All three unordered uses are distinct (each start has positive product 21 with this oriented axis and each end has −21). Changing to W' reverses the axis, and permuting labels gives no new unordered data. This proves the exact double count; binom(m,3)≤(2/3)binom(m,2) and binom(m,3)≤m for m≤4 give both upper bounds.

**Global ownership is stronger than root-wise injectivity.** Other components cannot reuse this same three-label set. Any further eligible native V with those three top labels has V·L=57, square 39 and hence squared distance 21/2 from L/2, the midpoint of W,W'. Thus
~~~
||V−W||² + ||V−W'||² = 42.
~~~
If V differed from both, each nonzero neutral native difference would have square at least 28, impossible. No three-H label set can support a second difference direction. Similarly a given four top blocks have at most one W: the only other W' allowed by any three of them has product 3·8−19=5 with the fourth. These are actual block indicators, not averaged labels.

### Whole fourth-entry packing, without counting the same triple twice

Under the fourth entry (no genuine 018/026), [the 513-histogram whole-entry theorem](../2026-12-25-rank38-fourth-513/README.md) gives J≤5,S≤54. The following integers bound the *entire graph* simultaneously by actual J:
~~~
J                           0   1   2   3   4   5
T                           0  27  36  42  48  54
max(0,T−S)                  0   0   0   0   2   4
Q3                          0   0   0   1   4  10
~~~
For smaller S the earlier homogeneous component bounds still hold; use the better bound. No feasible graph or whole-entry closure is asserted.

The independent small checker repeats the previous transition/physical-Gram component construction. The fifteen-point orbit is excluded by the [previously proved real 339 contradiction](https://github.com/mxym/math/commit/36f81bbfa68ab6267cbb4797c01ba774e8c05a48). For a formal component it computes exactly which actual triple labels it must own. At a center with signature t and active distinct labels a,b the 339 W=H_a+H_b−Y is forced. For c distinct, the formula W·H_c=H_a·H_c+H_b·H_c−(7t_c−3) detects another top label by testing equality to 19. Since W is a sum of a block and a true 123, its minimum coordinate is ≥−1. W−H_c, when of square 23 and sum +11, has minimum ≥−2, hence cannot be a negated literal. Every counted triple therefore yields a genuine 042 three-use axis. Conversely the previous construction for any triple-used axis provides just such wedges in that same component. Thus the mask represents the exact required labels and distinct components' masks are disjoint.

For each degree-sorted labeled block graph the checker forms pairs (component vertex count n, edge count m) annotated by the mask of its triangles. The empty-mask templates may be repeated; each nonempty option may be used at most once and cannot overlap any previously used mask. Dynamic programming stores the best edge total for a given number of vertices ≤54 and used mask. When two templates have the same (n,m,mask), retaining just one loses no option. For empty masks the increasing-vertex-size recurrence handles multiplicity. Maximize edges, edges minus vertices and occupied triangle count separately. These are maxima of necessary formal packings, not a sufficiency claim. The case J=0 is trivially edgeless. Run `python3 -I verify.py`; standard library only.

