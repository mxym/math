# Only the weight-20 two-wing pattern remains

Zhang, Yongxian.

**Update:** The weight-20 pattern characterized here is [now also excluded](2026-12-20-rank38-two-wings-independent.md). The text below records the intermediate reduction.

This sharpens the earlier [two-wing coefficient calculation](2026-12-20-rank38-two-wing-code.md). It does not rule out the surviving pattern or rank 38. The hypotheses and definitions are identical; the weight-24 case can be excluded without choosing the third matching or any far adjacency.

For the remaining representative with three eight-cycles and seeds (1,2),(1,4),(2,4), let z_pq count far vertices choosing P-value pair p and Q-value pair q. Each far vertex contributes twice to each wing; more precisely it chooses two distinct nonmate sites in each, with p and q recording the respective unordered pair of field values including multiplicities. The allowed pairs satisfy sum(p)+sum(q)=0 modulo 7. The previous exact row, column and cross-pair counts yield Az=y with 78 fixed counts and 63 nonnegative integer columns. For every column j, define U_j=min_i floor(y_i/A_ij) over positive entries. No guessed capacity or bounded search radius is used.

Exact rational row reduction leaves 57 pivots. For the deterministic order in the replay, the six free columns (zero-based) and respective caps are (52,1),(53,1),(55,4),(59,1),(61,1),(62,1). Assigning these entries in their integer ranges gives exactly 160 cases. Substitution into the rational echelon rows shows that none puts every pivot in its integer interval [0,U_j]. Every test replays with rational arithmetic and integers; no optimization package, floating-point cutoff, or timeout is involved.

Therefore a nonzero full-graph relation over F7 supported on the two wings has weight precisely 20, and is equivalent to the one pattern of seeds (0,1),(1,3),(2,4). It has exactly two zero P coefficients and two zero Q coefficients; their respective supporting eight-cycles are different. This is a necessary condition only. The original zero-or-one dimension conclusion remains valid. The two-wing result applies to any such graph, not just the rank-38 branch.

Run `python3 2026-12-20-rank38-two-wing-support20-check.py`. The script is self-contained Python standard library, assuming only the previously verified two-pattern reduction. Expected lines: 78 equations; 63 columns; 57 pivots; 160 free tuples; zero integer nonnegative tables.
