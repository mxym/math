# Joint stock bounds for rank 38 without genuine 018, 026 or 230

Zhang, Yongxian

If genuine 018 and 026 are both absent (the fourth rank-38 entry) and **genuine 230 is absent**, the following simultaneous necessary stock bounds hold:

|physical stock|integer bound|
|---|---:|
|unoriented 016 lines D|≤265|
|unoriented 024 lines L24|≥3347|
|genuine positive-charge 121 fields g|≥2156|
|genuine positive-charge 337 fields B|≥88728|
|genuine original-class 123 fields S (station translates removed)|≤6|

This covers both supports **with or without genuine 228**. Nothing sets 228, or raw 230 translations, to zero. It does not close either support. The previous exact-eight +125 case gave D≤319, L24≥2251, g≥1714. Here the two essential joint physical rows are:

* Each double 121 edge charges two distinct unoriented 024 axes, neither usable by an ordinary-product-four 016 pair. Thus b4+g≤L24+1386; see [the disjointness proof](https://github.com/mxym/math/commit/fdfe30a85882f4523e520a0872d57d1c3a3dd17e).
* Count repeated same-shore nonedge pairs among all true 016s: each contributes 56 to the total through 4158 nonedges. Orthogonal pairs never contribute ([proof](https://github.com/mxym/math/commit/5fd447fed0f40df59fb9ddc3103cc9c316245a79)). Products one and two can only be paid by rooted genuine 228 and 230, respectively. A **double-invoiced 228 forces a genuine 230**: in the [two-root proof](https://github.com/mxym/math/commit/c34b255f2a8830b88f3a74a495a0ea7d1b727221) each product-two cross pair already has two opposite-sign disagreements y,z. It therefore has four agreeing sites, split two of each sign because three same-sign agreements force product ≥5. Taking its two positive common points gives a true 230 by the same real two-positive invoice used to define these roots. Hence each 228 can pay at most one root on this domain. With no true 026/230, there remain only b3 (in fact zero) and 2b4 (products five/six excluded [here](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513) and [here](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0)). Thus 56kD−4158 binom(k+1,2)≤344U228+b3+2b4 for every nonnegative integer k, where 344U228 is the original chart normalization for the actual positive-charge population, not the raw shell.

The old near/far colored fan and cone rows have only the fourth entry's no018/no026 hypotheses. Their original physical-row generator checks all 513 admissible colored-neighborhood signatures, including nonunit raw026 strata. Only jointly scoped rows with prefix allfourth/ are admitted; no no121whole/ or exact-eight-only occupancy bound is used. Aside from the ordinary absence of 018, genuine 026 and their resulting angle zeros, the sole new absence equality is U230=0. The original 221-dimensional chart is unchanged. The exact dual strengths for the five respective targets (−D,L24,g,B,−S) are approximately −265.017, 3346.127, 2154.912, 88727.799, −6.762; this decimal display is not used for validation. For g use the established true 121 reflection at the main edge, so g is even. Each certificate is an exact signed linear combination of equalities and nonnegative multiples of physical inequality rows, plus its stated rational constant.

Standalone stdlib replay (five hash-pinned published inputs are accepted, no LP solver):

    python3 -IB verify.py source.zip base.py replay.tar.gz joint.b64 /path/to/exact-eight/verify.py

Use the same first four files as the [previous two exact-eight certificates](https://github.com/mxym/math/commit/2fa8e0fe167ac22bffd9a4dc53928810f51823a8), and its original verify.py as the fifth. Same author and original repository; the wrapper verifies the pinned SHA-256 before harvesting its row definitions, bypassing the exact-eight certificate loop and its additional absence hypotheses. All 221 coordinates of every identity must agree.


The frozen certificate SHA-256 and all five original-coordinate identities were independently cold reproduced. The source checks 93 or 138 named nonzero physical terms per price over all 221 coordinates; all bounds above are necessary only.
