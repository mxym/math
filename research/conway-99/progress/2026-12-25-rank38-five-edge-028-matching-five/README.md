# A terminal physical 028 with two matching shores has at most five actual exchanges over all positive pairs

Zhang, Yongxian

On the rank-38 seven-family face 016,020,121,125,127,226,337, fix a genuine unoriented 028 f with five disjoint edges and four isolates on each shore. At most **five** unordered co-positive radius-fourteen 337 exchanges have this difference anywhere in the graph, even across different positive pairs. Together with [one junction](https://github.com/mxym/math/commit/431fa463bee4f8ed42450523afda8bd8a78a2641) and [two junctions](https://github.com/mxym/math/commit/2ba5b5f8e365c91b69b739ce68d2cac5570a814e), the physical terminal-axis ceilings for J=0,1,2 are now **5,3,2**. They are upper bounds, not examples or proved sharp maxima. No complete rank exclusion follows.

## Six-record radius constraints

Six different records on a fixed f give six distinct exterior x fields. Their differences agree with those of the physical 337 sources and are neutral integral fields. From the [common-projection and short-neighbor theorem](https://github.com/mxym/math/commit/8cf4c8f8bd10cf2ef86e3c2c3ce04c1b0493ba91), after subtracting the same projection they lie on a sphere of squared radius at most V=4402/587. For their pairwise half squared distances r this gives each r≤2V<15 and sum r≤36V/2<135. Neutral minimum and the absence of true 018 and 024 imply r lies in {7,8,10,11,13,14}. A neutral with square≤24 is signed unit by the short station shift, so the absent true types are sufficient. We do not assume the radius-13 or radius-14 difference to be signed unit.

Color radius-seven pairs red and radius-eight pairs blue. From the [unique Fano](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415), there is at most one red edge globally within this family. Two uses on one line would be disjoint parallel edges. Equal sphere norm implies their starting points differ by a nonzero perpendicular neutral of half squared length d≥7. The long diagonal has half squared length d+7≤14, hence d=7 itself. This would be a second perpendicular Fano line, impossible. The physical local degree bounds from the same short-neighbor theorem give blue degree at most four at an ordinary vertex and three at a vertex of a red edge. No blue edge has two common blue neighbors (the actual product-eight partners of an 016 form a matching at a fixed source) and the ends of the red edge have no common blue neighbor (two 016 differences there would have product 9).

Start other pairs at ten. With b blue edges and e red ones, the minimum cost is 150−2b−3e. To cost at most 134 there are at least seven blue edges. The checker generates every blue graph on six vertices meeting this threshold and takes representatives under all permutations. It tries each allowed red choice under the blue stabilizer. On every as-yet uncolored pair add 0,1,3,4 to ten, exhausting the available slack below 135, and quotient only by permutations preserving both colors. The resulting **119** distance boards include all physical possibilities. No rank/discriminant screening, numerical relaxation or adjacency sample is used.

## Two physical obstructions cover all 119

1. A triangle of half squared distances 7,8,10 would give a true Fano and a true 016 of product 7+8−10=5 by taking the differences from their common endpoint. The [ordinary product-five exclusion](../2026-12-23-fano-support-and-016-signed-mass.md) holds at **all ranks**, even without this seven-family palette.
2. If four sites form a blue cycle with both opposite pairs at distance ten, subtract the sum of one opposite pair from that of the other. This integral neutral field has squared length 2(4·8−10−10)=24. It is a genuine 024, absent here. This applies to physical fields with different original positive pairs too.

Exactly 43 boards have only the first obstruction, 15 only the second, and 61 both, leaving none. Run `python3 -B verify.py` using the standard library.
