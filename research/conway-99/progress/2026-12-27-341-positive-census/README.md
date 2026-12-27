# Complete physical positive-shore census of genuine 341 fields

Zhang, Yongxian

Let `D` count unoriented true 016 axes; let `A2` count genuine 125 fields with two positive edges. Let `Hnon` count all induced negative three-point paths in **nongenuine** 125 fields, counted in the path convention of [the nonunit 125 debit](https://github.com/mxym/math/commit/5776ab696ed958620e134879661f6183705f09d6). Write `G` for the number of genuine positive-charge 341s, and `E` for the total number of physical edges induced on their positive shores, with an edge counted once for each field containing it. This is not a count of edges of some larger raw inventory.

Every genuine 341 has exactly four positive stations. Their entire physical graph has one of the following four shapes, with these **exact unmarked field counts**:

| Positive shore | Actual number |
|---|---:|
| Two disjoint edges | A2 |
| A three-point path and an isolated vertex | 16D − Hnon |
| One edge and two isolated vertices | E − 2A2 − 2(16D − Hnon) |
| Four isolated vertices | G − E + A2 + 16D − Hnon |

The geometric identities hold without any rank or palette hypothesis. G and E separately have original rank-38 221-coordinate formulas below. A2 and Hnon are genuine physical refinements; the formulas do not silently equate either to an entire raw atom. These strengthen the earlier [specified double-image bijection](https://github.com/mxym/math/commit/6655c7bbadeb223f143032760a7f9695e30b8713) to a census. No existence or nonexistence of the graph follows here.

## Small shells and the four shapes

Use `d_x=(3I−Adj)e_x`, `D_S=Σ_{x∈S}d_x`. For a charge-q, square-n raw field z, `Σz=−11q`, `Adj z=−4z−2q·1`, `z·D_S=7Σ_S z+2q|S|`, and `D_S²=21|S|+2|S|²−14e(S)`. These are integral field translations, not a choice of signs outside a local board.

No raw 224 exists. Its total defect Σz(z+1)/2 would be one. A single −2 at x would give z+d_x of charge 3 and square 27, smaller than its absolute coordinate sum 33; the other case, a single +1 at x, would give z−d_x in raw 125 with a −2 coordinate at x, excluded by the [raw 125 classification](https://github.com/mxym/math/commit/98e979786b516485009b27ac3b94ba1db32676e2). Consequently a raw 341 cannot have +2 at x (subtract d_x to get 224). It cannot have −3 there either (add d_x: charge 4, square 34 < 44); its total defect four excludes more extreme values. With k negative doubles it therefore has 4−k positive singles and no other types except zero and negative singles. At a negative double the signed neighbor sum is 2: hence k≤2; if k=2 both doubles see both positives and no negative site. The doubles are nonadjacent, and so are the two positives, which share both doubles. In particular a raw 341's nongenuine positive graph never has four points.

For a genuine 341 the positive degree of a positive vertex is at most two by its signed neighbor equation. At any positive edge uv take z−D_uv; this is raw 125. A third positive adjacent to both endpoints would become +3. Two distinct other positives adjacent to either endpoint would give either this forbidden event or two different +2 sites. Both are impossible for raw 125. Thus positive triangles, four-cycles and four-point paths are excluded. The four shapes in the table exhaust the positive graphs.

Suppose a genuine 341 has two positive edge components uv and ab. The unique cap c of uv cannot be positive. If z(c)=0, the 125 inverse z−D_uv has +2 at c, while a and b are still adjacent positive singles. But a nongenuine raw 125 with +2 at c is d_c+f for a true 016, f(c)=−1. Its four positive singles lie on f's independent positive shore. This is a contradiction. Both positive edges of z therefore have negative caps. The existing exact double-image bijection applies to **every** genuine 341 with this shape: z maps to D_{u,v,a,b}−z, a genuine 125 with two positive edge components, and the transformation is inverse in both directions. This proves the first row, including exhaustiveness of the physical population.

## All positive paths from physical 016 axes

At a positive induced path u–v–w of a raw 341, set `f=z−D_{u,v,w}`. It has charge zero and square 16 (41+53−78), so is a true signed 016. Its endpoints have value −1 and its center 0. Conversely, take any oriented true 016, a deficient negative pair u,w having just one opposite-shore common neighbor, and their unique external common neighbor v. The field f+D_{u,v,w} is a raw 341 positive on this path. This is a two-way correspondence of **marked paths**. Each oriented 016 supplies eight deficient pairs. A raw 341 has at most one positive path: a genuine one's four shores have the shapes already proved, and a nongenuine one has at most three positives. Thus the raw path population is exactly 16D.

Here is the genuine debit. Each old 016 shore is independent, each same-shore pair has one or two opposite-shore common neighbors, and its eight deficient pairs form a triangle-free graph, as checked on [the 016 core](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701). The high station v sees exactly two vertices of each shore: a third on one shore would give a triangle of deficient pairs; the two heights agree. The graph on these four neighbors is a matching in the link of v. Let t be its edge count. Each of u,v and v,w has exactly one cap, inside the old positive shore precisely when its negative endpoint is in that matching. The two caps are distinct, and the other common neighbor of u,w is old positive and not a neighbor of v (else two common neighbors of an adjacent pair). Outside the path an old negative can never see an endpoint u or w, and the only two old negatives adjacent to v are u and w. Consequently the only possible negative doubles of f+D_{u,v,w} are the 2−t caps of those two path edges that are old zero. There are no positive doubles. The case t=0 would give two doubles alongside three already positive sites, impossible by the defect. Hence t=1 or 2, and the resulting field is genuine exactly when t=2.

The two orientations of the old 016 supply one path each at the same physical high station. For that station the nonunit-125 negative-path incidence in the published 016 debit is exactly Σ_{i in its four neighbors}(1−deg(i))=4−2t. This is also exactly the number of the two raw path fields that are not genuine. Summing gives 16D−Hnon, without charging the same path field twice. For an independent finite check, the verifier reconstructs all 40,320 possible two-shore matchings and all 1,820 passing the previously established necessary conditions: on each one separately the number of genuine path outputs plus the nongenuine-125 debit equals 16. With all four shapes known, counting edges and then subtracting from G yields the remaining two table rows.

## Original-coordinate formulas for G and E

Write a_i for the indexed original atom. A marked chart entry is Θ=344·W−343·C, using only the canonical lookup at that same entry. The checker verifies the physical W labels rather than treating a missing W entry as zero. For every **ordered nonedge** and every value a,b∈{−2,−1,0,1} at its ends there is a W entry for raw 341. The sum of these 16 normalized entries is the entire raw 341 population. The total negative-double incidences are 99 times the sum of the normalized nonedge entries with first value −2. Their two-double unmarked population is 4,158 times the nonedge (−2,−2) entry, by the nonadjacency proved above. Subtract all double incidences from the raw total and restore the double pairs. This gives exactly
```
G = 344a188+688a189+344a190−33368a260−33368a261
    +688a295+688a296+1396640a334−33368a363+344a383.
```

The raw number of positive edge flags is 693 times the (++ adjacent) entry. A nongenuine raw 341 with a positive edge must have exactly one negative double z, as the two-double case has independent positives. At least one endpoint of that edge must see z: otherwise subtracting its D_uv would leave a −2 in raw 125. Hence every nongenuine edge flags exactly one marked triangle (++−2), or one marked induced path (−2,+,+) with the **middle positive**, not the middle double. The corresponding multiplicities are 693 and 16,632, respectively. This yields
```
E = 238392 a553 − 5721408 a3095 − 238392 a3806.
```
The raw positive P3 flag itself is 2,860,704 a2848 = 16D by the bijection above.

A related exact inventory requested in the same application: two positives of a genuine 448 cannot be adjacent, since subtracting their D_uv would give the nonexistent raw 224 (48+36−60). All raw 448s with two specified +1 sites are genuine by their defect two. The [physical no-double-common-zero theorem](https://github.com/mxym/math/commit/2d69576994e203a174975bd98bbe9d69267b7b81) leaves either one zero and one negative common neighbor or two negative common neighbors. Therefore all genuine 448s, and the subpopulation with **no** common zero, are respectively
```
344·4158·(a3094+a3095),     344·4158·(a3094−a3095).
```
The counts concern positive charge throughout (there is no extra factor of two for the opposite charge). Replay with `python3 -IB verify.py [path/to/replay.tar.gz]` using the pinned six-type-convex archive.