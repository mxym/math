# In a 118-point cap, no 19-point cut contains a nine-point solid

Author: Zhang, Yongxian

If a 118-point cap in PG(6,3) exists, **every 4-space through any nine-point solid has at most eighteen cap points**. This does not exclude a nine-point solid, exclude 19-point cuts not containing one, or improve the overall 112–118 interval.

The [integrated proof](PROOF.md) closes Class19, the last marked 19-point type, using the local width-47 lemma and the [seven other types](https://github.com/mxym/math/tree/663a631e09854871db211dbb897790aa8e10d831/research/theory-2026-12-12/pg63-n118-marked-k19-class19). The local hypotheses are supplied by the previously verified [ten-point-solid exclusion](https://github.com/mxym/math/tree/9c7b21213266e25a8e82eb2ea91e4128d77532de/research/theory-2026-12-12/pg63-n118-no-ten-point-solid) and [marked 20-point exclusion](https://github.com/mxym/math/tree/6f54604c8482bd552f23b70989891282244d06c3/research/theory-2026-12-12/pg63-n118-no-marked-k20). After normalizing the first hyperplane, one must reselect the second largest at the resulting cut; all 11 ordered width rectangles cover that change of flag. The 44,44,44,43 pencil is treated separately.

The original run completed all eleven rectangles (7,716,935,850 physical pairs, counted with overlap, and 4,383,717 exact fallback pairs). An independent cold audit [regenerated the physical catalogues and checked all group, extension and fallback inputs, terminal ledgers and live controls](INDEPENDENT-GEOMETRY-AND-CONTROLS.txt), with 22 direct row-pair checks. A separate independent cold replay [reproduced all 42 blocks of the 44,44,44,43 pencil](INDEPENDENT-STAR-REPLAY.txt). The eleven large joins were **not** independently rerun. Instructions for doing so are included.

Archive: `class19-118.tar.gz` (SHA-256 `c477da3270eb5c84410fb0f0f722f4a23c4d512031a6003c19ee46a7e763f787`).
