# Excluding B=100,201 on the rank-38 terminal-six face

Zhang, Yongxian.

The previous [upper proof](../2026-12-22-terminal-six-upper-tree-100201/README.md) left B≤100,201. At its remaining endpoint the following two exact trees exclude both G flags, so `B≤100,200`. Together with the same certified lower bound, the interval on this face is **99,385–100,200** (difference 815). The conclusion is not a whole-rank or graph exclusion.

The same [complementary branch coverage](../2026-12-22-terminal-six-upper-tree-100228/README.md) applies, leaving Q=1,T=E=H=0, G=0 or 1. No G014 assumption is made. The [fixed-extension support gap](https://github.com/mxym/math/commit/a6347b72ca9552352804cc91088637937a92ba7c) combined with G335≡5B mod 7 forces G335≥15 here (more generally ≥5 times the representative of B mod 7 in 0,…,6). Only this extra nonnegative row and B=100,201 are added to the original chart.

The complete trees have 11 and 10 interval nodes and two empty leaves each. Both prove G014/2=0, then split the two possibilities L20=24,625 and 24,626. The first branch closes at an empty interval for i; the second closes for PL at G=0 and PV at G=1. Each split or leaf is checked using exact rational coefficient equalities and inward-rounded integer endpoints. All branch forms are the actual physical counts or integer forms certified in the [earlier 99,381 verifier package](../2026-12-22-terminal-six-low-tree-99381/README.md); no new integrality assumption, auxiliary solver, or floating-point feasibility status is used in verification.

```sh
python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT
```

The eight source inputs are the same pinned original files as in the previous upper proof. An independent exact run against those files passed both trees and all 21 nodes after checking the two certificate hashes.
