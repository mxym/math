# At least 133 completely loaded triangles and 77 three-flag active squares

Zhang, Yongxian

Assume the first rank-38 entrance, with genuine 018, no genuine 026 and no genuine 127. Suppose that a physical double-121 edge is on at most two active clean-226 squares. This last assumption is not proved here. No assumption is made on genuine 228.

An edge is **good** if it carries two centered projective 121 directions and lies on two distinct active squares. A triangle is **complete** if all three of its edges are good. Then at least 133 distinct physical triangles are complete, and at least 77 distinct active squares have **at least three sides whose own triangles are complete**. In each of the latter squares two such sides are opposite. This is stronger than saying that just these sides have two directions, and does not claim those two sides are the positive diagonals.

Use the [fourteen-edge star ledger](../2026-12-29-full-double-121-star/README.md) and its original price. Let b count the non-double edges, m0 those carrying no 121, d=693−b and S the number of active squares. Put t=g+S−3094 and B the sum, over non-double edges, of eight minus their actual active-square load. In this setting t,B≥0 and the cited derivation gives

    S=322+2(b+m0)+t,
    T=Σ_double (2−load)=98−2b−8m0−4t−B.

Every double edge that is not good spends at least one unit of T. Thus h, the number of good edges, satisfies h≥d−T=595+b+8m0+4t+B. The 693 ordinary edges belong to exactly 231 physical triangles, each edge having one common neighbor. Every noncomplete triangle needs an edge among the 693−h nongood edges, and different triangles cannot use the same edge. Hence the number H of complete triangles is at least

    H≥231−(693−h)≥133+b+8m0+4t+B.

Count flags (active square, one chosen side from a complete triangle). There are exactly 6H: for each of its three sides the triangle supplies precisely its two actual active squares. These six squares are distinct for a fixed triangle, because an induced square cannot contain two adjacent edges of the same triangle. A side belongs to exactly one triangle, so one active square carries at most four such flags. If A counts squares with three or four, then 6H≤2(S−A)+4A. Therefore

    A≥(6H−2S)/2≥77+b+22m0+11t+3B.

Three distinct sides of a square include an opposite pair. The actual caps of distinct sides are also distinct: any outside common cap on adjacent or opposite sides would see a diagonal pair already having its two common neighbors inside the square. In particular each of these A squares contains an opposite pair of good sides on different complete triangles, yielding at least A different square-marked opposite pairs. This does not assert they have different H39 isomorphism types, or that any of them are impossible.

Run `python3 -IB verify.py` to check all feasible ledger values and the side multiplicities. The complete triangle or the three-flag square provides a necessary target; this short proof does not settle either remaining no127 palette.
