# At least 43,946 rooted high-angle same-star 337 pairs on the no121 six-type face

Zhang, Yongxian

Work in the rank-38 face with true-family support contained in {016,020,125,127,226,337}, in particular no018/no026/no121/no024/no228/no230. Use the independent exact whole-graph bounds \(U_{337}\ge78{,}387\) ([no230 census](https://github.com/mxym/math/commit/a05f6343)) and \(U_{335}\le1{,}948\) ([335 certificate](2026-12-21-rank38-final-six-stock-bounds/README.md); every 335 is signed-unit). No pair or triple is assumed eligible in one common maximal extension.

A rooted seed of a 337 consists of one positive root p and the four zero neighbors O of p. Since 026 is absent, the other ten neighbors are negative and the four zero neighbors are on four distinct axes of the neighborhood matching (7K_2). There are at most \(99\binom{7}{4}2^4=55{,}440\) possible seeds. Every 337 contributes exactly two rooted flags, so the total bucket size is 2 U337.

Let H be the number of unordered pairs in these buckets whose physical inner product is at least 17, with the seed retained as a flag. In each bucket remove one endpoint per such edge, costing no more than H fields across all buckets. Any four same-bucket fields have pair-product sum at least 104 by the [common-star four-field bound](2026-12-21-common-star-337-shell-switches.md). Thus each surviving bucket has at most three fields. If it has three, the similar triple bound is at least 48, and each angle is at most 16; hence all three products are 16 and the sum is 48.

Write A for the matched partners of O and N for those ten neighbors of p that are negative. For the surviving triple apply the common-star transform
```
             W=b_1+b_2+b_3+2·1+2d_p+D_N.
```
It has charge three and squared norm (2·48−61=35), hence is a genuine335, with its unique positive at p and exactly four zero neighbors A. The mates of A recover the original O. Therefore the surviving size-three buckets inject into actual 335 fields. This does not require the original triple decomposition of W to be unique, since exactly one surviving triple is used in each such bucket and different buckets give different W.

Consequently
```
  2 U337 ≤ 2·55,440 + H + U335,
  H ≥ 2·78,387 − 110,880 − 1,948 = 43,946.
```
The tally is rooted, not a claim of 43,946 distinct unordered physical pairs. A pair can be flagged at no more than its two common positive roots. In fact if flagged at both roots, it has the same positive pair and agrees on both full neighborhoods: their common neighbors are negative and the union of the two negative neighborhoods has 18 sites. Exchange size is then at most 17, so its product is at least 20. In addition the Fano/016 same-pair exchanges make physical angles 30 and 29 incompatible with the same positive pair in this face (they force 121 and 230 respectively). Pairs of angles 17,18,19,29,30 are therefore each counted at most once.

