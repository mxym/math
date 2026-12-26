# Many distinct clean original 028 lines must have low matching degree

Zhang, Yongxian

Work in the rank-38 fourth face without genuine 125 (no genuine 018, 026 or 125). This covers both remaining no-125 supports: the eight-color +230 and nine-color +228,+230. It does not assume absence of 228, or absence of 121. By [the whole-face unique-Hoffman exclusion](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca), the original Hoffman population vanishes. A line below means an unoriented signed-unit original neutral 028, with two shores of 14 vertices each. A line is **clean** if it has no extreme native 123 (no two original true 123 fields with difference either orientation of the line). It is **matching** if both its same-shore subgraphs are matchings, possibly empty. Let e denote the number of edges *on each shore*, so a line has 2e same-shore edges in total.

| Assumption | Simultaneous property of each counted line | Minimum number of distinct lines |
|---|---|---:|
| whole face | clean, matching, e ≤ 4 | 114 |
| whole face | clean, matching, e ≤ 3 | 68 |
| N ≥ 3 | clean, matching, e ≤ 2 | 14 |
| N ≥ 8 | clean, matching, e ≤ 1 | 13 |

Here N=C123−99 is the number of true original charge-one cost-23 fields. The quotas are nested and are not to be added. These statements do not imply that a zero-edge line exists or exclude the whole face.

## Physical stocks and the missing 339 coordinate

Use the [original H=0 price](https://github.com/mxym/math/commit/bb1475e104ceace035e297e54a303cd353d8f1d8) notation: U=C028/2−6N+E counts the actual unoriented original 028 lines, E=693a770 counts original true 123 positive edges, and L=C339−231 is the original positive-charge 339 surplus over ordinary triangle stations. I=98406a1023 and J=49896a1823 count genuine original 339 with independent or single-edge positive triple. Known N≤11, N+I+J≤74, U≥303, L≤73. All a's here are original (C) chart coordinates, not all-extension populations.

Write Q0 and Qadj for native nonunit 339s with one negative double and two nonadjacent or adjacent positives respectively. For a charge-three cost-39 field G, sum G(G+1)=6. A −3 would consume all six with no positive neighbor, contrary to (AG)(p)=6 there. A +2 shifts to original charge-two cost-22 (excluded). A negative double then forces exactly two unit positives or a second negative double with one positive or a third negative double with no positive; the latter two are impossible since at every double (AG)(p)=2 requires two positive neighbors. Thus the unique double is adjacent to both positives. For a unit 339 the positive shore is either independent, one-edge, a path, or a triangle. A path gives a nonzero original 014 after subtracting its three stations (squared norm 14); unavailable. A triangle is exactly its ordinary station sum: at each positive site, its other 12 neighbors must be negative; the 36 such negative sites are disjoint because adjacent vertices have one common neighbor. Hence L=I+J+Q0+Qadj.

There are 99(C(14,2)−7)=8316 unordered induced three-point paths with designated center. A native 339 having values (+1,−2,+1) on that path is precisely one Q0 field, once only; the canonical marked-shell row is a3084. With adjacent positives the rooted triangle row is a3803, whence Qadj=693a3803. The [original positive-edge inverse](https://github.com/mxym/math/commit/f16b4dad27fd566c492f6efc5c4e187b0bae9905) gives N+E=693a3803+J. The resulting exact signed identity used in the four prices is therefore

    Q0 = 8316a3084 = L−I−N−E.

The [monochrome-wedge return](https://github.com/mxym/math/commit/8bb8caf2222e1c16ae4082849e7a3d97e227b540) implies that the whole-graph number W of same-shore induced P3s across all signed-unit original 028 lines satisfies W≤3I+Q0. Same-shore triangles are impossible (subtracting their three stations gives charge 3, cost 25, below absolute mass 33). A nonmatching line therefore has at least one such P3 and in particular e≥2. As a preliminary check, W≤3(L−N−E)≤219−3N. By the [native 123 pair inverse](https://github.com/mxym/math/commit/f2d504493ba477aa9b877a55040d4aae6d256ba4), at most C(N,2) lines are dirty. Already at least U−(219−3N)−C(N,2) ≥ 62 lines are clean and matching. The table is considerably stronger.

## Count genuine incidences with raw marked upper bounds

For a true line and one of its same-shore edges, orient the line with the edge positive; this is a unique orientation. Its unique common neighbor on the graph triangle is negative or zero, never positive. The full *raw* original 028 inventories on these triangles give

    Rtrue = sum_over_lines 2e ≤ XA + ZA,
    XA = 693a3660 [++−],    ZA = 693a3715 [++0].

The coefficient 693 counts unordered graph edges (each specifies its triangle and the marked opposite cap). No other factor of two is present; the two shores were already counted by choosing the sign. Raw marked counts may include nonunit fields, which is harmless for this upper bound. The replay checks all three canonical atoms 3084/3660/3715 against the input chart. They are the center-rooted path [T2,C,(-5,57,1,2,1)] and triangle [T3,C,(-7,91,0,2,2)] / [T3,C,(-6,72,1,1,2)]. Equivalently their physical pretranslation markings are (339,+1,−2,+1), (028,+1,+1,−1), (028,+1,+1,0) using the distinguished vertex in the triangle convention.

Fix c=2m∈{4,6,8,10} and let X be the number of clean matching lines with e<m. Start with c on each of the U clean-or-dirty axes. Remove the dirty lines at cost at most c C(N,2); charge their actual edges nothing. Clean matching high lines spend at least c same-shore edges, while the X exceptions cost at most c of deficit each. Each clean nonmatching line spends at least four edges and so costs at most c−4 in deficit, with their number at most W. Therefore

    c X ≥ c(U−C(N,2)) − (XA+ZA) − (c−4)(3I+Q0).

Since 0≤N≤11, C(N,2)≤5N, which supplies a single affine proof covering every integral N. The original 221-coordinate certificates give lower bounds on the right with 5N substituted. The respective real lower bounds exceed 1134, 536, 80 and 50 for c=10,8,6,4 (last two conditioned as in table). Taking the ceiling after division by c gives 114,68,14,13. The certificate inequalities permit no nonzero residual on any original coordinate, including all angular coordinates.

## Independent replay

Use the same four hash-pinned inputs as [the original H0 replay](https://github.com/mxym/math/commit/bb1475e104ceace035e297e54a303cd353d8f1d8). The fifth argument below is the folder containing that commit's verify_prices.py and certificates.json (both independently hash-pinned by this checker). The script first replays its full four source certificates, then exactly verifies this package's four prices. No solver, floating point or extra packages are required.

    python -IB verify.py rank38-four-families.zip PARENT_221_VERIFY.py replay.tar.gz joint.b64 PATH_TO_H0_PACKAGE

