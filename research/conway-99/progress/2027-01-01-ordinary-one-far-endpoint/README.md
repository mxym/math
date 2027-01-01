# A far ordinary light edge has at most one near edge at each end

Zhang, Yongxian

In any rank-38 Conway SRG, write Be and Bn for the unordered light pairs of ordinary 016 axes whose two opposed stations are adjacent and nonadjacent, respectively. A light pair shares an actual alternating square, with two positive and two negative agreements and one opposed station of each sign after orienting the product to +2. No axis can have one far and two near partners. No condition on the three mutual satellite angles is imposed.

In particular, by the [far matching theorem](../2027-01-01-ordinary-far-matching-662/README.md) the 2Bn distinct far endpoints each have at most one near partner. Every other axis has at most four by the [unrestricted degree bound](../2027-01-01-ordinary-light-degree-four/README.md). Summing near degrees gives Be+3Bn≤2D. The ordinary square census 56D−2(Be+Bn+b4)≤4158 gives 26D+2Bn≤2079+b4; neither degree estimate assumes any short family is absent. The three-partner obstruction itself does not use either linked degree theorem.

**Physical domain.** Rebuild the sixteen-site signed core, its 1,820 labelled hosts with 163 physical orbits, all eighty candidate signatures and every reverse-host map, exactly as in the unrestricted degree proof. Of the eighty signatures, precisely 32 are far. First test all far singletons. On each host test every near singleton compatible with some surviving far singleton. Test every possible far-near dyad, then every near-near dyad belonging to the current near-neighbour pool of at least one far singleton. A valid triple contains a single marked far line and an unordered pair of near lines, and it passes all three pair tests. Partition by the stabilizer of the complete host, explicitly checking closure on the candidate keys. Unknowns from finite budgets are retained. No optional real Schur screen, auxiliary finite lattice reduction, or cached orbit list is read.

**Additional exact rows.** The matrix of the graph is A and d_a=(3I−A)e_a. All sixteen d_a on the initial support are completely determined at all 99 physical sites. They obey (A+4I)d_a=−2·1, using A²=12I−A+2J. The ordinary fields and the far companion Fano from the opposed stations are neutral (−4)-fields. Take any signed sum S of at most three of these neutral fields and form S, S+d_a, S+d_a−d_b or S+d_a+d_b (a≠b). These are genuine integral fields, not hypothetical short objects. The two shifted-station norms are 42+14A_ab for a difference, 50−14A_ab for a sum; a single d_a has norm 23, and S·d_a=7S(a). For the norm windows 30, 27, 30 at charges q=0,1,2 retain **only** a literally ternary field, with positive and negative sets P,N; a nonunit is simply ignored. Remove repeated signed fields. Reversing a neutral field has no effect. A norm-14 neutral ternary field gives a true Fano, so it has independent shores, degrees zero or one into each shore from a zero point, and distinct such axes have absolute product 1,2,4.

If k=|P|, then |N|=k+11q. At every vertex y,

    deg_N(y) = deg_P(y) + 4u(y) + 2q.

Write e+ and e− for internal edge counts. Counting cross edges once from each side gives

    e−−e+ = 2qk−22q+11q².

The total number of common neighbours of unordered pairs in P is k(k−1)−e+. These three integer identities are the entire additional cost test for the new fields. At each stage intersect the upper and lower bounds on each vertex's degree to P,N, on e+ and e−, and on the number of pair witnesses already required. All bounds and every branch refer to the same actual graph on 99 names. The near-line true 123 companion inequalities, ordinary signed assignment, exact degree/codegree tests and graph-edge branching are unchanged from the linked degree proof. Bounds that are exhausted without a contradiction never discard a record.

**Replay.** Run `python3 -IBu verify.py` with standard Python and g++/C++17/libstdc++ (no GMP, solver, network, or externally supplied tables). It rebuilds every host and final target and requires zero survivors.

## Consequence for the actual positive-edge 123 stock

Let E be the number of positive edges on genuine charge-one 123 fields, counted with the field. This is [an even integer](../2026-12-22-123-ordinary-edge-stock/). Let T,N be the genuine unoriented 026,018 counts. In the [joint threshold calculation](../2027-01-01-ordinary-matching-price-663/) retain the term 146(E−2Be) from its [matching decomposition](../2027-01-01-ordinary-far-matching-662/), rather than dropping it. Put X=D−2Bn, Y=E−2Be; both are nonnegative by the matching and square bounds. At T+13N=663 we obtain

    146(X+Y) + 964N ≤ 2366.

The X term here is exactly the remainder 292(D/2−Bn), not a second charge. At T+13N=665 with at most 25 Fano axes the right side is 1120 instead. By the new partner inequality,

    E = 2Be + Y ≤ 4D−6Bn + Y = D+3X+Y ≤ 141+3(X+Y).

Thus at 663 the upper bounds on E for N=0,1,2 are **188,168,150** respectively. At 665 with at most 25 Fano axes the bounds for N=0,1 are **162,144**. These are necessary conditions only. The calculation uses only the preceding four-partner bound, not an improvement to three partners.
