# Local 022 price of crowding single hats around a double-hat 226

Zhang, Yongxian

Assume true 024, 026, 228 and 230 are absent. Fix a square and a positive diagonal \(P\). Suppose its family contains a genuine double-negative-hat 226 \(T\); let there be \(s\) genuine single-negative-hat 226s on \(P\). Then at least \((s-2)_+\) of these \(s\) fields \(S\) make the exceptional same-positive pair with \(T\) whose signed-unit difference is an independent neutral 022. There is no rank or negative-triangle hypothesis. This is a lower price on marked exceptional pairs, not a multiplicity claim for unmarked 022 fields.

All fields considered have their dark negatives in the same set \(D_0\) of at most 19 points (dark vertices missing all four square-edge caps). For a single-hat field \(S\), write \(L_S\) for its five dark negatives and \(A_S\) for its ordinary A eight-set. The [fixed-hat theorem](2026-12-21-226-equal-single-hat-cap/README.md) gives at most two fields for each named negative hat. In a two-field same-hat family their \(L\)'s are disjoint and their ordinary A sets have one-sided exchange six: its exact margin list is \((5,3,5),(6,3,5),(6,4,5)\), with the first excluded by no026.

The [mixed-square margin theorem](2026-12-21-226-mixed-square-margins/README.md) gives for two fields \(S,S'\) with different negative hats on \(P\):
\[
\begin{array}{c|c}
|L_S\cap L_{S'}|&\text{allowed ordinary A exchange}\\\hline
2&1\\
1&3,4\\
0&2,3,4,5
\end{array}
\]
This is exactly its no024/no026/no228/no230 residual table, with dark exchange \(d=5-|L_S\cap L_{S'}|\). In the bipartite array indexed by the two hat orientations, a cell of value two forces every other cell in its row or column to have value zero. Otherwise one of the alternatives has ordinary A exchange at most four to the same field, while the value-two cell gives exchange one; the triangle inequality would contradict exchange six within a two-field same-hat family. Consequently the sum of the dark intersection cells is at most two for a \(2\times1\) array and at most four for a \(2\times2\) array. These follow either by all entries being at most one, or by considering the forced zero neighbors of a value-two cell.

For a same-positive \(S/T\) pair, the same margin theorem gives \(|L_S\cap L_T|\le1\), except when this intersection is exactly three and ordinary A exchange is exactly three. The exceptional signed-unit neutral difference then has squared norm 22. Its shores are independent: a same-shore edge of a true neutral 022 would give a true 230 by the two-station edge reflection.

Now \(|D_0\setminus L_T|\le9\). A nonexceptional single-hat field provides at least four points to this complement; an exceptional one provides exactly two. Within each hat orientation these contributions are disjoint. When \(s=3\) and all fields were nonexceptional, the two orientation-unions in the complement would have intersection at least \(8+4-9=3\), above the bound two. When \(s=4\) and there were at most one exceptional field, the corresponding intersection would be at least \(16-2-9=5\), above four. Thus at least \(s-2\) exceptions are required in both cases; \(s\le2\) needs no condition.

A simple reverse flag can also be read from an exceptional output. Under the orientation \(\delta=S-T\), the old zero hat \(z\) of \(S\) is positive, and its old negative hat \(h\) is a zero of height zero: all its neighbors have the same value in both fields (two positive corners, the two fixed caps, and the private wing \(B_h\) which is zero in both). The two common neighbors of \(h,z\) recover \(P\). Supplying \(h,z\) together with the oriented \(\delta\) identifies a unique input pair because \(T\) is unique on \(P\) without 026, and \(S=T+\delta\). The statement does not identify \(h,z\) from \(\delta\) alone.

