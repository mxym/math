# Saturated S=5: 61 grids fail; the 62- and 63-grid cases need degree-four lines

Zhang, Yongxian

Only the top native layer S=5 of the rank-38 fourth entry is under study. Let d(T) be the number of completed rook grids through a graph triangle, G their total, and K=Σd(T)². The [native saturation and grid demand](https://github.com/mxym/math/commit/d40fbedbbb719a18b21537ad141a81e04408d172) prove G≥61 and K≥822; the universal upper bound is G≤63.

| G | conclusion | number of triangles with d(T)≥3 | number with d(T)≥4 |
|---|---|---:|---:|
| 61 | K≤820, impossible here | — | — |
| 62 | not excluded | at least 28 | at least 14 |
| 63 | not excluded | at least 30 | at least 18 |

For G=61 the K≤820 assertion itself is independent of the rank and of S=5. In the last two rows the high-line counts do impose the S5-derived K≥822. The degree-five case does not occur in the original all-grid chart; the established 63-grid case also has no degree-six line. Triangle edges partition all 693 graph edges, and in the all-grid case every edge of T lies as a rung in exactly d(T) prisms. Thus at least 42 (or 54) distinct physical edges are on triangles of degree at least four. Since at most one edge of the entire graph can lack its second 121 direction, **every one of these triangles has at least two double-direction edges**.

## Exact arithmetic

Reuse the complete 24,594 physically necessary catalogue columns, universal flags and path inequalities of the [two-family grid-collision price](https://github.com/mxym/math/commit/0e8998c671b3b70be7f2ce0d62c54c917987f5ea); no new diagrams are omitted. At each fixed G impose equality on the grid-count row. At 61 include the tautology K≥0; at 62,63 use K≥822. Grid columns have target minus their sum of six line degrees for the first objective. For the other objectives count incident lines of the indicated degree at points: this is exactly three times the triangle count. The G=63 conditions on degree six, private lines and unused lines are imposed **only** at 63; no 64-grid flag is used as a filter.

For transparency the prices use integer column remainders: if the least per-column surplus is −c, subtract c times an a priori upper bound on the number of actual objects in any assignment. There are 99 point objects, G grid objects, ≤231 line objects, ≤231 line-matrix objects (one on a line of degree 2,3,4), and ≤6G slot objects (one per incident grid/nonprivate line, demonstrably also by the chart's hit balance). Thus at most 561+7G objects occur. All five certificates are evaluated exactly, no LP tolerance is used. At 61 the bound is K≤821.86184074; K is even because d²≡d modulo two and Σd=6G. The other four bounds on three times the objective are ≥82.34936455, 41.32540618, 87.01863030, and 54, respectively.

Run `python -IB verify.py` in the checkout, or pass the existing `conway99-six-v1.tar.gz` as the one positional argument. Only the Python standard library is needed. As before, these are necessary conditions for the top layer rather than an exclusion of it, and say nothing by themselves about smaller S.
