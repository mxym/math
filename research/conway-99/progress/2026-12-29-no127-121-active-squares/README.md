# At least 85 double-121 edges with two distinct clean-226 squares if genuine 127 is absent

Zhang, Yongxian

In the rank-38 entrance with genuine 018 and no genuine 026 or 127, at least **85 distinct physical edges** must each have two independent centered genuine 121 directions and lie on **at least two distinct active clean-226 squares**. The squares at different edges may overlap and the edges need not be vertex-disjoint. This is a necessary local target, not an exclusion of that configuration or of the entrance.

Write g for the number of actual positive-charge genuine 121 fields and G for the number of actual positive-charge 226 fields. The [positive-pair and diagonal switch theorems](../../unpublished-neighbor-sieve/shared-norm-18/u226-positive-pair.md) imply every 226 is clean and its active square supports exactly two 226 fields, one on each diagonal; see the [unconditional uniqueness and eight-square cap](../../unpublished-neighbor-sieve/shared-norm-18/active-square-eight-all.md). In particular G is even. Each of the G/2 squares has four edges, giving **2G edge incidences**, and at most eight per edge. Independently the [two-direction cap](../2026-12-21-all-rank-two-direction-cap/README.md) gives at most two projective centered lines per edge, with exactly two positive-charge fields per line. If D2 edges carry two lines, g≤4D2+2(693−D2); hence D2≥g/2−693 and g≤2772.

One 165-term certificate on the [unrestricted no127 cone](https://github.com/mxym/math/commit/dc8c60141ff2aca1c6dccfe4ccc3abc0ceb718e6) proves
~~~
g+G/2 ≥ 933754921104499696202522288297230931 / 301836326557503666176866943656854 > 3093.
~~~
The left side is an integer, so it is at least 3094. This inequality does not use an assumption on the overlap of 121 edges with the active squares. At most 8(693−D2) incidences are on other edges, so double edges support at least 2G−8(693−D2)≥4g+2G−11088≥1288 incidences. Even after allowing one incidence on *every* double edge, the excess is at least 1288−693=595. A double edge with at least two active squares contributes at most seven excess incidences. Therefore at least 595/7=85 such edges occur.

To replay run `python3 -IB verify.py` from a full checkout; equivalently use the same five original inputs as in the linked no127 inventory. The verifier rechecks the exact rational identity across all 221 coordinates and independently enumerates the physical count inequalities. No extra single-source signed-flag equations or equality of a local relaxation to an actual graph are required.
