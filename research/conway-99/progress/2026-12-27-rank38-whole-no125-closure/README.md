# Both rank-38 fourth-branch supports without a genuine 125 are impossible

Zhang, Yongxian

**Theorem.** In a rank-38 Conway 99 candidate, if no genuine 018 or 026 is present, then at least one genuine 125 is present. In particular both previously surviving no-125 supports of that fourth branch are excluded. This does not exclude a fourth-branch candidate with a genuine 125, the other rank-38 branches, or Conway 99 as a whole.

Take the opposite hypothesis. Write D for the number of physical unoriented 016s, L for the number of unoriented Fanos, U for the full ordinary genuine 123 population and N for its native subpopulation. The [prior full-domain reductions](https://github.com/mxym/math/commit/374ab377583b73efe98536427c8cd0e1de5a6d74) give native positive-edge total E=0 and N≤1 on these supports, and the [E=0 Fano bound](https://github.com/mxym/math/commit/ddd1b3799e284b2c42b600818b6a2770543cf668) gives L≤8−2N. No particular value of N, D, L, ordinary positive-edge total, or 121 stock is fixed in the certificate.

Let Z be the actual number of unordered different 016s with the same projective residue. The [finite covariance/contrast bound](../2026-12-26-rank38-finite-ordinary-seven/) gives excess e≤18 when N=0 and e≤17 when N=1, hence Z≤binom(19,2)=171 throughout. Let O count *opposing common stations* on unordered angular-two 016 pairs, not such pairs themselves. The [complete ordinary 123 invoice](https://github.com/mxym/math/commit/6c3acdd270da6ef10f8a7e4524b25a3791544b80) gives O≤U+Eord. At most U−N of the ordinary 123s can have a positive edge, since each has at most one and their N native members have none; thus O≤2U−N. This does not say Eord=0.

The rank-38 [protected-five physical-edge theorem](https://github.com/mxym/math/commit/aa31a68cd40c5cc9fe8e5a8fa33e6edfe78d7dcc) says
```
48D ≤ 15939 + 17O/6 + 2Z/5.
```
Multiply by 30 and insert the two upper bounds. Every actual candidate must satisfy
```
T = 480222 + 170U − 85N − 1440D ≥ 0.
```
The attached original-coordinate certificate gives the opposite, **T ≤ −10014281/2137 < 0**, throughout both supports. Specifically, −T is 10014281/2137 times the constant row plus 39 strictly positively priced, physically nonnegative rows and 58 signed identically zero rows. All 221 coordinates are checked exactly. No LP tolerance, integer rounding, Fano-presence split, or residual D-interval exclusion is required.

Of the named rows beyond the pinned [original 221-coordinate inputs](../2026-12-27-rank38-physical-022-stock/), the only inequality rows with positive price are `L8=8−2N−L` and `tangent6=G024+2772−2g+2U−224D+49896`, where g=G121. For the latter the [nonedge cap-sharing theorem](https://github.com/mxym/math/commit/01fd4e169ccfc05398afeae3f46b49aa23e5cb4d) gives 224D−49896≤2b4+O, while its disjoint 121 bank gives 2b4≤G024+2772−2g and O≤2U. The only added zero row is the proven native E=0. All other rows come unchanged from the public pinned cone, excluding the fixed four-native phase, Fano count, fixed D, saturated g, and the unfixed physicalW row.

For a clean replay from this repository, run `python -IB verify.py` in this folder, or give the repository's `research/conway-99/progress` directory as its sole argument. Python standard library only; `price.json` holds the full exact certificate. Output: 221 entries, 39 positive and 58 signed, strictly negative T.