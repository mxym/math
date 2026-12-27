# A missing genuine 230 at rank 38 requires at least 11,699 genuine 125s; without 228 at least 15,029

Zhang, Yongxian

On the whole fourth entry (rank 38, no genuine 018 or 026), assume no genuine 230. Then the number of actual positive-charge, signed-unit 125 fields is at least **11,699**, independent of the presence of 228. If genuine 228 is also absent then there are at least **15,029**. These sharpen the earlier shared stock of 11,284 for 125 plus 230. They are lower bounds, not exclusions. They do not require the appearance of a 125 negative path of length two.

In the arbitrary-228 case the required exact 221-coordinate price has 36 nonnegative and 97 signed zero rows. The exact-eight case uses 28 nonnegative and 72 signed zero rows, including the [published opposite nonedge cap two](https://github.com/mxym/math/commit/d288d37a338194e8bc3bcd5534f7fe7d7f6e01d4), which gives D≤259 on that face. No 228 stock is set to zero in the larger case. Both objectives are 344·U125, **not** raw G125: latter also counts 16D nonunit shifts. The whole-fourth atom, finite-angle, physical-cone, algebraic and tangent rows are reconstructed as in the [previous whole-fourth bound](https://github.com/mxym/math/commit/0fe7f291d237bdecb06e16cd2f68b07e020d8cbd). Occurrence of residual column names in equalities is permitted only for the published fourth-entry zero columns. No additional restriction about local paths, edges or caps of a 125 is needed by these two receipts.

The exact lower values before taking integer ceilings are 995129532817725612104592982354873131318271794835365323369716648 / 66215406333987722541982448175957511480286843591005727272549 and 117256181287204704190982012465822659684513025244022292019484077897 / 10022909334349153034840361907712837941169368933454462523736168, respectively for exact eight and arbitrary 228.

Reproduce with the four existing hash-pinned public inputs (same order as the six-support original-coordinate proof):
```
python3 -IB verify.py rank38-four-families.zip ../2026-12-24-rank38-global-small-shelf-prices/verify.py ../2026-12-21-rank38-six-type-convex/replay.tar.gz ../2026-12-26-rank38-fourth-angle-five/joint.b64
```
