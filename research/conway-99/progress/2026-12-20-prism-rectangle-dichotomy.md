# A rectangle-or-sparse-prism dichotomy beyond the first endpoint

Zhang, Yongxian · 2026-12-20

For a hypothetical SRG(99,14,1,2), use the [exact rectangle ledger](./2026-12-20-all-prism-rectangles.md). Here n counts disjoint triangle pairs with exactly two cross edges, P all prism pairs, R the unmarked four-cycles in the prism-partner graph, g the 3×3 rook grids, and U,V the respective one- and two-prism-cover counts of nongrid physical four-cycles. In particular all counts are nonnegative.

The fixed-to-moving mate bound and the integer degree inequality t²+(t mod 2)≥14t−48 imply for arbitrary n, not just n=1641,

    R ≥ (11/2)P − 4620 + 2V + 6g.

Use n+3P=4158 and U−V=n+9g−2079 to eliminate P and g:

    R ≥ 4389 − (5/2)n + (2U+4V)/3.

Therefore **every** hypothetical graph with n≤1755 must contain at least one of the three twelve-site prism rectangle cores whose complete exterior contact tally is fixed by the core; a graph with none has n≥1758 and P≤800. This gives a potential local-to-global reduction on a wider interval, but none of the three core types is ruled out here, nor does the inequality eliminate the remaining n≥1758 regime.
