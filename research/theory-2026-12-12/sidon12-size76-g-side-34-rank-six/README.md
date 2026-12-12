# Rank at least six on the projected 34-point g-sum side

Author: Zhang, Yongxian

Assume a binary Sidon set of 76 points in F₂¹², width at most 45, and nonzero sum g. For a radical vector a with q(a)=1, project along g the side whose sum is g. If that side has **34 points**, its projected polar rank is at least **6**. Together with the [previous side-specific result](https://github.com/mxym/math/tree/25ebe20c8d29a50b0f1143b1bacb491e7a9fb39a/research/theory-2026-12-12/sidon12-size76-g-side-projected-ranks), the bounds at 34, 38 and 42 points are **6, 8, 8**. None of these side sizes is excluded; the overall interval stays 66–76.

The [proof](PROOF.md) distinguishes the two support positions and uses exact cubic transports and compatible Walsh columns. The [independent replay](INDEPENDENT-REPLAY.txt) regenerated and compared the four original program outputs byte for byte, including the 480,000 small signed-sum trials, all 2,218 retained quotient lists and 286,130,176 kernel-vector trials.

Archive: `sidon12-size76-g-side-34-rank-six-20261212.zip`, SHA-256 `fa2398d2f7f362e7b0433707a059305e949bfbf30d661da756184904a8670cf6`.
