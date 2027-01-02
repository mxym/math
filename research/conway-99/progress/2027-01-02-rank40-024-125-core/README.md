# Rank 40: three unconditional covers, and six required types without 024 and 125

Zhang, Yongxian

At original station rank 40, write N for the graph-wide **genuine signed-unit** populations of the indicated types. A neutral population counts both signs and a positive-charge population counts its indicated orientation once. Let D=N016/2 be the ordinary unoriented count. With **no absences** the following holds simultaneously:

|Population sum|Lower bound|
|---|---:|
|N016+N024+N125|56|
|N024+N026+N125|341|
|N024+N125+N228|946|

The first is a rank-40 complement to the [earlier rank-38 cover](../2026-12-21-disjoint-family-covers/); it is disjoint from [the rank-40 018/026/337 cover](../2027-01-02-rank40-three-ledgers-710/). The second statement strengthens the support consequence of the [four-stock inequality](../2027-01-02-rank40-four-unavoidable-stocks/) by allowing 121 without replacement. The three new conclusions are simultaneous constraints, not disjoint receipts. The second and third also retain their dependence on D:
~~~
N024+N026+N125 ≥ 276603/812 + (1986/203)(188−2D),
N024+N125+N228 ≥ 946 + 8(188−2D).
~~~

**If 024 and 125 are both absent**, at least six marked types occur. Five are mandatory, namely 016,020,026,127,228, and at least one of 230,337 occurs. More precisely
~~~
30 ≤ D ≤ 50,     N127 ≥ 2D,     N020 ≥ 128,
N026 ≥ 14972,    N228 ≥ 3300,   N230+N337 ≥ 4893.
~~~
Thus for an exact six-type support only {016,020,026,127,228,230} and {016,020,026,127,228,337} are left by this result. Neither existence nor elimination of these last cases is asserted. Some proper subfaces have earlier exclusions. No condition on raw 026 is imposed.

**Why the second table has stronger axis caps.** The source chart gives G024=N024 coordinate by coordinate. Absolute product four of two ordinary axes produces a genuine unoriented 024; in its absence the [heavy-free ordinary theorem](../2027-01-02-rank40-ordinary-heavy-free-fifty/) gives D≤50. Each pair of distinct Fano axes in this rank has absolute product 1, 2 or 4 by the [rank-40 Fano theorem](../2027-01-02-rank40-fano-twenty-nine/). Products one and two buy an actual 024, by [the contact payment](../2026-12-31-global-024-four-banks/); the remaining product-four graph is [triangle-free without a rank hypothesis](../2027-01-02-all-ranks-fano-four-triangle/). Thus F≤2. The ordinary-to-127 injection N127≥N016 is one of the known [original three-station chart](../2026-12-21-rank40-42-original-three-station/) rows; it does not require 337 to vanish.

**Source and verification.** In the first three prices use only [D≤94](../2027-01-02-rank40-complement-ninety-four/) and [F≤20](../2027-01-02-rank40-fano-physical-20/); neither numeric cap was optimized further. In the remaining five use D≤50 and F≤2, and impose precisely the two genuine absences, not any conditional dual-absence color table or zero-337 atom. The original unrestricted color rows and their physical atom labels come from the SHA-pinned 139-coordinate three-station chart. The other optional physical rows are those in its replay (the Hoffman endpoint injection and the original ordinary/127 and 121 estimates). The three universal exact right-hand sides before rounding are 230425/4137, 276603/812 and 946. The five conditional right-hand sides are checked without any floating arithmetic. For example the 026 cut is N026≥164690/11+(2984/11)(100−2D); the 228 cut is N228≥3300+16(100−2D). For 020 one has N020≥5420/43+(846/43)(100−2D). Neutral rounding uses an even integer.

Run `python3 -IBu verify.py` with the SHA-checked rank-40/42 source chart in its published sibling directory (or pass its directory explicitly). Only the Python standard library is needed. All eight positive-price lists and arbitrary-sign equalities retain their source row names.
