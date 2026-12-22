# A conditional 478-prism upper bound in the high-W rank-42 corner

Research: Zhang, Yongxian. This is a necessary bound on the physical graph if the specified rank-42, no-Fano M51/Y24 phase is present, not an exclusion of that phase, of rank 42, or of the graph.

Fix the notation of [the 339/450 ordinary inventory and self-prism map](2026-12-22-min020-angle13-and-Y24-prism-stock.md). W counts native raw charge-1 norm-23 fields, F=W−99 the genuine ones, E those genuine ones whose positive shore has a positive edge, t ordinary 444 per signed phase (0≤t≤4). Write D for the number of native norm-39 charge-3 fields with a negative double (one such double per field). PNN counts actual flags (f,xy): f genuine 123, xy an edge of its negative shore, and the unique cap of xy is f-positive. The native 339 shell has three disjoint baseline families: the positive-double family, the 231 triangle fields, and one injective image f+D_x+D_y for each f-negative edge. The native mass remaining after these three families is R=2(F−261−3t)−E. An ordinary one-site 339/450 balance gives D≥12W+6t−6528. There are F+E f-negative edges in total, all matched in the negative shore, and exactly F+E−PNN baseline fields with a negative double. All these previous counts are for actual fields; no independence or probability assumption is involved.

Let j be the number of DISTINCT residual native signed-unit 339s with independent positive triple that actually receive at least one non-grid prism. Here a prism on six vertices S has physical field w=−1−(3I−A)1_S, with three unit positives precisely its rung caps. If the caps span three edges it uniquely completes a 9-site rook grid; two edges are impossible. If they span zero edges, this field is in the residual R (not the +2 baseline, triangle field or single-positive-edge negative-edge image). It is unit and cannot have a negative double. Thus
\[
0\le j\le R,\quad D\le F+E-\mathrm{PNN}+R-j,\quad
j+\mathrm{PNN}\le5709-9W-12t.
\]
The last identity follows on substituting F=W−99 and R; it does NOT assume that every unused residual field has a negative double.

Let P count all physical induced triangular prisms and G count all physical 9-site rook grids. Each grid contributes six distinct prisms with triangular cap set, and such a prism lies in precisely one grid. The global count B=P−6G is therefore the number of bad (non-grid) prisms. Those with independent caps occur at multiplicity at most three per one of the j fields; see [bad-prism classes](../rook-array-exclusion/bad-prisms.md) or [the independent-cap 339 theorem](2026-12-22-native-C339-prism-fibers.md). Those with one cap edge are exactly twice the number V of non-grid squares with both completed directions. Each one injects into a PNN flag: w has a unique cap edge xy and yields genuine f=w−D_x−D_y with xy a negative edge capped by an f-positive site. The equal-image multiplicity is at most one by the published V-square inverse: f reconstructs the unique doubly completed square; both candidate covering prisms share that square, whereas two distinct prism components for the same w are disjoint. All these non-grid prism facts are rank-independent. Consequently
\[
2V\le\mathrm{PNN},\qquad B\le3j+2\lfloor\mathrm{PNN}/2\rfloor.
\]

For completeness use the existing stronger unconditional [good-prism rectangle-class forest](../rook-array-exclusion/rectangle-class-forest.md) and [triangle parity bound](../rook-array-exclusion/triangle-grid-parity.md). Each actual good-prism rectangle charges a pair of distinct equal-image bad prisms. The single-cap-edge image cannot have two such components; therefore each rectangle charges one of our j independent-positive fields, not a PNN field. A fixed class of size at most three can supply at most two rectangles (the class-forest theorem). Thus the count C4 of such unoriented rectangles obeys C4≤2j. The unconditional path inequality is 72G−5544+2p≤3696−P+2C4, with p=Σ_T(g_T−3)(g_T−4)≥726−6G and g_T the number of grids through the graph triangle T. Therefore
\[
 60G+P\le7788+2C_4\le7788+4j.
\]

**Endpoint.** At ordinary phase t=0,W=624,E=524 one has F=525, R=4 and j+PNN≤93. Checking j=0,1,2,3,4 gives the upper bounds 92,95,96,99,100 on B respectively, so B≤100. Also 60G+P≤7804. If G≤116 then P=6G+B≤696+100=796; if G≥117 then P≤7804−7020=784. This first calculation gives P≤796 without using the stronger direct grid count. The established [unconditional 63-grid theorem](../../theory-2026-12-13/conway-99/grid-bound-63/README.md) applies to this same induced grid counted once as a vertex set. It immediately sharpens the endpoint result to **P=6G+B≤6·63+100=478** (and the general statement to P≤378+3j+2⌊PNN/2⌋). This physical upper bound does not alone exclude the endpoint. It is not asserted that 478, the phase parameters or even the putative graph are realizable. The general bound can be applied to other integer (W,E,t) without treating relaxed stock values as realized.


Independent arithmetic check: at (W,E,t)=(624,524,0), F=525 and R=4; for j=0..4, the five bad-prism ceilings are 92,95,96,99,100. With G≤63 already established, P≤478. This is a conditional upper bound strictly below the general global cap; it is not an endpoint contradiction.
