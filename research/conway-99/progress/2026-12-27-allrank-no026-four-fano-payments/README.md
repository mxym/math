# Any rank without genuine 026: every genuine 123 has Fano degree at most four

Zhang, Yongxian

In any hypothetical Conway 99 graph **without genuine signed-unit 026**, a genuine signed-unit charge-one field Y of squared norm 23 has at most four distinct physical Fano lines satisfying |Y·F|=7. No condition on rank, nativity, 018, 125 or the other physical Fanos is used. This strengthens the [nonnative rank-38 four-payment result](../2026-12-27-rank38-nonnative123-four-paid/README.md). It does not exclude all graphs in this branch.

The [ordinary Fano translation theorem](../2026-12-27-ordinary123-fano-girth/README.md) turns payment into a genuine neighbor Y−F. The [independent-positive case](../2026-12-26-three-payment-only-no026/README.md) already has at most three payers, at every rank. Thus use the one-edge chart from the [five-payment argument](../2026-12-27-rank38-nonnative123-five-paid/README.md) and the [reversed exact Schur projector](../2026-12-27-rank38-nonnative123-four-paid/README.md). Their physical field equations, ordinary pair contacts, chart construction, row tests and real projector all hold at every rank. The only previous finite-residue step was the restriction on possible mother matrices; **here it is entirely removed**. Once Y·F_i=7 all oriented Fano mutual products are +2 or +4. The light and heavy endpoint tables used below are the rank-independent no-026 contacts from the independent-positive reference.

### Universal quintuple join

Keep all 137 parent charts and 180 matching assignments, all 14,872 pre-projection rows and the 13,036 single-projection survivors. The checker picks strictly increasing single-row indices. Distinct actual payers cannot have identical rows: the latter would share all of their at least four named negative entries, but two payers share at most two. For every selected pair test **both** allowed half-products h=1 and h=2 independently; if both pass, explore both. At each depth enforce the named intersection conditions and PSD of the entire signed-plus-centered-endpoint Gram after projection off the 23 physical points. No finite-rank classifier, mod-7 condition, floating filter, template mother or symmetry pruning of the tuple is used. Four five-tuples survive globally, all on the same board, with edge 01 and the following labeled data (bit 0 is positive vertex 0):
```
M parent masks = 13,21,38,56,3,6,9,10,10,12,17,18,18,33,33,36,48
matched negative indices = (0,3),(1,2)
J positive masks = 20,24,34,40
```

### Completing even one real two-parent zero point is impossible

For each of the four actual named marks j in J, let T denote its two prescribed positive neighbors. Since (A+4I)Y=−2·1, the zero j has exactly four negative neighbors, a set V⊂M. Enumerate all 2,380 choices. For known vertices set H=T∪V. Its common-neighbor count with each old vertex x among the 23 old points is |H∩Nold(x)|≤2−1[x∈H]. For each x,y∈H add the shared neighbor j to |Nold(x)∩Nold(y)|; the total cannot exceed 2−1[x~y]. At the third j (positive mask 34) exactly 13 possibilities remain before Fano status is specified.

For each Fano independently try the four true statuses of j: outside nonblind, positive support, negative support, or blind. Any mandatory J point for this Fano must be negative. A neighbor already blind prevents j from being support or blind. If u,v are numbers of its known positive or negative Fano neighbors, the respective necessary upper bounds on (u,v) are (1,1), (0,4), (4,0), (0,0). These follow from the true 14-point Fano support and its blind set; unknown points are not incorrectly counted as absent.

For any pair of Fanos, charge j and the existing 23 sites to the same-sign intersection inventories (h on each shore) and enforce zero opposite-sign overlap. The bound for the blind set of one meeting either shore of the other is 2−h, and for the two blind sets meeting it is 2(2−h). A violation cannot be repaired by the unnamed vertices. Each of the four quintuple survivors has **zero** assignments on j of mask 34, even allowing all 13 neighborhoods and all physical statuses independently. Thus none can occur. No inference from a sample of charts or a complete induced 27-station graph is needed.

Consequently for the [ordinary 123 translation graph](../2026-12-27-ordinary123-fano-girth/README.md), if I of its U vertices have independent positive shore, its 2e oriented incidences satisfy `2e≤4U−I` regardless of rank or residue. This counts genuine signed-unit fields of fixed positive charge (not their negatives as separate charge-one fields). It bounds payments, not all perpendicular Fanos and not all potential nonunit fields.

Run `node verify.js` with no dependencies. Expected: 137 charts, 180 mates, 14,872 rows, 13,036 single survivors, four five-tuples, all four obstructed.
